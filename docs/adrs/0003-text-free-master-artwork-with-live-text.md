# 0003. Text-free master artwork with live text

- Status: Accepted
- Date: 2026-11-21 (proposed), 2026-11-22 (accepted by the repository owner)

## Context

The four existing images are 1199 x 1312 px with the headline painted into the pixels and no spare background ([asset audit](../../books/helpful-little-tricks/research/2026-11-21-asset-audit.md)).

- Printers ask for 300 DPI and trim 0.125 in from the bleed edges ([print requirements](../research/2026-11-21-print-requirements.md)).
- Apple Books rejects books whose images contain embedded text ([ebook requirements](../research/2026-11-21-ebook-requirements.md)).
- Ebook stores cap image size below print size, so the ebook needs downscaled copies.

## Decision

Keep one master image per page that contains no text, and set all text as live type in the page template.

- Masters are at least 2625 x 2625 px for an 8.5 x 8.5 in trim, which covers the largest bleed page of the three printers (8.75 x 8.75 in at 300 DPI). A different trim size changes this figure.
- Masters carry spare background on every edge so that 0.125 in can be trimmed and 0.5 in stays clear of important content.
- Masters are RGB and are never modified by the build. Downscaled and converted copies are build outputs.
- Text uses a typeface whose license permits embedding in PDF and EPUB.

## Alternatives considered

| Alternative | Why not |
|---|---|
| Use the current images as they are | About 139 ppi on an 8.5 in page, no bleed, and Apple rejects text in images |
| Upscale the current images | Fixes pixel count but not the baked-in text, the bleed, or the aspect ratio |
| Keep text in the art and add hidden HTML text for the ebook | Two copies of every line to keep in sync, and the visible text still cannot be corrected or translated |

## Consequences

- All existing artwork must be re-exported or redone. Whether a higher-resolution source exists is the first [open decision](../../books/helpful-little-tricks/open-decisions.md).
- The hand-lettered look of the current headlines is replaced by a font. The typeface choice is an open decision.
- Text can be corrected, restyled, or translated without touching the art.
- The same master serves every printer and every store.

## Verification

Partly run on 2026-11-22. The build checks that each master is square and at least the pixel size set for the book, and fails otherwise. Still to run: a printed proof, to check sharpness and content near the trimmed edges.
