# Open decisions

Decisions that are still pending, in the order they block each other. When one is made, record it as an ADR in [adrs/](../../docs/adrs/README.md) and remove it from this file.

Last updated: 2026-11-21.

| # | Decision | Blocks |
|---|---|---|
| 1 | Artwork source | Everything |
| 2 | Printer and binding | Trim size, page count, PDF profile, cover |
| 3 | Trim size | Artwork dimensions, templates |
| 4 | Page count and contents | Cover spine, printing cost |
| 5 | Ebook stores | EPUB image size, store-specific markup |
| 6 | Typeface | Templates |
| 7 | Cover and ISBN | Publication |

Proposed ADRs 0002 to 0005 also await a yes or no.

## 1. Artwork source

Can the illustrations be re-exported or regenerated at about 2625 px or larger, without text, and with spare background on every edge?

- The current files are 1199 x 1312 px with text in the image ([asset audit](research/2026-11-21-asset-audit.md)).
- If no better source exists, the options are redoing the art or choosing a much smaller trim. At 300 DPI the current files cover 4.0 x 4.4 in before bleed.
- Related: [ADR 0003](../../docs/adrs/0003-text-free-master-artwork-with-live-text.md).

## 2. Printer and binding

| Option | For | Against |
|---|---|---|
| KDP paperback | Sold directly on Amazon. 24 page minimum. Accepts a plain PDF. | No square hardcover. Hardcover needs 75 pages. |
| Lulu | Hardcover from 24 pages. Square and landscape sizes. sRGB preferred. | Paperback needs 32 pages. |
| IngramSpark | Bookstore and library distribution. 18 page minimum. Square case laminate hardcover. | Requires CMYK PDF/X files and a 240% ink limit, which adds a conversion step. |

More than one printer can be used. Each needs its own interior PDF and cover. Printing cost and royalties have not been researched. Details: [print requirements](../../docs/research/2026-11-21-print-requirements.md).

## 3. Trim size

- 8.5 x 8.5 in is the one square size offered by all three printers.
- KDP also offers 8.25 x 8.25. IngramSpark also offers 8 x 8. Lulu also offers 7.5 x 7.5.
- Landscape options differ by printer.
- The current art is taller than it is wide (ratio 0.914), so a square trim needs the compositions adjusted.

## 4. Page count and contents

- Decided 2026-11-21: the first edition has 30 lessons. The number is part of the cover catchphrase ([cover.md](cover.md)). At two pages each that is 60 pages.
- Eight of the 30 lessons are listed in [README.md](README.md).
- Minimums: IngramSpark 18, KDP paperback 24, Lulu hardcover 24, Lulu paperback 32. KDP hardcover needs 75.
- To decide: the other 22 lessons, front matter (title page, copyright page, a note to parents), and back matter.
- Page counts are rounded up to an even number by KDP and IngramSpark.

## 5. Ebook stores

Apple Books, Kindle, Google Play Books, an aggregator, or none for the first edition.

- The strictest image limit among the chosen stores sets the ebook image size.
- Kindle and Apple each need a few store-specific additions.
- Details: [ebook requirements](../../docs/research/2026-11-21-ebook-requirements.md).

## 6. Typeface

The current headline lettering is part of the image. Live text needs a font.

- The license must permit embedding in PDF and EPUB.
- KDP's minimum interior font size is 7 pt. Apple's contrast minimum is 4.5:1, or 3:1 for large text.

## 7. Cover and ISBN

- Decided 2026-11-21: the front cover catchphrase is "30 Tricks That Stick for Life!". A front cover layout and an image generator prompt are proposed in [cover.md](cover.md).
- Still to decide: front cover art, back cover art and text, and finish (glossy or matte).
- Each printer needs a one-piece cover PDF sized to its own template. The spine width depends on the final page count and paper.
- At 60 pages plus front and back matter, IngramSpark allows spine text (48 pages and up). KDP (more than 79 pages) and Lulu (more than 80) do not, unless front and back matter add 20 pages or more.
- ISBN: buy one, or use a printer-assigned one where offered. ISBN options were not researched.
- IngramSpark requires a barcode on the cover. KDP adds one if none is supplied.
