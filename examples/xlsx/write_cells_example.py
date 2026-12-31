from __future__ import annotations

from pathlib import Path

from offinject.xlsx import inject_cells_mixed


def main() -> None:
    base_dir = Path(__file__).resolve().parent
    source_path = base_dir / "Template.xlsx"
    output_dir = base_dir / "output"
    output_dir.mkdir(exist_ok=True)
    output_path = output_dir / "rendered_cells.xlsx"

    report = inject_cells_mixed(
        source_path,
        output_path,
        sheet_name="Template",
        cell_values={
            "B3": "SITE-2026-0001",
            "B4": 310,
            "B7": "ok",
        },
        guard_cells=["B6"],
    )

    print(report)


if __name__ == "__main__":
    main()
