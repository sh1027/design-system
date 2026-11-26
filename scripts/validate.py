#!/usr/bin/env python3
"""Validate registry, immutable release checksums, tokens, and contrast calculations."""
from __future__ import annotations

import hashlib
import importlib.util
import json
import math
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

from generate import PALETTE, ROOT, SOURCE, render_adapters

sys.dont_write_bytecode = True


def require(condition: bool, message: str) -> None:
    if not condition:
        raise ValueError(message)


def read_json(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def luminance(hex_value: str) -> float:
    channels = [int(hex_value[i:i+2], 16) / 255 for i in (1, 3, 5)]
    linear = [x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4 for x in channels]
    return sum(x * w for x, w in zip(linear, (0.2126, 0.7152, 0.0722)))


def contrast(first: str, second: str) -> float:
    light, dark = sorted((luminance(first), luminance(second)), reverse=True)
    return (light + 0.05) / (dark + 0.05)


def validate() -> None:
    registry = read_json(ROOT / "design-system.json")
    require(registry["default_palette"] in registry["palettes"], "Default palette missing")
    for name, entry in registry["palettes"].items():
        for key in ("definition", "guidelines", "preview"):
            path = (ROOT / entry[key]).resolve()
            require(path.is_relative_to(ROOT) and path.is_file(), f"Invalid registry path: {name}/{key}")
        require(read_json(ROOT / entry["definition"])["name"] == name, f"Palette name mismatch: {name}")
    require((ROOT / registry["palettes"]["wa-academic"]["definition"]).resolve() == SOURCE, "wa-academic canonical path changed")
    print("OK: registry")

    manifest = PALETTE / "MANIFEST.sha256"
    listed = set()
    for line in manifest.read_text(encoding="utf-8").splitlines():
        expected, filename = line.split(maxsplit=1)
        filename = filename.strip().lstrip("*")
        path = (PALETTE / filename).resolve()
        require(path.is_relative_to(PALETTE) and path.is_file(), f"Missing manifest asset: {filename}")
        require(hashlib.sha256(path.read_bytes()).hexdigest() == expected, f"Checksum mismatch: {filename}")
        listed.add(filename)
    actual = {p.relative_to(PALETTE).as_posix() for p in PALETTE.rglob("*") if p.is_file() and p != manifest and "__pycache__" not in p.parts and p.suffix != ".pyc"}
    require(listed == actual, f"Manifest coverage mismatch: {listed ^ actual}")
    print(f"OK: {len(listed)} release assets and SHA-256 checksums")

    definition = read_json(SOURCE)
    tokens = definition["tokens"]
    groups = definition["groups"]
    families = definition["family_order"]
    tones = definition["tone_levels"]
    require(definition["color_space"] == "sRGB" and definition["channel_depth"] == 8, "Unexpected color encoding")
    require(len(tokens) == 56 and len(groups["neutrals"]) == 6 and len(groups["near_neutrals"]) == 2, "Unexpected token/group counts")
    require(families == ["blue", "red", "gold", "teal", "violet", "green", "orange", "magenta"], "Family order changed")
    require(tones == [50, 100, 300, 500, 700, 900], "Tone levels changed")
    for token, entry in tokens.items():
        value = entry["hex"]
        require(re.fullmatch(r"#[0-9A-F]{6}", value) is not None, f"Bad HEX: {token}")
        require(entry["rgb"] == [int(value[i:i+2], 16) for i in (1, 3, 5)], f"HEX/RGB mismatch: {token}")
    for item in groups["neutrals"]:
        require(len(set(tokens[item["token"]]["rgb"])) == 1, f"Not neutral: {item['token']}")
    for family in families:
        require(definition["families"][family]["tones"] == [f"{family}.{tone}" for tone in tones], f"Tone order mismatch: {family}")
    default = [groups["accent_1"]["token"], groups["accent_2"]["token"]] + [item["token"] for item in groups["extended"]]
    require(default == [f"{family}.500" for family in families] == definition["series"]["default"], "Series order changed")
    require([item["order"] for item in groups["extended"]] == list(range(1, 7)), "Extended order changed")
    require(definition["series"]["recommended_three"] == default[:3], "Three-series preset mismatch")
    require(definition["series"]["recommended_four_with_control"] == default[:3] + ["neutral.900"], "Control preset mismatch")
    for token in list(definition["roles"].values()) + list(definition["platform_themes"]["office"].values()) + list(definition["platform_themes"]["google_slides"].values()):
        require(token in tokens, f"Missing referenced token: {token}")
    print("OK: 56 tokens, RGB equivalence, ordered groups and presets")

    audit = read_json(PALETTE / "accessibility.json")
    require(audit["version"] == definition["version"], "Audit version mismatch")
    for token, entry in tokens.items():
        metric = audit["token_metrics"][token]
        require(math.isclose(metric["relative_luminance"], luminance(entry["hex"]), abs_tol=1e-9), f"Audit luminance mismatch: {token}")
        for background, ratio in metric["contrast"].items():
            require(math.isclose(contrast(entry["hex"], tokens[background]["hex"]), ratio, abs_tol=1e-9), f"Audit contrast mismatch: {token}/{background}")
    for family in families:
        require(contrast(tokens[f"{family}.500"]["hex"], tokens["neutral.white"]["hex"]) > 3, f"500 contrast: {family}")
        require(contrast(tokens[f"{family}.700"]["hex"], tokens["neutral.white"]["hex"]) > 4.5, f"700 contrast: {family}")
        for bg in ("near_neutral.warm", "near_neutral.cool"):
            require(contrast(tokens[f"{family}.900"]["hex"], tokens[bg]["hex"]) > 4.5, f"900 contrast: {family}/{bg}")
    print("OK: independently recalculated luminance and contrast for all tokens (CVD audit retained, not recomputed)")

    for relative, content in render_adapters(definition).items():
        require((PALETTE / relative).read_bytes() == content.encode("utf-8"), f"Stale generated adapter: {relative}")
    ET.parse(PALETTE / "swatches.svg")
    ET.parse(PALETTE / "office/wa-academic.xml")
    module_spec = importlib.util.spec_from_file_location("wa_academic", PALETTE / "python/wa_academic.py")
    module = importlib.util.module_from_spec(module_spec)
    module_spec.loader.exec_module(module)
    require(dict(module.TOKENS) == {k: v["hex"] for k, v in tokens.items()}, "Python adapter token mismatch")
    require(list(module.CATEGORICAL) == [tokens[k]["hex"] for k in default], "Python series mismatch")
    print("OK: generated adapters, Python API, SVG and Office XML")


if __name__ == "__main__":
    try:
        validate()
    except (ValueError, KeyError, OSError, ET.ParseError) as error:
        print(f"Validation failed: {error}", file=sys.stderr)
        raise SystemExit(1)
