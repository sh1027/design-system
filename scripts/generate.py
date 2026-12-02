#!/usr/bin/env python3
"""Check or render generated palette adapters; preserve static palette assets."""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
import sys

sys.dont_write_bytecode = True

ROOT = Path(__file__).resolve().parents[1]
PALETTE = ROOT / "color/palettes/wa-academic"
SOURCE = PALETTE / "wa-academic.json"
KNOWN_PALETTES = {
    "wa-academic": PALETTE,
    "kimono-vivid": ROOT / "color/palettes/kimono-vivid",
}


def palette_sources(registry: dict) -> dict[str, Path]:
    """Resolve only the supported, explicitly registered canonical sources."""
    sources = {}
    for name, entry in registry["palettes"].items():
        if name not in KNOWN_PALETTES:
            raise ValueError(f"Unsupported registered palette: {name}")
        expected = KNOWN_PALETTES[name] / f"{name}.json"
        if (ROOT / entry["definition"]).resolve() != expected:
            raise ValueError(f"Canonical definition path changed: {name}")
        sources[name] = expected
    return sources


def render_adapters(definition: dict) -> dict[str, str]:
    name, version = definition["name"], definition["version"]
    tokens = definition["tokens"]
    groups = definition["groups"]
    series = definition["series"]
    platforms = definition["platform_themes"]

    def hex_of(token: str) -> str:
        return tokens[token]["hex"]

    def var_name(token: str) -> str:
        return "--wa-" + token.replace(".", "-").replace("_", "-")

    css = [f"/* {name} {version} | generated from wa-academic.json | encoded sRGB */", ":root {"]
    css += [f"  {var_name(token)}: {hex_of(token)};" for token in tokens]
    css += [""]
    aliases = dict(definition["roles"])
    aliases["accent_1"] = groups["accent_1"]["token"]
    aliases["accent_2"] = groups["accent_2"]["token"]
    aliases.update({f"extended-{item['order']:02}": item["token"] for item in groups["extended"]})
    aliases.update({f"series-{i:02}": token for i, token in enumerate(series["default"], 1)})
    css += [f"  {var_name(alias)}: var({var_name(token)});" for alias, token in aliases.items()]
    css += ["}"]

    colors = [hex_of(token)[1:] for token in series["default"]]
    markers = series["matplotlib_markers"]
    linestyles = series["matplotlib_linestyles"]
    mpl = [
        f"# {name} {version} — generated from the canonical JSON.",
        "# Six-digit color values omit the hash because mplstyle uses it for comments.",
        f"# The color/marker/line cycle repeats after {['zero','one','two','three','four','five','six','seven','eight'][len(colors)] if len(colors) <= 8 else len(colors)}; label categories directly.",
        f"axes.prop_cycle: cycler('color', {colors!r}) + cycler('marker', {markers!r}) + cycler('linestyle', {linestyles!r})",
    ]
    roles = definition["roles"]
    mpl_roles = {
        "figure.facecolor": "background",
        "axes.facecolor": "plot_background",
        "savefig.facecolor": "background",
        "text.color": "text",
        "axes.labelcolor": "axes",
        "axes.edgecolor": "axes",
        "xtick.color": "axes",
        "ytick.color": "axes",
        "grid.color": "decorative_grid",
    }
    mpl += [f"{key}: {hex_of(roles[role])[1:]}" for key, role in mpl_roles.items()]
    mpl += ["grid.linewidth: 0.6", "axes.grid: False"]

    office = [
        '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>',
        f"<!-- {name} {version}; generated from ../wa-academic.json. Color scheme only. -->",
        f'<a:clrScheme xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" name="{name}">',
    ]
    office += [f'  <a:{slot}><a:srgbClr val="{hex_of(token)[1:]}"/></a:{slot}>' for slot, token in platforms["office"].items()]
    office += ["</a:clrScheme>"]

    gs_rows = "\n".join(f'  {slot}: "{hex_of(token)}", // {token}' for slot, token in platforms["google_slides"].items())
    gs_template = (ROOT / "scripts/templates/google-slides.gs.in").read_text(encoding="utf-8")
    gs = gs_template.replace("@@THEME_ROWS@@", gs_rows).replace("@@VERSION@@", version)

    gpl = ["GIMP Palette", f"Name: {name} {version}", "Columns: 8", "# Exact sRGB values from wa-academic.json"]
    gpl_order = [item["token"] for group in ("neutrals", "near_neutrals") for item in groups[group]]
    gpl_order += series["default"]
    gpl_order += [token for token in tokens if token not in gpl_order]
    for token in gpl_order:
        r, g, b = tokens[token]["rgb"]
        gpl.append(f"{r:3} {g:3} {b:3}\t{token}")

    return {
        "web/wa-academic.css": "\n".join(css) + "\n",
        "python/wa-academic.mplstyle": "\n".join(mpl) + "\n",
        "office/wa-academic.xml": "\n".join(office) + "\n",
        "google-slides/wa-academic.gs": gs,
        "gimp/wa-academic.gpl": "\n".join(gpl) + "\n",
    }


def render_palette_adapters(name: str, definition: dict) -> dict[str, str]:
    """Return generated adapters, or no outputs for an explicitly static palette."""
    if definition["name"] != name:
        raise ValueError(f"Palette name mismatch: {name}")
    if name == "wa-academic":
        return render_adapters(definition)
    if name == "kimono-vivid":
        # These released files are maintained directly and checked by validate.py.
        return {}
    raise ValueError(f"Unsupported registered palette: {name}")


def refresh_manifest(palette_dir: Path) -> None:
    manifest = palette_dir / "MANIFEST.sha256"
    files = sorted(
        (path for path in palette_dir.rglob("*")
         if path.is_file() and path != manifest
         and "__pycache__" not in path.parts and path.suffix != ".pyc"),
        key=lambda path: path.relative_to(palette_dir).as_posix(),
    )
    lines = [f"{hashlib.sha256(path.read_bytes()).hexdigest()}  {path.relative_to(palette_dir).as_posix()}" for path in files]
    manifest.write_bytes(("\n".join(lines) + "\n").encode("utf-8"))
    print(f"Refreshed {palette_dir.name} SHA-256 manifest for {len(files)} palette assets.")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    modes = parser.add_mutually_exclusive_group()
    modes.add_argument("--check", action="store_true", help="check generated adapters without writing (default)")
    modes.add_argument("--write", action="store_true", help="write generated adapters; review other release assets separately")
    modes.add_argument("--refresh-manifest", action="store_true", help="refresh checksums for reviewed palette assets after checking generated adapters")
    args = parser.parse_args()
    registry = json.loads((ROOT / "design-system.json").read_text(encoding="utf-8"))
    rendered = []
    for name, source in palette_sources(registry).items():
        definition = json.loads(source.read_text(encoding="utf-8"))
        rendered.append((source.parent, definition, render_palette_adapters(name, definition)))
    stale = []
    for palette_dir, definition, adapters in rendered:
        for relative, content in adapters.items():
            path = palette_dir / relative
            if args.write:
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_bytes(content.encode("utf-8"))
            elif not path.is_file() or path.read_bytes() != content.encode("utf-8"):
                stale.append(f"{definition['name']}/{relative}")
    if stale:
        print("Adapter mismatch: " + ", ".join(stale))
        return 1
    for _, definition, adapters in rendered:
        if adapters:
            print(f"{'Generated' if args.write else 'Verified'} {len(adapters)} adapters from {definition['name']} {definition['version']}.")
        else:
            print(f"Static assets: {definition['name']} {definition['version']} (not generated or compared here; validate with scripts/validate.py).")
    if args.write:
        print("Review the preview, audit, guide, and Python module, then use --refresh-manifest before committing.")
    elif args.refresh_manifest:
        for palette_dir, _, _ in rendered:
            refresh_manifest(palette_dir)
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except (ValueError, KeyError, OSError) as error:
        print(f"Generation failed: {error}", file=sys.stderr)
        raise SystemExit(1)
