# 0004. WeasyPrint interior PDF per printer profile

- Status: Accepted
- Date: 2026-11-21 (proposed), 2026-11-22 (accepted by the repository owner)
- Depends on: [0002](0002-html-css-source-with-one-folder-per-lesson.md)

## Context

The three printers researched differ in bleed geometry and color rules ([print requirements](../research/2026-11-21-print-requirements.md)):

- KDP and IngramSpark want bleed on three edges. Lulu wants it on four.
- KDP and Lulu accept an RGB PDF. IngramSpark requires CMYK images and PDF/X-1a:2001 or PDF/X-3:2002.

All three require embedded fonts, single pages, and no crop marks in the file.

## Decision

Render the interior with WeasyPrint, producing one PDF per printer profile.

- A printer profile is a small set of values: trim size, which edges get bleed, and safety margins.
- Fonts are embedded in full (`--full-fonts`), which matches KDP's stated preference.
- Images are embedded at their original quality.
- The output for KDP and Lulu is an sRGB PDF with bleed and no marks.
- IngramSpark output is out of scope until that printer is chosen. It needs an added CMYK PDF/X conversion step and its own ADR.

## Alternatives considered

| Alternative | Why not |
|---|---|
| Vivliostyle CLI | Comparable for print and also emits EPUB, but its PDF/X-1a path is deprecated and its EPUB output is not documented as fixed layout. It remains the fallback if WeasyPrint's CSS support falls short. |
| Prince | The only checked tool that documents converted PDF/X-1a output. US$495, and the free version adds a logo to page 1. Reconsider if IngramSpark is chosen. |
| Typst | Supports bleed but does not take HTML/CSS, so it would not share a source with the EPUB |
| Paged.js | Latest tag is from July 2023 and no CMYK or PDF/X support was found |

## Consequences

- KDP and Lulu files come from the same source with a profile switch.
- Choosing IngramSpark later adds a conversion step and a color proofing step.
- Layout is limited to the CSS that WeasyPrint supports. It does not run JavaScript.
- Color is not managed to a press profile. The printed proof is the color check.

## Verification

Partly run on 2026-11-22 with WeasyPrint 70.0 ([build environment note](../research/2026-11-22-build-environment.md)).

1. Run, and now part of every build: the built PDF's page size is checked against the profile, fonts are confirmed embedded (`pdffonts`), and images are confirmed to be at least 300 ppi (`pdfimages -list`). One difference from this record was found: with `--full-fonts`, `pdffonts` still reports the fonts as subsets. They are embedded, which is what all three printers require.
2. Not run: upload to the chosen printer's previewer and confirm it reports no errors.
3. Not run: order a printed proof.
