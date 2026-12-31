# Excel usage

The primary interface is the Python API in `offinject.xlsx`. The CLI is a thin generic wrapper for numeric cell writes. Architecture and constraints live in [01_architecture.md](../internals/01_architecture.md).

## Prepare

```bash
just setup
```

## Recommended API: numeric injection

```python
from offinject.xlsx import inject_cells

report = inject_cells(
    "source.xlsx",
    "output.xlsx",
    sheet_name="Eingabemaske",
    cell_values={"C45": 12.34, "D45": "11,90"},
)
print(report)
```

`inject_cells` normalizes strings such as `"12,34"` to numbers, skips empty and `NaN` values, and applies the safe recalculation policy by default.

## Mixed text and numeric writes

```python
from offinject.xlsx import inject_cells_mixed

report = inject_cells_mixed(
    "source.xlsx",
    "output.xlsx",
    sheet_name="Template",
    cell_values={
        "B10": "BK4S1-0008738",
        "B16": 310,
        "B17": 129,
        "B20": "ja",
    },
    guard_cells=["B19", "B25"],
    validate_sheet_rules=True,
)
print(report)
```

Numbers become numeric `<v>` cells and strings become `inlineStr` cells. When `validate_sheet_rules=True`, direct worksheet validations of type `list`, `textLength`, `whole` and `decimal` are checked before any mutation is written.

## Low-level writes

```python
from pathlib import Path
from offinject.xlsx import write_cells, write_numeric_cells

mixed = write_cells(
    Path("source.xlsx"),
    Path("output.xlsx"),
    sheet_name="Template",
    cell_values={"B10": "BK4S1-0008738", "B16": 310},
    guard_cells=["B19"],
    validate_sheet_rules=True,
)

numeric = write_numeric_cells(
    Path("source.xlsx"),
    Path("numeric.xlsx"),
    sheet_name="Eingabemaske",
    cell_values={"B45": 45717.25, "C45": 12.34},
    guard_cells=["H2"],
)
```

Formula cells are protected by default. Targeting one raises `RuntimeError` unless `allow_formula_overwrite=True`. Guard cells are compared before and after the write; a changed guard raises and the output is not trusted.

## Recalculation behavior

`inject_cells` and `inject_cells_mixed` apply a safe recalculation policy by default: they remove `xl/calcChain.xml` and set workbook `calcPr` full-calculation flags. To also clear cached formula values on the target sheet:

```python
inject_cells(
    "source.xlsx",
    "output.xlsx",
    sheet_name="Template",
    cell_values={"C45": 12.34},
    clear_formula_cached_values=True,
)
```

The lower-level policy helper is also available:

```python
from offinject.xlsx import apply_recalc_policy

apply_recalc_policy(
    "output.xlsx",
    remove_calc_chain_file=True,
    set_full_calc_on_load=True,
    clear_formula_cached_values=False,
)
```

If Excel still shows stale results in an unusual workbook, clear the formula cache as shown above and re-test in Excel.

## Helpers for larger integrations

```python
from offinject.xlsx import (
    build_column_cell_map,
    inject_cells,
    merge_cell_maps,
    to_excel_serial,
)

timestamp_map = build_column_cell_map(2, timestamp_values, 45, value_transform=to_excel_serial)
site_c_map = build_column_cell_map(3, site_c_values, 45)
site_d_map = build_column_cell_map(4, site_d_values, 45)
all_cells = merge_cell_maps(timestamp_map, site_c_map, site_d_map)

inject_cells("source.xlsx", "output.xlsx", sheet_name="Eingabemaske", cell_values=all_cells)
```

`build_column_cell_map` converts an iterable into an `A1 -> value` mapping for one column, `merge_cell_maps` combines mappings with later maps winning, and `to_excel_serial` converts datetimes to the Excel 1900 date serial.

## CLI: write cells from JSON or CSV

The unified command is:

```bash
offinject xlsx write-cells \
  --input /path/source.xlsx \
  --output /path/output.xlsx \
  --sheet Eingabemaske \
  --cells-file /path/cells.json \
  --guard-cells H2,B35188
```

The legacy `xlinject-write-cells` command is installed as an alias with the same flags. Inside a checkout you can also run `uv run offinject ...` or `uv run xlinject-write-cells ...`.

JSON object format:

```json
{ "C45": 12.34, "D45": 11.9 }
```

JSON list format:

```json
[
  { "cell": "C45", "value": 12.34 },
  { "cell": "D45", "value": 11.9 }
]
```

CSV format requires `cell` and `value` headers:

```csv
cell,value
C45,12.34
D45,11.90
```

Inline JSON avoids a file:

```bash
offinject xlsx write-cells \
  --input source.xlsx --output output.xlsx --sheet Template \
  --cells-json '{"C45":12.34,"D45":11.90}'
```

## Production checklist

1. Keep the source workbook immutable and write to a new output path.
2. Set guard cells around critical formulas.
3. Open the result in Excel and confirm there is no repair prompt and formulas recalculate.
4. Remove sensitive IDs and tokens from logs before sharing.
5. Use synthetic sample files in bug reports and pull requests.
