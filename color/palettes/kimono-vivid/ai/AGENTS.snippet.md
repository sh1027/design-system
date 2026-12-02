## Academic visuals: kimono-vivid 1.0.0

For original academic figures, presentations and web reports in this project,
use `kimono-vivid` version `1.0.0`. Explicit user instructions and an explicitly
supplied project brand or template take precedence.

Before choosing or changing colors for such work, read both project-relative
files:

- `design/kimono-vivid/KIMONO-VIVID.md` - roles and usage rules.
- `design/kimono-vivid/kimono-vivid.json` - canonical tokens, exact values and groups.

Use the canonical neutral and near-neutral groups, Accent 1, Accent 2 and the
ordered Extended group. Preserve category-to-color assignments across related
figures. Use the stored HEX values and documented tone levels, backgrounds,
contrast and non-color cues. Preserve an existing scientific color encoding
when changing it would change the meaning.

Resolve values from the JSON and use the supplied adapters where practical.
Use 500 for fills, 600 for lines on white, 700 for small colored text on white,
900 for small text on Warm/Cool, and Black for small text on any 500 fill.
Use labels, markers, line styles or patterns alongside color. Treat the six-color
sequence as categorical, not as a continuous data scale.

If either source is unavailable or its version differs, identify the missing
or mismatched source before substituting colors. Apply the palette without
routine confirmation when the task and sources are clear.
