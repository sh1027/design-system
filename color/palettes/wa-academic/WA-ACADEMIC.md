# wa-academic 1.0.0

Release: 2026-11-26. Color encoding: **8-bit sRGB**.
A role-based color palette for academic figures, presentations, and reports.

## Authority and structure

- [wa-academic.json](wa-academic.json) is the canonical source of exact color values, groups, order, presets, roles, and platform mappings. This document is the shared usage contract.
- The JSON contains **56 tokens**: 6 neutrals, 2 near-neutrals, and 8 chromatic families × 6 tones. `tokens` is a flat dictionary: access `palette["tokens"]["blue.500"]["hex"]`, not nested `tokens.blue.500`.
- Each token has `hex` and equivalent 8-bit `rgb`. `groups.neutrals` and `groups.near_neutrals` are arrays; `groups.accent_1` and `groups.accent_2` are objects; `groups.extended` is an ordered array with `order` fields.
- `family_order`, `tone_levels`, `roles`, `series`, and `platform_themes` provide explicit mappings. Preserve array order; do not alphabetically sort the families or Extended colors.
- Preserve the canonical HEX values. Do not regenerate them from color names, approximate LCH coordinates, or theme tints. If an adapter or this document differs from the JSON, resolve exact values from the JSON and flag the mismatch.
- Explicit user instructions, a supplied project brand/template, and established scientific encodings take precedence. Apply ordinary palette use without repeated confirmation.

## Neutrals and near-neutrals

| Token | HEX | Intended role |
|---|---|---|
| `neutral.white` | `#FFFFFF` | Figure and slide background |
| `neutral.100` | `#EEEEEE` | Panel fill; decorative grid |
| `neutral.300` | `#CBCBCB` | Decorative divider |
| `neutral.500` | `#909090` | Secondary marks on white; not small text |
| `neutral.700` | `#666666` | Secondary text on the three light backgrounds |
| `neutral.900` | `#2C2C2C` | Ink: body text, axes, outlines, control group |
| `near_neutral.warm` | `#F4F1E9` | Warm page or callout background |
| `near_neutral.cool` | `#E6ECEE` | Cool page or callout background |

Use white inside data plots. Warm and Cool are optional surrounding surfaces, callouts, or slide backgrounds; a white plot panel can sit on either. Decorative low-contrast dividers or grids must not carry essential information.

## Accents and ordered Extended colors

| Series position | Group | Family | Base token | HEX | Contrast on white |
|---|---|---|---|---|---|
| 1 | Accent 1 | Blue | `blue.500` | `#0C528C` | 8.073:1 |
| 2 | Accent 2 | Red | `red.500` | `#C34156` | 4.987:1 |
| 3 | Extended 1 | Gold | `gold.500` | `#A49106` | 3.167:1 |
| 4 | Extended 2 | Teal | `teal.500` | `#008C8C` | 4.094:1 |
| 5 | Extended 3 | Violet | `violet.500` | `#8582CC` | 3.464:1 |
| 6 | Extended 4 | Green | `green.500` | `#327745` | 5.440:1 |
| 7 | Extended 5 | Orange | `orange.500` | `#BE7125` | 3.765:1 |
| 8 | Extended 6 | Magenta | `magenta.500` | `#984F92` | 5.428:1 |

The fixed eight-family order is **Blue → Red → Gold → Teal → Violet → Green → Orange → Magenta**. Accent 1 and Accent 2 are emphasis roles; they do not automatically mean positive/negative, control/treatment, or good/bad. Assign meaning explicitly and keep it stable across related figures and slides.

`series.default` uses all eight in that order. It is a stable assignment convention, not a guarantee that all eight colors can be distinguished. The separate presets `series.recommended_three` (Blue, Red, Gold) and `series.recommended_four_with_control` (Blue, Red, Gold, Ink) are preferred when they fit the data. The fourth color in the four-series preset is Ink, not Teal; the eight-color default itself is unchanged.

## Six tones per family

The tone number is a design label, not a numeric data value, opacity, percentage, or equal perceptual interval. Colors at the same level across families do not have identical luminance or contrast. These categorical colors and six discrete tones are not a perceptually uniform sequential color map.

| Family | 50 | 100 | 300 | 500 | 700 | 900 |
|---|---|---|---|---|---|---|
| Blue | `#EFF6FD` | `#CDE0F5` | `#769DC6` | `#0C528C` | `#003A69` | `#032543` |
| Red | `#FEF2F2` | `#FDD1D3` | `#E89097` | `#C34156` | `#932A3C` | `#601C27` |
| Gold | `#F7F5EC` | `#E4DFC1` | `#C7BB79` | `#A49106` | `#796B00` | `#504601` |
| Teal | `#EEF7F7` | `#C8E5E4` | `#7DBCBB` | `#008C8C` | `#006767` | `#004344` |
| Violet | `#F4F4FC` | `#DBDBF4` | `#B2B2E4` | `#8582CC` | `#615E9A` | `#403E65` |
| Green | `#F0F7F1` | `#D0E4D3` | `#86B18E` | `#327745` | `#1E572F` | `#14381E` |
| Orange | `#FCF3ED` | `#F2D9C5` | `#DDA87D` | `#BE7125` | `#8F500E` | `#5E350D` |
| Magenta | `#FAF2F9` | `#EED5EB` | `#C896C3` | `#984F92` | `#71376D` | `#492347` |

| Level | Default use |
|---|---|
| 50 | Subtle background |
| 100 | Pale fill or highlighted area |
| 300 | Medium fill; check meaningful boundaries |
| 500 | Base marks, lines, and categorical fills on white |
| 700 | Small colored text on white |
| 900 | Small colored text on Warm or Cool |

For a continuous heatmap or signed diverging quantity, select and evaluate a purpose-built scale for that task; do not interpolate this eight-color order as a rainbow or silently redefine the palette.

## Accessibility contract

The exact values and model results are recorded in [accessibility.json](accessibility.json). These are checks of specified combinations, not certification of a whole figure or universal color discrimination.

1. Use Ink (`neutral.900`) for body text and axes; use `neutral.700` for secondary text on white, Warm, or Cool.
2. All eight 500 bases exceed **3:1 against white**. This checks the white background only; neighboring colored marks, fine lines, transparency, and nonwhite backgrounds need separate assessment. Meaningful graphical boundaries should meet the applicable 3:1 adjacent-color criterion. [S2]
3. All 700 tones exceed **4.5:1 on white**. Prefer them for small colored text. For small colored text on Warm or Cool, use 900, Ink, or Secondary text. [S1]
4. **Gold 700 on Cool = 4.493637787235007:1**, below 4.5:1. Do not round this into a pass; use Gold 900 or the neutral text colors. Gold 500 on Warm/Cool and Violet 500 on Cool also fall below 3:1, supporting the white plot-background default. [S1, S2; local audit]
5. Use 50/100/300 for fills with readable text. When a pale boundary conveys information, add an outline that contrasts sufficiently with its actual neighbors.
6. Encode categories and status with direct labels, distinct markers, line styles, or patterns as well as color. Text and a legend containing only colored swatches may be insufficient for an ambiguous plot. [S3]
7. Prefer three chromatic categories, or those three plus Ink for a control, where appropriate. Retain noncolor cues even with these presets. For dense comparisons, consider separate panels instead of adding more colors.
8. Review the final output at its intended size, including a grayscale view and the relevant CVD simulations. Preserve the scientific meaning when recoloring existing work.

| Potential confusion in the supplied audit | Pair |
|---|---|
| Protan simulation | Blue / Magenta |
| Deutan simulation | Gold / Orange |
| Tritan simulation | Blue / Green |
| Grayscale; nearly equal luminance | Green / Magenta |

The audit uses Machado et al. severity-1.0 CVD matrices on linear sRGB with gamut clipping, luminance-preserving grayscale, and `100 × Euclidean Oklab distance`. That distance is neither CIEDE2000 nor a validated pass/fail threshold. The model supports design review; individual vision and viewing conditions vary. [S4, S5]

## Output and adapters

Keep sRGB as the master. If a publisher or printer requests CMYK, convert a delivery copy using its specified ICC output profile and rendering intent, then inspect the proof. A single profile-independent CMYK table is not part of this palette. [S6]

| Asset | Purpose |
|---|---|
| `swatches.svg`, `wa-academic-guide.pdf` | Visual reference and guide |
| `office/wa-academic.xml`, `office/README.md` | Office theme colors and installation instructions |
| `google-slides/wa-academic.gs`, `google-slides/README.md` | Google Slides theme script and instructions |
| `web/wa-academic.css` | CSS variables |
| `python/wa_academic.py`, `python/wa-academic.mplstyle`, `python/README.md` | Python/Matplotlib adapters and usage |
| `gimp/wa-academic.gpl` | Palette swatches |
| `ai/AGENTS.snippet.md`, `ai/CLAUDE.snippet.md`, `ai/README-ai.md` | Project instruction snippets and setup |

The supplied Office/Slides mappings place Blue, Red, Gold, Teal, Violet, Green in the six accent slots. Use explicit values for Orange and Magenta. Automatically generated theme tints are not the canonical 50/100/300/700/900 tones; use the exact token values for these tones.

## AI use and maintenance

Extract the full package to `design/wa-academic/`. Append the relevant snippet to the project's existing `AGENTS.md` or `CLAUDE.md`, preserving existing instructions; see `ai/README-ai.md`. Before academic visual work, read this document and the JSON. In a chat without repository access, supply both files and request `wa-academic 1.0.0` explicitly. File delivery alone does not register the palette globally across services.

Keep category assignments consistent and resolve values from the JSON when practical. Before delivery, compare used values and intended backgrounds with the source. A deliberate color revision needs a new version plus synchronized adapters, swatches, documentation, and accessibility results; do not silently change the v1.0.0 colors.

## References and their scope

- **Local specification and calculation:** `wa-academic.json` and `accessibility.json` provide the palette values, role decisions, contrast ratios, and simulated comparisons in this release.
- **S1 — [W3C: Contrast (Minimum)](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html):** normal-text 4.5:1 reference and the rule against rounding borderline ratios into a pass.
- **S2 — [W3C: Non-text Contrast](https://www.w3.org/WAI/WCAG22/Understanding/non-text-contrast.html):** 3:1 against adjacent colors for meaningful graphical information; fine-line rendering considerations.
- **S3 — [W3C: Use of Color](https://www.w3.org/WAI/WCAG22/Understanding/use-of-color.html):** accompanying color with another visible information channel.
- **S4 — [Machado, Oliveira & Fernandes (2009)](https://doi.org/10.1109/TVCG.2009.113):** model underlying the CVD simulations; implementation details are recorded in the local audit.
- **S5 — [Ottosson: Oklab](https://bottosson.github.io/posts/oklab/):** color-space definition used for the reported distances; the local audit defines their scaling.
- **S6 — [International Color Consortium: Profile](https://www.color.org/profile/):** device profiles and transformations supporting output-dependent color conversion.
