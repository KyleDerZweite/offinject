# Architecture Notes

## Goal

Change only the XML nodes and archive parts required for a write, while preserving workbook or presentation structure, formulas, formatting, layouts, relationships and metadata whenever feasible. The library never rebuilds the full Office object model.

## Package boundaries

```text
offinject
├── ooxml.py          # Shared strict XML parsing and mc:Ignorable serialization
├── cli.py            # `offinject` dispatcher: xlsx write-cells | pptx render
├── xlsx/             # SpreadsheetML domain (formerly the xlinject package)
│   ├── cellrefs.py       # A1 / column / range parsing
│   ├── workbook_map.py   # Sheet name -> worksheet part via workbook rels
│   ├── injector.py       # Node-level cell writes, guards, validations, reports
│   ├── highlevel.py      # Dict API, helpers, recalculation policy
│   └── cli.py            # `offinject xlsx write-cells` and legacy alias
└── pptx/             # PresentationML domain (formerly the ppinject package)
    ├── injector.py       # Slide text and media mutation, archive repack
    ├── highlevel.py      # render_template_slide adapter
    └── cli.py            # `offinject pptx render`
```

The dependency direction is one way: `cli` and `highlevel` call `injector`, and both domains may use `ooxml`. Domain packages never import each other. Application-specific orchestration belongs in the caller.

`ooxml.py` intentionally stays small. Only genuinely format-independent XML handling is shared. ZIP traversal and rewrite loops remain domain code because Excel and PowerPoint have different part layouts, in-place write semantics and metadata guarantees.

## Excel write path

1. Resolve the sheet name to `xl/worksheets/sheetN.xml` through `xl/workbook.xml` and `xl/_rels/workbook.xml.rels`.
2. Parse the worksheet with the strict shared parser.
3. Build row and cell caches, creating missing `<row>` and `<c>` nodes in schema order for sparse sheets.
4. Refuse formula cells unless `allow_formula_overwrite=True`.
5. Write numbers into `<v>` and text into `inlineStr` nodes.
6. Compare guard-cell signatures before and after mutation.
7. Serialize with `mc:Ignorable` prefix restoration and copy every archive item, replacing only the target sheet part.
8. The high-level API then applies recalculation policy (`calcPr` flags, optional `calcChain.xml` removal and formula-cache clearing).

In-place output writes go through a temporary file and an atomic replace so a failure does not truncate the source.

## PowerPoint render path

1. Open the `.pptx` as an OPC ZIP and read one slide part plus its relationships part.
2. Concatenate all `<a:t>` runs in each paragraph, replace placeholders on the paragraph string, write the result into the first run and clear the remaining runs. This keeps the run elements but does not preserve mixed formatting inside a replaced span.
3. Resolve each picture shape name to its media part through the slide relationships.
4. Replace the media bytes in place, requiring the replacement file extension to match the target media extension.
5. Repack the archive copying every `ZipInfo` so ordering, timestamps, compression and attributes are retained.

The output path must differ from the template, including symlink and hard-link aliases. Input validation failures happen before the output is opened; write-time I/O failures are not transactional.

## Preservation evidence

Tests compare unrelated archive parts byte for byte, compare ZIP entry metadata, and canonicalize the mutated XML tree after removing only the intended difference. The Excel suite additionally round-trips through `openpyxl` and checks formula, style, validation and namespace survival. The PowerPoint suite includes unknown namespaces, comments, geometry, split runs and missing-target reporting.

These checks do not prove that real Excel or PowerPoint opens the result without a repair prompt. The manual gates in the [release runbook](../operations/04_release.md) remain required.

## Non-goals

- No formula authoring, style/table/pivot manipulation or full Excel object model.
- No PowerPoint slide authoring, animation, master editing or chart generation.
- No arbitrary multi-paragraph text flow or full mixed-run formatting preservation in PowerPoint.
- No execution of workbook formulas or macros.
- No network access, accounts or telemetry.
