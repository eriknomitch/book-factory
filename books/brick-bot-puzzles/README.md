# Brick Bot Puzzles

A puzzle book for children of about eight. Two toy robots built from bricks, Cog and Zip, set four puzzles that are solved by picturing space: what a thing looks like from above, from behind, turned round, and from someone else's point of view.

"Brick Bot Puzzles" is a working title.

## Status (2026-11-28)

All 24 pages and the covers are built. Each puzzle is checked by a script to have exactly one right answer, and every picture that carries a puzzle was compared with that script's data. The build passes every check except the two for the owner's text, which is empty. An agent has reviewed every picture and nobody else has, and no child has tried the puzzles. The current state, the next steps, and what is waiting on the owner are in [progress.md](progress.md).

![All spreads](previews/contact-sheet.jpg)

To build: `python3 -m factory.build brick-bot-puzzles` from the repository root. See [Producing a book](../../docs/producing-a-book.md).

To check the puzzles and draw their layouts again: `python3 books/brick-bot-puzzles/art/blueprints/make.py`.

## The brief

Given by the owner on 2026-11-28, in two messages.

> Create a new book with small puzzles (3-4 ish) that involve spacial reasoning or alike - base them all on toy lego ish style robots and any interaction with them. Target age range is 8.

> Make the art style, technological, and robotic

## The four puzzles

| # | Pages | Puzzle | Answer |
|---|---|---|---|
| 1 | 6 to 9 | The view from above. Cog has built four towers. Zip flies up and takes a photo from straight above. Which of four photos is it? | C |
| 2 | 10 to 13 | The view from behind. Cog holds a flag. The reader is in front of him and Zip behind. Which photo did Zip take? | D |
| 3 | 14 to 17 | The missing piece. Zip's landing pad has a hole. Which of four pieces fits, turned but not flipped? | B |
| 4 | 18 to 21 | Zip's program. Cog faces the reader and follows five lines. Where does he stop? | The magnet |

Each puzzle is two openings: the puzzle, then its answer with something to try ([ADR 0035](../../docs/adrs/0035-brick-bot-puzzles-four-puzzles-in-24-pages.md)). What was checked about each is in the [research note](research/2026-11-28-the-four-puzzles.md).

## How it differs from the first two books

- Its pictures are a technical drawing, not a painting: the style [technical-drawing](../../styles/README.md), added for this book at the owner's request ([ADR 0034](../../docs/adrs/0034-a-technical-drawing-art-style.md)).
- A picture that carries a puzzle is laid out by a script and then rendered, so that no square is out of place ([ADR 0036](../../docs/adrs/0036-puzzle-pictures-laid-out-by-arithmetic.md)).
- It mixes the two units of content: a puzzle spread is a lesson, and an answer spread is a story spread.
- Its typeface is Chakra Petch, not Fredoka.

## Contents of this folder

| Path | Contents |
|---|---|
| [book.yaml](book.yaml) | Title, the owner's text, trim, type, colours, layout, printers, art settings, cover, page order |
| [progress.md](progress.md) | The working log |
| [open-decisions.md](open-decisions.md) | Decisions still pending |
| `lessons/<slug>/` | One folder per puzzle: `lesson.yaml` with the words, the letters set on the picture, the alt text and the prompt of its two pages, and their two masters |
| `story/<slug>/` | The opening spread, and one folder per answer: `spread.yaml` and two masters |
| `matter/` | The title page, pages 2 and 3, and pages 22 to 24 |
| [art/blueprints/make.py](art/blueprints/make.py) | The four puzzles as data: it proves each answer and draws the layouts in the same folder |
| `art/` | The palette and the two robots in words, the composition rule, the character sheet and its prompt, the layouts, and the spend ledger |
| [fonts/](fonts/README.md) | Chakra Petch and its license |
| [research/](research/2026-11-28-the-four-puzzles.md) | What was checked about each puzzle and each picture |
| `previews/` | Small images of every spread and of the covers, rebuilt by each build |
