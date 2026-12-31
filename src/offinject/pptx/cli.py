"""Command line entry for targeted PPTX template rendering."""

from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Sequence

from offinject.pptx.highlevel import render_template_slide

DEFAULT_PROG = "offinject pptx render"


def _load_text_replacements(*, json_text: str | None, json_file: str | None) -> dict[str, object]:
    if json_text and json_file:
        raise ValueError("Use only one of --text-json or --text-file")

    if json_file:
        raw = json.loads(Path(json_file).read_text(encoding="utf-8"))
    elif json_text:
        raw = json.loads(json_text)
    else:
        return {}

    if not isinstance(raw, dict):
        raise ValueError("Text replacements must be a JSON object mapping placeholder to value")

    replacements: dict[str, object] = {}
    for key, value in raw.items():
        replacements[str(key)] = value
    return replacements


def _parse_image_args(values: Sequence[str] | None) -> dict[str, Path]:
    images: dict[str, Path] = {}
    for entry in values or ():
        if "=" not in entry:
            raise ValueError(f"Invalid --image {entry!r}; expected NAME=PATH")
        name, raw_path = entry.split("=", 1)
        name = name.strip()
        path = Path(raw_path.strip())
        if not name:
            raise ValueError("Image shape name must not be empty")
        images[name] = path
    return images


def build_parser(prog: str = DEFAULT_PROG) -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog=prog,
        description=(
            "Replace paragraph-scoped text placeholders and existing picture "
            "shapes on one slide inside a .pptx template."
        ),
    )
    parser.add_argument("--template", required=True, help="Path to the source .pptx template")
    parser.add_argument("--output", required=True, help="Path to write the rendered .pptx")
    parser.add_argument("--slide", type=int, default=1, help="1-based slide number (default: 1)")
    parser.add_argument(
        "--text-json",
        help='Inline JSON object, e.g. \'{"headline": "Demo", "year": "2026"}\'.',
    )
    parser.add_argument("--text-file", help="Path to a JSON object file of text replacements")
    parser.add_argument(
        "--image",
        action="append",
        default=[],
        metavar="NAME=PATH",
        help="Replace the existing picture shape NAME with the image at PATH. Repeatable.",
    )
    return parser


def main(argv: Sequence[str] | None = None, *, prog: str = DEFAULT_PROG) -> int:
    parser = build_parser(prog)
    args = parser.parse_args(argv)

    try:
        text_replacements = _load_text_replacements(
            json_text=args.text_json,
            json_file=args.text_file,
        )
        image_replacements = _parse_image_args(args.image)
    except (ValueError, json.JSONDecodeError) as exc:
        parser.error(str(exc))

    if not text_replacements and not image_replacements:
        parser.error("Provide at least one text replacement (--text-json/--text-file) or --image")

    report = render_template_slide(
        Path(args.template),
        Path(args.output),
        text_replacements=text_replacements,
        image_replacements=image_replacements,
        slide_number=int(args.slide),
    )

    print(f"Output: {report.output_file}")
    print(f"Text paragraphs changed: {report.text_replacement_count}")
    print(f"Replaced text keys: {', '.join(report.replaced_text_keys) or '-'}")
    print(f"Missing text keys: {', '.join(report.missing_text_keys) or '-'}")
    print(f"Replaced images: {', '.join(report.replaced_image_names) or '-'}")
    print(f"Missing images: {', '.join(report.missing_image_names) or '-'}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
