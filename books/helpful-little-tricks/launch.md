# Putting Helpful Little Tricks on sale

Written: 2026-11-29, by an agent. It lists what stands between the built book and its first hundred buyers, in order, and says who does each step and what is ready for it.

It rests on [selling a picture book](../../docs/research/2026-11-29-selling-a-picture-book.md), whose facts were all seen in search summaries only, and on the [will-it-sell review](reviews/2026-11-29-will-it-sell/review.md). The letters and numbers in brackets are that note's facts. Where a step depends on a figure, open the store's page and confirm it first.

Nothing here is a promise. A book reaches the first place in a category when people buy it and say so in reviews. The steps below make that possible. They do not make it happen.

## What is ready

| Thing | Where |
|---|---|
| Interior and cover files for the KDP paperback and the Lulu hardcover, and an EPUB | `build/helpful-little-tricks/`, after `python3 -m factory.build helpful-little-tricks` |
| A cover that was tested on fourteen simulated shoppers | [ADR 0040](../../docs/adrs/0040-a-cover-on-a-band-of-colour.md), [previews](previews/cover-kdp-paperback.jpg) |
| The listing: description, seven keywords, and recommended categories and prices | [listing.yaml](listing.yaml). The build writes it out as `build/helpful-little-tricks/listing/listing.md`. |
| Six pictures for the product page | The same folder. [A sheet of them](previews/listing-images.jpg). |

## The steps

| # | Step | Who | Notes |
|---|---|---|---|
| 1 | Look through every spread and the cover, and say what to change | The owner | Nobody but agents has looked. A picture costs about US$0.17 to paint again. |
| 2 | Read the book to a child, and give it to one parent to read without you there | The owner | The one test nothing here replaces. The [mock reading](readings/README.md) lists what to watch for. |
| 3 | Write the copyright page, the line about the pictures, and three sentences about yourself | The owner | `owner` in [book.yaml](book.yaml), and `ai_line` and `author_bio` in [listing.yaml](listing.yaml). Shoppers in the test asked who the author is and who made the pictures. A plain answer on the page beats a discovery in a review ([D1 to D4](../../docs/research/2026-11-29-selling-a-picture-book.md)). |
| 4 | Order one printed proof | The owner | Look at the blue band for streaks and scuffs, at the small words on the pictures, and at the gutter. |
| 5 | Set up the paperback at KDP: paste the listing, choose categories and price, declare the AI-made pictures | The owner | [ADR 0015](../../docs/adrs/0015-declare-ai-generated-artwork.md) says what to answer. Choose one broad category and two narrow ones (B3), after looking at what sells in each. |
| 6 | Add the product-page pictures (A+ Content) | The owner | Four rows, described in `listing.md`. They answer "what does a page look like", which every shopper in the test asked. |
| 7 | Give 20 to 25 copies to people who will read it to a child | The owner | Parents, a kindergarten teacher, a librarian. Free copies are allowed (A9). Asking for a review in return is not, and reviews from your household or close friends may be removed (A10). Ask them to tell you what the child did. That is worth more than the review. |
| 8 | Wait for about ten honest reviews before spending anything on advertising | The owner | A listing with no reviews turns shoppers away, as six of the fourteen said. B5 and B6 are sellers' claims, not Amazon's. |
| 9 | Change what the readers of step 7 stumbled on, and build again | An agent | A print-on-demand book can be corrected after it is on sale. |
| 10 | Decide on a second book | The owner | Thirty more sayings exist. A series is how a children's book keeps selling, and it is only worth making if the first one is read. |

## What could stop it

| Risk | How large | What reduces it |
|---|---|---|
| The pictures are AI-made, and some buyers refuse such books | Large. 7 of the 14 simulated shoppers said the pictures looked machine-made or asked who drew them, and two called it close to a reason not to buy. They are agents and knew how the book was made, so the true share is unknown. | Say it plainly, in the owner's words, on the copyright page and in the listing. Repaint the pictures with visible faults: the [picture audit](reviews/2026-11-29-will-it-sell/data.md) ranks them. A hand-painted cover by a named illustrator would change this more than anything else here, and it is the owner's decision and cost. |
| It is a book of thirty separate things, not a story | Medium. Four shoppers said they would buy a story instead for a child of four or five. | The listing says how it is read: one trick a day, with a chart. Nothing in the book changes this. |
| "Ages 4 to 8" is wide | Medium. All six shoppers of the second round doubted it fitted their own child. | The listing says which tricks are for which age. The cover shows two tricks for small children and two for bigger ones. |
| Nobody has heard of the author | Certain | Reviews, and the three sentences of step 3 |
| A figure in the listing's limits is wrong | Small | Each is checked when it is pasted: the setup page refuses what does not fit |

## Not researched

- Advertising on Amazon: what it costs and whether it pays for a picture book at this price.
- Selling outside Amazon: bookshops, schools, libraries, and Lulu's own shop.
- Editions for other countries. Shoppers asked whether the sayings are American. ROY G. BIV, "Never Eat Soggy Waffles", and the planets sentence are, and the spelling is American by the owner's choice.
- What a hand-painted cover costs.
