# Progress: Brick Bot Puzzles

The working log for this book. Newest entry first. An agent starting a session reads this file before anything else.

## Where it stands

Last updated: 2026-11-28.

| | |
|---|---|
| Stage | Complete in draft. All 24 pages and the covers are built. An agent has reviewed every picture, and nobody else has. No child has tried a puzzle. |
| Pages | 24: title page, "This book belongs to", how the book works, the two robots, four puzzles of four pages each, a floor for the child's own program, a page for the solver's name, and notes for the adult |
| Puzzles | Four, each proved by [a script](art/blueprints/make.py) to have exactly one right answer: C, D, B, and the magnet |
| Build | Runs. 268 checks pass, with no warnings. Two fail, and that is the correct result: the author name and the copyright line are empty. |
| Files built | Interior PDF and cover PDF for Lulu hardcover and for KDP paperback, a fixed-layout EPUB, and a square ebook cover image |
| Image spend | US$3.67 of an agent's guard of US$8, in 52 requests. The owner set no budget. The style's sample picture cost US$0.06 more, outside the book. The OpenRouter account had US$5.73 of credit left when the book was built. |
| Reference | [The two robots](art/references/cast.jpg) |
| Previews | [previews/](previews/contact-sheet.jpg) |

![All spreads](previews/contact-sheet.jpg)

![Cover for the Lulu hardcover](previews/cover-lulu-hardcover.jpg)

The book is not publishable. Two checks fail, no printer, store, or reader has seen it, and the owner has not looked through it.

## Next

1. The owner looks through the previews and says what to change. A picture costs about US$0.13 to render again, and a draft US$0.01.
2. The owner gives the author name and the copyright line, or says to use those of the first two books. Then the build passes every check.
3. Try the book on a reader. The `read-aloud` skill gives a prediction. A child of about eight solving the four puzzles gives the answer.
4. Review the book from the top down with the `review-book` skill. Each page was reviewed as it was made, and the book as a whole was not.
5. Upload the interior and cover PDFs to each printer's previewer and read what it reports. Order a printed proof.
6. Open the EPUB in Kindle Previewer and Apple Books.
7. Re-check the printer and store figures against the pages linked from the [research notes](../../docs/research/README.md) before submitting.

## Waiting on the owner

| Item | Why it is needed |
|---|---|
| The author name, the copyright line, any further legal text, and a dedication if wanted | Only the owner can give them. `owner` in [book.yaml](book.yaml) is empty, and two checks fail until the first two are set. A line about the AI-made illustrations belongs here ([ADR 0015](../../docs/adrs/0015-declare-ai-generated-artwork.md)). |
| A look at every spread and the cover | The pictures were chosen and reviewed by the agent that made them |
| A child of about eight trying the four puzzles | Whether they are too easy, too hard, or unclear is an agent's guess |
| Every word of the book | All of it was written by an agent: the puzzles, the hints, the answers, the things to try, page 3, page 24, and the back cover |
| The age line on the back cover | It says "Ages 7 to 9". The brief says a target age of 8. |
| Whether the title stays | "Brick Bot Puzzles" is a working title. Whether another book or a product has it was not looked up. |
| A budget, if more pictures are wanted | The guard is US$8 and US$3.67 is spent. The account's credit is the nearer limit. |
| ISBNs, prices, and cover finish | As for the first two books |
| The declarations of AI-generated artwork | Made by the owner when uploading. [ADR 0015](../../docs/adrs/0015-declare-ai-generated-artwork.md) says what to answer. |
| Uploading, the printed proof, and the decision that the book is finished | Only the owner can do these |

Known faults an agent chose to leave. None changes an answer. Each is a reason to render a page again if the owner wants it gone.

| Page | What |
|---|---|
| 6 | Zip's lens faces the reader, and a dashed line runs from Zip down to the plate. The words say Zip looks straight down. |
| 9 | The picture shows four towers, two of them blue. The words say "a few towers". |
| 14 | Cog's box of pieces covers part of the right-hand edge of the landing pad |
| 17 | Cog bends over the four bricks at an odd angle, as if about to tip over |
| 19 and 20 | The blue can was laid out as an oil can and rendered as a watering can. The floor's tiles are a little wider than they are tall. |
| 20 | Cog stands on the start tile and the arrow shows his way. He is not drawn where he stops. |
| 23 | The picture is small, because the page also holds a line for a name |
| Several | Cog's wind-up key shows at his shoulder when he is seen a little from the side. Circuit traces on the two robots differ from page to page. |

## Decisions

Made by an agent under [ADR 0006](../../docs/adrs/0006-agents-decide-under-delegation.md), unless the row says otherwise. The owner can reverse any of them.

| Date | Decision | Record |
|---|---|---|
| 2026-11-28 | A new shared art style, `technical-drawing`. The look is the owner's request: "Make the art style technological and robotic". | [ADR 0034](../../docs/adrs/0034-a-technical-drawing-art-style.md) |
| 2026-11-28 | Four puzzles in 24 pages, each a puzzle spread and an answer spread. The two robots, the typeface, the colours, and the cover. The subject, the number of puzzles and the age are the owner's. | [ADR 0035](../../docs/adrs/0035-brick-bot-puzzles-four-puzzles-in-24-pages.md) |
| 2026-11-28 | A picture that carries a puzzle is laid out by a script, rendered by the quality model, and compared with the data | [ADR 0036](../../docs/adrs/0036-puzzle-pictures-laid-out-by-arithmetic.md) |

Smaller choices, not worth an ADR each.

| Choice | Reason |
|---|---|
| The robots are called Cog and Zip | Short, easy to read at eight, and each says what the robot is like |
| Cog has a wind-up key on his back | Puzzle 2 needs his back to look unlike his front at a glance |
| The right answers are C, D, B, and a thing | No letter is right twice, and A is never right, so a child who guesses the first choice learns nothing |
| Puzzle 1 has four towers, not three | Three made the scene thin. The mirror image and the swapped photo are still wrong at every turn of the book. |
| Photo A of puzzle 1 is a view from the front | It catches the child who draws what they know of the towers, not what is seen from above |
| The pieces of puzzle 3 lie flat with their studs up | It gives a reason a child can see for the rule "turn, but never flip" |
| The floor of puzzle 4 is seen from above, with Cog standing on it like a piece on a board | It shows which way he faces, which a true view from above would not |
| Each wrong thing in puzzle 4 is where a likely slip ends | A slip gives a wrong answer to check, not an empty tile |
| Puzzle 4's answer page shows the way and leaves Cog on the start tile | Cog drawn on the last tile hid the last step of the way |
| The hints name something to do | "Turn the book around" keeps the puzzle. "His right is your left" would give it away. |
| Every headline is one line, and the caption sits at 1.5 in | A puzzle's name is short. With the caption close under it, the two read as one block. |
| The letters A to D of puzzle 3 sit under the pieces | Beside the pieces, B and D stood between two of them |
| The program is five lines of type on an empty screen | No picture carries lettering ([ADR 0003](../../docs/adrs/0003-text-free-master-artwork-with-live-text.md)) |
| The cover uses the title page's picture | One picture fewer to pay for. The first book does the same with a lesson's picture. |
| One character sheet, at 2K and 16:9 | It shows Cog from the front, the back and the side, and Zip from the front and above. The layouts cut their figures from it. |
| The budget is a guard of US$8 | The owner set none, and the account had US$9.45 of credit |

## Log

### 2026-11-28: the book, from the brief to a first build

The owner asked for a book of three or four small puzzles about spatial reasoning, with toy robots built from bricks, for children of eight, and then for a technological, robotic art style.

- **Style.** `styles/technical-drawing` was written and its sample painted ([ADR 0034](../../docs/adrs/0034-a-technical-drawing-art-style.md)). The character sheet of the two robots came back right at the first request.
- **Puzzles.** The four puzzles were written as data in [art/blueprints/make.py](art/blueprints/make.py). The script proves each answer and draws thirteen layouts.
- **Pictures.** 21 masters. Eleven were rendered straight from a layout, two were drafted with a layout as a reference, and eight are scenes drafted from words. 25 drafts and 26 renders were made. Five renders were not used: two changed a puzzle, one turned a plate, one put studs in a hole, and one was made from a stale layout after the script had stopped on a check, which was the agent's mistake and cost US$0.12.
- **What went wrong and how it was caught.** The first render of puzzle 2's photos put the flag of the right answer on the wrong side. The first render of puzzle 1's photos changed the size of two bricks on the right answer. Both were seen when the render was compared with the data. Both layouts were drawn again with large photos, rendered exactly, and promoted with `--shrink 64`. The details are in the [research note](research/2026-11-28-the-four-puzzles.md).
- **The draft model ignores the empty top** in this style. Every scene was promoted with `--shrink`, between 53 and 95 percent.
- **Words.** "Build three towers" on page 9 became "Build a few towers", because the picture shows four.
- **Build.** 268 checks pass. Two fail, for the author name and the copyright line.
- **Not done.** No review of the whole book, no mock reading, no reading by a child.
