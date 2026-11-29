# Three Knocks

*A Last Word Mystery.* A story in five chapters for readers of six to nine. Every chapter stops one word short, and the missing word is the one the reader most wants to know. To find it, the child solves five or six small puzzles. Each puzzle has one letter for an answer, and the letters spell the word.

"Three Knocks" is a working title.

## Status (2026-11-29)

All 36 pages and the covers are built. The build works out the answer of each of the 29 puzzles from its data, and checks that each chapter's letters spell its word. It passes every check except the two for the owner's text, which is empty. An agent has reviewed every picture and nobody else has, and no child has read the book or tried a puzzle. The current state, the next steps, and what is waiting on the owner are in [progress.md](progress.md).

![All spreads](previews/contact-sheet.jpg)

To build: `python3 -m factory.build three-knocks` from the repository root. See [Producing a book](../../docs/producing-a-book.md).

## The brief

Given by the owner on 2026-11-29.

> Create a multi-chapter book where the objective is, for each chapter, so solve a series of small puzzles which all have one-letter answers. At the end up each chapter, the final word of the story is filled in by the solution to the mini-puzzles (e.g., _ _ _ _ _ _ ). Make the last word important to the story arc and give it some ambiguity or "suspense" until the word is solved.
>
> For the story, characters, age range, art style, etc. create a plan and think about what you think is best fit for the idea of the book and the goal of it being a popular or widely liked book.

## The plan

The reasons are in [ADR 0037](../../docs/adrs/0037-three-knocks-a-story-whose-chapters-end-one-word-short.md), and what was looked up is in the [research note](research/2026-11-29-the-idea-and-its-readers.md).

| | Choice | Why |
|---|---|---|
| Reader | Six to nine. Read alone from about seven, read together at six. | The puzzles need the alphabet and short words. Puzzle story books in print start at seven. |
| Story | A girl, her grandfather, a lighthouse in a storm, and a visitor at the door | One place, three characters, a secret, a danger, a goodbye and a return. It can be told in 950 words. |
| The five words | DRAGON, FLAME, TICKLE, MOTHER, FRIEND | Each answers its chapter's question. Together they tell the story again. The first is a stranger and the last is a friend. |
| Suspense | At least three words fit each row of boxes, and the letters arrive out of order | A word spelled in order is guessed halfway |
| Checking | The next chapter's first words are the answer | The child finds out by reading on, not by looking it up |
| Pictures | Gouache: flat, strong colour on off-white paper | Night, storm and lamplight. No picture shows a word before it is solved. |
| Type | Andika, 17 pt, ranged left | Made for people learning to read. No two letters look alike. |
| Size | 36 pages, 8.5 in square, as the other books | Five chapters of six pages, three pages before and three after |

## The five chapters

Do not read this table if you want to solve the book.

| # | Pages | Chapter | The gap | Word | Other words that fit |
|---|---|---|---|---|---|
| 1 | 4 to 9 | Three Knocks | "And there on the step ... sat a" | DRAGON | parrot, lizard, turtle |
| 2 | 10 to 15 | Something Is Wrong | "It has lost its" | FLAME | tooth, voice |
| 3 | 16 to 21 | How to Light a Dragon | "It was the" | TICKLE | sneeze, hiccup |
| 4 | 22 to 27 | Lights Out | "Flicker, it is your" | MOTHER | father, sister |
| 5 | 28 to 33 | Knock, Knock, Knock | "sat her" | FRIEND | dragon |

Each chapter is two story spreads and one spread of puzzles ([ADR 0038](../../docs/adrs/0038-a-spread-of-letter-puzzles-as-a-third-unit-of-content.md)).

## The ten kinds of puzzle

| Kind | What the child does | Used |
|---|---|---|
| A gap | Finds the letter missing from a run of the alphabet | 3 |
| The odd one out | Finds the one letter that is not like the others | 2 |
| No twin | Finds the one letter that is there only once | 2 |
| In every word | Finds the one letter three words share | 3 |
| In and not in | Finds the letter that is in one word and not in another | 4 |
| The lamp code | Counts flashes, or adds two numbers, and reads the number as a letter | 5 |
| Change a letter | Changes one letter of a word to make the thing described | 5 |
| Add a letter | Adds one letter to a word to make the thing described | 1 |
| First letter | Names the thing described and takes its first letter | 1 |
| Sounds like | Finds the letter whose name sounds like a word | 3 |

## How it differs from the first three books

- It is a chapter story with running text, ranged left at 17 pt, not a picture book with a few lines to a page.
- It has a third unit of content, a spread of letter puzzles, set as type with no picture.
- The reader writes in it.
- Its pictures are gouache, and its typeface is Andika.

## Contents of this folder

| Path | Contents |
|---|---|
| [book.yaml](book.yaml) | Title, the owner's text, trim, type, colours, layout, printers, art settings, cover, page order |
| [progress.md](progress.md) | The working log |
| [open-decisions.md](open-decisions.md) | Decisions still pending |
| `story/<slug>/` | Two folders per chapter: `spread.yaml` with the text, the alt text and the prompt of a left and a right page, and their two masters |
| `puzzles/<slug>/` | One folder per chapter: `puzzles.yaml` with the puzzles as data and the word they spell |
| `matter/` | The title page, pages 2 and 3, and pages 34 to 36 |
| `art/` | The palette and the characters in words, the composition rule, the character sheet, and the spend ledger |
| [fonts/](fonts/README.md) | Andika and its license |
| [research/](research/2026-11-29-the-idea-and-its-readers.md) | What was looked up about books of this kind and their readers |
| `previews/` | Small images of every spread and of the covers, rebuilt by each build |
