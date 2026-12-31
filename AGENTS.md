# offinject

Surgical OOXML injection for two Office formats in one Python package:

- `offinject.xlsx` writes A1 cell values (numeric `<v>` and `inlineStr` strings) inside `.xlsx` workbooks.
- `offinject.pptx` renders one template slide (paragraph-scoped text placeholders and existing picture shapes) inside `.pptx` presentations.
- `offinject.ooxml` holds the shared strict XML parser and the `mc:Ignorable` preserving serializer.

Mutate XML nodes and ZIP parts in place; never rebuild the document object model. Formula cells are protected unless `allow_formula_overwrite=True`, and guard-cell signatures must not change. Preserve `mc:Ignorable` declarations, relationships, part ordering, ZIP metadata and unrelated archive bytes. The unified CLI is `offinject xlsx write-cells` and `offinject pptx render`; the legacy `xlinject-write-cells` command remains installed as an alias.

Tests and examples use synthetic fixtures only; never commit customer workbooks, presentations, meter IDs or tokens. Automated ZIP/XML and `openpyxl` checks do not prove that Excel or PowerPoint opens a file without a repair prompt; see the release runbook for the manual Office gates.

See [development](docs/operations/00_development.md) for commands and [architecture](docs/internals/01_architecture.md) for boundaries and non-goals.
