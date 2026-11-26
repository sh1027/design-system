# CSS

Loading `wa-academic.css` defines 56 color variables such as `--wa-blue-500` and semantic reference variables. It does not automatically style the body or headings.

```css
.figure {
  background: var(--wa-plot-background);
  color: var(--wa-text);
}
.primary-series { stroke: var(--wa-accent-1); }
.comparison-series { stroke: var(--wa-accent-2); }
.callout {
  background: var(--wa-blue-100);
  color: var(--wa-text);
}
```

The ordered chromatic colors are `--wa-series-01` through `--wa-series-08`. The Extended colors alone are `--wa-extended-01` through `--wa-extended-06`. The six defined neutrals are `--wa-neutral-white` and the five levels from `--wa-neutral-100` through `--wa-neutral-900`. Near-neutrals are `--wa-near-neutral-warm` and `--wa-near-neutral-cool`.

Even on a dark page, a white plot panel allows the white-background contrast results to be used. This file does not generate a dark-background palette automatically. Convey information through labels, line styles, and markers as well as color.
