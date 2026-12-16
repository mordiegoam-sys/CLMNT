[![CLMNT ORGANICA](docs/brand/banners/github-banner.png)](https://mordiegoam-sys.github.io/CLMNT/)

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

**1.0.5 — public beta.**

The developer built the firmware with FOMA locally and via GitHub Actions, and reported successful installation and operation on a physical FM-1, including switching between the development identity and the public identity `FM-1_360`. Host simulation and WebAssembly checks were also performed during development. Both known flash chip IDs are accepted by the inherited platform code; physical compatibility with every hardware revision is not established. Installation from official V15 and from a separate third-party firmware has not yet been documented here.

## Build and try locally

Clone this repository, start Docker, and run the following commands in the project directory:

```sh
./fm1 dev
```

Open http://localhost:8000 to try the FOMA emulator. For the hardware package:

```sh
./fm1 build
```

A successful 1.0.5 build produces `build/clmnt-1.0.5.fwsc`. See the [original FOMA documentation](FOMA-README.md) for toolchain and installation requirements. This is experimental firmware. Back up any important data before switching firmware. Use a reliable USB data cable and do not disconnect the device during installation.

## Development and distribution

The repository retains the upstream FOMA build system and history.

- [Try CLMNT in the browser / install](https://mordiegoam-sys.github.io/CLMNT/)
- [Download the firmware from GitHub Releases](https://github.com/mordiegoam-sys/CLMNT/releases)
- [Report an issue](https://github.com/mordiegoam-sys/CLMNT/issues)

## Sound resources

The CLMNT application contains synthesized preset parameter sets and additive wavetable data (ORGANIC and SPECTRAL), described in the source as generated offline. Noise and drone sounds are synthesized by the application. The application source does not identify imported recordings or commercial sample banks. The bundled source and resources retain their respective license notices; this description is not an independent audit of all upstream assets.

## License and credits

The CLMNT application source (`src/main.c`) carries a GPL-3.0-only SPDX identifier. Upstream components and bundled resources retain their respective licenses and copyright notices. Preserve those notices when redistributing or modifying the project.

Built with [FOMA](https://github.com/konsumer/foma) by konsumer and contributors, on Felucca by Hügelton Instruments / Leo Kuroshita and contributors. See the [original FOMA documentation](FOMA-README.md) and [typography attribution](docs/clmnt/TIPOGRAFIA.md), as well as the upstream licensing files.

*CLMNT is an independent experimental firmware project, not an official M-VAVE product.*

## User manuals

- [English User Guide](docs/manual/CLMNT_ORGANICA_1.0.5_Manual_EN.pdf)
- [Manual de usuario en español](docs/manual/CLMNT_ORGANICA_1.0.5_Manual_ES.pdf)


## Performance quick reference

- [English Performance Guide](docs/manual/CLMNT_ORGANICA_1.0.5_Performance_EN.pdf)
- [Guía rápida de performance en español](docs/manual/CLMNT_ORGANICA_1.0.5_Performance_ES.pdf)

