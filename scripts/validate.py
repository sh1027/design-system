#!/usr/bin/env python3
"""Check palette references and generated application exports."""
from __future__ import annotations

import ast
import importlib.util
import json
from pathlib import Path
import re
import sys
import xml.etree.ElementTree as ET

from generate import expected_outputs
from palettes import Palette, ROOT, discover_palettes, identifier

sys.dont_write_bytecode = True


def require(condition: bool, message: str) -> None:
    if not condition:
        raise ValueError(message)


def validate_exports(palette: Palette) -> None:
    """Independently read platform formats and compare them with canonical values."""
    folder, name, tokens = palette.source.parent, palette.name, palette.tokens
    prefix = palette.data.get('css_prefix', name)
    css = (folder / f'web/{name}.css').read_text(encoding='utf-8')
    exported = dict(re.findall(rf'--{re.escape(prefix)}-([\w-]+): (#[0-9A-F]{{6}});', css))
    require(exported == {identifier(key): value for key, value in tokens.items()}, f'CSS tokens differ: {name}')
    gimp_rows = (folder / f'gimp/{name}.gpl').read_text(encoding='utf-8').splitlines()[4:]
    gimp = {fields[3]: list(map(int, fields[:3])) for row in gimp_rows if (fields := row.split(maxsplit=3))}
    expected_rgb = {key: [int(value[i:i + 2], 16) for i in (1, 3, 5)] for key, value in tokens.items()}
    require(len(gimp_rows) == len(tokens) and gimp == expected_rgb, f'GIMP tokens differ: {name}')
    for filename, full in (('swatches.svg', False), ('swatches_full.svg', True)):
        svg = ET.parse(folder / filename)
        swatches = [(element.attrib['data-token'], element.attrib['fill'])
                    for element in svg.findall('.//{*}rect') if 'data-token' in element.attrib]
        if full:
            require(len(swatches) == len(tokens) and dict(swatches) == tokens, f'Full preview tokens differ: {name}')
        else:
            expected = [(token, tokens[token]) for token in palette.presets['default']]
            require(swatches == expected, f'Simple preview tokens differ: {name}')
    office = ET.parse(folder / f'office/{name}.xml')
    slots = {element.tag.rsplit('}', 1)[-1]: '#' + element[0].attrib['val'] for element in office.getroot()}
    expected_themes = palette.themes()
    require(slots == {slot: tokens[token] for slot, token in expected_themes['office'].items()}, f'Office slots differ: {name}')
    slides = (folder / f'google-slides/{name}.gs').read_text(encoding='utf-8')
    slots = dict(re.findall(r'^  ([A-Z0-9_]+): "(#[0-9A-F]{6})",', slides, re.MULTILINE))
    require(slots == {slot: tokens[token] for slot, token in expected_themes['google_slides'].items()}, f'Slides slots differ: {name}')
    mpl = (folder / f'python/{name}.mplstyle').read_text(encoding='utf-8')
    cycle = next(line for line in mpl.splitlines() if line.startswith('axes.prop_cycle:'))
    color_list = ast.literal_eval(cycle.split("cycler('color', ", 1)[1][:-1])
    require(color_list == [tokens[token][1:] for token in palette.presets['default']], f'Matplotlib colors differ: {name}')
    module_path = folder / f"python/{name.replace('-', '_')}.py"
    spec = importlib.util.spec_from_file_location(name.replace('-', '_'), module_path)
    require(spec is not None and spec.loader is not None, f'Cannot load Python adapter: {name}')
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    require(dict(module.TOKENS) == tokens, f'Python tokens differ: {name}')
    for key, values in palette.presets.items():
        require(module.series(key) == tuple(tokens[token] for token in values), f'Python series differs: {name}/{key}')
    require(module.style_path() == folder / f'python/{name}.mplstyle', f'Python style path differs: {name}')


def validate() -> None:
    outputs = expected_outputs()
    for path, content in outputs.items():
        require(path.is_file() and path.read_bytes() == content.encode('utf-8'),
                f'Stale generated file: {path.relative_to(ROOT)}; run scripts/generate.py --write')
    registry = json.loads((ROOT / 'design-system.json').read_text(encoding='utf-8'))
    for name, entry in registry['palettes'].items():
        for key in ('definition', 'guidelines', 'preview', 'preview_full'):
            path = (ROOT / entry[key]).resolve()
            require(path.is_relative_to(ROOT) and path.is_file(), f'Invalid registry path: {name}/{key}')
    for palette in discover_palettes():
        validate_exports(palette)
        print(f'OK: {palette.name}: JSON references, guide, preview and platform exports')
    print(f'OK: registry and {len(outputs)} generated files')


if __name__ == '__main__':
    try:
        validate()
    except (ValueError, KeyError, TypeError, OSError, ET.ParseError) as error:
        print(f'Validation failed: {error}', file=sys.stderr)
        raise SystemExit(1)
