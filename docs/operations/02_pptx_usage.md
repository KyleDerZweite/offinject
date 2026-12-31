# PowerPoint usage

The primary interface is `render_template_slide` in `offinject.pptx`. The unified CLI exposes the same path as `offinject pptx render`. Architecture and limitations are in [01_architecture.md](../internals/01_architecture.md).

The repository ships a synthetic template at `examples/pptx/Template_Slide.pptx` and a runnable script at `examples/pptx/render_slide.py`.

## Python API

```python
from offinject.pptx import render_template_slide

report = render_template_slide(
    "examples/pptx/Template_Slide.pptx",
    "output.pptx",
    text_replacements={
        "data1": "Demo Value 1",
        "year": "2026",
        "headline": "Synthetic example output",
    },
    image_replacements={
        "Grafik 46": "examples/pptx/example_chart.png",
        "Grafik 54": "examples/pptx/example_chart.png",
    },
)
print(report)
```

Notes:

- Keys in `text_replacements` may include or omit the surrounding braces.
- `image_replacements` maps existing picture shape names to replacement image paths.
- `slide_number` defaults to `1`; set it to target another slide part.
- In the bundled template the two picture shapes are named `Grafik 46` and `Grafik 54` and currently resolve to the same placeholder artwork.

## Report object

`render_template_slide` returns a frozen `RenderReport`:

```python
RenderReport(
    output_file=Path("output.pptx"),
    text_replacement_count=1,
    replaced_text_keys=("headline",),
    missing_text_keys=(),
    replaced_image_names=("Grafik 46",),
    missing_image_names=(),
)
```

Use it to fail fast in application code:

- Raise if `missing_text_keys` or `missing_image_names` is not empty.
- Log `text_replacement_count` for template regression checks.

A missing placeholder or picture is reported, not raised. Invalid slide numbers, missing archive parts, malformed XML, missing image files and image extension mismatches raise before the output is opened.

## CLI

Text replacements are passed as a JSON object, inline or from a file. Images use repeatable `NAME=PATH` arguments:

```bash
offinject pptx render \
  --template examples/pptx/Template_Slide.pptx \
  --output rendered.pptx \
  --text-json '{"headline": "Demo", "year": "2026"}' \
  --image "Grafik 46=examples/pptx/example_chart.png" \
  --image "Grafik 54=examples/pptx/example_chart.png"
```

Use `--text-file replacements.json` for larger mappings. The command prints the output path, changed paragraph count, replaced and missing keys, and replaced and missing image names.

## Bundled example script

```bash
uv run python examples/pptx/render_slide.py
```

The script writes its result under `examples/pptx/output/`, which is gitignored. The template and chart are synthetic and safe to publish.

## Current limitations

1. Replacement is paragraph-scoped, not arbitrary multi-paragraph flow.
2. Placeholders split across runs are matched after concatenating the paragraph, but the replacement is written into the first run and the other runs are cleared. Mixed run formatting inside the replaced span is not preserved.
3. Image replacement targets existing picture shapes only; it cannot add new shapes.
4. The replacement image extension must match the existing media part extension.
5. One slide per call.
6. The output must differ from the template, including symlink and hard-link aliases; aliases raise `ValueError` before writing.
7. Write-time I/O failures can leave a partial output file even though validation failures do not create one.

## Production checklist

1. Keep the source template immutable and render to a new output path.
2. Assert that `missing_text_keys` and `missing_image_names` are empty.
3. Keep placeholder vocabulary and picture shape names stable in the template.
4. Open the result in PowerPoint on Windows and confirm no repair prompt, correct text and images, and unchanged layout.
5. Use synthetic templates and images in bug reports and pull requests.
