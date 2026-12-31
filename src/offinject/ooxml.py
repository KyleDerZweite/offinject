"""Shared Office Open XML (OPC/OOXML) primitives.

The Excel (SpreadsheetML) and PowerPoint (PresentationML) domains both edit
XML parts inside ZIP archives with lxml. This module keeps the small set of
helpers that are genuinely format-independent: strict parsing and namespace
preserving serialization. Archive traversal and the actual mutations stay in
the domain packages because their part layouts and safety rules differ.
"""

from __future__ import annotations

import io
from typing import Any, TypeAlias

from lxml import etree as ET

NS_MC = "http://schemas.openxmlformats.org/markup-compatibility/2006"

# Prefixes that Excel commonly lists in mc:Ignorable. When lxml drops an
# undeclared prefix after a node-level edit, restore its original URI so the
# serialized worksheet keeps opening without a repair prompt.
IGNORABLE_NAMESPACE_FALLBACKS: dict[str, str] = {
    "x14ac": "http://schemas.microsoft.com/office/spreadsheetml/2009/9/ac",
    "xr": "http://schemas.microsoft.com/office/spreadsheetml/2014/revision",
    "xr2": "http://schemas.microsoft.com/office/spreadsheetml/2015/revision2",
    "xr3": "http://schemas.microsoft.com/office/spreadsheetml/2016/revision3",
}

XmlElement: TypeAlias = Any


def parse_xml(xml_bytes: bytes) -> ET._Element:
    """Parse an OOXML part without removing blank text or recovering errors."""
    parser = ET.XMLParser(remove_blank_text=False, recover=False)
    return ET.fromstring(xml_bytes, parser=parser)


def collect_namespace_prefixes(xml_bytes: bytes) -> dict[str, str]:
    """Return the first URI declared for each namespace prefix in a part."""
    prefix_map: dict[str, str] = {}
    for event, data in ET.iterparse(io.BytesIO(xml_bytes), events=("start-ns",)):
        del event
        if not isinstance(data, tuple) or len(data) != 2:
            continue

        raw_prefix, raw_uri = data
        if not isinstance(raw_uri, str):
            continue

        prefix = raw_prefix if isinstance(raw_prefix, str) else ""
        if prefix not in prefix_map:
            prefix_map[prefix] = raw_uri
    return prefix_map


def serialize_preserving_ignorable(
    root: XmlElement,
    original_xml: bytes,
    *,
    fallbacks: dict[str, str] | None = None,
) -> bytes:
    """Serialize an XML tree while retaining every prefix in mc:Ignorable.

    lxml can omit namespace declarations that are only referenced through
    mc:Ignorable on the root. Excel then rejects the part. Re-add any missing
    declarations from the original bytes or the known fallback table.
    """
    fallback_table = IGNORABLE_NAMESPACE_FALLBACKS if fallbacks is None else fallbacks

    serialized = ET.tostring(
        root,
        encoding="UTF-8",
        xml_declaration=True,
        standalone=True,
    )

    ignorable_text = root.attrib.get(f"{{{NS_MC}}}Ignorable")
    if not ignorable_text:
        return serialized

    original_prefixes = collect_namespace_prefixes(original_xml)
    required_prefixes = [prefix for prefix in str(ignorable_text).split() if prefix]

    text = serialized.decode("utf-8")
    declaration_end = text.find("?>")
    search_start = declaration_end + 2 if declaration_end >= 0 else 0
    root_start = text.find("<", search_start)
    if root_start < 0:
        return serialized

    root_end = text.find(">", root_start)
    if root_end < 0:
        return serialized

    start_tag = text[root_start:root_end]
    additions: list[str] = []
    for prefix in required_prefixes:
        if prefix == "":
            continue
        if f"xmlns:{prefix}=" in start_tag:
            continue
        uri = original_prefixes.get(prefix) or fallback_table.get(prefix)
        if uri:
            additions.append(f' xmlns:{prefix}="{uri}"')

    if not additions:
        return serialized

    patched_start_tag = start_tag + "".join(additions)
    patched_text = text[:root_start] + patched_start_tag + text[root_end:]
    return patched_text.encode("utf-8")
