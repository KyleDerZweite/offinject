# offinject Documentation

offinject combines the former `xlinject` Excel injector and `ppinject` PowerPoint renderer in one package. The documentation is split by why and how rather than by every function signature; the source and type hints carry the reference details.

## Internals

- [Glossary](internals/00_glossary.md) - OPC, SpreadsheetML, PresentationML and preservation vocabulary.
- [Architecture](internals/01_architecture.md) - package boundaries, read/write paths, shared core and non-goals.
- [Roadmap](internals/02_roadmap.md) - inherited beta status, the unified release line and planned work.

## Operations

- [Development](operations/00_development.md) - first checkout, `uv`/`just` commands, CI matrix and troubleshooting.
- [Excel usage](operations/01_xlsx_usage.md) - numeric, mixed, low-level, helper and CLI examples plus recalculation.
- [PowerPoint usage](operations/02_pptx_usage.md) - API, report object, bundled example and current limitations.
- [Migration from xlinject and ppinject](operations/03_migration.md) - import, CLI, version and repository mapping.
- [Release process](operations/04_release.md) - build, PyPI trusted publishing and manual Office validation gates.

## Additional files

- [README](../README.md) - project overview and quickstart.
- [Security policy](../SECURITY.md)
- [Contributing](../CONTRIBUTING.md)
- [License](../LICENSE)
