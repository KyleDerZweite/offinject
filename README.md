<p align="center">
  <img src="./assets/icon.png" width="80" height="80" alt="offinject icon" />
</p>

<h1 align="center">offinject</h1>

<p align="center">Surgical OOXML injection for Excel <code>.xlsx</code> cells and PowerPoint <code>.pptx</code> template slides.</p>

<p align="center">
  <a href="./docs/README.md"><strong>Get started</strong></a> ·
  <a href="./docs/operations/01_xlsx_usage.md">Excel guide</a> ·
  <a href="./docs/operations/02_pptx_usage.md">PowerPoint guide</a> ·
  <a href="https://discord.gg/hAU3UdtyWr">Discord</a>
</p>

**offinject** is an API-first Python library (`lxml`, Python 3.11+, GPL-3.0-or-later) for applications that must populate approved Office templates without rebuilding the document object model. It merges the former `xlinject` (SpreadsheetML cell writes) and `ppinject` (PresentationML slide rendering) libraries into one package, one CLI and one test suite. Only targeted XML nodes and archive parts change, so formatting, formulas, layouts, relationships and unrelated parts survive whenever feasible.

## What you get

- **Excel cell injection.** Write numeric `<v>` values and `inlineStr` strings into specific A1 cells without whole-workbook reserialization, including sparse rows and cells.
- **Formula and guard protection.** Formula cells are blocked unless explicitly allowed, and guard-cell signatures are checked before and after every write.
- **Excel compatibility handling.** Preserve `mc:Ignorable` namespaces and apply recalculation policy (`calcPr` flags and `calcChain.xml` removal) so dynamic-array workbooks keep working.
- **PowerPoint template rendering.** Replace paragraph-scoped text placeholders, even when PowerPoint splits them across runs, and swap existing picture shapes by name while keeping media paths and extensions.
- **Archive preservation.** Unrelated ZIP parts, part ordering, metadata and neighboring XML survive a round trip, verified by byte-level and canonical-XML tests.
- **One CLI and import path.** The `offinject` command groups `xlsx write-cells` and `pptx render`; the legacy `xlinject-write-cells` command still works as an alias.

## Install

The unified package is new and is not published to PyPI yet. Install from the public repository:

```bash
python -m pip install "offinject @ git+https://github.com/KyleDerZweite/offinject.git"
```

For development, clone and use `uv` and `just`:

```bash
git clone https://github.com/KyleDerZweite/offinject.git
cd offinject
just setup
```

The predecessor packages remain on PyPI as `xlinject` and `ppinject`; see the [migration guide](docs/operations/03_migration.md) for the import and command mapping.

## Quickstart: Excel

```python
from offinject.xlsx import inject_cells_mixed

report = inject_cells_mixed(
    "template.xlsx",
    "output.xlsx",
    sheet_name="Template",
    cell_values={"B10": "BK4S1-0008738", "B16": 310, "B20": "ja"},
    guard_cells=["B19", "B25"],
    validate_sheet_rules=True,
)
print(report.written_count)
```

## Quickstart: PowerPoint

```python
from offinject.pptx import render_template_slide

report = render_template_slide(
    "Template_Slide.pptx",
    "rendered.pptx",
    text_replacements={"headline": "Synthetic example", "year": "2026"},
    image_replacements={"Grafik 46": "example_chart.png"},
)
print(report.missing_text_keys, report.missing_image_names)
```

## CLI

```bash
offinject xlsx write-cells \
  --input template.xlsx --output out.xlsx --sheet Template \
  --cells-json '{"C45": 12.34, "D45": "11,90"}'

offinject pptx render \
  --template Template_Slide.pptx --output out.pptx \
  --text-json '{"headline": "Demo"}' \
  --image "Grafik 46=example_chart.png"
```

## Documentation

- [Documentation index](docs/README.md)
- [Excel usage](docs/operations/01_xlsx_usage.md) - numeric, mixed, low-level, helper and CLI examples plus recalculation
- [PowerPoint usage](docs/operations/02_pptx_usage.md) - API, report object, bundled template and limitations
- [Migration from xlinject and ppinject](docs/operations/03_migration.md) - import, CLI and version mapping
- [Architecture](docs/internals/01_architecture.md) - package boundaries, data flow, preservation and non-goals
- [Development](docs/operations/00_development.md) - setup, checks, test matrix and troubleshooting
- [Roadmap](docs/internals/02_roadmap.md) - inherited beta status and planned work
- [Release process](docs/operations/04_release.md) - build, PyPI trusted publishing and manual Office gates

## Contributing

Run `just setup` and `just check-all` before opening a pull request. Read [CONTRIBUTING.md](CONTRIBUTING.md), follow the [Code of Conduct](CODE_OF_CONDUCT.md), and report vulnerabilities privately through [SECURITY.md](SECURITY.md). Use synthetic data only in tests, examples and issues. Questions are welcome on [Discord](https://discord.gg/hAU3UdtyWr) or in [GitHub Issues](https://github.com/KyleDerZweite/offinject/issues).

## License

`offinject` is open source under the GNU General Public License v3.0 or later (`GPL-3.0-or-later`). It contains and supersedes code previously released under the same license in `xlinject` and `ppinject`. See [LICENSE](LICENSE).
