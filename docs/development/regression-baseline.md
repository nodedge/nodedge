# Regression baseline (#3)

This document records the original #3 evidence plan; the pending entries below
are historical placeholders, not the current CI status. For current setup
instructions, use the [PDM workflow](pdm.md) and check the latest GitHub Actions
run for the commit being reviewed.

The PDM regression workflow runs the inherited pytest suite on Windows and Ubuntu, with Python 3.11 and 3.12. Tests and installation failures are blocking; Ruff and Mypy are diagnostic until inherited debt is classified. Qt uses offscreen mode; interactive GUI smoke tests remain manual.

## Evidence

For each matrix job, retain JUnit XML, coverage XML and the resolved lockfile when available. Record commit, OS, Python version, dependency resolution, collected/passed/failed/skipped counts and failure categories. Compare failures against the pre-migration commit using the original frozen requirements and pytest configuration; do not mark inherited failures as regressions without comparison.

| Environment | Result |
|---|---|
| Windows / 3.11 | Pending |
| Windows / 3.12 | Pending |
| Ubuntu / 3.11 | Pending |
| Ubuntu / 3.12 | Pending |

## Local reproduction (PowerShell)

```powershell
pdm use 3.11
pdm lock --check
pdm sync -G test -G dev
pdm run test --junitxml=pytest-results.xml --cov=nodedge --cov-report=xml
pdm run lint
pdm run typecheck
```

The lockfile is now committed. A clean checkout must pass `pdm lock --check`;
do not generate a replacement lock as part of normal setup. The legacy CI
fallback for a missing lock remains in the workflow, but is not the documented
contributor path.

## Acceptance

- CI executes on both target platforms.
- Baseline failures and quality diagnostics are recorded and triaged.
- No new regression is accepted without review.
- A reviewed lockfile is committed for reproducible runs.

The original #3 change did not alter application source or inherited test
expectations.
