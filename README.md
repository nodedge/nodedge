# Nodedge — Engineering & Simulation Workbench

[![License: CeCILL-C](https://img.shields.io/badge/license-CeCILL--C-blue.svg)](LICENSE.en)

An independent fork evolving Nodedge into a generic, extensible engineering environment for scientific libraries, custom graphical interfaces and simulation kernels.

## Target workspaces

| Workspace | Purpose |
|---|---|
| Model Designer | Visual composition of typed engineering models |
| Panel Designer | Custom scientific GUIs and data binding |
| Simulation Studio | Configure, execute and monitor simulations |
| Data Analyzer | Explore, compare and export results, building on Dats |

Target execution modes: reactive dataflow, explicit workflow/batch execution, and time-driven or event-driven simulation. Interactive panels are clients of these runtimes.

The initial scientific integration will target [Astro](https://github.com/ludodo23/astro); external C++ ECSS SMP kernels are a later milestone.

## Status and development

This is a roadmap, not a claim that the target features already exist. Existing visual modelling, Python code generation and Dats analysis are inherited from upstream. Dependencies and packaging use PDM with a committed lockfile. CI runs regression tests on Windows and Ubuntu with Python 3.11/3.12 and validates built distributions. See the [development workflow](docs/development/pdm.md) and [contribution guide](CONTRIBUTING.rst).

- [Vision](VISION.md)
- [Architecture](ARCHITECTURE.md)
- [Roadmap](ROADMAP.md)
- [Architecture decisions](docs/adr/README.md)
- [Issues](https://github.com/ludodo23/nodedge/issues)

## Current installation and examples

Install Python 3.11 and PDM 2.29.8 first; see the [platform setup instructions](docs/development/pdm.md).

```text
git clone https://github.com/ludodo23/nodedge.git
cd nodedge
pdm use -f 3.11
pdm lock --check
pdm sync -G test -G dev
pdm run start
```

See [examples](examples) for existing models and datasets. The upstream PyPI package is not a release of this independent fork.

## Acknowledgements and license

Based on [Nodedge](https://github.com/nodedge/nodedge), copyright (c) 2020 Nodedge. We acknowledge its original authors and contributors. The original MIT license and copyright notices are preserved; see [LICENSES/MIT.txt](LICENSES/MIT.txt) and [NOTICE.md](NOTICE.md). The independently maintained derivative is distributed under [CeCILL-C 1.0](LICENSE.en), subject to existing third-party rights. Official texts: [French](LICENSE.fr) and [English](LICENSE.en). This fork follows its own roadmap.
