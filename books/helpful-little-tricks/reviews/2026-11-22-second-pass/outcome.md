# Outcome of the second-pass review

Written: 2026-11-22, when all four stages were done. The [review](review.md) holds the findings and the plan. The [prompt](prompt.md) holds the owner's request and answers. This file says what was done with them.

## What changed, stage by stage

### Stage 1: the concept, and the book as a whole

Nothing in the book. The [review and plan](review.md) and its [data](data.md) were written. The owner answered three questions and one follow-up, and approved the plan with a different opening from the one proposed.

### Stage 2: the top level

| Change | Record |
|---|---|
| "Righty tighty" is lesson 1 and "My left hand makes an L" is lesson 2. The nine everyday habits follow as lessons 3 to 11, with no two of one subject side by side. Lessons 12 to 30 kept their places. | [ADR 0022](../../../../docs/adrs/0022-a-famous-saying-opens-helpful-little-tricks.md) |
| The numbers in the notes on the last page follow the new order | [matter/notes.yaml](../../matter/notes.yaml) |
| Page 3 gained a paragraph that sends the adult to the notes on the last page before teaching the safety tricks | [matter/grown-ups.yaml](../../matter/grown-ups.yaml) |
| A book can set a lower size limit for words on pictures, and the build warns about each label under it. This book sets 14 pt. | [ADR 0023](../../../../docs/adrs/0023-a-lower-size-limit-for-words-on-pictures.md) |

The whole book was then read again from the contact sheet, with the changed spreads at full preview size. It is better as a whole: the first spread is the cover's picture and the first saying on the back cover, and the opening no longer reads as a book about hygiene.

### Stage 3: the parts

| Page | Change | Why |
|---|---|---|
| Never Eat Soggy Waffles | N, E, S, W on the compass ring went from 13 pt to 16 pt | The trick is those four letters |
| Knuckles are the long months | The twelve months went from 12 and 13 pt to 16 pt | The trick is those twelve names |
| A friend to the end, right page | "my friend" on the card went from 12 pt to 14 pt | It was under the new limit |
| Never Eat Soggy Waffles, right page | "Your turn" is now "Point and say it: North, East, South, West." | "Find the compass on the treasure map" did not have the child use the trick |
| Dessert, right page | "Your turn" is now "How many S's are in “dessert”?" | "What is your favorite dessert?" did not have the child use the trick |
| The alligator | The lesson number was lifted to sit beside the top of the pile | In its usual corner it hid one of the ten apples that "10 > 2" counts |

The other 28 "Your turn" lines were read and left. The other twelve pages with words on them were at or above the limit and were left.

To lift a lesson number, a page can now set `number_bottom`. The build checks that a moved number stays inside the safety margin.

### Stage 4: the small details

| Detail | Fix |
|---|---|
| The apples on the alligator page | Counted at full size: ten in the pile and two beside the tail. See stage 3 for the number badge. |
| Letter spacing | `kerning_scan.py` over 305 strings: no pair loses half or more of a letter |
| The lesson table in the book's `README.md` showed the order of the first review | Rewritten in the present order |
| `AGENTS.md`, the book's `README.md`, and `progress.md` said the build fails two checks for the owner's text | Corrected: the owner set the author and the copyright line, and every check passes |
| The ebook | The alligator page was opened from the built EPUB in a browser. The moved number shows as in print. |
| Links | `check_links.py` reports none broken |
| Alt text | No picture changed, so none was rewritten |

## What was not changed, and why

| Left alone | Why |
|---|---|
| Everything the first review kept | No new reason to reopen it |
| Lessons 12 to 30 | The rule of ADR 0021 works there |
| Page 2 | The owner chose to leave it for now. It prints "2027" and "Set in Fredoka." |
| The "Your turn" line of "A friend to the end": "Who is your friend to the end?" | It does not practise the spelling. It is the warmest line in the book, and the headline beside it shows "end" in red. |
| The lesson number on the other 29 left-hand pages | It sits on artwork on many of them and hides nothing a child must count or read |
| The steps of the order are not printed | The chart has no room for headings, and page 3 says the tricks grow harder |
| No picture was redrawn | Every fault found could be fixed with type |

## What is still open

| Item | Whose |
|---|---|
| Page 2: a full copyright notice, a rights line, and a line about the AI-made pictures | The owner |
| A read of every spread, and of the notes for grown-ups in particular | The owner |
| A read-aloud with a child, and a printed proof. Whether 16 pt months and compass letters read well on paper can only be judged there. | The owner |
| Everything still listed in the first review's [outcome](../2026-11-22-top-down/outcome.md#what-is-still-open): ISBNs, prices, the EPUB in the stores' previewers, the declarations, uploading | The owner |

## Money

| | Requests | Cost |
|---|---|---|
| Image requests for this review | 0 | US$0.00 |

The ledger stands at US$12.46 of the US$60.00 budget. The OpenRouter account had US$1.63 of credit left.

## Checks

`python3 -m factory.build helpful-little-tricks` on 2026-11-22: 853 passed, 0 warnings, 0 failed.

Not checked by anyone: the printers' previewers, the stores, the EPUB in Apple Books and Kindle Previewer, paper, and a reader. Only agents have read the changed pages.
