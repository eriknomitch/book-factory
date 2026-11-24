# 0027. Cover for Erik Mooves In

- Status: Accepted
- Date: 2026-11-24
- Decided by: an agent, under [0006](0006-agents-decide-under-delegation.md)

## Context

[Erik Mooves In](../../books/erik-mooves-in/README.md) had all 32 pages built and no cover. The build makes a cover from the `cover` section of a book's `book.yaml`: the title page's type on the front over one picture, and a headline, paragraphs, a small line, and pictures from inside on the back.

Cover sizes, the barcode area, and the page count a spine needs for text are in [covers, costs, and store rules](../research/2026-11-22-covers-costs-and-store-rules.md).

## Decision

The front shows Erik sitting against Moomis, both looking out of the cover, under the title and the author's name. The back says who is in the book and that it is about being adopted, and shows two pictures from inside.

- Front picture: a new painting, `matter/cover-front.jpg`. Erik leans on Moomis, who lies on the striped hallway rug, and his green shoes stand beside him. It is a full-page master whose picture sits in the lower half, placed as a page is.
- Back headline: "A new house. A very large face."
- Back text: three sentences. Erik is four and has one small bag, a new mother and father, a big sister, and a cow. Moomis lives in the house and nobody finds that strange. It is a story about being adopted and about a house becoming home.
- Back small line: "Ages 3 to 5", from the owner's brief.
- Back pictures: the row of shoes with the four red boots, from page 5, and Moomis looking round the corner, from page 8.
- Spine: empty. 32 pages is below what either printer needs for spine text.

## Alternatives considered

| Alternative | Why not |
|---|---|
| The title page's picture, Moomis alone | The book is about a boy. The cover should show him. |
| A picture from inside, such as the last page | The last page is the ending, and it is a night scene. A cover on cream paper matches the first book. |
| The whole family of five on the front | Five figures under a two-line title leave each one small. The two the title names are enough. |
| No word about adoption on the back | A parent looking for this book looks for that word |

## Consequences

- The cover gives away that Erik and Moomis end as friends. The story's first joke, the large face, is still a surprise inside.
- The back text is an agent's. The owner may want other words, as for the first book.
- The barcode area on the back is clear. A barcode is added by KDP, and by Lulu only for distribution.
- A change in page count changes the spine and the cover size. The build recomputes both.

## Verification

Run on 2026-11-24: the build made a cover PDF for each printer and an ebook cover image, and all 17 cover checks pass: page size, one page, fonts embedded, images at 300 ppi, the front type clear of the picture, type inside the safety margin, no spine text, and the barcode area clear. Both cover previews were looked at. Not run: either printer's previewer.
