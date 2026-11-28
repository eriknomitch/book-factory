# 0035. Brick Bot Puzzles: four puzzles, each a puzzle spread and an answer spread, in 24 pages

- Status: Accepted
- Date: 2026-11-28
- Decided by: the owner, for the subject, the number of puzzles and the age. An agent, under [0006](0006-agents-decide-under-delegation.md), for the rest.

## Context

The owner asked: "Create a new book with small puzzles (3-4 ish) that involve spacial reasoning or alike - base them all on toy lego ish style robots and any interaction with them. Target age range is 8." The style is the owner's as well ([ADR 0034](0034-a-technical-drawing-art-style.md)).

- Both printers need at least 24 pages ([print requirements](../research/2026-11-21-print-requirements.md)).
- A puzzle's answer must not be on the opening that asks it.
- The build knows two units of content: a lesson, which is one spread with a headline, a caption, a number and a line for the child, and a story spread, which carries a few lines of running text ([ADR 0024](0024-a-story-spread-as-a-second-unit-of-content.md)).
- The artwork may show no brand, logo or recognisable toy.
- A child of eight reads the book alone.

## Decision

The book is [Brick Bot Puzzles](../../books/brick-bot-puzzles/README.md): four puzzles with two toy robots built from plain bricks, in 24 pages, with no change to the build code.

**A puzzle is two openings.** The first is a lesson: the left page sets the scene and carries the puzzle's number, the right page asks the question and gives a hint. The second is a story spread: the left page gives the answer and the reason, the right page gives something to try with real bricks or with a friend. `layout.turn_lead` is "Hint:". A hint names something to do, not the answer.

**The four puzzles**, from the easiest to the hardest. What each was checked for is in the book's [research note](../../books/brick-bot-puzzles/research/2026-11-28-the-four-puzzles.md).

| # | Puzzle | What it asks for |
|---|---|---|
| 1 | The view from above: which photo did the flying robot take of four towers? | A view from straight above shows place and outline, and nothing of height |
| 2 | The view from behind: which photo was taken from the other side? | Seen from the other side, left and right change places |
| 3 | The missing piece: which of four pieces fits the hole? | Turning a shape in the mind, and telling a turned shape from a mirrored one |
| 4 | Zip's program: where does the robot stop? | Following left and right from the point of view of someone who faces you |

**The robots.** Cog is big, orange and boxy, with a screen for a face, two claws, and a wind-up key on his back, which is what tells his back from his front in puzzle 2. Zip is small and white, with one lens and a propeller, and sees things from above. Both are built from plain bricks with studs. No stud carries a mark, and neither robot is a figure of any brand.

**The pages.**

| Pages | Contents |
|---|---|
| 1 to 3 | Title page, "This book belongs to", how the book works |
| 4 and 5 | The two robots |
| 6 to 21 | Four puzzles, four pages each |
| 22 | An empty floor for the child's own program |
| 23 | "All four solved!", with a line for a name |
| 24 | Notes for the adult, with the answers to the four things to try |

**The format.**

| Choice | Value | Why |
|---|---|---|
| Trim, printers, ebook | Those of the first two books | [0008](0008-square-8-5-inch-trim-for-helpful-little-tricks.md), [0012](0012-lulu-hardcover-and-kdp-paperback-for-helpful-little-tricks.md), [0013](0013-one-fixed-layout-epub-for-four-stores.md) |
| Typeface | Chakra Petch, semi-bold and regular | A squared, technical face that a child of eight still reads easily. SIL Open Font License, embedding allowed. |
| Colours | Dark navy type `#16365f`, an orange-red accent `#e8452c`, a yellow badge `#ffcc33` | The navy is the outline colour of the drawings. Contrast on the sheet is checked by the build. |
| Headline | 40 pt | Chakra Petch is wider than Fredoka. A six-word question did not fit at 44 pt. |
| Cover | The title page's picture under the title. On the back, four questions and two pictures from inside. | No picture was paid for twice |
| Art budget | A guard of US$8 | The owner set none. The account had US$9.45 of credit. |

## Alternatives considered

| Alternative | Why not |
|---|---|
| A new unit of content, "puzzle", in the build | A lesson and a story spread already carry everything a puzzle needs. Two books is too few to know what a third unit should hold. |
| All answers on one page at the back | The reason is half of each answer, and it needs a picture. A back page would hold four small ones. |
| Three puzzles | Twelve pages of puzzles leave nine to fill, and the fourth puzzle is the one that uses what the second teaches |
| More puzzles, to make a longer book | The owner asked for three or four |
| Fredoka, as in the first two books | Round and soft. It works against a technical look. |
| Gears, counting hidden bricks, or shadows as a puzzle | Gears test mechanics more than space. Hidden bricks and shadows depend on exact drawing in three dimensions, which could not be checked as surely as a flat grid. |
| A child in the pictures | The owner asked for robots. A third character is one more thing to keep the same on every page. |

## Consequences

- The first lesson of this book is not the first content page: the two robots come before it. The build's check that lessons start on a left-hand page still holds.
- The subtitle starts with "4", and the build checks that the book has four lessons.
- A puzzle that is added needs four pages. Three more make the book 36 pages.
- The book has no chart page, and no lesson has a `chart` entry.
- The author, the copyright line and any legal text are the owner's, and are empty.

## Verification

Run on 2026-11-28. `python3 -m factory.build brick-bot-puzzles` builds 24 pages, two cover PDFs, an EPUB and an ebook cover. 268 checks pass and two fail: the author name and the copyright line, which are the owner's. `python3 books/brick-bot-puzzles/art/blueprints/make.py --check` proves that each puzzle has exactly one right answer. No child has tried the book.
