# CLMNT — ORGANICA

**Generative synthesis and electronic music performance for the M-VAVE FM-1.**

![CLMNT boot screen](docs/clmnt/boot.png)

CLMNT is an experimental instrument built with FOMA on Felucca. It brings generative sequencing, multiple synthesis engines and atmospheric sound design together in an organic 240 × 240 interface designed for musical exploration and live performance.

## Features

- 39 instrument pages and 64 synthesized presets, including 17 polyphonic presets (up to four voices).
- Virtual analog, FM, wavetable and polyphonic synthesis.
- Generative sequencing with a new pattern at the first PLAY of a fresh session when the initial pattern has not been edited.
- EVOLVE, groove, step editing, parameter locks, harmonic tools and Clock Lab.
- Atmospheric drones, noise textures, modulation, delay, reverb and mastering tools.
- RGB565 artwork, animated musical graphics and the default ATELIER theme.
- RAM-only pattern memory; no persistent application flash writes. No external MIDI clock in the instrument code.

![CLMNT settings screen](docs/clmnt/settings.png)

## Status

**1.0.4 — public beta candidate, not yet a public release.**

The developer successfully built the firmware with FOMA, installed it on an FM-1 running Felucca and reported that the initial physical checks passed. Host simulation and WebAssembly checks were also performed during development. Compatibility across hardware revisions, rollback and recovery validation, and a distinct public USB identity remain release requirements. The current development identity is `FM-1_950`; it is not exclusive to CLMNT.

## Build and try locally

Clone this repository, start Docker, and run the following commands in the project directory:

```sh
./fm1 dev
```

Open http://localhost:8000 to try the FOMA emulator. For the hardware package:

```sh
./fm1 build
```

A successful 1.0.4 build produces `build/clmnt-1.0.4.fwsc`. See the [original FOMA documentation](FOMA-README.md) for toolchain and installation requirements. Until the release checks are complete, treat the package as experimental. Do not install an unverified build. Back up any important data before switching firmware.

## Development and distribution

The repository retains the upstream FOMA build system and history. The public emulator, installer and verified hardware package are planned; no public download is announced yet.

## License and credits

The CLMNT application source (`src/main.c`) carries a GPL-3.0-only SPDX identifier. Upstream components and bundled resources retain their respective licenses and copyright notices. Preserve those notices when redistributing or modifying the project.

Built with [FOMA](https://github.com/konsumer/foma) by konsumer and contributors, on Felucca by Hügelton Instruments / Leo Kuroshita and contributors. See the [original FOMA documentation](FOMA-README.md) and [typography attribution](docs/clmnt/TIPOGRAFIA.md), as well as the upstream licensing files.

*CLMNT is an independent experimental firmware project, not an official M-VAVE product.*
