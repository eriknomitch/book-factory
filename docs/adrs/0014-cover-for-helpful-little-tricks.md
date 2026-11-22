# 0014. Cover for Helpful Little Tricks

- Status: Superseded by [0018](0018-cover-with-pictures-from-inside-for-helpful-little-tricks.md)
- Date: 2026-11-22
- Decided by: an agent, under [0006](0006-agents-decide-under-delegation.md)

## Context

The print cover was open ([open decision 7](../../books/helpful-little-tricks/open-decisions.md)). The catchphrase was decided by the owner. A front cover layout was proposed in the book's [cover.md](../../books/helpful-little-tricks/cover.md).

- The owner's own cover image is portrait, has the title painted in, and shows toy bricks in the jar. The print cover is square, and type is live text ([ADR 0003](0003-text-free-master-artwork-with-live-text.md)).
- Each printer wants one PDF holding the back, the spine, and the front. A Lulu casewrap is 19 x 10.25 in for this book. A KDP paperback is 17.4 x 8.75 in. Neither allows spine text at 64 pages. The figures are in [covers, costs, and store rules](../research/2026-11-22-covers-costs-and-store-rules.md).
- KDP places a barcode at the bottom of the back cover, next to the spine, and rejects a cover with anything in that place.

## Decision

The build makes the covers from the book's `cover` settings: a print cover PDF for each printer and a square ebook cover image.

- Front: the title, the catchphrase with its yellow badge, and the author, set exactly as on the title page, over the child holding up the jar lid.
- Back: a headline, two short paragraphs for the adult buying the book, and three small pictures from inside.
- Spine: empty.
- The barcode area at the bottom of the back panel is left clear for both printers.
- The paper and the pictures are put together as one 300 ppi image with the pictures' edges faded into the paper. The type is set on top as live text.
- The ebook cover is the front panel alone.
- The owner's cover image stays in the book's `images/` folder and is not printed.

Panel sizes, spine widths, and safety margins are in `covers` in `factory/profiles.yaml`. What is on the cover is in `cover` in the book's `book.yaml`.

## Alternatives considered

| Alternative | Why not |
|---|---|
| Print the owner's cover image | It is portrait and 2048 px wide, its title is part of the picture, and its jar holds bricks where the book has cookies |
| A portrait ebook cover at Kindle's ideal 1.6 to 1 | It needs a second composition. A square cover meets every store's minimum. |
| A cover designed in a layout application | It would not be rebuilt when the page count or the author's name changes |
| Lesson objects scattered around the child, as cover.md proposed | Each object risks a wrong detail on the most visible page. Pictures already reviewed are used on the back. |

## Consequences

- The spine width follows the page count on every build.
- The back cover text is for buyers. It is short, and the owner may want to rewrite it.
- A cover for Lulu's Global Distribution needs Lulu's own template and a barcode. That is not built.
- The ISBN, the barcode, the price, and the finish (glossy or matte) stay with the owner.

## Verification

The build checks each cover's page size against the computed geometry, that fonts are embedded, that images are at 300 ppi, that type is inside the safety margin, and that nothing sits in the barcode area. Not yet run: Lulu's and KDP's cover previewers.
