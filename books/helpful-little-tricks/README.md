# Helpful Little Tricks

A picture book for children. It teaches practical everyday skills using simple tricks or mnemonics and warm, easy-to-understand illustrations.

## Status (2026-11-22)

All 30 lessons, the front matter, the closing page, and the covers are built: 64 pages, with new text-free artwork at print resolution and live type. The build fails two checks, because the author name and the copyright line are the owner's to supply. The current state, the next steps, and what is waiting on the owner are in [progress.md](progress.md).

![All spreads](previews/contact-sheet.jpg)

To build: `python3 -m factory.build helpful-little-tricks` from the repository root. See [Producing a book](../../docs/producing-a-book.md).

## Lessons

Each lesson is one spread: a "trick" page on the left (the saying and a picture of it) and a "benefit" page on the right (the child using the trick). The cover catchphrase is "30 Tricks That Stick for Life!".

The owner chose lessons 1 to 4, 11, 13, 27, and 30. The rest were chosen under [ADR 0011](../../docs/adrs/0011-thirty-lessons-and-64-pages-for-helpful-little-tricks.md). Each was checked before it was drawn: see the [fact check](research/2026-11-22-lesson-tricks.md).

| # | Lesson | Teaches |
|---|---|---|
| 1 | [Righty tighty, lefty loosey](lessons/righty-tighty/lesson.yaml) | Which way to turn a lid to open or close it |
| 2 | [My left hand makes an L](lessons/left-hand-l/lesson.yaml) | Telling left from right |
| 3 | [Loop, swoop, and pull](lessons/loop-swoop-pull/lesson.yaml) | Tying shoelaces |
| 4 | [Hold your cuffs](lessons/hold-your-cuffs/lesson.yaml) | Putting on a jacket without the sleeves bunching up |
| 5 | [The tag goes in the back](lessons/tag-in-back/lesson.yaml) | Putting clothes on the right way round |
| 6 | [Start with the bottom button](lessons/bottom-button/lesson.yaml) | Buttoning up so the buttons and holes line up |
| 7 | [Cough into your elbow](lessons/elbow-cough/lesson.yaml) | Keeping coughs and sneezes off your hands |
| 8 | [Scrub for twenty seconds](lessons/scrub-twenty/lesson.yaml) | Washing hands for long enough |
| 9 | [Two minutes, two times a day](lessons/two-by-two/lesson.yaml) | Brushing teeth for long enough, often enough |
| 10 | [Short hand, hour](lessons/clock-hands/lesson.yaml) | Which clock hand shows the hour and which the minutes |
| 11 | [Knuckles are the long months](lessons/knuckle-months/lesson.yaml) | How many days each month has |
| 12 | [The alligator eats the bigger number](lessons/alligator-mouth/lesson.yaml) | Which way the greater-than and less-than signs point |
| 13 | [Very Angry Elephants In Orange Underpants](lessons/angry-elephants/lesson.yaml) | The five vowels in order |
| 14 | [Big Elephants Can Always Understand Small Elephants](lessons/big-elephants/lesson.yaml) | Spelling the word because |
| 15 | [A friend to the end](lessons/friend-to-the-end/lesson.yaml) | Spelling the word friend |
| 16 | [Dessert has two S's](lessons/dessert-seconds/lesson.yaml) | Spelling dessert and desert |
| 17 | [Fork and left have four letters](lessons/fork-left/lesson.yaml) | Where the fork, knife and spoon go |
| 18 | [I cut, you choose](lessons/cut-and-choose/lesson.yaml) | Sharing something fairly between two people |
| 19 | [Smell the flower, blow out the candle](lessons/smell-the-flower/lesson.yaml) | Calming down with slow breaths |
| 20 | [Stop, look, listen, think](lessons/stop-look-listen/lesson.yaml) | What to do before crossing a road |
| 21 | [Lost? Hug a tree](lessons/hug-a-tree/lesson.yaml) | What to do if you are lost outdoors |
| 22 | [Short shadow? Seek shade](lessons/short-shadow/lesson.yaml) | Knowing when the sun is strongest |
| 23 | [When thunder roars, go indoors](lessons/thunder-indoors/lesson.yaml) | What to do when a thunderstorm is near |
| 24 | [Stop, drop, and roll](lessons/stop-drop-roll/lesson.yaml) | What to do if your clothes catch fire |
| 25 | [Never Eat Soggy Waffles](lessons/soggy-waffles/lesson.yaml) | The four compass directions in order |
| 26 | [Port and left have four letters](lessons/port-left/lesson.yaml) | Which side of a boat is port |
| 27 | [ROY G. BIV](lessons/roy-g-biv/lesson.yaml) | The colours of the rainbow in order |
| 28 | [D has one hump, B has two](lessons/camel-humps/lesson.yaml) | Telling a dromedary from a Bactrian camel |
| 29 | [Stalactites and stalagmites](lessons/stalactites/lesson.yaml) | Which cave formation hangs down and which grows up |
| 30 | [My Very Educated Mother Just Served Us Nachos](lessons/planets/lesson.yaml) | The order of the planets from the Sun |

## Contents of this folder

| Path | Contents |
|---|---|
| [progress.md](progress.md) | Working log: done, next, decisions, spend, waiting on the owner |
| [reviews/](reviews/README.md) | Dated reviews of the whole book. The [top-down review of 2026-11-22](reviews/2026-11-22-top-down/review.md) judges it from the buyer's, the reader's, and the child's side and ends with a plan, which waits for the owner's approval. Its folder also holds the owner's [prompt](reviews/2026-11-22-top-down/prompt.md) and the [data](reviews/2026-11-22-top-down/data.md) behind it. |
| [book.yaml](book.yaml) | Title, the owner's text, trim, type, colors, layout, printers, art settings, cover, and page order |
| [lessons/](lessons/) | One folder per lesson: its text, art prompts, and master artwork |
| [matter/](matter/) | Front and back matter pages: the title page, "This book belongs to", a note for grown-ups, and the closing page |
| [art/](art/) | Style text, composition rule, reference images, blank paper, and the image spend ledger |
| [fonts/](fonts/README.md) | Fredoka and its license |
| [previews/](previews/) | Small images of every spread and of the covers, rewritten by each build |
| [images/](images/) | The owner's original artwork: four illustrations and a front cover. Used as style references, not printed. |
| [cover.md](cover.md) | The cover as built, and the earlier proposal |
| [open-decisions.md](open-decisions.md) | Decisions still pending for this book |
| [research/](research/) | Dated research notes specific to this book: the [asset audit](research/2026-11-21-asset-audit.md) of the original artwork and the [fact check of the lesson tricks](research/2026-11-22-lesson-tricks.md) |

Printer requirements, store requirements, tooling, and the build pipeline are shared across books. They are in [docs/](../../docs/README.md) at the repository root.
