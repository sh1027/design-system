# wa-academic 1.0.0 — Validation record

Original validation date: 2026-11-26.

- Verified the eight base colors and all 48 chromatic tone tokens in the canonical JSON.
- Checked HEX/RGB equivalence for 56 tokens, R=G=B for six neutrals, and absence of duplicates in the eight-family and Extended orders.
- Compared the 56 CSS color values, reference variables, and 56 GIMP entries against the canonical definition.
- Checked the Office XML namespace, order of 12 slots, and all HEX values against the canonical definition.
- Checked Google Slides Apps Script syntax and mocked updates to 12 colors on each of two masters. Checked that missing enums or a missing target presentation stop execution.
- Checked the three Python presets, series styles, and out-of-range behavior. Loaded the style in Matplotlib 3.10.8 and plotted eight series to verify color order.
- Rendered and visually inspected all three PDF pages; checked all 56 HEX values, text placement, and SVG XML syntax.
- Confirmed using unrounded contrast values that all eight 500 colors exceed 3:1 on white, all eight 700 colors exceed 4.5:1 on white, and all eight 900 colors exceed 4.5:1 on Warm and Cool.

The Office and Google Slides files were prepared from official API and format documentation. They have not been applied to the user's live PowerPoint or Google Slides environment. Mock tests are not equivalent to live application testing.

The accessibility methods, all contrast values, CVD comparisons, and their limitations are documented in `accessibility.json` and `WA-ACADEMIC.md`.
