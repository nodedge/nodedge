.. highlight:: shell

============
Contributing
============

Report bugs, propose features and find work in the
`fork's issue tracker <https://github.com/ludodo23/nodedge/issues>`_.
For bugs, include your OS, Python and PDM versions, steps to reproduce and
relevant logs. Discuss substantial features in an issue before implementation.

Development setup
-----------------

Use Python 3.11 and PDM 2.29.8. The package declares Python 3.10 through 3.12;
CI tests Python 3.11 and 3.12 on Windows and Ubuntu.

The `PDM development workflow
<https://github.com/ludodo23/nodedge/blob/main/docs/development/pdm.md>`_
contains clean-checkout commands for Windows PowerShell and Ubuntu, Qt system
dependencies, dependency updates, optional groups and troubleshooting.

1. Fork the repository, clone your fork and enter its directory.
2. Install PDM 2.29.8 using the platform instructions in the workflow guide.
3. Select Python and install the committed lockfile::

       pdm use -f 3.11
       pdm lock --check
       pdm sync -G test -G dev

4. Create a branch for your change::

       git switch -c docs/short-description

5. Make the change and run the relevant checks::

       pdm run test
       pdm run lint
       pdm run typecheck
       pdm build
       pdm run python tools/check_package_notices.py

   Tests run with offscreen Qt. Use ``pdm run start`` in a desktop session for
   GUI checks. Ruff and Mypy are currently diagnostic in CI; report their
   findings separately from test failures. Run a specific test file with
   ``pdm run test tests/node_test.py``.

6. Review your diff, commit the relevant files and push your branch to your
   fork. Open a pull request against ``ludodo23/nodedge``.

Pull request guidelines
-----------------------

* Explain the problem and resulting behavior, and use ``Closes #<number>``
  for the issue addressed by the PR.
* Add or update tests when behavior changes and update relevant documentation.
* Record checks and any failures or unverified platforms. The regression
  matrix and package validation must pass before merge.
* Keep changes focused. Avoid unrelated reformatting of inherited code.
* For dependency changes, review and commit both ``pyproject.toml`` and
  ``pdm.lock``. Normal setup uses ``pdm sync`` without regenerating the lock.
* Preserve third-party attribution and document new dependency or asset
  licenses; see ``NOTICE.md`` and ``docs/development/license-audit.md``.

Release publication is handled by maintainers. A local ``pdm build`` creates
artifacts without publishing them. The upstream PyPI package and installers
are not releases of this fork; inherited release automation needs separate
review before use.
