# Outcome of the will-it-sell review

Written: 2026-11-29, when all four stages were done. The [review](review.md) holds the findings and the plan. The [prompt](prompt.md) holds the owner's request. The [data](data.md) holds the tests. This file says what was done with them.

Nothing here has been seen by a shopper, a reader, a child, a printer, or a store. The tests behind the changes are predictions made by agents.

## What changed, stage by stage

### Stage 1: the concept, and the book as a whole

Nothing in the book. Helpful Little Tricks was chosen as the book to sell first ([ADR 0039](../../../../docs/adrs/0039-helpful-little-tricks-is-the-book-to-sell-first.md)). The market was searched ([selling a picture book](../../../../docs/research/2026-11-29-selling-a-picture-book.md)). The cover was tested on fourteen simulated shoppers in two rounds, every picture was audited at full size, and the book was read aloud once by a persona.

### Stage 2: the top level

| Change | Record |
|---|---|
| A new cover: a blue band behind the title, the book's paper below, the child saying "Righty tighty, lefty loosey!", four pictures named with their sayings, and a badge "Ages 4 to 8". The back has its headline and three sayings on the band. | [ADR 0040](../../../../docs/adrs/0040-a-cover-on-a-band-of-colour.md), which supersedes ADR 0018 |
| The cover build gained a band, captions, a speech bubble, a badge, a lead on the back, and its own type positions for the front, with 27 new checks | The same ADR, and "Covers" in the [runbook](../../../../docs/producing-a-book.md) |
| A store listing, kept with the book and checked by the build: a description, seven keywords, recommended categories and prices, and six pictures for the product page | [ADR 0041](../../../../docs/adrs/0041-a-listing-kit-for-each-book.md), [listing.yaml](../../listing.yaml), [the pictures](../../previews/listing-images.jpg) |
| A plan for putting the book on sale | [launch.md](../../launch.md) |

The whole book was looked at again from the contact sheet after stage 3. The inside is the same book.

### Stage 3: the parts

Four pictures were painted again, in the order of the harm each could do in a review.

| Page | What was wrong | Now |
|---|---|---|
| 10, Hold your cuffs | The jacket had three sleeves, and the fist held nothing. The child of the mock reading took it for a punch. | Two steps, with no figure: a fist holding the end of a striped sleeve, then the same fist coming out of a blue jacket sleeve with the cuff still held |
| 29, I stay safe and dry | The child knelt at a window, watching lightning | The child sits on a rug in the middle of a room with the bear and the lamp. The window is far behind, with rain and no lightning. |
| 30, Short shadow | The shadow was a wavy blue patch on the sun's side. The child of the mock reading called it a puddle. | A dark shape that starts at the shoes, has the hat's outline, and lies on the side away from the sun |
| 27, My buttons all line up straight | Four buttons in the row and one off to the side | A round neck, and five buttons in one line |

Words changed, each from the mock reading:

| Page | Was | Now |
|---|---|---|
| 6 | Hold up both hands. The L is your left! | Hold up both hands, palms away. The L is your left! |
| 35 | Which hand would pick up the fork? | Which side does the fork go on? |
| 28 | The caption broke after "until" | It breaks at the full stop, and reads "Stay in until thunder has been quiet for half an hour." |
| 3 | One trick a day makes a month. | Three or four at a sitting is plenty, and one a day makes a month. |
| 3 | Please read its notes on the safety tricks before you teach them. | Please read its notes on the safety tricks, numbers 9, 13, 14, 15, and 17, before you teach them. |
| 66 | The note for lesson 13 | It gained "Keep away from windows and doors." ([fact check](../../research/2026-11-29-thunder-indoors.md)) |

The other 57 masters were left. Their faults are in the [data](data.md#the-picture-audit).

### Stage 4: the small details

| Detail | Fix |
|---|---|
| The chart's small picture for lesson 4 | Cut from the new picture |
| The chart's small picture for lesson 14 | Cut from the new picture |
| The alt text of pages 10, 29, and 30 | Says what each new picture shows |
| A small picture on the back cover cut off two children's heads | The crop was moved |
| A stray edge of a waffle plate beside the compass on the front | A cover picture can now name a box to paint over with paper |
| Counts in the review, the data, the ADRs, the plan, and the reading's report | Each was set against the fourteen shoppers' reports and the reading's files, and those that were wrong were corrected |
| Links | Checked with `just links` |
| The build | 899 checks pass, with no warnings, and none fail |

## What was left alone, and why

| Left | Why |
|---|---|
| The title and the catchphrase | Both read at the size of a search result. They are the owner's. |
| The inside of the book, apart from the four pictures and six lines above | Two reviews settled it, and no reader has seen it yet |
| Thirteen pictures with a fault of severity 2 | The credit, and the owner's look, which comes first. The clock's hands, the seven-armed octopus, and the hands with three fingers are the next three. |
| The loop, swoop, and pull picture | It reads correctly at arm's length. A lace that is right at every crossing is the hardest thing in the book to paint. |
| The four "Your turn" lines that need a lid, a coat, a shadow, or a lace | A question for the owner. The lines are plain, and the things are in every house. |
| The other three books | [ADR 0039](../../../../docs/adrs/0039-helpful-little-tricks-is-the-book-to-sell-first.md) |

## What is still open, and whose it is

| Open | Whose |
|---|---|
| A look at the new cover, the four new pictures, and the listing | The owner |
| The line that says how the pictures were made, and three sentences about the author. Both slots in `listing.yaml` are empty. | The owner |
| The copyright page | The owner, as before |
| The price and the categories. The listing holds recommendations. | The owner |
| Every store limit in `factory/profiles.yaml`: none was read on the store's own page | Whoever enters the listing |
| A real reading with a child, and a real shopper's eye on the cover | The owner |
| A printed proof, to see how the blue band prints | The owner |
| Whether to pay an illustrator for a hand-painted cover | The owner |

## Spent

| | Requests | Cost |
|---|---|---|
| 1K drafts | 8 | US$0.08 |
| 4K renders | 4 | US$0.50 |
| Total | 12 | US$0.58 |

The ledger stands at US$13.96 of US$60. The account had US$1.83 of credit left.

All four pictures were accepted on their first render. For three of them the better of two drafts was rendered. The shadow's draft failed the text-area measure and was rendered all the same, which the runbook says not to do. The render was made smaller when it was promoted, and then passed.

## Not checked

- No printer's previewer, no store, no reader, no child, and nobody but agents has seen any of it.
- The built cover is not the tested prototype in every detail, and was not tested again.
- The EPUB was checked by EPUBCheck only. The new cover image in it was not opened in a reader.
- How the band's blue prints, and whether the yellow and the paper colour are readable on it in print.
- The new pictures were looked at by the agent that made them.
- Whether any of this sells a book.
