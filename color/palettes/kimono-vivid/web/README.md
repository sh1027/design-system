# CSS

Loading `kimono-vivid.css` defines **51 exact color variables** and semantic
aliases with the `--kv-` prefix. Apply those variables to the elements you want
to style.

```css
.figure {
  background: var(--kv-plot-background);
  color: var(--kv-text);
}
.primary-series { stroke: var(--kv-line-series-01); }
.comparison-series { stroke: var(--kv-line-series-02); }
.callout {
  background: var(--kv-blue-100);
  color: var(--kv-text);
}
.base-color-label {
  background: var(--kv-accent-2);
  color: var(--kv-neutral-black);
}
```

## Variables

| Variables | Meaning |
| --- | --- |
| `--kv-blue-500`, `--kv-yellow-green-600`, etc. | Exact family/tone values |
| `--kv-accent-1`, `--kv-accent-2` | Blue 500 and Red 500 |
| `--kv-extended-01` through `--kv-extended-04` | Yellow green, Gold, Purple, Coral at 500 |
| `--kv-series-01` through `--kv-series-06` | All six colors in base order at 500 |
| `--kv-line-series-01` through `--kv-line-series-06` | The same order at 600 |
| `--kv-neutral-white`, `--kv-neutral-black` | White and Black |
| `--kv-neutral-100`, `--kv-neutral-300`, `--kv-neutral-500`, `--kv-neutral-700`, `--kv-neutral-900` | Five neutral levels |
| `--kv-near-neutral-warm`, `--kv-near-neutral-cool` | Near-neutral backgrounds |
| `--kv-text`, `--kv-axes`, `--kv-plot-background`, etc. | Semantic roles from the JSON |

The six-color order is **Blue, Red, Yellow green, Gold, Purple, Coral**. Token
names use hyphens in CSS where the JSON uses underscores or dots.

Use 500 tones for fills, 600 for lines on white, 700 for small colored text on
white, and 900 for small text on Warm/Cool. Small text on a 500 fill uses Black.
Yellow green and Gold 500 need a contrasting outline or 600 tone for meaningful
boundaries on white.

Keep plotting areas white, including when embedding them in a dark page.
Preserve category assignments and provide labels, markers, line styles or
patterns. The palette does not guarantee that all six colors are distinguishable
for every viewer. See [KIMONO-VIVID.md](../KIMONO-VIVID.md) and
[kimono-vivid.json](../kimono-vivid.json) for the complete contract.
