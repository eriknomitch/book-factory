# 0012. Lulu hardcover and KDP paperback for Helpful Little Tricks

- Status: Accepted
- Date: 2026-11-22
- Decided by: an agent, under [0006](0006-agents-decide-under-delegation.md)

## Context

The printer and binding were open ([open decision 2](../../books/helpful-little-tricks/open-decisions.md)). The book is 8.5 x 8.5 in ([ADR 0008](0008-square-8-5-inch-trim-for-helpful-little-tricks.md)) and has 64 pages ([ADR 0011](0011-thirty-lessons-and-64-pages-for-helpful-little-tricks.md)).

- KDP has no square hardcover, and its hardcover needs 75 pages. Its paperback is the way onto Amazon ([print requirements](../research/2026-11-21-print-requirements.md)).
- Lulu prints a square hardcover from 24 pages and prefers sRGB files.
- IngramSpark needs CMYK PDF/X files with a 240% ink limit, which the build does not make ([ADR 0004](0004-weasyprint-interior-pdf-per-printer-profile.md)). Its content guidelines do not accept "works created solely using generative AI" and ask for attribution in a way that could not be read ([covers, costs, and store rules](../research/2026-11-22-covers-costs-and-store-rules.md)).
- Printing costs and the lowest list prices are in the same note.

## Decision

The book is prepared for two printers: a hardcover casewrap at Lulu and a premium color paperback at KDP. IngramSpark is not used for the first edition.

- The build already makes an interior PDF for each. It now makes a cover PDF for each as well ([ADR 0014](0014-cover-for-helpful-little-tricks.md)).
- The files are prepared for sale in the Lulu Bookstore and on Amazon. Lulu's Global Distribution is left for the owner to choose: it needs an ISBN, a fee, a second cover file on Lulu's own template, and a list price about twice the printing cost.

## Alternatives considered

| Alternative | Why not |
|---|---|
| KDP paperback only | No hardcover, which is the usual form of a picture book for a gift |
| Lulu only | Not on Amazon without Global Distribution, and Amazon takes no hardcover from Lulu |
| IngramSpark hardcover | Needs CMYK PDF/X output, and its rule on generated content is unclear for this book |
| Lulu paperback | It would compete with the KDP paperback and adds a third cover |

## Consequences

- Two interior PDFs and two cover PDFs are checked on every build. Their bleed and cover geometry differ, so neither file can be reused for the other printer.
- Each printed format needs its own ISBN if it is sold beyond the printer's own shop. ISBNs and prices are the owner's.
- Bookshop and library distribution is not covered. Adding it later means CMYK output and a third profile.
- A Lulu hardcover costs about four times as much to print as a KDP paperback.

## Verification

The build checks page size, page count, fonts, and image resolution for both interiors and both covers. Not yet run: neither printer's previewer has seen the files, and nothing has been printed. Uploading is the owner's step.
