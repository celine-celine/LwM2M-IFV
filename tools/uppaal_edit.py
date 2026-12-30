"""Shared helpers for deterministic UPPAAL text edits.

These helpers keep composition generators anchored: an edit must match exactly
one existing element (or exactly one target template/query block), otherwise the
build aborts instead of silently producing a no-op.
"""

import re
import xml.etree.ElementTree as ET

TEMPLATE_RE = re.compile(r"<template(?:\s[^>]*)?>.*?</template>", re.S)


def location_id(text, template_name, location_name):
    """Return the UPPAAL id of exactly one named location in a template."""
    root = ET.fromstring(text)
    hits = []
    for template in root.findall("./template"):
        if template.findtext("name") != template_name:
            continue
        hits.extend(
            location
            for location in template.findall("location")
            if location.findtext("name") == location_name
        )
    if len(hits) != 1:
        raise SystemExit(
            f"location {template_name}.{location_name} matched {len(hits)} times"
        )
    return hits[0].get("id")


def sub_once(text, pattern, repl, what, flags=re.S):
    """Replace exactly one match; abort on zero or multiple matches."""
    new, count = re.subn(pattern, repl, text, count=1, flags=flags)
    if count != 1:
        raise SystemExit(f"{what}: matched {count} times")
    return new


def insert_in_template(text, template_name, snippet, what):
    """Insert snippet before the closing tag of exactly one named template."""
    hits = [
        match
        for match in TEMPLATE_RE.finditer(text)
        if re.search(
            rf"<name[^>]*>{re.escape(template_name)}</name>", match.group(0)
        )
    ]
    if len(hits) != 1:
        raise SystemExit(
            f"{what}: template {template_name} matched {len(hits)} times"
        )
    match = hits[0]
    closing = match.end() - len("</template>")
    return text[:closing] + snippet + text[closing:]


def insert_before_queries(text, snippet, what):
    """Insert snippet before the single closing queries tag."""
    return sub_once(
        text,
        r"</queries>",
        lambda match: snippet + match.group(0),
        what,
    )
