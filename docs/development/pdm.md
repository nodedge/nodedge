# PDM development workflow

Use **PDM 2.29.8**, matching CI, and Python 3.11 for development. The package
declares Python `>=3.10,<3.13`; CI tests **3.11 and 3.12 on Windows and Ubuntu**.
Python 3.10 and macOS are outside that matrix. PDM manages environments,
dependencies and scripts; setuptools builds distributions.

## Clean checkout

Install Git and Python 3.11 first. Start outside any activated virtual
environment. Clone your own fork if you intend to push changes.

## Windows PowerShell

```powershell
py -3.11 -m pip install --user "pdm==2.29.8"
git clone https://github.com/ludodo23/nodedge.git
cd nodedge
pdm --version
pdm use -f 3.11
pdm lock --check
pdm sync -G test -G dev
pdm run test
pdm run lint
pdm run typecheck
pdm build
pdm run start
```

If `pdm` is not on PATH, use `py -3.11 -m pdm` instead. PDM creates a project
environment; activation and virtualenvwrapper are unnecessary. Do not copy
`.venv` or `.pdm-python` between machines. If an interpreter has been removed,
select the installed one again with `pdm use -f 3.11`.

## Ubuntu / Bash

Install Python 3.11 with venv support using your distribution's tooling.
Install the Qt libraries used by CI, then bootstrap PDM in its own environment:

```bash
sudo apt-get update
sudo apt-get install -y xvfb xauth libegl1 libgl1 libxkbcommon-x11-0 libxcb-cursor0 libxcb-icccm4 libxcb-image0 libxcb-keysyms1 libxcb-randr0 libxcb-render-util0 libxcb-xinerama0
python3.11 -m venv "$HOME/.venvs/nodedge-pdm"
"$HOME/.venvs/nodedge-pdm/bin/python" -m pip install "pdm==2.29.8"
export PATH="$HOME/.venvs/nodedge-pdm/bin:$PATH"
git clone https://github.com/ludodo23/nodedge.git
cd nodedge
pdm --version
pdm use -f 3.11
pdm lock --check
pdm sync -G test -G dev
pdm run test
pdm build
pdm run start
```

The bootstrap environment holds PDM; the project gets its own environment.
Launch `pdm run start` from a desktop session. Tests set Qt to offscreen through
the PDM script. For a manual GUI check, open an example model and a Dats dataset
from `examples/`, and check icons and both themes.

## Daily checks

After pulling, run `pdm lock --check` and `pdm sync -G test -G dev`. This installs
the project in editable mode with runtime, test and dev dependencies. Run these
commands from the repository root:

| Command | Purpose |
|---|---|
| `pdm run test` | Full pytest suite with offscreen Qt; required in CI |
| `pdm run coverage` | Tests with terminal coverage report |
| `pdm run lint` | Ruff diagnostics; currently nonblocking in CI |
| `pdm run typecheck` | Mypy diagnostics; currently nonblocking in CI |
| `pdm run format` | Rewrite Python files with Ruff; review the diff |
| `pdm build` | Wheel and sdist in `dist/` |
| `pdm run python tools/check_package_notices.py` | Check archive notices and assets after building |
| `pdm run start` | Launch application |

Append a test file or `-k expression` to `pdm run test` to select tests. Report
Ruff/Mypy findings separately from test failures and avoid unrelated formatting
changes. See [regression evidence](regression-baseline.md).

Optional groups:

```text
pdm sync -G test -G dev -G docs
pdm run docs
pdm sync -G test -G dev -G packaging
```

The docs script builds the inherited Sphinx manual; `docs/` is a separate
Markdown website. Packaging CI installs Twine 6.1.0 separately, checks archives,
installs the wheel in a fresh environment and runs `tools/check_wheel.py`
outside the source tree. Consult the workflows in `.github/workflows/` for the
exact validation commands.

The frozen `requirements/`, `tox.ini`, `.travis.yml` and pre-commit configuration
are inherited tooling, not the current CI contract. Hook installation is
optional; their older formatting versions can produce additional changes.

## Dependency changes

`pyproject.toml` and the committed `pdm.lock` are the source of truth. A normal
checkout must pass `pdm lock --check`; do not regenerate the lock to mask a
failure. `pdm sync` installs locked versions. `pdm install` may update the lock
when metadata changes; see [PDM lockfiles](https://pdm-project.org/en/stable/usage/lockfile/).

For intentional dependency changes, use PDM 2.29.8:

```text
pdm add "package==version"
pdm add -dG dev "tool==version"
pdm lock --check
pdm sync -G test -G dev
pdm run test
pdm build
```

Replace the example package names and versions. After editing `pyproject.toml`
directly, run `pdm lock`. Review and commit both dependency files. Check Python
3.11/3.12 and Windows/Linux compatibility, native wheels, license obligations
and distribution contents. Do not update frozen requirements as a substitute.
Keep environments, local interpreter paths and build outputs out of commits.

## Pull requests and releases

Create a dedicated branch and PR, describe the resulting behavior, use
`Closes #<number>` and record checks and limitations. The regression matrix and
**Package build and validation** job must pass; Ruff/Mypy remain diagnostic.

Building locally does not publish. Release publication is maintainer work;
the inherited release workflow needs separate review before use for this fork.
The upstream PyPI package and installers are not releases of this fork.

## Clean-checkout verification (#5)

On 2026-12-21, a fresh local Git clone of commit `3f6c14f` was checked on
Windows with Python 3.11.3 and PDM 2.29.8, without reusing the working copy's
environment. `pdm use -f 3.11`, `pdm lock --check` and
`pdm sync -G test -G dev` succeeded (88 dependencies installed).
`pdm run test` passed **139 tests**, with 24 deprecation warnings. `pdm build`
produced the wheel and sdist, and `pdm run python tools/check_package_notices.py`
verified their notices and resources. These results validate the documented
setup against that source commit; Ubuntu and Python 3.12 were not rerun locally.
`pdm run lint` reported 254 existing diagnostics (exit 1); `pdm run typecheck`
passed for 166 source files. No application code was changed for this ticket.
