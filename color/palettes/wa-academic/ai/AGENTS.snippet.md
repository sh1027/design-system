## Academic visuals: wa-academic 1.0.0

For original academic figures, presentations, and web reports, use `wa-academic`
version `1.0.0`. Explicit user instructions
and an explicitly supplied project brand or template take precedence.

Before choosing or changing colors for such work, read both repository-relative
files:

- `design/wa-academic/WA-ACADEMIC.md` — roles and usage rules.
- `design/wa-academic/wa-academic.json` — canonical tokens, exact values, and groups.

Use the canonical neutral and near-neutral groups, Accent 1, Accent 2, and the
ordered Extended group as specified. Preserve category-to-color assignments
across related figures. Keep canonical HEX values unchanged; do not recreate
colors from their names or silently generate a different palette. Follow the documented rules for tone
levels, backgrounds, contrast, and noncolor cues. Preserve an existing scientific
color encoding when changing it would change the meaning.

Resolve values from the JSON where practical and use the supplied platform
adapters. Do not treat this categorical palette as a sequential color scale.
If either reference is unavailable or the requested version differs, identify
the missing or mismatched source before substituting colors. Apply the palette
without routine confirmation when the task and source are clear.
