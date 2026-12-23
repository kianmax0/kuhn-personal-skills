#!/usr/bin/env python3
"""Render color variants of a self-contained SVG with explicit data-fc-* roles."""
import argparse
import base64
import json
from pathlib import Path
import re
import shutil
import struct
import subprocess
import sys
from xml.etree import ElementTree as ET
from xml.sax.saxutils import escape

LIBRARY = Path(__file__).resolve().parents[1] / "assets" / "palettes.json"
SVG = "http://www.w3.org/2000/svg"
ET.register_namespace("", SVG)
ET.register_namespace("xlink", "http://www.w3.org/1999/xlink")


def bindings(root):
    """Change only presentation attributes deliberately assigned a role."""
    if root.tag != "{" + SVG + "}svg":
        raise ValueError("Expected a standalone SVG with the SVG namespace.")
    for el in root.iter():
        for tag, role in el.attrib.items():
            if not tag.startswith("data-fc-"):
                continue
            prop = tag[8:]
            if prop not in ("fill", "stroke", "stop-color", "color"):
                raise ValueError(f"Unknown paint attribute {tag}")
            if re.search(r"(?:^|;)\s*" + prop + r"\s*:", el.get("style", ""), re.I):
                raise ValueError(f"Move the overriding inline {prop} style to an attribute.")
            yield el, prop, role


def raster(svg, width=None):
    cmd = ["rsvg-convert", "--format=png"]
    if width:
        cmd.extend(["--width", str(width)])
    result = subprocess.run(cmd, input=svg, capture_output=True)
    if result.returncode:
        raise ValueError(result.stderr.decode(errors="replace"))
    return result.stdout


def sheet(items, width, columns):
    """Use equal-sized raster renders so proof labels stay outside each figure."""
    dims = {struct.unpack(">II", image[16:24]) for _, image in items}
    if len(dims) != 1:
        raise ValueError("Renders have different dimensions.")
    w, h = dims.pop()
    cols = min(columns, len(items))
    rows = (len(items) + cols - 1) // cols
    pad = max(16, round(width * .045))
    size = max(12, round(width * .027))
    row = h + 2 * size + pad
    W, H = cols * (w + pad) + pad, rows * row + pad
    parts = [f'<svg xmlns="{SVG}" xmlns:xlink="http://www.w3.org/1999/xlink" width="{W}" height="{H}">',
             '<rect width="100%" height="100%" fill="white"/>']
    for i, (name, png) in enumerate(items):
        x, y = pad + (i % cols) * (w + pad), pad + (i // cols) * row
        data = base64.b64encode(png).decode("ascii")
        parts.append(f'<text x="{x}" y="{y+size}" font-family="sans-serif" font-size="{size}" fill="#626970">{escape(name)}</text>')
        parts.append(f'<image x="{x}" y="{y+size*2}" width="{w}" height="{h}" xlink:href="data:image/png;base64,{data}"/>')
    return raster(("".join(parts) + "</svg>").encode())


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("svg", type=Path)
    parser.add_argument("out", type=Path, help="New directory for SVG variants and proof.png")
    parser.add_argument("--library", type=Path, default=LIBRARY, help="Role palette JSON")
    parser.add_argument("--palettes", nargs="+", help="Keys in display order (default all)")
    parser.add_argument("--width", type=int, default=680, help="Pixels per variant")
    parser.add_argument("--columns", type=int, default=2)
    args = parser.parse_args()
    if args.out.exists():
        parser.error("Choose a new output directory. Existing files are never replaced.")
    if not shutil.which("rsvg-convert"):
        parser.error("rsvg-convert is required for PNG previews.")
    if args.width < 160 or args.columns < 1:
        parser.error("Use width >= 160 and columns >= 1.")
    palettes = json.loads(args.library.read_text(encoding="utf-8"))
    keys = args.palettes or list(palettes)
    if not keys or len(set(keys)) != len(keys):
        parser.error("Choose at least one palette, without duplicates.")
    root = ET.parse(args.svg).getroot()
    targets = list(bindings(root))
    if not targets:
        parser.error('Add paint roles, for example data-fc-stroke="a" or data-fc-fill="b".')
    files, previews = {}, []
    for key in keys:
        if key not in palettes or not re.fullmatch(r"[a-zA-Z0-9_-]+", key):
            parser.error(f"Unknown or invalid palette {key}. Available: {', '.join(palettes)}")
        palette = palettes[key]
        for el, prop, role in targets:
            color = palette.get(role)
            if not isinstance(color, str) or not re.fullmatch(r"#[0-9A-Fa-f]{6}", color):
                parser.error(f"{key} needs a six-digit hex color for role {role!r}.")
            el.set(prop, color)
        svg = ET.tostring(root, encoding="utf-8")
        files[key + ".svg"] = svg
        previews.append((palette.get("name", key), raster(svg, args.width)))
    if len(previews) > 1 and len({png for _, png in previews}) == 1:
        parser.error("All renders are identical. Check role visibility and CSS overrides.")
    files["proof.png"] = sheet(previews, args.width, args.columns)
    args.out.mkdir(parents=True, exist_ok=False)
    for name, data in files.items():
        (args.out / name).write_bytes(data)
    print(args.out / "proof.png")


if __name__ == "__main__":
    try:
        main()
    except (ET.ParseError, OSError, ValueError) as error:
        sys.exit(str(error))
