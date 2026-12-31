# Development

## Prerequisites

- Python 3.11 or newer for consumers. `.python-version` selects 3.11 for the default development environment.
- [uv](https://docs.astral.sh/uv/) satisfying `[tool.uv].required-version` in `pyproject.toml` (`>=0.11.16`).
- [just](https://just.systems/) as the unified task runner for local development and CI.

The CI quality job runs the full gate on Python 3.11 on Ubuntu. The compatibility job runs the test suite on Python 3.12, 3.13 and 3.14 on Ubuntu, Python 3.11 and 3.14 on Windows, and Python 3.14 on macOS. The matrix sets `UV_PYTHON` so uv uses the matrix interpreter despite `.python-version`.

## First checkout

```bash
just setup
uv run --locked pre-commit install
```

`just setup` runs `uv sync --locked --dev`. The lockfile is committed and must be updated intentionally with `uv lock`.

## Common commands

| Command | What it runs |
| --- | --- |
| `just setup` | `uv sync --locked --dev` |
| `just check-changed` | Fast local gate: Ruff lint, MyPy strict, plain-text style check and pytest |
| `just check-all` | Full CI-equivalent gate: `check-changed` plus `uv build` and `twine check` |
| `just lint` | `ruff check .` and `mypy .` |
| `just style` | Plain-text style check (no em dashes, no emojis) over tracked and untracked non-ignored files |
| `just fmt` | `ruff format .` |
| `just test` | `pytest -q` |
| `just build` | Remove `dist/`, build sdist and wheel with `uv build`, then run `twine check` |
| `just clean` | Remove build output and tool caches |

Run a single domain's tests with `uv run pytest tests/test_xlsx_injector.py` or `uv run pytest tests/test_pptx_render.py`.

## Layout

- `src/offinject/ooxml.py`: shared XML helpers.
- `src/offinject/xlsx/`: Excel domain and its CLI.
- `src/offinject/pptx/`: PowerPoint domain and its CLI.
- `tests/`: one flat suite; `test_xlsx_*` and `test_pptx_*` hold the migrated domain tests, `test_unified_cli.py` covers command routing and installed entry points, and `test_package.py` locks the public API.
- `examples/pptx/` and `examples/xlsx/`: synthetic, safe-to-publish examples.

## Troubleshooting

- **Stale editable install after moving a checkout or renaming the package:** re-run `just setup` so `.venv` points at the current project. The distribution and import root are now both `offinject`; old `xlinject` or `ppinject` virtual environments are separate and should not be reused.
- **`uv sync --locked` fails after editing dependencies:** run `uv lock`, review `uv.lock`, and commit the manifest and lockfile together.
- **Plain-text style failures:** `scripts/check_plain_text_style.py` rejects em dashes and emoji in checked text files. Use ASCII hyphens or colons. The checker excludes itself because it contains the literal em dash it detects.
- **Excel compatibility:** the ZIP/XML and `openpyxl` tests do not guarantee Excel opens every workbook without a repair prompt. Validate worksheet serialization, namespace handling and recalculation changes in real Excel.
- **PowerPoint compatibility:** synthetic ZIP/XML tests do not prove PowerPoint opens the result. Follow the manual gate in [04_release.md](04_release.md).
- **Windows symlink test skipped:** the alias-rejection test skips symlink creation when the Windows account lacks the privilege; the same guarantee is still covered for identical paths and hard links.
