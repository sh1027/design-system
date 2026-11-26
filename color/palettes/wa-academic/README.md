# wa-academic 1.0.0 — Quick start

`wa-academic` is a role-based color palette for academic figures, papers, and presentations.

**[wa-academic.json](wa-academic.json) is the canonical color definition; [WA-ACADEMIC.md](WA-ACADEMIC.md) is the usage specification.** Its 56 tokens comprise six neutrals, two near-neutrals, and eight families with six tones each. HEX values are 8-bit sRGB.

## Palette preview

![wa-academic color palette](swatches.svg)

[PDF guide](wa-academic-guide.pdf) · [Exact color definition](wa-academic.json) · [Full usage specification](WA-ACADEMIC.md)

## Core colors

| Group | Color | Base 500 HEX |
|---|---|---|
| Accent 1 | Blue | `#0C528C` |
| Accent 2 | Red | `#C34156` |
| Extended 1 | Gold | `#A49106` |
| Extended 2 | Teal | `#008C8C` |
| Extended 3 | Violet | `#8582CC` |
| Extended 4 | Green | `#327745` |
| Extended 5 | Orange | `#BE7125` |
| Extended 6 | Magenta | `#984F92` |

The fixed order is **Blue → Red → Gold → Teal → Violet → Green → Orange → Magenta**. Keep the same color for the same category across figures and slides.

Use **Ink `#2C2C2C`** for body text, axes, and control groups, `#666666` for secondary text, and white for the plot background. The near-neutrals **Warm `#F4F1E9`** and **Cool `#E6ECEE`** can be used for page backgrounds or callouts. The canonical definition and visual reference contain all neutral levels and 48 chromatic tones.

## Basic rules

- Use white plot backgrounds and choose tone 500 for colored lines and points.
- Use **700 for small colored text on white** and **900 for small colored text on Warm or Cool**. Use Ink for body text and neutral 700 for secondary text.
- Use 50/100/300 for backgrounds and fills. Add a distinguishable outline when boundaries convey meaning.
- Prefer the **three-color (Blue, Red, Gold)** or **three-color plus Ink** presets. The fourth color in the latter is Ink, not Teal as in the fixed eight-color sequence.
- Use markers, line styles, direct labels, and patterns in addition to color. The eight-color order does not guarantee discrimination of every pair.
- Tone levels 50–900 are design labels, not equal perceptual intervals or numeric data values; do not interpolate them as a continuous heatmap.

## Files and adapters

| Purpose | Files and instructions |
|---|---|
| Visual reference | `swatches.svg` / `wa-academic-guide.pdf` |
| PowerPoint / Office | `office/wa-academic.xml`; setup in [office/README.md](office/README.md) |
| Google Slides | `google-slides/wa-academic.gs`; setup in [google-slides/README.md](google-slides/README.md) |
| Web | `web/wa-academic.css`; see [web/README.md](web/README.md) |
| Python / Matplotlib | `python/wa_academic.py` / `python/wa-academic.mplstyle`; see [python/README.md](python/README.md) |
| GIMP and similar applications | `gimp/wa-academic.gpl` |
| Codex / Claude Code | `ai/AGENTS.snippet.md` / `ai/CLAUDE.snippet.md`; see [ai/README-ai.md](ai/README-ai.md) |
| Custom implementations / other AI tools | `wa-academic.json` and `WA-ACADEMIC.md` |
| Accessibility evaluation | `accessibility.json` |

The Office and Slides themes use Blue, Red, Gold, Teal, Violet, and Green for the six accent slots. Add Orange and Magenta by explicit HEX. Automatically generated theme tints and shades need not match the canonical tones; use exact HEX values when consistency matters.

## Use with AI tools

For global installation in Claude Code and Codex, see the [shared skill installation guide](../../../skills/visual-design/INSTALL.md). For standalone project-local use:

1. Extract the complete palette package to `design/wa-academic/` in the project.
2. Append the relevant snippet to the existing `AGENTS.md` for Codex or `CLAUDE.md` for Claude Code. Do not overwrite existing instructions.
3. Start a new session and ask: "Read `design/wa-academic/WA-ACADEMIC.md` and `wa-academic.json`, and create a figure using wa-academic 1.0.0."
4. In chats without repository access, attach both canonical files to the conversation.

See `ai/README-ai.md` for details, including a shared AGENTS.md setup for Claude Code. Saving files does not automatically register them across services or future chats. Explicit requests, specified templates, and established scientific encodings take precedence.

## Accessibility checks

All eight base 500 colors exceed 3:1 contrast against white, and all eight 700 tones exceed 4.5:1 against white. These results assess specified backgrounds only, not adjacent colors or accessibility of a complete figure. The calculation results are in `accessibility.json`.

**Gold 700 on Cool has a contrast of 4.493637787235007:1, below 4.5:1.** Do not round it into a pass; use Gold 900 or neutral text. Gold 500 on Warm/Cool and Violet 500 on Cool also fall below 3:1, supporting white plot backgrounds.

The closest or potentially confusing pairs include Blue/Magenta in the protan simulation, Gold/Orange in deutan, and Blue/Green in tritan. Green/Magenta have nearly equal grayscale luminance. Add noncolor cues and inspect final-size, projected, and printed output.

## Output and updates

Keep sRGB as the master. If CMYK is required, convert a delivery copy using the specified ICC profile and conversion settings and inspect the proof. No device-independent fixed CMYK values are defined.

For an intentional color revision, update the version and canonical JSON, then keep the adapters, visual references, Python module, documentation, and accessibility evaluation consistent. Preserve the previous version in Git for reproducibility.

From the repository root, regenerate the supported adapters after changing the JSON:

```sh
python3 scripts/generate.py --write
```

Review the other palette assets separately. After intentional changes to any palette files, refresh the checksum manifest and validate:

```sh
python3 scripts/generate.py --refresh-manifest
python3 scripts/validate.py
```

For installed agent skills, follow the update instructions in the [installation guide](../../../skills/visual-design/INSTALL.md).

## References

Values, order, and evaluation are based on the two canonical files and `accessibility.json`.

- [W3C Contrast (Minimum)](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html): the 4.5:1 normal-text reference and the rule against rounding threshold values.
- [W3C Non-text Contrast](https://www.w3.org/WAI/WCAG22/Understanding/non-text-contrast.html) / [Use of Color](https://www.w3.org/WAI/WCAG22/Understanding/use-of-color.html): 3:1 adjacent contrast for meaningful graphics and noncolor cues.
- [Machado et al. (2009)](https://doi.org/10.1109/TVCG.2009.113) / [Oklab](https://bottosson.github.io/posts/oklab/): CVD simulation and distance methods; see `WA-ACADEMIC.md` for interpretation.
- [ICC: Profile](https://www.color.org/profile/): device-profile-based color conversion.
