# Using Kimono Vivid in PowerPoint

Version: 1.0.0 / Canonical source: [kimono-vivid.json](../kimono-vivid.json)

`kimono-vivid.xml` defines the **12-color Office DrawingML scheme** named
**Kimono Vivid**: four text/background colors, six accents and two hyperlink
colors. [1][2]

## Installation in PowerPoint for Windows

1. Open the target presentation and select **Design > Variants > Colors > Customize Colors**. [1]
2. Set each entry below using **More Colors > Custom**. Enter its HEX value if supported, or its integer RGB values.
3. Name the scheme **Kimono Vivid** and save it.
4. Select the saved scheme from the **Colors** menu when using it in another presentation.

Menu placement can vary by version and display language. Use these exact values
as the reference.

| PowerPoint setting | XML slot | Canonical token | HEX | RGB |
| --- | --- | --- | --- | --- |
| Text/Background - Dark 1 | `dk1` | `neutral.900` | `#202020` | 32, 32, 32 |
| Text/Background - Light 1 | `lt1` | `neutral.white` | `#FFFFFF` | 255, 255, 255 |
| Text/Background - Dark 2 | `dk2` | `neutral.700` | `#666666` | 102, 102, 102 |
| Text/Background - Light 2 | `lt2` | `near_neutral.warm` | `#F4F1E9` | 244, 241, 233 |
| Accent 1 | `accent1` | `blue.500` | `#2F7DC1` | 47, 125, 193 |
| Accent 2 | `accent2` | `red.500` | `#E2421F` | 226, 66, 31 |
| Accent 3 | `accent3` | `yellow_green.500` | `#96B332` | 150, 179, 50 |
| Accent 4 | `accent4` | `gold.500` | `#F8B400` | 248, 180, 0 |
| Accent 5 | `accent5` | `purple.500` | `#B168A8` | 177, 104, 168 |
| Accent 6 | `accent6` | `coral.500` | `#E86B79` | 232, 107, 121 |
| Hyperlink | `hlink` | `blue.700` | `#17466F` | 23, 70, 111 |
| Followed Hyperlink | `folHlink` | `purple.700` | `#663960` | 102, 57, 96 |

## Using the XML file

The file contains the DrawingML `clrScheme` slots in their required order. [2]
Use it with a tool that accepts color-scheme XML or with Office's
`ThemeColorScheme.Load(FileName)` method. [3] For manual setup, use the table
above. A complete `.thmx` theme also includes fonts and effects. [1]

## Applying colors

The six theme accents cover the complete categorical order: **Blue, Red,
Yellow green, Gold, Purple, Coral**. The first two are the main accents; the
remaining four are the ordered Extended colors. Additional neutrals, Cool and
all tones remain available in the JSON.

- Use **500** for base fills and emphasis, **600** for lines on white,
  **700** for small colored text on white, and **900** for small text on Warm/Cool.
- Use **Black `#000000` for small text inside any 500 fill**. The default Ink
  `#202020` is intended for ordinary body text and axes.
- Yellow green and Gold 500 are below 3:1 against white. Give meaningful
  boundaries a contrasting outline or use their 600 tones.
- Enter stored HEX values for the palette's tones; PowerPoint's automatically
  generated tints and shades can differ.

Theme-linked text, shapes and charts follow the new scheme. Explicit RGB
colors and colors within images may need separate adjustment. Review the
actual slides after applying the scheme, including text on colored fills.

Keep category assignments stable and add labels, markers, line styles or
patterns. The six colors do not guarantee discrimination for every viewer.
See [KIMONO-VIVID.md](../KIMONO-VIVID.md) for the full usage rules.

## References

1. Microsoft Support, [Create your own theme in PowerPoint](https://support.microsoft.com/en-us/powerpoint/create-your-own-theme-in-powerpoint).
2. Microsoft Learn, [ColorScheme Class](https://learn.microsoft.com/en-us/dotnet/api/documentformat.openxml.drawing.colorscheme?view=openxml-3.0.1).
3. Microsoft Learn, [ThemeColorScheme.Load method](https://learn.microsoft.com/en-us/office/vba/api/office.themecolorscheme.load).

References reviewed on 2026-12-02. Color values are from the canonical JSON.
