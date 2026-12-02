# kimono-vivid 1.0.0 — Validation record

Validation date: 2026-12-02.

- Verified the six base colors, seven neutrals, two near-neutrals and all 42 chromatic tone tokens against the approved definition.
- Checked HEX/RGB equivalence, fixed group/family order, token references and the seven tone levels.
- Independently recalculated the linear-sRGB tone construction, luminance and foreground/background contrast values. Stored Ostwald component fractions were also checked during creation.
- Compared all 51 CSS values and GIMP entries with the canonical definition; checked the six line colors, markers and line styles in the Matplotlib export.
- Checked the Office XML namespace, 12-slot order and color mappings. Checked Google Slides syntax and mocked updates to 12 colors on three masters, with failures before writes for invalid inputs or missing targets.
- Checked the Python adapter's exact token/series access, relocation, lazy loading and lack of automatic Matplotlib styling. Loaded the style in Matplotlib and confirmed context restoration.
- Rendered and visually inspected all three PDF pages; confirmed the 51 HEX labels, simulated swatches and SVG XML. Layout alignment preserves the existing visual assets byte-for-byte.
- Verified package-path parity with wa-academic after substituting palette names, Markdown references, SHA-256 manifest coverage and repository registration.
- Verified adapter checks and the repository installer tests for both palettes. Tested applying the complete addition patch to a clean copy of its GitHub main baseline.

## Contrast results

| Checked combination | Minimum calculated contrast |
|---|---:|
| 600 tones on White | 3.367793583153714:1 |
| 700 tones on White | 5.067509369843781:1 |
| 900 tones on Warm | 8.24990707363444:1 |
| 900 tones on Cool | 7.802950167672259:1 |
| Black text on 500 fills | 4.82436489269106:1 |

Threshold decisions use unrounded values. Yellow green and Gold 500 are below 3:1 on white; use 600 for meaningful lines/boundaries. White and Ink do not reach 4.5:1 on Blue, Red or Purple 500 fills.

## Reproduce the repository checks

Run from the repository root using Python 3.10+:

```sh
python3 scripts/validate.py
python3 scripts/generate.py --check
python3 -m unittest discover -s tests
```

These commands use only the standard library. The generator check covers wa-academic; Kimono Vivid's fixed assets are checked by the validator. After intentional edits to palette assets, refresh their checksum manifest before validation:

```sh
python3 scripts/generate.py --refresh-manifest
python3 scripts/validate.py
```

There is no Kimono Vivid generator in this package. The shared checks independently validate stored tone values, audit luminance/contrast and file consistency. They retain the recorded CVD results rather than recomputing those simulations.

Office and Google Slides assets follow the cited official specifications. They have not been applied to the user's live applications. Mock tests do not establish live application behavior or universal accessibility. See [KIMONO-VIVID.md](KIMONO-VIVID.md) and [accessibility.json](accessibility.json) for methods and limits.
