"""Unified command line interface for the Excel and PowerPoint injectors.

The domain CLIs own their full argument sets. This dispatcher only selects the
domain and command so the option definitions stay in one place per format.
"""

from __future__ import annotations

from collections.abc import Sequence
import sys

from offinject.pptx.cli import main as pptx_main
from offinject.xlsx.cli import main as xlsx_main

USAGE = """\
Usage: offinject <domain> <command> [options]

Domains:
  xlsx write-cells   Write explicit A1 cell values into an .xlsx workbook.
  pptx render        Replace text placeholders and pictures on one .pptx slide.

Run 'offinject <domain> <command> --help' for the full option list.
"""

_XLSX_USAGE = "Usage: offinject xlsx write-cells [options]\n"
_PPTX_USAGE = "Usage: offinject pptx render [options]\n"


def main(argv: Sequence[str] | None = None) -> int:
    args = list(sys.argv[1:] if argv is None else argv)

    if not args:
        sys.stderr.write(USAGE)
        return 2

    if args[0] in ("-h", "--help"):
        print(USAGE)
        return 0

    domain = args[0]
    rest = args[1:]

    if domain == "xlsx":
        if rest and rest[0] == "write-cells":
            rest = rest[1:]
        elif rest and rest[0] in ("-h", "--help"):
            return xlsx_main(["--help"])
        else:
            sys.stderr.write(_XLSX_USAGE)
            sys.stderr.write("Run 'offinject xlsx write-cells --help' for options.\n")
            return 2
        return xlsx_main(rest)

    if domain == "pptx":
        if rest and rest[0] == "render":
            rest = rest[1:]
        elif rest and rest[0] in ("-h", "--help"):
            return pptx_main(["--help"])
        else:
            sys.stderr.write(_PPTX_USAGE)
            sys.stderr.write("Run 'offinject pptx render --help' for options.\n")
            return 2
        return pptx_main(rest)

    sys.stderr.write(f"Unknown domain {domain!r}. Expected 'xlsx' or 'pptx'.\n")
    sys.stderr.write(USAGE)
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
