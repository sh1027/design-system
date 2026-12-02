# Python / Matplotlib

`kimono_vivid.py` reads [kimono-vivid.json](../kimono-vivid.json) from its parent
directory on the first color request. Place the full package in
`design/kimono-vivid/` and preserve this layout. Importing the module uses only
the Python standard library and does not change Matplotlib settings.

## Plot with explicit colors

Run this example from the project root. Supply your own `x`, `ys` and `labels`.
The local style context supplies white backgrounds and Ink text/axes. Explicit
series values retain the same color, marker and line-style assignments. [1]

```python
import sys
from pathlib import Path

import matplotlib.pyplot as plt

sys.path.insert(0, str(Path("design/kimono-vivid/python").resolve()))
import kimono_vivid as kv

colors = kv.series("lines_on_white")
markers = kv.markers()
linestyles = kv.linestyles()
if not 1 <= len(ys) <= len(colors):
    raise ValueError("Use one to six series, or split the figure into panels.")
if len(labels) != len(ys):
    raise ValueError("Provide one label per series.")

with plt.style.context(kv.style_path()):
    fig, ax = plt.subplots()
    for index, (y, label) in enumerate(zip(ys, labels, strict=True)):
        ax.plot(
            x, y, label=label, color=colors[index],
            marker=markers[index], linestyle=linestyles[index],
        )
    ax.set_xlabel("Time (s)")
    ax.set_ylabel("Response (a.u.)")
    ax.legend(frameon=False)
    fig.savefig("figure.svg", facecolor=kv.color("neutral.white"))
```

Keep each category's index stable across related plots. Label the axes with
your actual quantities and units.

## API

| Call | Result |
| --- | --- |
| `color("blue.500")` | One exact sRGB HEX value; unknown tokens raise `KeyError` |
| `series("base")` | Six 500-tone HEX values for fills; also the default `series()` result |
| `series("lines_on_white")` | Six 600-tone HEX values for lines on white |
| `markers()` | Six Matplotlib marker names in the same category order |
| `linestyles()` | Six Matplotlib line styles in the same category order |
| `style_path()` | Path to the supplied `.mplstyle` file |

Both series use **Blue, Red, Yellow green, Gold, Purple, Coral**. Unsupported
series names raise `ValueError`. The functions return the defined six entries;
the example above checks series counts before plotting.

Use 700 tones for small colored text on white, 900 for small text on Warm/Cool,
and `color("neutral.black")` for small text inside any 500 fill. Exact tokens
such as `color("blue.100")` are available for other documented roles.

## Style file

```python
with plt.style.context(kv.style_path()):
    fig, ax = plt.subplots()
    # ax.plot(...) cycles through six 600-tone colors, markers and line styles
```

The style sets white backgrounds, Ink text and axes, and the six line colors
with their markers and line styles. It leaves fonts and figure dimensions to
the application. The Matplotlib property cycle repeats at the seventh series;
check counts as above when a repeated assignment would be misleading. [2]

Scatter plots and bars may need explicitly assigned markers, patterns or direct
labels. Color alone does not guarantee six-way discrimination. See
[KIMONO-VIVID.md](../KIMONO-VIVID.md) for all background and contrast rules.

## References

1. Matplotlib, [Customizing with style sheets and rcParams](https://matplotlib.org/stable/users/explain/customizing.html).
2. Matplotlib, [Styling with cycler](https://matplotlib.org/stable/users/explain/artists/color_cycle.html).
