# Open decisions

Decisions that are still pending. When one is made, record it as an ADR in [adrs/](../../docs/adrs/README.md) and remove it from this file.

Last updated: 2026-11-29.

Both entries need the owner. Nothing here is left for an agent to decide under [ADR 0006](../../docs/adrs/0006-agents-decide-under-delegation.md).

| # | Decision | Blocks |
|---|---|---|
| 7 | ISBNs, prices, and cover finish | Publication |
| 9 | Author and legal text | Publication |

Numbers are kept from the first version of this list, so links to a numbered decision keep working. Decided since then:

| # | Decision | Record |
|---|---|---|
| 1 | Artwork source | [ADR 0007](../../docs/adrs/0007-generated-artwork-through-an-image-api.md): all artwork is regenerated |
| 2 | Printer and binding | [ADR 0012](../../docs/adrs/0012-lulu-hardcover-and-kdp-paperback-for-helpful-little-tricks.md): Lulu hardcover and KDP paperback |
| 3 | Trim size | [ADR 0008](../../docs/adrs/0008-square-8-5-inch-trim-for-helpful-little-tricks.md): 8.5 x 8.5 in |
| 4 | Page count and contents | [ADR 0016](../../docs/adrs/0016-thirty-lessons-in-a-new-order-and-66-pages-for-helpful-little-tricks.md): 30 lessons, 66 pages. It replaced [ADR 0011](../../docs/adrs/0011-thirty-lessons-and-64-pages-for-helpful-little-tricks.md). |
| 5 | Ebook stores | [ADR 0013](../../docs/adrs/0013-one-fixed-layout-epub-for-four-stores.md): one EPUB for four stores |
| 6 | Typeface | [ADR 0009](../../docs/adrs/0009-fredoka-typeface-for-helpful-little-tricks.md): Fredoka |
| 7 | Cover, in part | [ADR 0040](../../docs/adrs/0040-a-cover-on-a-band-of-colour.md): the cover design, which replaced [ADR 0018](../../docs/adrs/0018-cover-with-pictures-from-inside-for-helpful-little-tricks.md), which had replaced [ADR 0014](../../docs/adrs/0014-cover-for-helpful-little-tricks.md). ISBNs, prices, and finish remain below. A recommended price is in [listing.yaml](listing.yaml). |
| 8 | Rules for AI-generated content | [ADR 0015](../../docs/adrs/0015-declare-ai-generated-artwork.md): declare it wherever a store asks |

ADRs 0002 to 0005 were accepted on 2026-11-22.

## 7. ISBNs, prices, and cover finish

The cover design is decided and built. These parts are the owner's.

- ISBN: each printed format needs its own if it is sold beyond the printer's own shop. One EPUB sold unchanged in several stores uses one. Kindle needs none.
- Free ISBNs: KDP's can be used only on KDP. Lulu's names Lulu as the imprint.
- Bowker's prices could not be read from its own site.
- Barcode: the covers leave the barcode area clear. KDP adds its own. Lulu needs one only for Global Distribution, which also needs a second cover file on Lulu's template.
- Price: printing one copy costs about US$24.73 at Lulu and US$6.12 at KDP. The lowest list prices follow from that.
- Finish: glossy or matte, chosen when uploading.
- Lulu Global Distribution: whether to use it at all. It roughly doubles the lowest list price of the hardcover.

Figures and sources: [covers, costs, and store rules](../../docs/research/2026-11-22-covers-costs-and-store-rules.md).

## 9. Author and legal text

Only the owner can supply these. They go in `owner` in [book.yaml](book.yaml), and the build fails two checks until the first two are filled in.

- Author name as it should appear on the title page and the front cover.
- Copyright line and year.
- Any further legal text, including a line saying the illustrations were made with an AI image model ([ADR 0015](../../docs/adrs/0015-declare-ai-generated-artwork.md)).
- A dedication, if wanted.
- Whether "30 Tricks That Stick for Life!" is already used by another book or product. This was not checked ([cover.md](cover.md)).
