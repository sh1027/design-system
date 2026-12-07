# Application adapters

From the repository root, run `python3 scripts/generate.py --write`. The agent installer also generates these files in `color/palettes/<name>/`:

| Format | Local file |
|---|---|
| CSS | `web/<name>.css` |
| Python | `python/<name_with_underscores>.py` |
| Matplotlib | `python/<name>.mplstyle` |
| Office | `office/<name>.xml` |
| Google Slides | `google-slides/<name>.gs` |
| GIMP | `gimp/<name>.gpl` |

## Python / Matplotlib

Add the generated `python/` directory to the import path and keep the module beside its style file:

```python
import matplotlib.pyplot as plt
import kimono_vivid as palette

with plt.style.context(palette.style_path()):
    fig, ax = plt.subplots()
    ax.plot(x, y, label="Method")
    ax.legend()
```

`color(token)` returns exact HEX; `series(preset="default")` returns ordered colors. `plot_style(index, preset)` adds marker/line-style cues. The style sets colors and surface/text roles; category indices stay consistent across related figures.

## CSS / GIMP

Load the CSS and use its variables, such as `var(--kv-text)` for Kimono Vivid. The prefix is `css_prefix` in `palette.json`, defaulting to the palette name. GIMP imports the `.gpl` file as a palette.

## PowerPoint / Office

Open **Design > Variants > Colors > Customize Colors**, enter the 12 HEX values from the generated XML and save the scheme. Slots `dk1/lt1/dk2/lt2` are Dark 1/Light 1/Dark 2/Light 2; `accent1`–`accent6` are accents; `hlink/folHlink` are normal/followed links.

Tools can load the XML through `ThemeColorScheme.Load(FileName)`. It supplies theme colors; a complete `.thmx` theme also includes fonts and effects.

## Google Slides

1. Open **Extensions > Apps Script** in the presentation.
2. Add the generated `.gs` file and run its theme function, e.g. `applyKimonoVividTheme`.
3. Authorize access on the first run, then review the slides.

The script updates all 12 colors on every master. Theme-linked elements follow the scheme; explicit RGB fills and images retain their values.

References: [PowerPoint colors](https://support.microsoft.com/en-us/powerpoint/create-your-own-theme-in-powerpoint), [Office XML loading](https://learn.microsoft.com/en-us/office/vba/api/office.themecolorscheme.load), [Slides colors](https://developers.google.com/apps-script/reference/slides/color-scheme).
