# Color

This area contains canonical color definitions, palette-specific usage rules, visual references, and adapters for applications. Each palette is independently documented and versioned under `palettes/<palette-name>/`.

## Available palettes

| Palette | Purpose |
|---|---|
| [wa-academic](palettes/wa-academic/README.md) | A role-based palette for academic and technical communication. |
| [kimono-vivid](palettes/kimono-vivid/README.md) | A kimono-inspired palette combining vivid accents with softer supporting colors. |

The active default is defined in [`design-system.json`](../design-system.json). Each palette's JSON is the single source of truth for exact color values, roles, and ordering. Do not infer missing values or treat application-generated tints as canonical.

## Use

Open the selected palette's README for its preview, usage specification, accessibility notes, and platform-specific instructions.

## Add a palette

Add a folder under `palettes/<name>/` containing the canonical definition, usage guide, and preview. Register their paths in [`design-system.json`](../design-system.json). Set `default_palette` to a registered name to change the default; the shared skill follows the registry.

The shared validator checks both palettes. `wa-academic` has an adapter generator; `kimono-vivid` is distributed as fixed assets. Include validation for any new palette.
