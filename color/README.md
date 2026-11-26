# Color

This area contains canonical color definitions, palette-specific usage rules, visual references, and adapters for applications. Each palette is independently documented and versioned under `palettes/<palette-name>/`.

## Available palettes

| Palette | Purpose |
|---|---|
| [wa-academic](palettes/wa-academic/README.md) | A role-based palette for academic and technical communication. |

The active default is defined in [`design-system.json`](../design-system.json). Each palette's JSON is the single source of truth for exact color values, roles, and ordering. Do not infer missing values or treat application-generated tints as canonical.

## Use

Open the selected palette's README for its preview, usage specification, accessibility notes, and platform-specific instructions.

## Add a palette

Add a folder under `palettes/<name>/` containing the canonical definition, usage guide, and preview. Register their paths in [`design-system.json`](../design-system.json). Set `default_palette` to a registered name to change the default; the shared skill follows the registry.

The current generator and palette-specific validation target wa-academic. Extend them or provide separate adapters and checks for new palettes as needed.
