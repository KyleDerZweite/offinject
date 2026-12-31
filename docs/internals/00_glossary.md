# Glossary

**OPC (Open Packaging Conventions)** is the ZIP-based container used by both `.xlsx` and `.pptx` files to bundle XML parts, relationships and binary assets.

**OOXML / Office Open XML** is the family of XML vocabularies stored in an OPC package. offinject touches two of them: SpreadsheetML for workbooks and PresentationML for slides.

**SpreadsheetML** is the markup namespace for `.xlsx` workbooks (`xl/workbook.xml`, `xl/worksheets/sheetN.xml`).

**PresentationML** is the markup namespace for PowerPoint slides, layouts and shapes (`ppt/slides/slideN.xml`).

**`inlineStr`** is a SpreadsheetML cell type (`t="inlineStr"`) that stores a string directly inside the `<c>` element instead of referencing `xl/sharedStrings.xml`. It lets offinject write text without mutating the shared string table.

**Guard cell** is an Excel cell reference (for example `H2`) whose XML signature (attributes, formula and cached value) is captured before and after a write. A change raises before the result is trusted.

**`mc:Ignorable`** is the Markup Compatibility attribute on an XML root that lists extension prefixes (such as `x14ac` or `xr`) an older consumer may ignore. These declarations must survive a node edit or Excel can reject the part.

**`calcPr` / `calcChain`** are workbook recalculation controls: `<calcPr>` lives in `xl/workbook.xml`, and `xl/calcChain.xml` records formula dependencies. Removing the chain and setting full-calculation flags prompts Excel to recompute dependent formulas on open.

**Paragraph-scoped placeholder** is a PowerPoint token that lives inside one `<a:p>` paragraph, even when PowerPoint split its characters across several `<a:t>` runs.

**Picture shape** is an existing `<p:pic>` element on a slide identified by its shape name (`<p:cNvPr name="...">`). Its backing media part is replaced in place without changing the part path or file extension.

**`WriteReport` / `RenderReport`** are the frozen result objects returned by the Excel and PowerPoint entry points. They record output path, counts and the keys or picture names that were replaced or missed.
