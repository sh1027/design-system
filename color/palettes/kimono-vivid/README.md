# kimono-vivid 1.0.0 — Quick start

`kimono-vivid` is a kimono-inspired palette combining vivid accents with softer supporting colors for research figures, papers and presentations.

**[kimono-vivid.json](kimono-vivid.json) is the canonical color definition; [KIMONO-VIVID.md](KIMONO-VIVID.md) is the usage specification.** Its 51 tokens comprise seven neutrals, two near-neutrals and six families with seven tones each. HEX values are 8-bit sRGB.

## Palette preview

![Kimono Vivid color palette](swatches.svg)

[PDF guide](kimono-vivid-guide.pdf) · [Exact color definition](kimono-vivid.json) · [Full usage specification](KIMONO-VIVID.md)

## Core colors

| Group | Color | Base 500 HEX |
|---|---|---|
| Accent 1 | Blue | `#2F7DC1` |
| Accent 2 | Red | `#E2421F` |
| Extended 1 | Yellow green | `#96B332` |
| Extended 2 | Gold | `#F8B400` |
| Extended 3 | Purple | `#B168A8` |
| Extended 4 | Coral | `#E86B79` |

The fixed order is **Blue → Red → Yellow green → Gold → Purple → Coral**. Keep the same color for the same category across figures and slides.

Use **Ink `#202020`** for body text and axes, `#666666` for secondary text, and white for plot backgrounds. Warm `#F4F1E9` and Cool `#E6ECEE` are optional surrounding surfaces. Use **Black `#000000` for small text inside all six base 500 fills**.

## Basic rules

- Use 500 for base fills and emphasis, and **600 for colored lines on white**. Yellow green and Gold 500 are below 3:1 against white.
- Use **700 for small colored text on white** and **900 on Warm or Cool**. Prefer Ink for body text.
- Use 50/100/300 for backgrounds and fills. Add a contrasting outline when a boundary carries meaning.
- Pair categories with direct labels, markers, line styles or patterns. The six-color order does not guarantee discrimination of every pair.
- Tone levels are design labels. Use an appropriate continuous or diverging scale for numerical data; preserve established scientific color meanings.

## Files and adapters

| Purpose | Files and instructions |
|---|---|
| Visual reference | `swatches.svg` / `kimono-vivid-guide.pdf` |
| PowerPoint / Office | `office/kimono-vivid.xml`; [office/README.md](office/README.md) |
| Google Slides | `google-slides/kimono-vivid.gs`; [google-slides/README.md](google-slides/README.md) |
| Web | `web/kimono-vivid.css`; [web/README.md](web/README.md) |
| Python / Matplotlib | `python/kimono_vivid.py` / `python/kimono-vivid.mplstyle`; [python/README.md](python/README.md) |
| GIMP and compatible applications | `gimp/kimono-vivid.gpl` |
| Codex / Claude Code | `ai/AGENTS.snippet.md` / `ai/CLAUDE.snippet.md`; [ai/README-ai.md](ai/README-ai.md) |
| Custom implementations / other AI tools | `kimono-vivid.json` and `KIMONO-VIVID.md` |
| Evaluation and validation | `accessibility.json`, [VALIDATION.md](VALIDATION.md), `MANIFEST.sha256` |

Office and Slides use all six base colors as their accent slots. Apply the stored 600/700 tones separately for lines/text as appropriate; automatically generated theme tints need not match canonical tokens.

## Use with AI tools

For global installation in Claude Code and Codex, see the [shared skill installation guide](../../../skills/visual-design/INSTALL.md). Select `kimono-vivid` explicitly through the repository registry.

For standalone project-local use, copy the complete package to `design/kimono-vivid/`, then append the relevant snippet to the existing `AGENTS.md` or `CLAUDE.md`. Preserve existing instructions. Ask the agent to read `design/kimono-vivid/KIMONO-VIVID.md` and `kimono-vivid.json` before applying the palette. In a chat without repository access, provide both files. See [ai/README-ai.md](ai/README-ai.md).

## Accessibility checks

All six 600 tones exceed 3:1 against white, all six 700 exceed 4.5:1 against white, and all six 900 exceed 4.5:1 against Warm/Cool. Black on each base 500 fill also exceeds 4.5:1. White and Ink do not reach 4.5:1 on Blue, Red or Purple 500.

These are checks of specific color pairs. Blue/Purple and Yellow green/Gold remain close in the protan simulation; Yellow green/Coral are closest in deutan; Blue/Red approach in grayscale. Use noncolor cues and inspect final-size output. See [KIMONO-VIVID.md](KIMONO-VIVID.md) for methods and limitations.

## Output and updates

Keep sRGB as the source. When print conversion is required, use the requested output profile and inspect the proof. A deliberate color revision needs a new version and consistent exports, guides and evaluation.

This is a fixed palette package. Use the supplied files directly; no palette-specific build step is required. When deliberately revising the palette, update the canonical JSON and related assets together, then review the visual references.

Optional repository checks are documented in [VALIDATION.md](VALIDATION.md). Installed agent copies can be updated with the repository's existing installer.
