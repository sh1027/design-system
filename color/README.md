# Color

Default: **kimono-vivid**.

| Palette | Swatches |
|---|---|
| [kimono-vivid](palettes/kimono-vivid/README.md) | [<img src="palettes/kimono-vivid/swatches.svg" alt="kimono-vivid" height="50">](palettes/kimono-vivid/swatches_full.svg) |
| [wa-academic](palettes/wa-academic/README.md) | [<img src="palettes/wa-academic/swatches.svg" alt="wa-academic" height="50">](palettes/wa-academic/swatches_full.svg) |

Each `palettes/<name>/` keeps `palette.json`, `README.md`, `swatches.svg` (base colors) and `swatches_full.svg` (all tones) in Git. Adapters are generated locally and in CI.

## Add or update

Create or edit `palettes/<name>/palette.json`. Core fields are `name`, `version`, `tokens`, `roles.background`, `roles.text` and `series.default`. `name` matches the folder; HEX values use uppercase 8-bit sRGB. `usage_notes` and `text_on_base_fill` provide usage advice.

Minimal definition:

```json
{
  "name": "example", "version": "1.0.0",
  "tokens": {"paper": {"hex": "#FFFFFF"}, "ink": {"hex": "#202020"}},
  "roles": {"background": "paper", "text": "ink"},
  "series": {"default": ["ink"]}
}
```

From the repository root:

```sh
python3 scripts/generate.py --write
```

Use `--write --default <name>` to select a default. Include regenerated README/SVG files with palette revisions.

[Adapter setup](ADAPTERS.md)
