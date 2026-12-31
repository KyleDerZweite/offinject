# Release process

## Current state

`offinject` is not published to PyPI yet. The repository includes `.github/workflows/publish-pypi.yml`, but Trusted Publisher must be configured before the first release.

The predecessor packages remain on PyPI:

- `xlinject` `0.2.0b2`, uploaded 2026-04-01.
- `ppinject` `0.1.0b2`, published 2026-04-15.

Their GitHub repositories are archived. Two historical release notes remain with the archived projects: the `ppinject` `v0.1.0b2` GitHub Release was marked as a full release even though the package is a beta, and Windows PowerPoint validation evidence was never recorded. These are historical and do not require action on the archived repositories.

## One-time PyPI setup for offinject

1. Create the `offinject` PyPI project, or configure a pending Trusted Publisher.
2. Add a Trusted Publisher for this GitHub repository:
   - Owner: `KyleDerZweite`
   - Repository: `offinject`
   - Workflow file: `.github/workflows/publish-pypi.yml`
   - Environment: `pypi`
3. Create the `pypi` environment in GitHub repository settings and restrict it to the default branch and `v*` tags.
4. Do not store a PyPI API token when using Trusted Publisher.

## Local preflight

```bash
just setup
just check-all
```

`just check-all` runs Ruff, MyPy, the plain-text style check, the full pytest suite, `uv build` and `twine check`.

## Manual Office gates

Automated tests do not close these checks.

Excel:

1. Build a workbook from a synthetic template that includes formulas, dynamic arrays, data validations and `mc:Ignorable` extensions.
2. Run the injection and open the output in Microsoft Excel.
3. Confirm no repair prompt, formulas recalculate, guard formulas are unchanged, and formatting and validations survive.

PowerPoint:

1. Render the bundled synthetic template and a template with split-run placeholders and picture slots.
2. Open the output in PowerPoint on Windows.
3. Confirm no repair prompt, replaced text and images are correct, and layout and neighboring content are unchanged.
4. Record the source commit, template, Windows and PowerPoint versions, steps, result and validator in the release notes.

## Release steps

1. Bump `version` in `pyproject.toml` and run `uv lock`. The version contract test reads the installed distribution metadata, so no source constant needs editing.
2. Update the roadmap and release notes so the supported scope stays narrow and accurate.
3. Commit on a task branch, open a pull request, and confirm CI passes.
4. After review and merge, create a GitHub Release with a matching tag such as `v0.1.0` or `v0.1.0b1`. Mark beta releases as pre-releases.
5. The `publish-pypi.yml` workflow builds and publishes to PyPI on the published release event.

## Verify installation

```bash
python -m pip install --upgrade offinject
python -c "import offinject; print(offinject.__version__)"
offinject --help
```

For a beta line, use `--pre`.

## Security notes

- Never store PyPI tokens in repository secrets when Trusted Publisher is configured.
- Keep workbooks, presentations, templates, images, tests and examples synthetic and anonymized.
- Never publish customer files, business identifiers, meter IDs or tokens.
- The library does not execute macros or formulas; it edits XML parts directly.
