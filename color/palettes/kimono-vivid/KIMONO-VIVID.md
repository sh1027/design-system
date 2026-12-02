# kimono-vivid 1.0.0

Release: 2026-12-02. Color encoding: **8-bit sRGB**.
A kimono-inspired palette combining vivid accents with softer supporting colors.

## Authority and structure

- [kimono-vivid.json](kimono-vivid.json) is the canonical source of exact colors, groups, order, roles and tone construction. This document is the shared usage contract.
- The JSON contains **51 tokens**: 7 neutrals, 2 near-neutrals and 6 chromatic families × 7 tones. Access the flat token dictionary as `palette["tokens"]["blue.500"]["hex"]`.
- Each token has `hex` and equivalent 8-bit `rgb`. Neutral groups are arrays; Accent 1/2 are objects; Extended is an ordered array with explicit `order` fields.
- Preserve `family_order`, `tone_levels`, group order, `series` and existing category meanings. Do not sort colors alphabetically or infer meaning from an accent's name.
- Use stored HEX values rather than recreating colors from names, approximate coordinates or platform-generated tints. Resolve discrepancies against the JSON and flag the mismatch.
- Explicit user instructions, supplied templates and established scientific encodings take precedence. Apply ordinary palette use without repeated confirmation.

## Neutrals and near-neutrals

| Token | HEX | Intended role |
|---|---|---|
| `neutral.white` | `#FFFFFF` | Figure and plot background |
| `neutral.100` | `#EEEEEE` | Panel fill; decorative grid |
| `neutral.300` | `#CBCBCB` | Decorative divider |
| `neutral.500` | `#909090` | Muted marks; not small text |
| `neutral.700` | `#666666` | Secondary text |
| `neutral.900` | `#202020` | Ink: body text, axes and controls |
| `neutral.black` | `#000000` | Small text inside base-color fills |
| `near_neutral.warm` | `#F4F1E9` | Warm surrounding surface |
| `near_neutral.cool` | `#E6ECEE` | Cool surrounding surface |

Use white inside data plots. Warm and Cool can surround white plot panels or support callouts. Low-contrast decorative dividers and fills must not carry essential information by themselves.

## Accents and ordered Extended colors

| Series position | Group | Family | Base token | HEX | Contrast on white |
|---|---|---|---|---|---|
| 1 | Accent 1 | Blue | `blue.500` | `#2F7DC1` | 4.353:1 |
| 2 | Accent 2 | Red | `red.500` | `#E2421F` | 4.173:1 |
| 3 | Extended 1 | Yellow green | `yellow_green.500` | `#96B332` | 2.389:1 |
| 4 | Extended 2 | Gold | `gold.500` | `#F8B400` | 1.823:1 |
| 5 | Extended 3 | Purple | `purple.500` | `#B168A8` | 3.878:1 |
| 6 | Extended 4 | Coral | `coral.500` | `#E86B79` | 3.084:1 |

The fixed order is **Blue → Red → Yellow green → Gold → Purple → Coral**. Accent 1 and Accent 2 are emphasis roles; assign any scientific or status meaning explicitly.

`series.base` uses the six 500 colors for fills and emphasis. `series.lines_on_white` uses the corresponding 600 tones in the same order. Attach `series.markers` and `series.linestyles` consistently to these categories. This is a stable assignment convention, not a six-way discrimination guarantee.

## Seven tones per family

| Family | 50 | 100 | 300 | 500 | 600 | 700 | 900 |
|---|---|---|---|---|---|---|---|
| Blue | `#F4F6FA` | `#DBE2EF` | `#A3B9D9` | `#2F7DC1` | `#205A8D` | `#17466F` | `#0B2B48` |
| Red | `#FCF4F4` | `#F7DCDA` | `#EDA7A2` | `#E2421F` | `#A62E14` | `#83220D` | `#551305` |
| Yellow green | `#F7F9F4` | `#E6ECDB` | `#C3D2A4` | `#96B332` | `#6D8322` | `#556719` | `#36420C` |
| Gold | `#FEF9F3` | `#FDECDA` | `#FAD2A0` | `#F8B400` | `#B68300` | `#916700` | `#5E4200` |
| Purple | `#F9F5F8` | `#EBDFE9` | `#D1B1CC` | `#B168A8` | `#814A7A` | `#663960` | `#41233D` |
| Coral | `#FDF5F6` | `#F8E0E2` | `#F0B2B7` | `#E86B79` | `#AA4D57` | `#873B44` | `#58242A` |

| Level | Construction in linear sRGB | Default use |
|---|---|---|
| 50 | 10% base + 90% white | Subtle background |
| 100 | 30% base + 70% white | Pale fill |
| 300 | 65% base + 35% white | Medium fill |
| 500 | Approved base | Base fill and emphasis |
| 600 | 50% base + 50% black | Lines on white |
| 700 | 30% base + 70% black | Small colored text on white |
| 900 | 12% base + 88% black | Small colored text on Warm/Cool |

Tone numbers are usage labels, not opacity, percentages or equal perceptual intervals. Application-generated tints can differ from these values. Use purpose-built scales for continuous and diverging quantities; preserve source-image colors and established depth, disparity, uncertainty and segmentation encodings.

## Accessibility contract

The exact calculations are in [accessibility.json](accessibility.json). They assess specified color combinations, not a complete figure or universal color discrimination.

1. Use Ink for body text and axes, and neutral 700 for secondary text.
2. All six 600 tones exceed **3:1 against white**. Yellow green and Gold 500 fall below 3:1; use 600 for meaningful lines/boundaries or add an outline that contrasts with its actual neighbors. [S2]
3. All six 700 tones exceed **4.5:1 on white**, and all six 900 tones exceed **4.5:1 on Warm and Cool**. Prefer these levels for small colored text. [S1]
4. Use **Black `#000000` for small text on every 500 fill**, as recorded in `text_on_base_fill`. All six pairs exceed 4.5:1. White and Ink do not meet that threshold on Blue, Red or Purple 500. Check other fill/foreground combinations separately.
5. Pair categories with direct labels, distinct markers, line styles or patterns. A legend containing only color swatches may not resolve an ambiguous plot. Use fewer series or separate panels for dense comparisons. [S3]
6. Review actual backgrounds, opacity, stroke size, projection and print at the intended output size. Compare unrounded contrast values with thresholds.

| Potential confusion in the supplied audit | Pair |
|---|---|
| Protan simulation | Blue / Purple; Yellow green / Gold |
| Deutan simulation | Yellow green / Coral |
| Tritan simulation | Red / Coral |
| Grayscale | Blue / Red |

The audit uses Machado et al. severity-1.0 matrices on linear sRGB with gamut clipping, luminance-preserving grayscale and `100 × Euclidean Oklab distance`. This distance is not CIEDE2000, a visibility multiplier or a validated pass/fail threshold. Simulations support review; individual vision and viewing conditions vary. [S4, S5]

## Design and Ostwald construction

The palette takes inspiration from color relationships in kimono patterns and coordinated accents. Historical kosode descriptions include red, blue, purple, yellow and yellow-green together. Styling examples also combine broad grounds with smaller coordinated accents. These sources provide design context rather than measured HEX values or fixed traditional area ratios. [S7, S8]

For decorative layouts, try a broad White or Warm ground, one main color and a smaller accent. Suggested pairs are Blue/Red, Purple/Yellow green and Blue/Gold. These are aesthetic suggestions, not accessibility presets.

Tones use an RGB implementation of Ostwald's full-color, white and black decomposition. [S6] For linear RGB vector `x`:

```text
w = min(x); k = 1 - max(x); c = max(x) - min(x)
F = (x - w) / c
x = cF + w(1,1,1) + k(0,0,0); c + w + k = 1
```

Each family retains its own full-color direction and component fractions. All families use the shared operations in the tone table. Linear sRGB is this implementation's choice; derived colors are encoded and rounded to 8-bit HEX. The model does not reconstruct historical color chips, ensure equal perceptual spacing or guarantee aesthetic harmony.

## Output and adapters

Keep sRGB as the master. For a required print conversion, use the specified output profile and inspect the proof. No profile-independent fixed CMYK values are defined.

| Asset | Purpose |
|---|---|
| `swatches.svg`, `kimono-vivid-guide.pdf` | Visual reference and guide |
| `office/kimono-vivid.xml`, [office/README.md](office/README.md) | Office color scheme and setup |
| `google-slides/kimono-vivid.gs`, [google-slides/README.md](google-slides/README.md) | Slides theme script and setup |
| `web/kimono-vivid.css`, [web/README.md](web/README.md) | CSS variables |
| `python/kimono_vivid.py`, `python/kimono-vivid.mplstyle`, [python/README.md](python/README.md) | Python/Matplotlib adapters |
| `gimp/kimono-vivid.gpl` | All 51 swatches |
| `ai/AGENTS.snippet.md`, `ai/CLAUDE.snippet.md`, [ai/README-ai.md](ai/README-ai.md) | Project-local AI instructions |

Office and Slides place all six bases in Accent 1-6. Their theme selection does not automatically apply 600/700 line/text rules. Use exact stored tokens when needed; explicit RGB fills and image colors are not recolored by changing theme slots.

## AI use and maintenance

The repository registry exposes this palette as `kimono-vivid` and points to this specification and the JSON. For standalone project use, put the package at `design/kimono-vivid/` and append the relevant AI snippet to existing instructions. Preserve other instructions and existing category meanings. Provide the two canonical files explicitly to remote agents or chats that cannot access the package.

The package is distributed as fixed assets, with no palette-specific build step. Keep the canonical JSON and related exports consistent when making a deliberate revision. The shared repository checks validate stored values and file consistency; see [VALIDATION.md](VALIDATION.md) for their scope.

For an intentional color revision, update the version and synchronize exports, guides and evaluation. Preserve prior releases in Git. Ordinary application of the palette must not modify its source to satisfy a figure's local needs.

## References and scope

- **Local definition and evaluation:** `kimono-vivid.json` and `accessibility.json` provide the exact values, roles, construction records and calculated results.
- **S1 — [W3C: Contrast (Minimum)](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html):** the 4.5:1 normal-text reference and unrounded threshold comparisons.
- **S2 — [W3C: Non-text Contrast](https://www.w3.org/WAI/WCAG22/Understanding/non-text-contrast.html):** adjacent contrast for meaningful graphical information.
- **S3 — [W3C: Use of Color](https://www.w3.org/WAI/WCAG22/Understanding/use-of-color.html):** additional visible cues beyond color.
- **S4 — [Machado, Oliveira & Fernandes (2009)](https://doi.org/10.1109/TVCG.2009.113):** the simulation model.
- **S5 — [Ottosson: Oklab](https://bottosson.github.io/posts/oklab/):** the color-space definition used for relative distance comparisons.
- **S6 — [Koenderink et al. (2015), Appendix B](https://journals.sagepub.com/doi/10.1068/i0701):** Ostwald RGB decomposition.
- **S7 — [Agency for Cultural Affairs: Red-ground kosode with snow-covered tachibana](https://online.bunka.go.jp/heritages/detail/135847):** historical color-family context, not sampled digital colors.
- **S8 — [Chiso: Kimono coordination, 2025-05-08](https://www.chiso.co.jp/honten/news/shop/25050701/):** color coordination context, not a fixed layout rule.
