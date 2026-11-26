# Using wa-academic in Google Slides

Version: 1.0.0 / Canonical source: `../wa-academic.json`

Paste `wa-academic.gs` into the target presentation's Apps Script project and run it to update **all 12 theme colors on every slide master**. In Google Slides, theme colors are updated on master pages. [1][2][3]

## Setup

1. Open the target presentation and select **Extensions → Apps Script**. [4]
2. Paste the contents of `wa-academic.gs` into a new script file and save. If scripts already exist, add a new file instead of replacing them.
3. Select the function **`applyWaAcademicTheme`** and click **Run**.
4. On the first run, follow Google's authorization prompts to permit access to the target presentation. The `@OnlyCurrentDoc` annotation limits the requested document access to the current document. [4]
5. Return to Google Slides and review the theme colors and appearance of the slides. The execution log reports the number of updated masters.

This script is designed for manual execution in the presentation's bound Apps Script project. It does not make external requests or use automatic triggers.

## The 12 theme colors

The mapping matches the corresponding PowerPoint roles. The API passes a `ThemeColorType` and a HEX string to `ColorScheme.setConcreteColor(type, hexColor)`. [1][5]

| Google Slides enum | Canonical token | HEX |
| --- | --- | --- |
| `DARK1` | `neutral.900` | `#2C2C2C` |
| `LIGHT1` | `neutral.white` | `#FFFFFF` |
| `DARK2` | `neutral.700` | `#666666` |
| `LIGHT2` | `near_neutral.warm` | `#F4F1E9` |
| `ACCENT1` | `blue.500` | `#0C528C` |
| `ACCENT2` | `red.500` | `#C34156` |
| `ACCENT3` | `gold.500` | `#A49106` |
| `ACCENT4` | `teal.500` | `#008C8C` |
| `ACCENT5` | `violet.500` | `#8582CC` |
| `ACCENT6` | `green.500` | `#327745` |
| `HYPERLINK` | `blue.500` | `#0C528C` |
| `FOLLOWED_HYPERLINK` | `magenta.500` | `#984F92` |

The primary wa-academic accents are **Blue / Red**. `ACCENT3`–`ACCENT6` contain the first four Extended colors: **Gold / Teal / Violet / Green**.

Add the remaining Extended colors **Orange `#BE7125` / Magenta `#984F92`** explicitly to shapes or series. Magenta is also used for followed hyperlinks. Cool `#E6ECEE`, additional neutrals, and all tones are defined in `../wa-academic.json`.

## Applying colors in slides

Text, shapes, and lines referencing theme colors follow the theme. Explicit RGB colors, image colors, and chart colors defined in the source data may need to be set separately.

Application-generated tints and shades may not match the wa-academic `50 / 100 / 300 / 700 / 900` tones. Use canonical HEX values for elements requiring exact color reproduction.

Use series names, markers, and line styles in addition to color for categorical figures. The palette does not guarantee that all eight colors are distinguishable without other cues.

## References

1. Google Apps Script, [ColorScheme](https://developers.google.com/apps-script/reference/slides/color-scheme) — theme color settings, HEX format, and required scopes.
2. Google Apps Script, [Presentation.getMasters](https://developers.google.com/apps-script/reference/slides/presentation) / [Master.getColorScheme](https://developers.google.com/apps-script/reference/slides/master) — master listing and color scheme access.
3. Google Slides API, [PageProperties](https://developers.google.com/workspace/slides/api/reference/rest/v1/presentations.pages#PageProperties) — theme colors on master pages.
4. Google Workspace, [Translate text from Google Slides](https://developers.google.com/workspace/add-ons/editors/slides/quickstart/translate) — creating Apps Script via Extensions and `@OnlyCurrentDoc`.
5. Google Apps Script, [ThemeColorType](https://developers.google.com/apps-script/reference/slides/theme-color-type) — the 12 enum names.

References reviewed on 2026-11-26. Color values are from the canonical wa-academic JSON.
