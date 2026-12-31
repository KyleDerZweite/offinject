"""PresentationML (.pptx) targeted slide template rendering."""

from offinject.pptx.highlevel import render_template_slide
from offinject.pptx.injector import RenderReport

__all__ = [
    "RenderReport",
    "render_template_slide",
]
