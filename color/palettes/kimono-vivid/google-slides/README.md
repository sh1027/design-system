# Using Kimono Vivid in Google Slides

Version: 1.0.0 / Canonical source: [kimono-vivid.json](../kimono-vivid.json)

Run `kimono-vivid.gs` from the target presentation's bound Apps Script project
to update **all 12 theme colors on every slide master**. The script uses
`ColorScheme.setConcreteColor(type, hexColor)`. [1]

## Setup

1. Open the target presentation and select **Extensions > Apps Script**. [2]
2. Add a script file, paste the contents of `kimono-vivid.gs`, and save. Preserve any existing scripts.
3. Select **`applyKimonoVividTheme`** and click **Run**.
4. On the first run, follow Google's authorization prompts. The script's `@OnlyCurrentDoc` annotation limits the requested document access to the current presentation. [2]
5. Return to Slides and inspect the theme colors and slide appearance. The execution log reports the number of updated masters.

The script runs manually, has no automatic triggers, and makes no external
requests. It validates the color values and theme enum names before changing
the masters.

## The 12 theme colors

Use the [Office mapping table](../office/README.md#installation-in-powerpoint-for-windows)
for the exact tokens, HEX values and RGB values shared by both adapters.
Google's enum names map to the Office slots as follows. [3]

| Google Slides enum | Office XML slot |
| --- | --- |
| `DARK1`, `LIGHT1`, `DARK2`, `LIGHT2` | `dk1`, `lt1`, `dk2`, `lt2`, respectively |
| `ACCENT1` through `ACCENT6` | `accent1` through `accent6`, respectively |
| `HYPERLINK` | `hlink` |
| `FOLLOWED_HYPERLINK` | `folHlink` |

The accent order is **Blue, Red, Yellow green, Gold, Purple, Coral**.
Hyperlinks use Blue 700; followed hyperlinks use Purple 700.

## Applying colors in slides

Use 500 tones for fills, 600 for lines on white, 700 for small colored text on
white, and 900 for small text on Warm/Cool. Use **Black `#000000` for small text
inside every 500 fill**. Yellow green and Gold 500 need a contrasting outline
or a 600 tone for meaningful boundaries on white.

Theme-linked elements follow the theme. Explicit RGB colors, images and linked
charts may need separate adjustment. Use the JSON's stored HEX values when
applying tones; application-generated tints and shades can differ.

Keep category assignments stable and use labels, markers, line styles or
patterns alongside color. Six-way discrimination is not guaranteed. The full
rules are in [KIMONO-VIVID.md](../KIMONO-VIVID.md).

## References

1. Google Apps Script, [ColorScheme](https://developers.google.com/apps-script/reference/slides/color-scheme).
2. Google Workspace, [Translate text from Google Slides](https://developers.google.com/workspace/add-ons/editors/slides/quickstart/translate) - bound-script setup and `@OnlyCurrentDoc`.
3. Google Apps Script, [ThemeColorType](https://developers.google.com/apps-script/reference/slides/theme-color-type).

References reviewed on 2026-12-02. Color values are from the canonical JSON.
