# Outcome of the top-down review

Written: 2026-11-22, when all four stages were done. The [review](review.md) holds the findings and the plan. The [prompt](prompt.md) holds the owner's request and answers. This file says what was done with them.

## What changed, stage by stage

### Stage 1: the concept, and the book as a whole

Nothing in the book. The [review and plan](review.md) and its [data](data.md) were written. The owner answered four questions and approved the plan.

### Stage 2: the top level

| Change | Record |
|---|---|
| "Eat a rainbow" replaced "Port means left". The angry elephants lost "Very". | [ADR 0016](../../../../docs/adrs/0016-thirty-lessons-in-a-new-order-and-66-pages-for-helpful-little-tricks.md), [fact check](../../research/2026-11-22-eat-a-rainbow.md) |
| A new order in seven groups | ADR 0016 |
| The ending: a chart of all thirty tricks on two pages, with a star to color for each, and a page of notes for grown-ups. 66 pages. | ADR 0016, [fact check of the notes](../../research/2026-11-22-notes-for-grown-ups.md) |
| A number in a badge on each lesson, and a "Your turn" line on each right-hand page | [ADR 0019](../../../../docs/adrs/0019-numbered-lessons-and-a-line-for-the-child.md) |
| Words set on thirteen pictures | [ADR 0017](../../../../docs/adrs/0017-words-on-pictures-are-set-as-live-type.md) |
| A front cover with five small pictures from inside. A back cover that names three sayings and says "Ages 4 to 8". | [ADR 0018](../../../../docs/adrs/0018-cover-with-pictures-from-inside-for-helpful-little-tricks.md) |
| A new note for grown-ups on page 3 | [matter/grown-ups.yaml](../../matter/grown-ups.yaml) |

### Stage 3: the parts

Each lesson was asked three questions: can a parent teach it from the page, does the picture carry the trick, and is the right-hand page worth its space.

| Page | Change | Why |
|---|---|---|
| The alligator | "10 > 2" set above the picture | The page is about a sign and had neither numbers nor the sign. The piles hold ten apples and two. |
| Stalactites | "ceiling" and "ground" set on the rim of the cave, with the c and the g in red | The trick is those two letters |
| A friend to the end, right page | "my friend" set on the card | The card showed a heart and no word |
| Start with the bottom button, right page | Redrawn with five buttons | The left page has five and the right page had four |
| Hold your cuffs | Caption now "Pinch your shirt sleeve as your arm goes in." | "Grip each sleeve end" did not say which sleeve |
| Scrub for twenty seconds, right page | Headline now "Clean hands! Now I can eat!" | "Clean hands are ready to eat!" read as if the hands were eaten |
| A friend to the end | Caption now ends "ends with 'end.'" | Shorter, and it says the word twice |
| Stop, drop, and roll, right page | "Show me how you stop, drop, and roll!" | The first wording had two colons |

The other 23 lessons were left as they were after stage 2.

### Stage 4: the small details

| Detail | Fix |
|---|---|
| In "ROY G. BIV" the typeface pulled the I into the V until it vanished | Kerning is switched off on that page with `kern: false` |
| On the planets page the same fault closed the space in "My Very" and in ", Venus" | Kerning off on that page. Its headline is 42 pt, because without kerning the first line filled the page at 44. |
| The headline check measured lines with kerning even where kerning was off | It now measures what is printed |
| Every pair of letters in the printed text was checked against the typeface's kerning table | No other pair loses a letter or a space |
| "Never Eat Soggy Waffles." had a full stop. The other three sayings made of first letters had none. | Removed |
| "Knife, spoon and right" lacked the comma that "Stop, drop, and roll" has | Added, and in three alt texts |
| British words in alt text: grey, coloured, kerb, zebra crossing, trousers | American words, as the owner chose |
| The alt text for the knuckles described dots that are not in the picture | Rewritten |
| Counts on facing pages | The buttons were fixed in stage 3. Clock times, cake strawberries, brownie halves, rainbow bands, and cutlery were compared and match. |
| Safety advice | Each note for grown-ups was checked against a page that was opened. Two first drafts said more than their sources and were cut back. |
| The ebook | Four pages were opened in a browser from the EPUB: the labels, the turned letters, and the stars show as in print. EPUBCheck reports no errors or warnings. |

## What was not changed, and why

| Left alone | Why |
|---|---|
| The title and the catchphrase | They work. See the review. |
| Seven of the owner's eight lessons, and the pictures of all eight | They are among the strongest pages. Only "Very" went. |
| The art style | Changing it would cost every page |
| Smell the flower: the cupcake on the right page is a muffin with a candle | A redraw would cost US$0.18 for a difference a child will not mind |
| Stop, drop, and roll, right page: a firefighter's thumbs-up, not the trick in use | The trick in use is a child on fire. The firefighter is the right picture. |
| The vowels book on the right-hand elephants page has no letters set on it | Six small pictures in a small book. Letters there would be 8 pt. |
| The names of the health and safety bodies are not printed in the book | The plan said the notes would name them. Naming organisations in a book for sale is the owner's call. They are all in the [fact check](../../research/2026-11-22-notes-for-grown-ups.md). |
| The colophon "Set in Fredoka." on page 2 | Harmless, and the page waits for the owner's lines anyway |
| The back cover headline "Tricky things made easy." | It still fits. The text under it is new. |

## What is still open

| Item | Whose |
|---|---|
| Author name, copyright line, any dedication. The build fails two checks until the first two exist. | The owner |
| A read of every spread, and of the notes for grown-ups in particular, since they give safety advice | The owner |
| The back cover text and the "Your turn" lines, all written by an agent | The owner may want other words |
| Whether to print the names of the bodies whose advice the notes follow | The owner |
| Whether "Tricks That Stick for Life" is in use elsewhere. Not searched. | The owner, or an agent if asked |
| ISBNs, prices, cover finish, store categories, uploading, a printed proof | The owner |
| The EPUB in Apple Books and Kindle Previewer. The chart's stars are inline SVG, which neither has shown yet. | The owner's steps |
| A child and a parent reading it | Nobody has |

## Money

| | Requests | Cost |
|---|---|---|
| "Eat a rainbow", two pages | 4 | US$0.35 |
| The five-button cardigan | 2 | US$0.18 |
| Total for the review | 6 | US$0.53 |

All three pages passed on their first draft. The ledger stands at US$12.46 of the US$60.00 budget. The OpenRouter account had US$1.63 of credit left.

## Checks

`python3 -m factory.build helpful-little-tricks` on 2026-11-22: 794 passed, 0 warnings, 2 failed. Both failures are the owner's text.
