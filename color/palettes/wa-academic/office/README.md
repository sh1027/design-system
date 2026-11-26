# Using wa-academic in PowerPoint

Version: 1.0.0 / Canonical source: `../wa-academic.json`

`wa-academic.xml` is an Office DrawingML file defining **only the 12-color scheme** named `wa-academic`. A PowerPoint custom color scheme contains four text/background colors, six accents, and two hyperlink colors. [1][2]

## Installation in PowerPoint for Windows

1. Open the target presentation and select **Design → Variants → Colors → Customize Colors**. [1]
2. Set the 12 entries below. Choose **More Colors → Custom** in the color picker. Enter the HEX value if available; otherwise enter the integer RGB values.
3. Enter **wa-academic** as the name and save.
4. In future presentations, select the custom scheme from **Design → Colors**.

UI names and placement may vary by PowerPoint version and display language. Use the table as the reference for all 12 values.

| PowerPoint setting | XML slot | Canonical token | HEX | RGB |
| --- | --- | --- | --- | --- |
| Text/Background - Dark 1 | `dk1` | `neutral.900` | `#2C2C2C` | 44, 44, 44 |
| Text/Background - Light 1 | `lt1` | `neutral.white` | `#FFFFFF` | 255, 255, 255 |
| Text/Background - Dark 2 | `dk2` | `neutral.700` | `#666666` | 102, 102, 102 |
| Text/Background - Light 2 | `lt2` | `near_neutral.warm` | `#F4F1E9` | 244, 241, 233 |
| Accent 1 | `accent1` | `blue.500` | `#0C528C` | 12, 82, 140 |
| Accent 2 | `accent2` | `red.500` | `#C34156` | 195, 65, 86 |
| Accent 3 | `accent3` | `gold.500` | `#A49106` | 164, 145, 6 |
| Accent 4 | `accent4` | `teal.500` | `#008C8C` | 0, 140, 140 |
| Accent 5 | `accent5` | `violet.500` | `#8582CC` | 133, 130, 204 |
| Accent 6 | `accent6` | `green.500` | `#327745` | 50, 119, 69 |
| Hyperlink | `hlink` | `blue.500` | `#0C528C` | 12, 82, 140 |
| Followed Hyperlink | `folHlink` | `magenta.500` | `#984F92` | 152, 79, 146 |

## Using the XML file

The supplied XML contains the 12 DrawingML `clrScheme` slots in the required order. [2] Pass it to an existing tool that accepts a color scheme XML file or to Office's `ThemeColorScheme.Load(FileName)` method. [3] For ordinary UI-based installation, use the table above.

A `.thmx` theme includes fonts and effects in addition to colors. [1] This XML defines the color scheme only.

## Applying colors

The primary wa-academic accents are **Blue / Red**. Accent slots 3–6 use the first four Extended colors: **Gold / Teal / Violet / Green**.

Specify the remaining Extended colors **Orange `#BE7125` / Magenta `#984F92`** explicitly for shapes or series. Magenta is also used for followed hyperlinks. Cool `#E6ECEE`, additional neutrals, and all tones are defined in `../wa-academic.json`.

PowerPoint-generated tints and shades may not match wa-academic's `50 / 100 / 300 / 700 / 900` tones. Use the canonical HEX values directly for consistency between papers and slides.

Text, shapes, and charts linked to theme colors will follow the new scheme. Explicit RGB colors and colors within images must be set separately when needed. Review background and text combinations after applying the scheme to existing slides.

Use series names, markers, and line styles in addition to color. The palette does not guarantee discrimination of all eight colors without other cues.

## References

1. Microsoft Support, [Create your own theme in PowerPoint](https://support.microsoft.com/en-us/powerpoint/create-your-own-theme-in-powerpoint) — 12 color entries, UI setup, and theme format.
2. Microsoft Learn, [ColorScheme Class](https://learn.microsoft.com/en-us/dotnet/api/documentformat.openxml.drawing.colorscheme?view=openxml-3.0.1) — DrawingML `clrScheme` slots and order.
3. Microsoft Learn, [ThemeColorScheme.Load method](https://learn.microsoft.com/en-us/office/vba/api/office.themecolorscheme.load) — loading a color scheme from XML.

References reviewed on 2026-11-26. Color values are from the canonical wa-academic JSON.
