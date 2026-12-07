#!/usr/bin/env python3
"""Generate the registry, guides, previews and adapters from palette JSON."""
from __future__ import annotations

import argparse
from collections.abc import Iterable
from dataclasses import dataclass
from html import escape
import json
from pathlib import Path
from pprint import pformat
import sys

from palettes import Palette, ROOT, discover_palettes, identifier

sys.dont_write_bytecode = True


def render_python(palette: Palette) -> str:
    template = (ROOT / 'scripts/templates/palette.py.in').read_text(encoding='utf-8')
    groups = palette.data.get('groups', {})
    replacements = {
        'NAME': repr(palette.name), 'VERSION': repr(palette.data['version']),
        'TOKENS': pformat(palette.tokens, sort_dicts=False),
        'PRESETS': pformat({key: tuple(value) for key, value in palette.presets.items()}, sort_dicts=False),
        'MARKERS': repr(tuple(palette.cues('markers'))),
        'LINESTYLES': repr(tuple(palette.cues('linestyles'))),
        'NEUTRALS': repr(tuple(palette.tokens[item['token']] for item in groups.get('neutrals', []))),
        'NEAR_NEUTRALS': repr(tuple(palette.tokens[item['token']] for item in groups.get('near_neutrals', []))),
        'EXTENDED': repr(tuple(palette.tokens[item['token']] for item in groups.get('extended', []))),
        'ACCENT_1': repr(palette.tokens[groups['accent_1']['token']] if 'accent_1' in groups else palette.tokens[palette.presets['default'][0]]),
        'ACCENT_2': repr(palette.tokens[groups['accent_2']['token']] if 'accent_2' in groups else palette.tokens[palette.presets['default'][min(1, len(palette.presets['default']) - 1)]]),
    }
    for key, value in replacements.items():
        template = template.replace(f'@@{key}@@', value)
    return template


def render_guide(palette: Palette) -> str:
    data = palette.data
    lines = [f"# {palette.name} {data['version']}", '', data.get('description', ''),
             '', '[Definition](palette.json) · [Simple swatches](swatches.svg) · [Adapter setup](../../ADAPTERS.md)',
             '', f'![{palette.name} full swatches](swatches_full.svg)']
    notes = data.get('usage_notes', []) + data.get('usage_rules', [])
    if notes:
        lines.append('')
        lines.extend(f'- {note}' for note in notes)
    return '\n'.join(lines) + '\n'


@dataclass(frozen=True)
class SwatchRow:
    label: str
    tokens: tuple[str, ...]
    family: str | None = None


def _full_swatch_rows(palette: Palette) -> list[SwatchRow]:
    rows: list[SwatchRow] = []
    seen: set[str] = set()

    def append(label: str, tokens: Iterable[str], family: str | None = None) -> None:
        selected = tuple(token for token in dict.fromkeys(tokens) if token not in seen)
        if selected:
            rows.append(SwatchRow(label, selected, family))
            seen.update(selected)

    groups = palette.data.get('groups', {})
    for key, label in (('neutrals', 'Neutrals'), ('near_neutrals', 'Surfaces')):
        append(label, (item['token'] for item in groups.get(key, [])))
    families = palette.data.get('families', {})
    order = dict.fromkeys([*palette.data.get('family_order', []), *families])
    for family in order:
        entry = families[family]
        append(entry.get('label', family), entry['tones'], family)
    remaining = [token for token in palette.tokens if token not in seen]
    label = 'Other' if rows else 'Colors'
    for offset in range(0, len(remaining), 7):
        append(label, remaining[offset:offset + 7])
    return rows


def render_preview(palette: Palette, *, full: bool = False) -> str:
    """Render exact sRGB swatches: base series, or rows of neutral/family tones."""
    rows = _full_swatch_rows(palette) if full else [SwatchRow('', tuple(palette.presets['default']))]
    padding, cell_width, gap, row_height = 24, 112, 12, 100
    label_width, top = (144, 64) if full else (0, 12)
    columns = max(len(row.tokens) for row in rows)
    width = padding * 2 + label_width + columns * cell_width + (columns - 1) * gap
    height = top + len(rows) * row_height + 12
    tokens, roles = palette.tokens, palette.roles
    foreground = tokens[roles['text']]
    border = tokens[roles.get('decorative_divider', roles['text'])]
    variant = 'full' if full else 'simple'
    lines = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img">',
             f"<title>{escape(palette.name)} {escape(palette.data['version'])} — {variant} swatches</title>",
             f'<rect width="100%" height="100%" fill="{tokens[roles["background"]]}"/>',
             f'<g font-family="system-ui, sans-serif" fill="{foreground}">']
    if full:
        lines.append(f'<text x="24" y="36" font-size="22">{escape(palette.name)} · {escape(palette.data["version"])}</text>')
    base_labels = {entry['base']: entry.get('label', family) for family, entry in palette.data.get('families', {}).items()}
    for row_index, row in enumerate(rows):
        family_attribute = f' data-family="{escape(row.family)}"' if row.family else ''
        lines.append(f'<g transform="translate(0 {top + row_index * row_height})"{family_attribute}>')
        if full:
            lines.append(f'<text x="24" y="54" font-size="16" font-weight="600">{escape(row.label)}</text>')
        tones = palette.data.get('tone_levels', [])
        for column, token in enumerate(row.tokens):
            x = padding + label_width + column * (cell_width + gap)
            label = palette.data['tokens'][token].get('label', token)
            if row.family:
                label = str(tones[column]) if len(tones) == len(row.tokens) else token.rsplit('.', 1)[-1]
            elif not full:
                label = base_labels.get(token, label)
            lines.extend([f'<text x="{x}" y="16" font-size="14">{escape(label)}</text>',
                          f'<rect x="{x}" y="26" width="{cell_width}" height="44" rx="6" fill="{tokens[token]}" stroke="{border}" stroke-width="0.7" data-token="{escape(token)}"/>',
                          f'<text x="{x}" y="90" font-size="13">{tokens[token]}</text>'])
        lines.append('</g>')
    return '\n'.join([*lines, '</g>', '</svg>']) + '\n'


def render_assets(palette: Palette) -> dict[str, str]:
    name, data, tokens, roles = palette.name, palette.data, palette.tokens, palette.roles
    prefix = data.get('css_prefix', name)

    def css_var(token: str) -> str:
        return f'--{prefix}-{identifier(token)}'

    css = [f"/* {name} {data['version']} | generated from palette.json | sRGB */", ':root {']
    css.extend(f'  {css_var(token)}: {value};' for token, value in tokens.items())
    css.extend(f'  {css_var(alias)}: var({css_var(token)});' for alias, token in palette.aliases.items())
    css.append('}')
    colors = [tokens[token][1:] for token in palette.presets['default']]
    mpl = [f"# {name} {data['version']} | generated from palette.json",
           '# Default categorical color cycle; plot_style() provides category markers and line styles.',
           f"axes.prop_cycle: cycler('color', {colors!r})"]
    mpl_roles = {'figure.facecolor': 'background', 'axes.facecolor': 'plot_background', 'savefig.facecolor': 'background',
                 'text.color': 'text', 'axes.labelcolor': 'axes', 'axes.edgecolor': 'axes', 'xtick.color': 'axes', 'ytick.color': 'axes',
                 'grid.color': 'decorative_grid'}
    mpl.extend(f'{key}: {tokens[roles[role]][1:]}' for key, role in mpl_roles.items() if role in roles)
    mpl.append('axes.grid: False')
    themes = palette.themes()
    office = ['<?xml version="1.0" encoding="UTF-8" standalone="yes"?>',
              f'<a:clrScheme xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" name="{name}">']
    office.extend(f'  <a:{slot}><a:srgbClr val="{tokens[token][1:]}"/></a:{slot}>' for slot, token in themes['office'].items())
    office.append('</a:clrScheme>')
    gs = (ROOT / 'scripts/templates/google-slides.gs.in').read_text(encoding='utf-8')
    replacements = {
        'NAME': name, 'VERSION': data['version'], 'CONSTANT': name.upper().replace('-', '_') + '_THEME_',
        'FUNCTION': 'apply' + ''.join(word.capitalize() for word in name.split('-')) + 'Theme',
        'THEME_ROWS': '\n'.join(f'  {slot}: "{tokens[token]}", // {token}' for slot, token in themes['google_slides'].items()),
    }
    for key, value in replacements.items():
        gs = gs.replace(f'@@{key}@@', value)
    gpl = ['GIMP Palette', f"Name: {name} {data['version']}", 'Columns: 8', f'# Exact sRGB values from palette.json']
    for token, value in tokens.items():
        r, g, b = (int(value[i:i + 2], 16) for i in (1, 3, 5))
        gpl.append(f'{r:3} {g:3} {b:3}\t{token}')
    return {
        'README.md': render_guide(palette), 'swatches.svg': render_preview(palette),
        'swatches_full.svg': render_preview(palette, full=True),
        f'web/{name}.css': '\n'.join(css) + '\n',
        f"python/{name.replace('-', '_')}.py": render_python(palette),
        f'python/{name}.mplstyle': '\n'.join(mpl) + '\n',
        f'office/{name}.xml': '\n'.join(office) + '\n',
        f'google-slides/{name}.gs': gs, f'gimp/{name}.gpl': '\n'.join(gpl) + '\n',
    }


def render_color_readme(palettes: list[Palette], default: str) -> str:
    """Render the color-area guide with the current palette catalog."""
    template = (ROOT / 'scripts/templates/color-readme.md.in').read_text(encoding='utf-8')
    rows = '\n'.join(f'| [{palette.name}](palettes/{palette.name}/README.md) | '
                     f'[<img src="palettes/{palette.name}/swatches.svg" alt="{palette.name}" height="50">](palettes/{palette.name}/swatches_full.svg) |'
                     for palette in palettes)
    return template.replace('@@DEFAULT_PALETTE@@', default).replace('@@PALETTE_ROWS@@', rows)


def expected_outputs(root: Path = ROOT, default: str | None = None) -> dict[Path, str]:
    """Validate definitions and render all output content before writing."""
    palettes = discover_palettes(root)
    registry_path = root / 'design-system.json'
    registry = json.loads(registry_path.read_text(encoding='utf-8')) if registry_path.exists() else {}
    selected = default or registry.get('default_palette')
    if selected not in {palette.name for palette in palettes}:
        raise ValueError(f'Default palette is missing or unknown: {selected!r}; use --default <name>')
    entries, outputs = {}, {}
    for palette in palettes:
        folder = palette.source.parent
        entries[palette.name] = {'definition': palette.source.relative_to(root).as_posix(),
                                 'guidelines': (folder / 'README.md').relative_to(root).as_posix(),
                                 'preview': (folder / 'swatches.svg').relative_to(root).as_posix(),
                                 'preview_full': (folder / 'swatches_full.svg').relative_to(root).as_posix()}
        outputs.update({folder / relative: content for relative, content in render_assets(palette).items()})
    registry = {'schema_version': 1, 'name': 'design-system', 'default_palette': selected, 'palettes': entries}
    outputs[registry_path] = json.dumps(registry, indent=2) + '\n'
    outputs[root / 'color/README.md'] = render_color_readme(palettes, selected)
    return outputs


def write_outputs(outputs: dict[Path, str]) -> None:
    """Write the rendered assets to their palette and registry paths."""
    for path, content in outputs.items():
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(content.encode('utf-8'))


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    modes = parser.add_mutually_exclusive_group()
    modes.add_argument('--check', action='store_true', help='check all generated files without writing (default)')
    modes.add_argument('--write', action='store_true', help='generate guides, previews and application adapters')
    parser.add_argument('--default', help='set the default palette (requires --write)')
    args = parser.parse_args()
    if args.default and not args.write:
        parser.error('--default requires --write')
    outputs = expected_outputs(default=args.default)
    if args.write:
        write_outputs(outputs)
    stale = []
    for path, content in outputs.items():
        if not path.is_file() or path.read_bytes() != content.encode('utf-8'):
            stale.append(path.relative_to(ROOT).as_posix())
    if stale:
        print('Generated files need updating:\n' + '\n'.join(stale))
        return 1
    print(f"{'Generated' if args.write else 'Verified'} {len(outputs)} files from palette JSON.")
    return 0


if __name__ == '__main__':
    try:
        raise SystemExit(main())
    except (ValueError, KeyError, TypeError, OSError) as error:
        print(f'Generation failed: {error}', file=sys.stderr)
        raise SystemExit(1)
