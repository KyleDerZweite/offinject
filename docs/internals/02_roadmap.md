# Roadmap

## Current stage

`offinject` starts its own unified release line at `0.1.0`. It consolidates two beta libraries whose behavior and tests were migrated without intentional functional change:

- `xlinject` `0.2.0b2` (SpreadsheetML cell injection).
- `ppinject` `0.1.0b2` (PresentationML slide rendering).

The predecessor GitHub repositories are archived and read-only. Their PyPI releases remain available under `xlinject` and `ppinject` for existing installs; the unified package is not published to PyPI yet.

## Inherited capabilities

Excel:

- [x] Sheet name to worksheet part resolution through workbook relationships.
- [x] Numeric `<v>` and `inlineStr` writes to explicit A1 cells, including sparse row/cell creation.
- [x] Single-column sentinel range replacement.
- [x] Formula overwrite protection and guard-cell signature checks.
- [x] Direct worksheet validation checks (`list`, `textLength`, `whole`, `decimal`).
- [x] `mc:Ignorable` namespace preservation with lxml serialization.
- [x] Recalculation policy: `calcPr` flags, `calcChain.xml` removal and optional formula-cache clearing.
- [x] JSON/CSV CLI input and the legacy `xlinject-write-cells` command.

PowerPoint:

- [x] Single-slide paragraph-scoped placeholder replacement across split runs.
- [x] Existing picture shape replacement by name with extension matching.
- [x] Relationship-safe media part replacement.
- [x] Byte-level preservation of unrelated parts and ZIP metadata.
- [x] Structured `RenderReport` with replaced and missing keys and names.
- [x] Bundled synthetic template and runnable example.

Unification:

- [x] One distribution, import root, lockfile, task runner, CI and documentation set.
- [x] Shared strict XML parser and `mc:Ignorable` serializer in `offinject.ooxml`.
- [x] Unified `offinject xlsx write-cells` and `offinject pptx render` CLI.
- [x] Legacy `xlinject-write-cells` console alias and migrated test suite.

## Open work carried from the predecessor roadmaps

Excel:

- [ ] Shared-string read path and broader cell-type reads.
- [ ] Range and sparse-matrix write helpers beyond the current single-column sentinel path.
- [ ] Benchmarking on large and sparse workbooks.
- [ ] Real Microsoft Excel validation evidence for serialization and recalculation changes.

PowerPoint:

- [ ] Record Windows PowerPoint opening validation evidence (no repair prompt, text and images correct).
- [ ] Preserve mixed-run formatting inside a replaced placeholder span more precisely.
- [ ] Higher-level helpers once the core mutation path is stable.

Unified project:

- [ ] Publish `offinject` to PyPI with Trusted Publisher configuration.
- [ ] Decide whether to provide thin compatibility import shims for `xlinject` and `ppinject` after observing real upgrade demand.
- [ ] Add a unified changelog when the first PyPI release is cut.
