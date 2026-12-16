#!/usr/bin/env python3
"""Add CLMNT's landing page after FOMA builds. Never touch firmware sources or binaries."""
import argparse
import json
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / 'site/clmnt'
MANUALS = ROOT / 'docs/manual'
DOC_NAMES = [f'CLMNT_ORGANICA_1.0.5_{kind}_{lang}.pdf' for kind in ('Manual', 'Performance') for lang in ('EN', 'ES')]


def check(site):
    info = json.loads((site / 'build.json').read_text())
    if not (info.get('ok') and info.get('wasm') and info.get('fwsc') and info.get('name') == 'CLMNT'):
        raise SystemExit('FOMA build is not a successful CLMNT build; nothing published.')
    for name in ('index.html', 'app.js', 'style.css', 'firmware.wasm', 'firmware.fwsc'):
        if not (site / name).is_file():
            raise SystemExit('Missing original FOMA file: '+name)
    landing = (SOURCE / 'index.html').read_bytes()
    original = (site / 'index.html').read_bytes()
    if original == landing:
        original = (site / 'instrument.html').read_bytes()
    if not all(x in original for x in (b'tab-emulator', b'tab-install', b'tab-rescue', b'app.js')):
        raise SystemExit('Unexpected FOMA index layout; no files changed.')
    for name in DOC_NAMES:
        if not (MANUALS / name).is_file():
            raise SystemExit('Missing manual: '+name)
    return original, landing


def assemble(site):
    original, landing = check(site)
    assets = site / 'clmnt-assets'
    assets.mkdir(exist_ok=True)
    shutil.copytree(SOURCE / 'assets', assets, dirs_exist_ok=True)
    manual_out = assets / 'manual'
    manual_out.mkdir(exist_ok=True)
    for name in DOC_NAMES:
        shutil.copy2(MANUALS / name, manual_out / name)
    (site / 'instrument.html').write_bytes(original)
    (site / 'index.html').write_bytes(landing)
    assert (site / 'instrument.html').read_bytes() == original
    print('CLMNT website assembled:', site)
    print('FOMA emulator / installer / rescue kept at instrument.html (original HTML unchanged).')


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--preview', action='store_true', help='Use a separate copy of build/web for local testing')
    args = parser.parse_args()
    built = ROOT / 'build/web'
    check(built)
    if args.preview:
        preview = ROOT / 'build/clmnt-preview'
        shutil.copytree(built, preview, dirs_exist_ok=True)
        assemble(preview)
    else:
        assemble(built)
