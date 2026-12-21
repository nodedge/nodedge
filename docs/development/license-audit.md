# License audit — issue #4

Status: preliminary repository audit; not legal clearance for distribution.

## Inherited source

The original LICENSE contained MIT, copyright (c) 2020 Nodedge; it is preserved in LICENSES/MIT.txt. AUTHORS.rst credits Anthony De Bortoli and Enrica Soria. Preserve LICENSE.fr, LICENSE.en, AUTHORS.rst, NOTICE.md, source-level notices and Git history. The maintainer approved CeCILL-C 1.0 for the derivative in ADR-0019. Existing MIT grants and third-party rights remain intact.

## Direct runtime dependencies

The following inventory matches pyproject.toml and the historical docs_sphinx/source/licenses.rst entries. Labels are historical metadata, not independent verification of the exact wheel license texts.

| Package | Version | Historical license | Review |
|---|---|---|---|
| asammdf | 7.4.0 | LGPLv3+ | Copyleft distribution obligations |
| coloredlogs | 15.0.1 | MIT | Preserve notices |
| npTDMS | 1.7.1 | LGPL (version to verify) | Copyleft distribution obligations |
| numpy | 1.26.2 | BSD | Bundled native libraries |
| pandas | 2.1.4 | BSD | Preserve notices |
| pyqtconsole | 1.2.3 | MIT | Preserve notices |
| pyqtgraph | 0.13.3 | MIT | Preserve notices |
| PySide6 | 6.6.1 | LGPL / proprietary alternatives | Verify exact Qt modules and terms |
| PyYAML | 6.0.1 | MIT | Bundled native code |
| scipy | 1.11.4 | BSD | Bundled native libraries |
| tables | 3.9.2 | BSD | HDF5 and compression libraries |

The historical inventory is not the current dependency closure. Review pdm.lock and installed distributions for each supported platform. Development-only tools are distinct from shipped components; PyInstaller bootloader and its exception require separate review for executables.

## Assets: unresolved release blocker

The former black/white PNG and SVG catalogues, node sprites, PSDs and colour-conversion scripts were retired in #68. The old filename script stripped an Icons8 prefix. Do not recover those icons for redistribution without permission.

The interface uses the SVG subset listed by `IconRegistry`. Files are copied verbatim from `package/icons/` in [lucide-static 0.468.0](https://registry.npmjs.org/lucide-static/-/lucide-static-0.468.0.tgz), SHA-256 `d87c47325f0b2ac3ad2d6f056889da32b8f1216eafe4ed6534bc02786effe8cc`. Verify with `npm pack --ignore-scripts lucide-static@0.468.0`, check the digest and compare each basename with the archive. Keep `LICENSES/Lucide.txt` from the [release](https://github.com/lucide-icons/lucide/blob/0.468.0/LICENSE) and `LICENSES/Feather.txt` from [Feather 4.29.2](https://github.com/feathericons/feather/blob/v4.29.2/LICENSE). The palette is applied at render time. CI checks the files and notices in both Python distributions.

Separate release blockers remain for the inherited application branding (including the executable icon), backgrounds, documentation media and example datasets including TDMS. Preserve the originals for review. Obtain permission and attribution requirements or replace before release.

## Qt and native distribution

Review Qt's LGPL/GPL/commercial alternatives and module-specific terms: https://www.qt.io/licensing/open-source-lgpl-obligations . For LGPL distribution, assess notices, corresponding library source availability, replacement/relinking rights and reverse-engineering allowances. A one-file PyInstaller executable must be evaluated against those requirements; do not assume dynamic linking alone establishes compliance. Inspect bundled BLAS, HDF5, compression libraries and other native components. Preserve their license texts. Future Astro and SMP integrations require independent review; they are not current runtime dependencies.

## Audit deliverables and distribution boundaries

The M0 audit records repository evidence and distribution obligations; it is not
release clearance. See the [locked runtime inventory](runtime-license-inventory.md)
for the transitive runtime resolution and the [asset register](asset-license-inventory.md)
for individual inherited media and datasets. Duplicate package versions can have
different environment markers. The old Sphinx license tables describe an older
development environment and must not be used as current runtime notices.

| Distribution | Repository evidence | Required verification before publication |
|---|---|---|
| Python wheel | `pyproject.toml` packages `nodedge*`, SVG, QSS and palette files; dependencies are declared, not vendored by this configuration | Inspect built wheel; retain project and icon notices; check licenses of every dependency actually distributed alongside it |
| Source archive | `MANIFEST.in` includes examples, documentation media and resource PNG/ICO files | Resolve the asset register as well as code notices; inspect archive contents rather than assuming wheel checks cover it |
| Native executable | `nodedge.spec` collects package data plus entire resources and examples directories, and uses `resources/Icon.ico` | Inventory collected binaries, Qt modules/plugins and datasets; supply applicable notices and corresponding source/replacement arrangements; validate the actual build |

For MIT, BSD and ISC components, preserve the applicable copyright, license and
disclaimer texts in the distributed form required by each license. Do not replace
dependency notices with this project's license. For LGPL components, document the
exact library version, corresponding source availability, modifications and the
recipient's ability to replace/relink the library. Review the actual Qt modules:
some modules have GPL-only open-source terms. Qt's
[official obligation guide](https://www.qt.io/development/open-source-lgpl-obligations)
describes notices, source provision and replacement rights; dynamic linking alone
does not complete this review.

PyInstaller's [license documentation](https://pyinstaller.org/en/stable/license.html)
describes its bundling exception, which does not waive dependency licenses.
Check the `COPYING.txt` of the pinned 6.3.0 source before executable distribution;
the current online guide is not evidence of the exact bundled version's terms.

Release reviewers must attach an artifact-specific record: OS/Python, artifact
filename and digest, installed dependency versions, collected license texts,
native library inventory, asset permissions, and source/replacement instructions.
License metadata alone is insufficient. Assign remaining artifact clearance to
M7 packaging/release validation (#52 and #55); unresolved media permissions also
block source archive publication. No platform-specific wheel inspection or legal
clearance is claimed by this repository audit.

## Publication checklist

- [x] Identify original project license and credits.
- [x] Inventory direct runtime dependencies from repository evidence.
- [x] Identify asset provenance risk and native distribution risks.
- [ ] Verify exact installed wheel license texts and transitive dependencies on each target platform.
- [ ] Resolve asset and example dataset provenance.
- [ ] Inspect actual wheel and executable contents and collect third-party notices.
- [ ] Confirm distribution obligations and obtain legal review where necessary.

Do not publish release artifacts until unresolved distribution risks are addressed. This document does not establish legal compliance.
