# Data for the will-it-sell review

Gathered: 2026-11-29. This file holds what the [review and plan](review.md) rests on: what was run, what was read, what was measured, and what was searched. It records facts and makes no decisions. The request it answers is in [prompt.md](prompt.md).

Three of its four parts are predictions made by agents: the cover test, the picture audit, and the mock reading. No shopper, reader, or child took part in any of them.

## The session

| | |
|---|---|
| Commit reviewed | 1fd100a |
| Build | `python3 -m factory.build helpful-little-tricks`, about 50 seconds |
| Checks at the start | 853 passed, no warnings, none failed |
| Checks at the end | 899 passed, no warnings, none failed. 27 are new cover checks and 19 are listing checks. |
| Pages | 66, unchanged |
| Files built | Interior and cover PDFs for the Lulu hardcover and the KDP paperback, an EPUB, the ebook cover, and the listing with six pictures |
| Image spend in the ledger | US$13.39 at the start, US$13.96 at the end, of a budget of US$60 |
| Image account | US$2.40 of credit at the start, US$1.83 at the end |
| Image requests made for the review | 12: eight drafts at US$0.01 and four 4K renders at about US$0.12, US$0.58 in all |

The session was cut off once by a usage limit, for about four hours. The mock reading and the three audits were resumed from where they had stopped.

## What was read

- The `progress.md`, `README.md`, and `book.yaml` of all four books, their contact sheets, and their covers.
- Both reviews of 2026-11-22 of this book, with their outcomes.
- Every page of this book as text, with `page_text.py`.
- The four covers at 160 px on white, as in a shop's search results.
- No comparable book was opened, and no store was looked at.

## The cover test

### Method

Each shopper was a fresh agent that was given a brief, one person to play, and a folder of images, and nothing else. It did three things, and wrote each answer before opening the next file:

1. Looked at one cover alone at 160 px on white, and said what kind of book it is, who it is for, and whether it would tap.
2. Looked at all the designs in a row at 160 px, numbered, and ranked them.
3. Looked at the same designs at 700 px, and ranked them again as something to buy.

The order of the designs was shuffled for each shopper with a seeded draw, and the designs carried numbers, not names. Nobody was told which design was the present cover, who made the book, or what anyone hoped.

The designs were prototypes made with a scratch script from the book's own masters and typeface. They are shown in [round 1](cover-test-round-1.jpg) and [round 2](cover-test-round-2.jpg).

| Design | What it is |
|---|---|
| A | The cover as built under ADR 0018: paper, five small pictures, no words on them |
| B | All blue, the pictures in paper-coloured discs, no words |
| C | A with the sayings set beside the pictures and a speech bubble. Set by eye: four of its captions touched their pictures. |
| D | B with the sayings under the discs and a speech bubble |
| E | D on yellow |
| G | A blue band behind the title, paper below, four named sayings, a speech bubble, an age badge |
| H | All blue with discs, and the same words as G |
| J | All paper, and the same words as G |

### Round 1: eight shoppers, designs A to E

Ranks run from most to least likely.

| Shopper | Saw alone | Tapped it alone? | Rank in the row, small | Rank to buy, large |
|---|---|---|---|---|
| A grandmother of 67, for a grandson of five | A | Yes, just about | B E D A C | D E B A C |
| A father of 34, daughter of four, searching "kindergarten readiness" | A | No | B D E A C | D E B A C |
| A kindergarten teacher of 41 | D | No | A B E D C | D E A B C |
| An uncle of 29, for a niece of six | D | Probably not | E B D C A | E D C B A |
| A home-schooling mother of 38 | B | No | A C B E D | C A E D B |
| A mother of 31, son of five who cannot tie his shoes | C | No | E B D A C | C A E D B |
| A grandfather of 72, for twins of seven | E | Yes, narrowly | D E B C A | D E B C A |
| A children's librarian of 45, for a nephew of four | E | No | A B C D E | A D B E C |

| | A | B | C | D | E |
|---|---|---|---|---|---|
| First in the row, small | 3 | 2 | 0 | 1 | 2 |
| Points in the row, small (4 for first, 0 for last) | 15 | 24 | 7 | 15 | 19 |
| First to buy, large | 1 | 0 | 2 | 4 | 1 |
| Last to buy, large | 2 | 2 | 4 | 0 | 0 |
| Points to buy, large | 14 | 10 | 11 | 24 | 21 |

### Round 2: six shoppers, designs A, G, H, J

| Shopper | Saw alone | Tapped it alone? | Rank in the row, small | Rank to buy, large |
|---|---|---|---|---|
| A grandmother of 70, for a granddaughter of six | A | Yes, only just | G A J H | G J H A |
| A mother of 36, son of five, searching "books for kindergarteners" | G | Yes, cautiously | H G J A | G H J A |
| A first-grade teacher of 29 | G | Yes | H G A J | G H J A |
| An aunt of 33, for a nephew of four | H | Yes, just about | G H A J | G H J A |
| A father of 44, an art teacher, daughter of five | J | No | A J G H | A J G H |
| A father of 41, a plumber, daughter of seven and son of five | G | Yes | H G A J | G H J A |

| | A | G | H | J |
|---|---|---|---|---|
| First in the row, small | 1 | 2 | 3 | 0 |
| First or second in the row, small | 2 | 5 | 4 | 1 |
| First to buy, large | 1 | 5 | 0 | 0 |
| Last to buy, large | 4 | 0 | 1 | 1 |

In round 1, two of the eight would tap the one cover they saw alone. In round 2, five of the six would, among them all three who saw G. The one who would not saw J.

### What the shoppers said

| Finding | Count | In their words |
|---|---|---|
| Could not say what "tricks" meant on a cover with no words on its pictures | 14 of 14 | "Could be magic tricks, party tricks or good-behaviour tips." "A boy with his hand in the biscuit jar under the word 'Tricks' could be a book of pranks." |
| The eye went first to a field of colour | 14 of 14 | "The yellow is the loudest thing in the row." |
| The speech bubble explained the book | At least 9 of the 14 said so unasked | "The moment I get it." "Explains the whole idea in a second." |
| Words that touched pictures (design C) were called careless | 8 of 8 | "If the cover is careless, I assume the inside is too." "Nobody checked the cover." |
| Yellow was called cheap | 7 of 8 | "Like a supermarket activity book." |
| All blue with discs was called a workbook or an app | 5 of 6 in round 2 | "The home screen of a phonics app." |
| The pictures looked machine-made, or the shopper asked who drew them | 7 of 14 | "The smooth, same-everywhere look I have started to distrust." "One name and no illustrator credit is a warning sign." |
| Wanted an age, in round 1, where no cover gave one | 7 of 8 | "Nothing on any cover gives one." |
| Doubted "Ages 4 to 8" for their own child, in round 2 | 6 of 6 | "Feels optimistic at the bottom end." "A wide span." |
| Wanted to see inside pages | 14 of 14 | |
| Wanted the size, the page count, the binding, or the price | 14 of 14 | |
| Asked who the author is or who made the pictures | 9 of 14 | |
| Asked what the thirty tricks are | 5 of 14 | |
| Asked whether the sayings are American | 4 of 14 | "I learned the rainbow a different way." |
| Would buy a story instead | 4 of 14 | "A list of sayings ... I cannot quite picture reading at bedtime." |
| Said reviews would decide it | 6 of 14 | "None of this matters if it has six reviews." |
| Buying for a girl, and noted the only child on the front is a boy | 3 of 14 | |
| Called "Tricks That Stick for Life!" a sales line or a large promise | 5 of 14 | |

The mock reading agrees on the old cover: its child "took 'tricks' for magic", and its parent "could not tell from the cover whether it is a story or a list".

## The picture audit

Three fresh agents were given a brief and a list of masters: 61 in all, with the chart and the cover. Each read every master whole, cut close-ups at full size of every hand, foot, face, and counted thing, and checked the picture against the page's words and its facing page. Severity 3 is a fault a reviewer would post, 2 is found on a close look, and 1 is pedantic.

Of 61 masters, 36 were found clean. The faults of severity 3 and 2:

| Page | What is wrong | Severity | Sure? | What was done |
|---|---|---|---|---|
| Hold your cuffs, left (p. 10) | The jacket has three sleeves. The fist holds nothing, and the arm is not going into a sleeve. | 3 | Sure | Painted again as two steps |
| Bottom button, right (p. 27) | Under "My buttons all line up straight!", four buttons are in the row and the fifth is off to the side on the neck band | 3 | Sure | Painted again with a round neck and five in a row |
| Loop, swoop, and pull, left (p. 38) | The laces are not crossed first, as the caption says, and a loop runs back to its own eyelet | 3 and 2 | Fairly | Left. Looked at: it reads as loop, swoop, pull. |
| Thunder, right (p. 29) | The child kneels at the window, watching lightning, under "I stay safe" | 2 | Fairly | Painted again. [Fact check](../../research/2026-11-29-thunder-indoors.md). |
| Short shadow, left (p. 30) | The shadow falls toward the sun | 2 | Fairly | Painted again |
| Cough into your elbow, left (p. 12) | The nose is above the sleeve, and drops fly out on both sides | 2 | Sure | Left |
| Smell the flower, right (p. 15) | The hands in the lap are one shape. The cupcake and the flower differ from the facing page's. | 2 | Fairly, sure | Left. The cupcake was known. |
| Two minutes, right (p. 17) | The teeth are one white mass | 2 | Fairly | Left |
| Left hand, right (p. 7), and both road pages (p. 20, 21) | A hanging hand with three fingers and a thumb, four times | 2 | Fairly | Left. Each is about half an inch high. |
| Road, right (p. 21) | The held hands are one shape | 2 | Fairly | Left |
| Bottom button, left (p. 26) | The band with the buttons lies over the band with the holes | 2 | Fairly | Left |
| Angry elephants, right (p. 41) | The octopus in the open book has seven arms. The book's pictures are upside down to the reader. Six things, where five are meant. | 2 | Sure, fairly | Left. The sixth was known. |
| Stop, drop, and roll, left (p. 36) | The middle figure has one shoe | 2 | Fairly | Left |
| Clock, both pages (p. 46, 47) | The "short" hand is about four fifths as long as the long one | 2 | Sure | Left |
| Knuckle months, left (p. 56) | The fists read as paws | 2 | Fairly | Left |
| Knuckle months, right (p. 57) | A paler box on the shirt behind the candles | 2 | Fairly | Left |
| Lesson numbers on pages 50 and 56 | The badge sits on the compass ring and on a sleeve | 2 | Sure | Left |
| Back cover | A small picture cut off the tops of two children's heads | 2 | Sure | The crop was moved |

About fourteen faults of severity 1 were also listed. They are in the three agents' reports, which are not filed.

No master was found with a hand of six fingers, a fused limb, or a face that was off.

## The mock reading

One reading, by a fresh agent, as a parent reading to a child of six. It is filed whole in [readings/2026-11-29-parent-child-6](../../readings/2026-11-29-parent-child-6/report.md). It read the book of commit 1fd100a, with the old cover.

| | |
|---|---|
| Time | 18:20 with talk, over two sittings. The first ended after 24 of 30 tricks. |
| Events | 110: 60 good moments and 50 predicted problems |
| Problems by severity | 2 of severity 4, 1 of 3, 19 of 2, 28 of 1 |
| Weakest stop | Pages 30 and 31, the short shadow |
| Strongest stop | Pages 40 and 41, the angry elephants |
| Proposals | 12. Eight were carried out. |

## Measurements

| What | How | Result |
|---|---|---|
| The cover at the size of a search result | The ebook cover scaled to 160 px and set on white, beside the other three books' covers | Looked at. The title read on every design. No caption read on any. |
| Room for type on the new front | The build's checks: each caption's box, measured with the font file, against the pictures | 4 captions, none on a picture, each at least 0.5 in inside the trim |
| The listing | The build's 19 checks | The description is 1,669 characters with its tags, of 4,000 |

## Searches

Fifteen web searches were made, all without the book's title or the owner's name. Fourteen are recorded in [selling a picture book](../../../../docs/research/2026-11-29-selling-a-picture-book.md), where each fact is marked as seen in a summary only. The fifteenth, on thunderstorms and windows, led to one page that was opened: it is in the [fact check](../../research/2026-11-29-thunder-indoors.md).

## Options thought of and not taken

| Option | Reason |
|---|---|
| A fifth book made for the market | [ADR 0039](../../../../docs/adrs/0039-helpful-little-tricks-is-the-book-to-sell-first.md) |
| A new title or catchphrase | Both read at every size. They are the owner's, and the store wants the cover to match the title. |
| A longer subtitle for the store, full of search words | The store wants the subtitle to match the cover. One seller says such titles are now marked down. |
| The friend, a girl, on the front | It would take a new painting of the two children. She is on the back. |
| "One trick a day" on the front | A fifth piece of type on the paper. It is on the back and in the listing. |
| Painting the loop, swoop, and pull page again | A lace that is right at every crossing is the hardest thing in the book for an image model, and the page reads correctly at arm's length |
| Painting every picture with a fault of severity 2 | Thirteen pictures at about US$0.15 to US$0.30 is more than the credit. The owner's look comes first. |

## Not verified

- Everything in the cover test. The shoppers are agents. Each had seen `AGENTS.md`, which told them the book exists, that it is made of lessons, that its pictures are made with image models, and that its cover has cookies in a jar. Several said this made them quicker to see "memory tricks" at a glance, and firmer about machine-made pictures, than a real shopper would be. Eight of the fourteen listed their parent folder by mistake and saw file names. None opened the key.
- The fourteen are the same model. Agreement among them is weaker evidence than agreement among fourteen people.
- The designs were ranked against each other, not against other books. A cover that wins among its own variants may still lose the row.
- The built cover differs from design G: a larger badge and captions, a smaller compass, the author line 0.1 in lower. It was not tested again.
- The audit's faults marked "fairly". Four pictures were opened and looked at by the reviewing agent before they were painted again: the cuffs, the thunder, the shadow, and the button pages. The others were not.
- The four new pictures were looked at by the agent that made them and by nobody else. A hanging hand on the new shadow page shows three fingers and a thumb, like the four the audit listed.
- The counts in "What the shoppers said" were taken by reading fourteen reports twice. The reports are not filed, so they cannot be recounted.
- Whether any of this sells a book.
