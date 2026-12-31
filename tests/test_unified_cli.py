from __future__ import annotations

import shutil
import subprocess
from pathlib import Path

import pytest
from openpyxl import Workbook, load_workbook  # type: ignore[import-untyped]

from offinject.cli import main


def _make_workbook(path: Path) -> None:
    workbook = Workbook()
    sheet = workbook.active
    assert sheet is not None
    sheet.title = "Sheet"
    sheet["B2"] = 1
    workbook.save(path)


def test_dispatch_without_domain_returns_usage_error() -> None:
    assert main([]) == 2
    assert main(["unknown"]) == 2
    assert main(["xlsx"]) == 2
    assert main(["pptx"]) == 2


def test_domain_help_exits_zero() -> None:
    with pytest.raises(SystemExit) as exc_info:
        main(["xlsx", "write-cells", "--help"])
    assert exc_info.value.code == 0

    with pytest.raises(SystemExit) as exc_info:
        main(["pptx", "render", "--help"])
    assert exc_info.value.code == 0


def test_xlsx_write_cells_via_unified_dispatch(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    source = tmp_path / "source.xlsx"
    output = tmp_path / "output.xlsx"
    _make_workbook(source)

    result = main(
        [
            "xlsx",
            "write-cells",
            "--input",
            str(source),
            "--output",
            str(output),
            "--sheet",
            "Sheet",
            "--cells-json",
            '{"A1": 3.5, "B3": 7}',
        ]
    )

    assert result == 0
    captured = capsys.readouterr()
    assert "Written cells: 2" in captured.out
    loaded = load_workbook(output)
    try:
        assert loaded["Sheet"]["A1"].value == 3.5
        assert loaded["Sheet"]["B3"].value == 7
        assert loaded["Sheet"]["B2"].value == 1
    finally:
        loaded.close()


def test_pptx_render_via_unified_dispatch(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    examples = Path(__file__).resolve().parents[1] / "examples" / "pptx"
    template = examples / "Template_Slide.pptx"
    image = examples / "example_chart.png"
    output = tmp_path / "rendered.pptx"

    result = main(
        [
            "pptx",
            "render",
            "--template",
            str(template),
            "--output",
            str(output),
            "--text-json",
            '{"data1": "CLI Value", "headline": "CLI Headline"}',
            "--image",
            f"Grafik 46={image}",
            "--image",
            f"Grafik 54={image}",
        ]
    )

    assert result == 0
    captured = capsys.readouterr()
    assert "Missing text keys: -" in captured.out
    assert "Missing images: -" in captured.out
    assert output.exists() and output.stat().st_size > 0


def test_installed_console_scripts_present() -> None:
    assert shutil.which("offinject") is not None, "offinject entry point must be installed"
    assert shutil.which("xlinject-write-cells") is not None, (
        "legacy xlinject-write-cells alias must be installed"
    )


def test_installed_offinject_script_writes_cells(tmp_path: Path) -> None:
    command = shutil.which("offinject")
    assert command is not None
    source = tmp_path / "source.xlsx"
    output = tmp_path / "output.xlsx"
    _make_workbook(source)

    completed = subprocess.run(
        [
            command,
            "xlsx",
            "write-cells",
            "--input",
            str(source),
            "--output",
            str(output),
            "--sheet",
            "Sheet",
            "--cells-json",
            '{"A1": 12.5}',
        ],
        capture_output=True,
        text=True,
        check=True,
        timeout=30,
    )

    assert "Written cells: 1" in completed.stdout
    loaded = load_workbook(output)
    try:
        assert loaded["Sheet"]["A1"].value == 12.5
    finally:
        loaded.close()
