---
name: visual-design
description: Apply the shared design system when creating or revising reports, dashboards, plots, scientific visualizations, diagrams, research figures, slides, or other academic and technical visual deliverables. Use wa-academic by default; respect explicit user, project, publisher, and scientific color requirements.
---

# Visual design

Use this skill for visual work. Do not load detailed palette resources for unrelated text or code tasks.

## Resolve the design system

1. Locate this skill's directory. In an installed copy, read `references/design-system.json` relative to this SKILL.md. In a source checkout, read `../../design-system.json` instead. Resolve registry paths relative to the directory containing the registry, not the current working directory.
2. Select the explicitly requested palette or the registry's `default_palette`. Read the selected entry's exact JSON (`definition`) and Markdown usage specification (`guidelines`) before choosing colors. For wa-academic, these are `color/palettes/wa-academic/wa-academic.json` and `color/palettes/wa-academic/WA-ACADEMIC.md` relative to the registry.
3. If the source or requested version is unavailable, identify the missing/mismatched reference and ask for it or use an explicitly authorized alternative. Never invent canonical HEX values or silently substitute a different palette.

## Apply

- Honor explicit user requirements, project branding, publisher templates, and established scientific encodings. Otherwise use the selected palette as the default.
- For wa-academic, use the documented neutral/near-neutral surfaces, Accent 1 and Accent 2, and ordered Extended group. Use white plot panels and Ink for body text and axes. Use 500 for categorical graphical marks on white, 700 for small colored text on white, 900 for small colored text on Warm/Cool; check actual contrast.
- Prefer the documented three-color or four-with-control presets when appropriate. Keep semantic/category-to-color assignments consistent across related figures, runs, slides and reports. Never infer success/failure from the accent colors. Encode status using readable labels as well as color.
- Use direct labels, markers, line styles or patterns to convey categories; verify contrast against actual backgrounds, grayscale and relevant color-vision simulations. An eight-color order is not an eight-way discrimination guarantee.
- Do not replace scientifically meaningful continuous, sequential or diverging colormaps (depth, disparity, uncertainty, signed errors, heatmaps, segmentation conventions) with a categorical palette. Use an appropriate scale, units, legend/colorbar and limits. Preserve meaningful encodings and source image colors.
- Use platform adapters when practical, resolving exact paths from the selected definition's parent directory. For wa-academic: `web/wa-academic.css`, `python/wa_academic.py`, `python/wa-academic.mplstyle`, `office/wa-academic.xml`, `google-slides/wa-academic.gs`. Do not use theme-generated tints as canonical tokens. Copy or bundle needed CSS/assets with standalone deliverables so they are usable after transfer.
- No typography/layout/figure-style standards beyond the palette are currently defined. Apply task-appropriate professional defaults; do not present them as fixed design-system rules.

## Delegation and verification

When delegating visual work, include the skill name, selected palette and version (resolved from the JSON), applicable exceptions, and the exact accessible source or skill location. If the worker is remote or sandboxed and cannot access the source, provide the required references explicitly. The worker must verify its own access rather than assume the conductor's installed skill is visible.

Before delivering, check the used HEX values and series order against the source, ensure readable contrast and noncolor cues, and review the rendered output. Mention any intentional departures if relevant. Keep palette maintenance separate from visual artifact work: never change the design-system source merely to satisfy a figure's local needs.
