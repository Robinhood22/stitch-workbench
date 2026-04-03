#!/usr/bin/env python3
from __future__ import annotations

import argparse
import json
import re
from pathlib import Path


CSS_VAR_RE = re.compile(r"(?P<name>--[A-Za-z0-9_-]+)\s*:\s*(?P<value>[^;}{]+);")
HEX_COLOR_RE = re.compile(r"#[0-9A-Fa-f]{3,8}\b")
FONT_FAMILY_RE = re.compile(r"font-family\s*:\s*([^;}{]+);", re.IGNORECASE)


def unique(items: list[str]) -> list[str]:
    seen: set[str] = set()
    ordered: list[str] = []
    for item in items:
        normalized = item.strip()
        if not normalized or normalized in seen:
            continue
        seen.add(normalized)
        ordered.append(normalized)
    return ordered


def extract_tokens(html: str) -> dict[str, object]:
    css_variables = {match.group("name"): match.group("value").strip() for match in CSS_VAR_RE.finditer(html)}
    colors = unique([match.group(0) for match in HEX_COLOR_RE.finditer(html)])
    fonts = unique([match.group(1).strip() for match in FONT_FAMILY_RE.finditer(html)])

    color_keys = {name for name in css_variables if "color" in name or "bg" in name}
    font_keys = {name for name in css_variables if "font" in name}
    radius_keys = {name for name in css_variables if "radius" in name}
    shadow_keys = {name for name in css_variables if "shadow" in name}
    categorized_keys = color_keys | font_keys | radius_keys | shadow_keys

    categorized = {
        "color": {name: value for name, value in css_variables.items() if name in color_keys},
        "font": {name: value for name, value in css_variables.items() if name in font_keys},
        "radius": {name: value for name, value in css_variables.items() if name in radius_keys},
        "shadow": {name: value for name, value in css_variables.items() if name in shadow_keys},
        "other": {
            name: value
            for name, value in css_variables.items()
            if name not in categorized_keys
        },
    }

    return {
        "cssVariables": css_variables,
        "colors": colors,
        "fontFamilies": fonts,
        "categorized": categorized,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Extract lightweight design tokens from Stitch HTML.")
    parser.add_argument("--input", required=True, help="Input HTML file.")
    parser.add_argument("--output", help="Optional JSON output path.")
    args = parser.parse_args()

    html = Path(args.input).read_text(encoding="utf-8")
    payload = extract_tokens(html)
    rendered = json.dumps(payload, indent=2) + "\n"

    if args.output:
        output_path = Path(args.output)
        output_path.parent.mkdir(parents=True, exist_ok=True)
        output_path.write_text(rendered, encoding="utf-8")
    else:
        print(rendered, end="")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
