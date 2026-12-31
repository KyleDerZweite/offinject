# Migrating from xlinject and ppinject

`offinject` consolidates the two libraries into one distribution and one import root. The runtime behavior, report fields and file-format guarantees were migrated unchanged; the main breaking change is the package and command names.

## Distribution

| Before | After |
| --- | --- |
| `pip install xlinject` | `pip install offinject` (PyPI publication pending; install from GitHub for now) |
| `pip install ppinject` | Same `offinject` distribution |
| Two `uv`/`just` projects | One project, one lockfile and one `just check-all` |

The old `xlinject` and `ppinject` packages remain on PyPI and the old GitHub repositories are archived read-only. Nothing is deleted for existing consumers.

## Python imports

| Old import | New import |
| --- | --- |
| `import xlinject` | `import offinject.xlsx as xlinject` or `from offinject.xlsx import ...` |
| `xlinject.cellrefs` | `offinject.xlsx.cellrefs` |
| `xlinject.workbook_map` | `offinject.xlsx.workbook_map` |
| `xlinject.injector` | `offinject.xlsx.injector` |
| `xlinject.highlevel` | `offinject.xlsx.highlevel` |
| `xlinject.cli_write_cells` | `offinject.xlsx.cli` |
| `import ppinject` | `import offinject.pptx as ppinject` or `from offinject.pptx import ...` |
| `ppinject.injector` | `offinject.pptx.injector` |
| `ppinject.highlevel` | `offinject.pptx.highlevel` |

The recommended entry points are also available at the top level:

```python
from offinject import inject_cells, inject_cells_mixed, render_template_slide
```

A direct search-and-replace for the common cases:

```text
from xlinject            -> from offinject.xlsx
import xlinject          -> import offinject.xlsx as xlinject
from ppinject            -> from offinject.pptx
import ppinject          -> import offinject.pptx as ppinject
```

The private `_serialize_with_ignorable_namespace_preservation` helper moved from `xlinject.injector` and `xlinject.highlevel` to `offinject.ooxml` as the public `serialize_preserving_ignorable` function. If you imported the private helper in tests, import the public name from `offinject.ooxml`. The underscore alias is still reachable at runtime from `offinject.xlsx.injector`, but strict type checking does not treat an imported underscore name as re-exported.

## Command line

| Before | After |
| --- | --- |
| `xlinject-write-cells --input ... --sheet ...` | `offinject xlsx write-cells --input ... --sheet ...` |
| No PowerPoint CLI | `offinject pptx render --template ... --output ...` |

The `xlinject-write-cells` console script is still installed by `offinject` as a compatibility alias with identical flags, so existing shell scripts and the old subprocess contract keep working.

## Versions and reports

The unified distribution starts at `0.1.0`. It contains the code previously released as `xlinject 0.2.0b2` and `ppinject 0.1.0b2`. The `WriteReport`, `ReplaceReport`, `ValidationRule` and `RenderReport` fields are unchanged.

## Compatibility shims

`offinject` does not ship top-level `xlinject` or `ppinject` modules. Shipping them inside the same wheel would collide with the standalone packages if both were installed. If upgrade demand appears, the safer path is separate thin shim distributions that depend on `offinject` and re-export the old names.

## Verification after upgrading

```bash
just setup
just check-all
```

For an existing integration, run its own test suite against `offinject`, then open one generated workbook in Excel and one presentation in PowerPoint to confirm the manual compatibility gates still pass.
