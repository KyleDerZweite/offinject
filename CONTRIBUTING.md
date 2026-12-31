# Contributing

Thanks for contributing to `offinject`.

The project is an API-first Python library with two format domains (`xlsx` and `pptx`) and one generic CLI. It consolidates the former `xlinject` and `ppinject` packages.

All contributors must follow the [Code of Conduct](CODE_OF_CONDUCT.md). Report security issues privately using [SECURITY.md](SECURITY.md).

## License and contributions

This project is licensed under GPLv3 or later. By submitting a contribution, you agree your changes are provided under the same license.

## Setup

```bash
just setup
uv run --locked pre-commit install
```

Use `just` and a `uv` version satisfying `[tool.uv].required-version` in `pyproject.toml`. The default development interpreter is Python 3.11; consumers support Python 3.11 and newer.

Run `uv lock` for intentional dependency updates, then review and commit `uv.lock` with the manifest change. Dependabot checks the native `uv` ecosystem and GitHub Actions weekly.

## Before opening a PR

```bash
just check-all
```

For a fast loop while iterating, run `just check-changed`. See [development](docs/operations/00_development.md) for individual recipes.

## Contribution rules

- Keep changes focused and small: one problem per pull request.
- Update the relevant docs under `docs/` when behavior or scope changes.
- Add tests with behavior changes. Migration changes should preserve the existing tests unless the architecture intentionally moved a symbol.
- Avoid unrelated cleanup in a feature PR.
- Use anonymized or synthetic data only in docs, tests, examples and issue reports.
- Keep the CLI generic and thin; domain logic belongs in the Python API.
- Do not add app-specific or customer-specific wrappers.

## Domain guidance

- **Excel (`offinject.xlsx`):** preserve formula, guard-cell, `mc:Ignorable`, recalculation and validation guarantees. If serialization or recalculation changes, add tests for `calcPr`, `calcChain` and namespace survival, and validate a real workbook in Excel.
- **PowerPoint (`offinject.pptx`):** keep replacement paragraph-scoped and image replacement limited to existing shapes. Add preservation tests for neighboring XML, relationships and unrelated archive parts, and validate output in PowerPoint on Windows before a release.
- **Shared core (`offinject.ooxml`):** add only genuinely format-independent XML or OPC helpers. Keep domain-specific archive traversal in the domain packages.

## Branch naming

Suggested prefixes:

- `feat/`
- `fix/`
- `docs/`
- `chore/`
- `test/`
