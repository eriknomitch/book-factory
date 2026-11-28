# Erik Mooves In

A picture book for children of three to five. It tells one story: a boy of about four is adopted by an Indian-American family, and over his first few days their house becomes his home. The family has a cow, and she lives indoors.

"Erik Mooves In" is a working title.

## Status (2026-11-24)

All 32 pages and the covers are built, from a manuscript and a character sheet the owner approved. Every picture is at print resolution with live type over it, and the build passes every check. An agent has reviewed every picture and nobody else has. The current state, the next steps, and what is waiting on the owner are in [progress.md](progress.md).

![All spreads](previews/contact-sheet.jpg)

| To read | What it is |
|---|---|
| [manuscript.md](manuscript.md) | The whole text, the page plan, and what each picture was asked to show |
| [characters.md](characters.md) | Erik, Mummy, Pappa, Hiral, Moomis, and the house, in words, and the painted sheets |

To build: `python3 -m factory.build erik-mooves-in` from the repository root. See [Producing a book](../../docs/producing-a-book.md).

## The brief

Given by the owner on 2026-11-24.

- The family: Erik, about four, quiet and watchful at the start. Mummy and Pappa, his new parents, who are Gujarati. Hiral, his sister, about seven, who wants to show him everything at once. Moomis, the family's cow, who lives in the house as a dog would. Nobody in the family finds this strange.
- Before: one gentle line and no more. No foster home, social worker, or birth family is shown or explained. A parent reading aloud can add their own child's history.
- The story: twelve beats, from Erik at the door with a small bag to Erik putting his own shoes in the line by the door and saying "our cow".
- Culture: food, everyday customs, and three or four Gujarati words. No festival. The home is ordinary and warm, and is not explained to the reader. Moomis is funny because she is a cow indoors, and she is always treated with affection.
- Tone and text: third person, past tense, 10 to 30 words a spread. The feelings are shown through what Erik sees, smells, and tastes. Nobody tells him how to feel. The word "adopted" can appear once, plainly.
- Format: the outputs and the square trim of [Helpful Little Tricks](../helpful-little-tricks/README.md). About 32 pages. Full-page illustrations with the text set as live type.

## How it differs from the first book

Helpful Little Tricks is thirty lessons that can be read in any order. This book is one story. Its unit is the story spread: two facing pages with a few lines of text each ([ADR 0024](../../docs/adrs/0024-a-story-spread-as-a-second-unit-of-content.md)). Its trim, typeface, colours, and printers are the first book's ([ADR 0025](../../docs/adrs/0025-erik-mooves-in-in-the-format-of-helpful-little-tricks.md)).

## Contents of this folder

| Path | Contents |
|---|---|
| [book.yaml](book.yaml) | Title, the owner's text, trim, type, colours, layout, printers, art settings, page order |
| [manuscript.md](manuscript.md) | The reading copy of the story, for the owner's approval |
| [characters.md](characters.md) | The character sheet in words |
| [progress.md](progress.md) | The working log |
| [open-decisions.md](open-decisions.md) | Decisions still pending |
| `story/<slug>/` | One folder per spread: `spread.yaml` with the text, alt text, and prompt of its two pages, and their two masters |
| `matter/` | The title page, page 2, page 32, and the picture on the front cover |
| `art/` | The style text, the composition rule, the reference sheets and their prompts, the spend ledger, and the blank paper of text-only pages |
| [fonts/](fonts/README.md) | Fredoka and its license |
| [research/](research/2026-11-24-gujarati-words-and-customs.md) | What was checked about the words, the customs, and the cow |
| `previews/` | Small images of every spread, rebuilt by each build |
| [readings/](readings/README.md) | Mock read-throughs of the book by a persona, made by an agent with the `read-aloud` skill. Predictions, not readings by a person. |
