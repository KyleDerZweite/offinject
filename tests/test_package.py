from __future__ import annotations

from importlib.metadata import version

import offinject
import offinject.pptx as pptx
import offinject.xlsx as xlsx
from offinject import (
    RenderReport,
    WriteReport,
    __version__,
    inject_cells,
    inject_cells_mixed,
    render_template_slide,
)

# Every public name the predecessor packages exposed must remain reachable in
# the unified package at its new format-specific location.
XLSX_PUBLIC_API = [
    "ReplaceReport",
    "ValidationRule",
    "WriteReport",
    "extract_validation_rules",
    "replace_sentinel_in_column_range",
    "validate_cell_values",
    "write_cells",
    "write_numeric_cells",
    "build_column_cell_map",
    "inject_cells",
    "inject_cells_mixed",
    "apply_recalc_policy",
    "merge_cell_maps",
    "normalize_numeric_value",
    "remove_calc_chain",
    "to_excel_serial",
]

PPTX_PUBLIC_API = ["RenderReport", "render_template_slide"]


def test_version_matches_installed_distribution() -> None:
    assert __version__ == version("offinject")
    assert __version__ != "0.0.0"
    assert offinject.__version__ == __version__


def test_top_level_entry_points_are_exported() -> None:
    assert callable(inject_cells)
    assert callable(inject_cells_mixed)
    assert callable(render_template_slide)
    assert issubclass(WriteReport, object)
    assert issubclass(RenderReport, object)


def test_xlsx_subpackage_keeps_full_legacy_surface() -> None:
    for name in XLSX_PUBLIC_API:
        assert hasattr(xlsx, name), f"missing xlsx API: {name}"


def test_pptx_subpackage_keeps_full_legacy_surface() -> None:
    for name in PPTX_PUBLIC_API:
        assert hasattr(pptx, name), f"missing pptx API: {name}"
