# Locked runtime dependency inventory

Source: `pdm.lock`, packages whose groups include `default`. This is the cross-platform resolution union, not the contents of an installed artifact. Markers must be evaluated for the target Python and operating system. License labels in the historical Sphinx tables are not evidence for these versions.

| Package | Locked version | Marker |
|---|---|---|
| annotated-types | 0.8.0 |  |
| asammdf | 7.4.0 |  |
| attrs | 26.1.0 |  |
| blosc2 | 4.3.3 |  |
| canmatrix | 1.3.3 |  |
| canmatrix | 1.3.3 |  |
| certifi | 2026.11.20 |  |
| charset-normalizer | 3.5.3 |  |
| click | 8.5.1 |  |
| coloredlogs | 15.0.1 |  |
| humanfriendly | 10.1 |  |
| idna | 3.21 |  |
| isal | 1.9.1 | "platform_machine == \"x86_64\" or platform_machine == \"AMD64\"" |
| jedi | 0.20.2 |  |
| lxml | 6.2.1 |  |
| lz4 | 4.4.5 |  |
| msgpack | 1.2.4 |  |
| ndindex | 1.10.1 |  |
| nptdms | 1.7.1 |  |
| numexpr | 2.14.1 |  |
| numpy | 1.26.2 |  |
| packaging | 26.4 |  |
| pandas | 2.1.4 |  |
| parso | 0.8.8 |  |
| py-cpuinfo | 9.0.0 |  |
| pydantic | 2.14.4 |  |
| pydantic-core | 2.50.5 |  |
| pyqtconsole | 1.2.3 |  |
| pyqtgraph | 0.13.3 |  |
| pyreadline3 | 3.5.6 | "sys_platform == \"win32\" and python_version >= \"3.8\"" |
| pyside6 | 6.6.1 |  |
| pyside6-addons | 6.6.1 |  |
| pyside6-essentials | 6.6.1 |  |
| python-dateutil | 3.0.0 |  |
| pytz | 2026.6 |  |
| pyyaml | 6.0.1 |  |
| qtpy | 2.4.3 |  |
| requests | 2.34.2 |  |
| scipy | 1.11.4 |  |
| shiboken6 | 6.6.1 |  |
| six | 1.17.0 |  |
| tables | 3.9.2 |  |
| threadpoolctl | 3.8.0 | "platform_machine != \"wasm32\"" |
| typing-extensions | 4.16.0 |  |
| typing-inspection | 0.4.5 |  |
| tzdata | 2026.6 |  |
| urllib3 | 2.8.0 |  |

For each selected wheel, retain its filename and lockfile digest, extract METADATA and all license/notice files, then review bundled native library notices. An absent License field is unresolved, not permission to redistribute. Development, test, docs and packaging groups are excluded unless their files enter the shipped artifact.
