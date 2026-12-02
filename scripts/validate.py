#!/usr/bin/env python3
"""Validate registry, release checksums, palette contracts and contrast calculations."""
from __future__ import annotations

import ast
import hashlib
import importlib.util
import json
import math
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

from generate import KNOWN_PALETTES, ROOT, palette_sources, render_palette_adapters

sys.dont_write_bytecode = True


def require(condition: bool, message: str) -> None:
    if not condition:
        raise ValueError(message)


def read_json(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def linear_rgb(hex_value: str) -> list[float]:
    channels = [int(hex_value[i:i+2], 16) / 255 for i in (1, 3, 5)]
    return [x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4 for x in channels]


def luminance(hex_value: str) -> float:
    return sum(x * w for x, w in zip(linear_rgb(hex_value), (0.2126, 0.7152, 0.0722)))


def contrast(first: str, second: str) -> float:
    light, dark = sorted((luminance(first), luminance(second)), reverse=True)
    return (light + 0.05) / (dark + 0.05)


def validate_manifest(palette_dir: Path) -> None:
    manifest = palette_dir / "MANIFEST.sha256"
    listed = set()
    for line in manifest.read_text(encoding="utf-8").splitlines():
        expected, filename = line.split(maxsplit=1)
        filename = filename.strip().lstrip("*")
        path = (palette_dir / filename).resolve()
        require(re.fullmatch(r"[0-9a-f]{64}", expected) is not None, f"Invalid checksum: {filename}")
        require(filename not in listed, f"Duplicate manifest asset: {filename}")
        require(path.is_relative_to(palette_dir) and path.is_file(), f"Missing manifest asset: {filename}")
        require(hashlib.sha256(path.read_bytes()).hexdigest() == expected, f"Checksum mismatch: {filename}")
        listed.add(filename)
    actual = {
        path.relative_to(palette_dir).as_posix() for path in palette_dir.rglob("*")
        if path.is_file() and path != manifest
        and "__pycache__" not in path.parts and path.suffix != ".pyc"
    }
    require(listed == actual, f"Manifest coverage mismatch: {listed ^ actual}")
    print(f"OK: {palette_dir.name}: {len(listed)} release assets and SHA-256 checksums")


def validate_tokens(definition: dict) -> None:
    tokens, groups = definition["tokens"], definition["groups"]
    require(definition["color_space"] == "sRGB" and definition["channel_depth"] == 8, "Unexpected color encoding")
    for token, entry in tokens.items():
        value = entry["hex"]
        require(re.fullmatch(r"#[0-9A-F]{6}", value) is not None, f"Bad HEX: {token}")
        require(entry["rgb"] == [int(value[i:i+2], 16) for i in (1, 3, 5)], f"HEX/RGB mismatch: {token}")

    references = list(definition["roles"].values())
    for group in ("neutrals", "near_neutrals", "extended"):
        references.extend(item["token"] for item in groups[group])
    references.extend(groups[key]["token"] for key in ("accent_1", "accent_2"))
    for family, entry in definition["families"].items():
        references.extend([entry["base"], *entry["tones"]])
        require(entry["base"] == f"{family}.500", f"Family base mismatch: {family}")
        require(entry["tones"] == [f"{family}.{tone}" for tone in definition["tone_levels"]], f"Tone order mismatch: {family}")
    for key, value in definition["series"].items():
        if isinstance(value, list) and key not in ("markers", "linestyles", "matplotlib_markers", "matplotlib_linestyles"):
            references.extend(value)
    for platform in ("office", "google_slides"):
        references.extend(definition.get("platform_themes", {}).get(platform, {}).values())
    references.extend(definition.get("platform_themes", {}).get("extra_chromatic_tokens", []))
    for token, entry in definition.get("text_on_base_fill", {}).items():
        references.extend([token, entry["text_token"]])
    for pair in definition.get("design_intent", {}).get("decorative_pairs", []):
        references.extend(pair)
    for token in references:
        require(token in tokens, f"Missing referenced token: {token}")
    for item in groups["neutrals"]:
        require(len(set(tokens[item["token"]]["rgb"])) == 1, f"Not neutral: {item['token']}")


def validate_wa_academic(definition: dict) -> None:
    tokens, groups = definition["tokens"], definition["groups"]
    families = ["blue", "red", "gold", "teal", "violet", "green", "orange", "magenta"]
    require(len(tokens) == 56 and len(groups["neutrals"]) == 6 and len(groups["near_neutrals"]) == 2, "Unexpected wa-academic token/group counts")
    require(definition["family_order"] == families, "wa-academic family order changed")
    require(definition["tone_levels"] == [50, 100, 300, 500, 700, 900], "wa-academic tone levels changed")
    default = [groups["accent_1"]["token"], groups["accent_2"]["token"]] + [item["token"] for item in groups["extended"]]
    require(default == [f"{family}.500" for family in families] == definition["series"]["default"], "wa-academic series order changed")
    require([item["order"] for item in groups["extended"]] == list(range(1, 7)), "wa-academic extended order changed")
    require(definition["series"]["recommended_three"] == default[:3], "Three-series preset mismatch")
    require(definition["series"]["recommended_four_with_control"] == default[:3] + ["neutral.900"], "Control preset mismatch")
    for family in families:
        require(contrast(tokens[f"{family}.500"]["hex"], tokens["neutral.white"]["hex"]) > 3, f"500 contrast: {family}")
        require(contrast(tokens[f"{family}.700"]["hex"], tokens["neutral.white"]["hex"]) > 4.5, f"700 contrast: {family}")
        for background in ("near_neutral.warm", "near_neutral.cool"):
            require(contrast(tokens[f"{family}.900"]["hex"], tokens[background]["hex"]) > 4.5, f"900 contrast: {family}/{background}")


def validate_kimono_vivid(definition: dict) -> None:
    tokens, groups = definition["tokens"], definition["groups"]
    families = ["blue", "red", "yellow_green", "gold", "purple", "coral"]
    levels = [50, 100, 300, 500, 600, 700, 900]
    base_hex = ["#2F7DC1", "#E2421F", "#96B332", "#F8B400", "#B168A8", "#E86B79"]
    neutral_hex = {
        "neutral.white": "#FFFFFF", "neutral.100": "#EEEEEE", "neutral.300": "#CBCBCB",
        "neutral.500": "#909090", "neutral.700": "#666666", "neutral.900": "#202020",
        "neutral.black": "#000000", "near_neutral.warm": "#F4F1E9", "near_neutral.cool": "#E6ECEE",
    }
    require(len(tokens) == 51 and len(groups["neutrals"]) == 7 and len(groups["near_neutrals"]) == 2, "Unexpected kimono-vivid token/group counts")
    require(definition["family_order"] == list(definition["families"]) == families, "kimono-vivid family order changed")
    require(definition["tone_levels"] == levels, "kimono-vivid tone levels changed")
    require(list(definition["tone_roles"]) == [str(level) for level in levels], "kimono-vivid tone role order changed")
    expected_tokens = set(neutral_hex) | {f"{family}.{level}" for family in families for level in levels}
    require(set(tokens) == expected_tokens, "kimono-vivid token IDs changed")
    require([item["token"] for item in groups["neutrals"]] == list(neutral_hex)[:7], "kimono-vivid neutral order changed")
    require([item["token"] for item in groups["near_neutrals"]] == list(neutral_hex)[7:], "kimono-vivid near-neutral order changed")
    for token, value in neutral_hex.items():
        require(tokens[token]["hex"] == value, f"kimono-vivid neutral value changed: {token}")
    base = [f"{family}.500" for family in families]
    require([tokens[token]["hex"] for token in base] == base_hex, "kimono-vivid base HEX values changed")
    require([groups["accent_1"]["token"], groups["accent_2"]["token"]] == base[:2], "kimono-vivid main accent order changed")
    require([item["token"] for item in groups["extended"]] == base[2:], "kimono-vivid extended colors changed")
    require([item["order"] for item in groups["extended"]] == [1, 2, 3, 4], "kimono-vivid extended order changed")
    for group, family in zip([groups["accent_1"], groups["accent_2"], *groups["extended"]], families):
        require(group["family"] == family, f"kimono-vivid group family mismatch: {family}")
    series = definition["series"]
    require(series["base"] == base, "kimono-vivid base series order changed")
    require(series["lines_on_white"] == [f"{family}.600" for family in families], "kimono-vivid line series order changed")
    require(series["markers"] == ["o", "s", "^", "D", "v", "P"], "kimono-vivid marker order changed")
    require(series["linestyles"] == ["-", "--", "-.", ":", "--", "-."], "kimono-vivid line style order changed")
    require(definition["roles"] == {
        "background": "neutral.white", "plot_background": "neutral.white", "text": "neutral.900",
        "secondary_text": "neutral.700", "axes": "neutral.900", "panel": "neutral.100",
        "decorative_divider": "neutral.300", "primary_accent": "blue.500",
        "secondary_accent": "red.500", "control": "neutral.900",
    }, "kimono-vivid semantic roles changed")

    # Independently derive each stored tone from its base using scalar sRGB math.
    operations = {"50": (0.1, "white"), "100": (0.3, "white"), "300": (0.65, "white"),
                  "500": (1.0, "black"), "600": (0.5, "black"), "700": (0.3, "black"), "900": (0.12, "black")}
    require(list(definition["construction"]["tone_construction"]) == list(operations), "kimono-vivid tone construction order changed")
    for level, (fraction, destination) in operations.items():
        operation = definition["construction"]["tone_construction"][level]["operation"]
        require(operation == {"retained_base": fraction, "destination": destination, "added_destination": 1 - fraction}, f"kimono-vivid tone operation changed: {level}")
        for family in families:
            mixed = [fraction * value + (1 - fraction if destination == "white" else 0) for value in linear_rgb(tokens[f"{family}.500"]["hex"])]
            encoded = [12.92 * value if value <= 0.0031308 else 1.055 * value ** (1 / 2.4) - 0.055 for value in mixed]
            expected = "#" + "".join(f"{math.floor(value * 255 + 0.5):02X}" for value in encoded)
            require(tokens[f"{family}.{level}"]["hex"] == expected, f"kimono-vivid tone construction mismatch: {family}.{level}")

    require(set(definition["text_on_base_fill"]) == set(base), "kimono-vivid filled-label assignments changed")
    for family in families:
        require(contrast(tokens[f"{family}.600"]["hex"], tokens["neutral.white"]["hex"]) >= 3, f"600 contrast: {family}")
        require(contrast(tokens[f"{family}.700"]["hex"], tokens["neutral.white"]["hex"]) >= 4.5, f"700 contrast: {family}")
        for background in ("near_neutral.warm", "near_neutral.cool"):
            require(contrast(tokens[f"{family}.900"]["hex"], tokens[background]["hex"]) >= 4.5, f"900 contrast: {family}/{background}")
        on_fill = definition["text_on_base_fill"][f"{family}.500"]
        ratio = contrast(tokens[f"{family}.500"]["hex"], tokens["neutral.black"]["hex"])
        require(on_fill["text_token"] == "neutral.black" and ratio >= 4.5, f"Base fill text contrast: {family}")
        require(math.isclose(on_fill["contrast"], ratio, abs_tol=1e-9), f"Stored filled-label contrast mismatch: {family}")


def validate_audit(definition: dict, audit: dict) -> None:
    tokens = definition["tokens"]
    require(audit["palette"] == definition["name"] and audit["version"] == definition["version"], "Audit palette/version mismatch")
    require(set(audit["token_metrics"]) == set(tokens), "Audit token coverage mismatch")
    for token, entry in tokens.items():
        metric = audit["token_metrics"][token]
        require(math.isclose(metric["relative_luminance"], luminance(entry["hex"]), abs_tol=1e-9), f"Audit luminance mismatch: {token}")
        for background, ratio in metric["contrast"].items():
            require(background in tokens, f"Unknown audit background: {background}")
            require(math.isclose(contrast(entry["hex"], tokens[background]["hex"]), ratio, abs_tol=1e-9), f"Audit contrast mismatch: {token}/{background}")
        if definition["name"] == "kimono-vivid":
            require(set(metric["contrast"]) == {"neutral.white", "near_neutral.warm", "near_neutral.cool", "neutral.900", "neutral.black"}, f"Audit background coverage mismatch: {token}")
    for comparison in audit["pairwise_sets"].values():
        require(all(token in tokens for token in comparison["tokens"]), "Unknown token in audit pairwise set")
        for condition in comparison["conditions"].values():
            require(len(condition["closest_pair"]) == 2 and all(token in comparison["tokens"] for token in condition["closest_pair"]), "Unknown audit closest-pair token")
    if definition["name"] == "kimono-vivid":
        require(audit["text_on_base_fill"] == definition["text_on_base_fill"], "Filled-label audit mismatch")


def validate_adapters(palette_dir: Path, definition: dict) -> None:
    name, tokens = definition["name"], definition["tokens"]
    for relative, content in render_palette_adapters(name, definition).items():
        require((palette_dir / relative).read_bytes() == content.encode("utf-8"), f"Stale generated adapter: {name}/{relative}")
    ET.parse(palette_dir / "swatches.svg")
    prefix = "kv" if name == "kimono-vivid" else "wa"
    css = (palette_dir / f"web/{name}.css").read_text(encoding="utf-8")
    values = dict(re.findall(rf"--{prefix}-([\w-]+): (#[0-9A-F]{{6}});", css))
    require(values == {key.replace("_", "-").replace(".", "-"): entry["hex"] for key, entry in tokens.items()}, f"CSS token mismatch: {name}")
    rows = (palette_dir / f"gimp/{name}.gpl").read_text(encoding="utf-8").splitlines()[4:]
    gimp = {fields[3]: list(map(int, fields[:3])) for row in rows if (fields := row.split(maxsplit=3))}
    require(len(rows) == len(tokens) and gimp == {key: entry["rgb"] for key, entry in tokens.items()}, f"GIMP token mismatch: {name}")

    if name == "wa-academic":
        office_expected = definition["platform_themes"]["office"]
        slides_expected = definition["platform_themes"]["google_slides"]
        line_tokens = definition["series"]["default"]
        markers, linestyles = definition["series"]["matplotlib_markers"], definition["series"]["matplotlib_linestyles"]
    else:
        office_expected = {"dk1": "neutral.900", "lt1": "neutral.white", "dk2": "neutral.700", "lt2": "near_neutral.warm"}
        office_expected.update({f"accent{i}": token for i, token in enumerate(definition["series"]["base"], 1)})
        office_expected.update({"hlink": "blue.700", "folHlink": "purple.700"})
        slides_names = ["DARK1", "LIGHT1", "DARK2", "LIGHT2", "ACCENT1", "ACCENT2", "ACCENT3", "ACCENT4", "ACCENT5", "ACCENT6", "HYPERLINK", "FOLLOWED_HYPERLINK"]
        slides_expected = dict(zip(slides_names, office_expected.values()))
        line_tokens = definition["series"]["lines_on_white"]
        markers, linestyles = definition["series"]["markers"], definition["series"]["linestyles"]
    scheme = ET.parse(palette_dir / f"office/{name}.xml").getroot()
    office_actual = {slot.tag.rsplit("}", 1)[-1]: "#" + slot[0].attrib["val"] for slot in scheme}
    require(list(office_actual) == list(office_expected) and office_actual == {slot: tokens[token]["hex"] for slot, token in office_expected.items()}, f"Office theme mapping mismatch: {name}")
    slides = (palette_dir / f"google-slides/{name}.gs").read_text(encoding="utf-8")
    slides_actual = dict(re.findall(r'^\s+([A-Z_0-9]+): "(#[0-9A-F]{6})",', slides, re.MULTILINE))
    require(slides_actual == {slot: tokens[token]["hex"] for slot, token in slides_expected.items()}, f"Slides theme mapping mismatch: {name}")
    style = (palette_dir / f"python/{name}.mplstyle").read_text(encoding="utf-8")
    cycle = {key: ast.literal_eval(values) for key, values in re.findall(r"cycler\('([a-z]+)', (\[[^\]]*\])\)", style)}
    require(cycle == {"color": [tokens[token]["hex"][1:] for token in line_tokens], "marker": markers, "linestyle": linestyles}, f"Matplotlib cycle mismatch: {name}")

    module_name = name.replace("-", "_")
    spec = importlib.util.spec_from_file_location(module_name, palette_dir / f"python/{module_name}.py")
    require(spec is not None and spec.loader is not None, f"Cannot load Python adapter: {name}")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    if name == "wa-academic":
        require(dict(module.TOKENS) == {key: value["hex"] for key, value in tokens.items()}, "wa-academic Python token mismatch")
        require(list(module.CATEGORICAL) == [tokens[token]["hex"] for token in definition["series"]["default"]], "wa-academic Python series mismatch")
    else:
        require({token: module.color(token) for token in tokens} == {key: value["hex"] for key, value in tokens.items()}, "kimono-vivid Python token mismatch")
        for kind in ("base", "lines_on_white"):
            require(module.series(kind) == tuple(tokens[token]["hex"] for token in definition["series"][kind]), f"kimono-vivid Python series mismatch: {kind}")
        require(module.markers() == tuple(markers) and module.linestyles() == tuple(linestyles), "kimono-vivid Python non-color cue mismatch")
        require(module.style_path() == palette_dir / "python/kimono-vivid.mplstyle", "kimono-vivid Python style path mismatch")


def validate() -> None:
    registry = read_json(ROOT / "design-system.json")
    require(registry["default_palette"] in registry["palettes"], "Default palette missing")
    sources = palette_sources(registry)
    require(set(sources) == set(KNOWN_PALETTES), "Registered palette set changed")
    for name, entry in registry["palettes"].items():
        for key in ("definition", "guidelines", "preview"):
            path = (ROOT / entry[key]).resolve()
            require(path.is_relative_to(ROOT) and path.is_file(), f"Invalid registry path: {name}/{key}")
        require(read_json(sources[name])["name"] == name, f"Palette name mismatch: {name}")
    print("OK: registry")

    for name, source in sources.items():
        palette_dir = source.parent
        validate_manifest(palette_dir)
        definition = read_json(source)
        validate_tokens(definition)
        if name == "wa-academic":
            validate_wa_academic(definition)
        elif name == "kimono-vivid":
            validate_kimono_vivid(definition)
        validate_audit(definition, read_json(palette_dir / "accessibility.json"))
        validate_adapters(palette_dir, definition)
        print(f"OK: {name}: {len(definition['tokens'])} tokens, ordered groups, independent contrast, adapters, Python API and XML")
    print("CVD audit retained; these checks do not recompute the vision simulations.")


if __name__ == "__main__":
    try:
        validate()
    except (ValueError, KeyError, OSError, ET.ParseError) as error:
        print(f"Validation failed: {error}", file=sys.stderr)
        raise SystemExit(1)
