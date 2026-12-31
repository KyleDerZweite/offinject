"""offinject: surgical OOXML injection for Excel (.xlsx) and PowerPoint (.pptx).

The package is organized by format:

- `offinject.xlsx`: SpreadsheetML cell injection and recalculation handling.
- `offinject.pptx`: PresentationML single-slide template rendering.
- `offinject.ooxml`: shared XML/namespace primitives.

The top level exposes the two recommended entry points for quick use. Import
the format subpackages directly for the full low-level API.
"""

from importlib.metadata import PackageNotFoundError, version

from offinject.pptx import RenderReport, render_template_slide
from offinject.xlsx import (
    WriteReport,
    inject_cells,
    inject_cells_mixed,
)

try:
    __version__ = version("offinject")
except PackageNotFoundError:
    __version__ = "0.0.0"

__all__ = [
    "RenderReport",
    "WriteReport",
    "inject_cells",
    "inject_cells_mixed",
    "render_template_slide",
    "__version__",
]
