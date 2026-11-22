# Helpful Little Tricks

A picture book for children. It teaches practical everyday skills using simple tricks or mnemonics and warm, easy-to-understand illustrations.

## Lessons

Each lesson is one spread: a "trick" page on the left (the saying and a diagram) and a "benefit" page on the right (the child using the trick).

| Lesson | Teaches | State |
|---|---|---|
| "Righty tighty, lefty loosey" | Which way to turn a lid | Built: [lessons/righty-tighty/](lessons/righty-tighty/lesson.yaml) |
| "My left hand makes an L" | Left from right | Built: [lessons/left-hand-l/](lessons/left-hand-l/lesson.yaml) |
| "Loop, Swoop, and Pull" | How to tie shoelaces | Not started |
| Winter jacket sleeve trick | How to put on a jacket without the sleeves getting bunched up | Not started |
| Knuckles for the number of days in a month | How many days each month has | Not started |
| "ROY G. BIV" | The colors of the rainbow | Not started |
| "My Very Educated Mother Just Served Us Nachos" | The order of the planets | Not started |
| "Very Angry Elephants In Orange Underpants" | The vowels in order (A, E, I, O, U) | Not started |

The first edition will have 30 lessons. The cover catchphrase is "30 Tricks That Stick for Life!" ([cover.md](cover.md)). The eight above are the only ones chosen so far.

## Status (2026-11-22)

A pilot is built: the title page and the first two lessons, with new text-free artwork at print resolution and live type. The current state, the next steps, and what is waiting on the owner are in [progress.md](progress.md).

![All spreads](previews/contact-sheet.jpg)

To build: `python3 -m factory.build helpful-little-tricks` from the repository root. See [Producing a book](../../docs/producing-a-book.md).

## Contents of this folder

| Path | Contents |
|---|---|
| [progress.md](progress.md) | Working log: done, next, decisions, spend, waiting on the owner |
| [book.yaml](book.yaml) | Title, trim, type, colors, layout, printers, art settings, and page order |
| [lessons/](lessons/) | One folder per lesson: its text, art prompts, and master artwork |
| [matter/](matter/) | Front and back matter pages. Currently the title page. |
| [art/](art/) | Style text, composition rule, reference images, blank paper, and the image spend ledger |
| [fonts/](fonts/README.md) | Fredoka and its license |
| [previews/](previews/) | Small images of every spread, rewritten by each build |
| [images/](images/) | The owner's original artwork: four illustrations and the front cover. Used as style references, not printed. |
| [cover.md](cover.md) | Front cover: catchphrase, proposed layout, and notes on the existing cover image |
| [open-decisions.md](open-decisions.md) | Decisions still pending for this book |
| [research/](research/2026-11-21-asset-audit.md) | Dated research notes specific to this book. Currently one: the asset audit of the original artwork |

Printer requirements, store requirements, tooling, and the build pipeline are shared across books. They are in [docs/](../../docs/README.md) at the repository root.
