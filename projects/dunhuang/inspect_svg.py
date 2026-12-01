"""Inspect SVG geometry with the parser from the Dunhuang glyph quality audit."""

import argparse
import json
import re
import xml.etree.ElementTree as ET

COMMAND_RE = re.compile(r"[MmZzLlHhVvCcSsQqTtAa]")
NUMBER_RE = re.compile(r"[-+]?(?:\d+(?:\.\d*)?|\.\d+)(?:[eE][-+]?\d+)?")


def local_name(tag):
    if "}" in tag:
        return tag.rsplit("}", 1)[1]
    return tag


def parse_numeric_attr(value):
    if value is None:
        return None
    match = NUMBER_RE.search(str(value))
    if not match:
        return None
    try:
        return float(match.group(0))
    except ValueError:
        return None


def parse_viewbox(value):
    if not value:
        return (None, None, None, None)
    numbers = NUMBER_RE.findall(value)
    if len(numbers) < 4:
        return (None, None, None, None)
    try:
        return tuple(float(x) for x in numbers[:4])
    except ValueError:
        return (None, None, None, None)


def parse_svg(svg_path):
    result = {
        "svg_width": None,
        "svg_height": None,
        "viewbox_min_x": None,
        "viewbox_min_y": None,
        "viewbox_width": None,
        "viewbox_height": None,
        "svg_parse_ok": False,
        "path_count": 0,
        "empty_path_count": 0,
        "command_count": 0,
        "command_types": set(),
        "error": None,
    }

    try:
        tree = ET.parse(str(svg_path))
    except Exception as exc:
        result["error"] = "svg_parse_error:" + exc.__class__.__name__
        return result

    root = tree.getroot()
    result["svg_parse_ok"] = True
    result["svg_width"] = parse_numeric_attr(root.get("width"))
    result["svg_height"] = parse_numeric_attr(root.get("height"))
    viewbox = parse_viewbox(root.get("viewBox") or root.get("viewbox"))
    result["viewbox_min_x"] = viewbox[0]
    result["viewbox_min_y"] = viewbox[1]
    result["viewbox_width"] = viewbox[2]
    result["viewbox_height"] = viewbox[3]

    for elem in root.iter():
        if local_name(elem.tag) != "path":
            continue
        result["path_count"] += 1
        d_value = elem.get("d") or ""
        commands = COMMAND_RE.findall(d_value)
        if not d_value.strip() or not commands:
            result["empty_path_count"] += 1
        result["command_count"] += len(commands)
        for command in commands:
            result["command_types"].add(command.upper())

    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("svg", help="Path to an SVG file")
    args = parser.parse_args()
    result = parse_svg(args.svg)
    result["command_types"] = sorted(result["command_types"])
    print(json.dumps(result, indent=2))
    raise SystemExit(0 if result["svg_parse_ok"] else 1)
