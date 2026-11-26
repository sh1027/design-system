# Python / Matplotlib

`wa_academic.py` reads `wa-academic.json` from its parent directory. Place the entire package in `design/wa-academic/` and preserve the relative positions of the JSON and Python files. Importing the module requires only the Python standard library and does not change global Matplotlib settings.

## Plot with explicit colors

Run this example from the project root. Replace `x`, `ys`, and `labels` with your data.

```python
import sys
from pathlib import Path

import matplotlib.pyplot as plt

sys.path.insert(0, str(Path("design/wa-academic/python").resolve()))
from wa_academic import color, plot_style

fig, ax = plt.subplots()
fig.set_facecolor(color("neutral.white"))
ax.set_facecolor(color("neutral.white"))

for index, y in enumerate(ys):  # This preset supports up to four series
    ax.plot(x, y, label=labels[index],
            **plot_style(index, "recommended_four_with_control"))

ax.set_xlabel("Time (s)", color=color("neutral.900"))
ax.set_ylabel("Response (a.u.)", color=color("neutral.900"))
ax.tick_params(colors=color("neutral.900"))
for spine in ax.spines.values():
    spine.set_color(color("neutral.900"))
ax.legend(labelcolor=color("neutral.900"), frameon=False)
fig.savefig("figure.svg", facecolor=color("neutral.white"))
```

Individual tones are available, for example `color("blue.100")`. Unknown tokens, presets, or out-of-range series indices raise errors. The helper does not silently repeat colors after eight series.

## Presets

| Name | Order |
|---|---|
| `default` | Blue, Red, Gold, Teal, Violet, Green, Orange, Magenta |
| `recommended_three` | Blue, Red, Gold |
| `recommended_four_with_control` | Blue, Red, Gold, Ink |

`series(preset)` returns a tuple of HEX values; `plot_style(index, preset)` returns a color, marker, and line style. Preserve category-to-color mappings across figures and inspect the appearance of each figure.

## Style file

```python
with plt.style.context("design/wa-academic/python/wa-academic.mplstyle"):
    fig, ax = plt.subplots()
    # ax.plot(...) cycles through the eight colors, markers, and line styles
```

The style sets white backgrounds, Ink text and axes, and the default eight colors with markers and line styles. It does not specify fonts or figure dimensions. The normal Matplotlib cycle repeats at the ninth series, so use `plot_style` when series counts must be controlled. Scatter plots and bar charts may not automatically apply markers or line styles; use direct labels, patterns, or other cues suitable for the plot type.

Official documentation: [Customizing Matplotlib](https://matplotlib.org/stable/users/explain/customizing.html) and [Styling with cycler](https://matplotlib.org/stable/users/explain/artists/color_cycle.html).
