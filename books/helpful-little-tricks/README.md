# Helpful Little Tricks

A picture book for children. It teaches practical everyday skills using simple tricks or mnemonics and warm, easy-to-understand illustrations.

## Status (2026-11-29)

On 2026-11-29 the book was reviewed for whether it will sell: see the [outcome](reviews/2026-11-29-will-it-sell/outcome.md). It has a new cover, chosen by a blind test on simulated shoppers ([ADR 0040](../../docs/adrs/0040-a-cover-on-a-band-of-colour.md)), a store listing in [listing.yaml](listing.yaml) ([ADR 0041](../../docs/adrs/0041-a-listing-kit-for-each-book.md)), a [plan for putting it on sale](launch.md), four pictures painted again, and a [mock reading](readings/README.md) by a persona. The state below it is of 2026-11-22.

All 30 lessons, the front matter, the ending, and the covers are built: 66 pages, with text-free artwork at print resolution and live type. A top-down review of the book was carried out in four stages on 2026-11-22, on a plan the owner approved: see its [outcome](reviews/2026-11-22-top-down/outcome.md). A second-pass review the same day changed the opening and enlarged the smallest words on the pictures: see its [outcome](reviews/2026-11-22-second-pass/outcome.md). The build passes every check. The current state, the next steps, and what is waiting on the owner are in [progress.md](progress.md).

![All spreads](previews/contact-sheet.jpg)

To build: `python3 -m factory.build helpful-little-tricks` from the repository root. See [Producing a book](../../docs/producing-a-book.md).

## Lessons

Each lesson is one spread ([ADR 0019](../../docs/adrs/0019-numbered-lessons-and-a-line-for-the-child.md)):

- The left page has the lesson's number in a yellow badge, the saying, a caption that says how to do it, and a picture of the trick. Where the trick lives in letters, the build sets them on the picture ([ADR 0017](../../docs/adrs/0017-words-on-pictures-are-set-as-live-type.md)).
- The right page shows the child using the trick, and has a "Your turn" line with something to do or answer.

The cover catchphrase is "30 Tricks That Stick for Life!". The lessons and the page count are in [ADR 0016](../../docs/adrs/0016-thirty-lessons-in-a-new-order-and-66-pages-for-helpful-little-tricks.md). Their order is in [ADR 0021](../../docs/adrs/0021-lessons-ordered-from-easiest-to-most-advanced-for-helpful-little-tricks.md) and [ADR 0022](../../docs/adrs/0022-a-famous-saying-opens-helpful-little-tricks.md). Each trick was checked before it was drawn: see the [fact check](research/2026-11-22-lesson-tricks.md) and the one for [Eat a rainbow](research/2026-11-22-eat-a-rainbow.md).

| # | Lesson | Teaches | Chosen by |
|---|---|---|---|
| 1 | [Righty tighty, lefty loosey](lessons/righty-tighty/lesson.yaml) | Which way to turn a lid to open or close it | The owner |
| 2 | [My left hand makes an L](lessons/left-hand-l/lesson.yaml) | Telling left from right | The owner |
| 3 | [Scrub for twenty seconds](lessons/scrub-twenty/lesson.yaml) | Washing hands for long enough | An agent |
| 4 | [Hold your cuffs](lessons/hold-your-cuffs/lesson.yaml) | Putting on a jacket without the sleeves bunching up | The owner |
| 5 | [Cough into your elbow](lessons/elbow-cough/lesson.yaml) | Keeping coughs and sneezes off your hands | An agent |
| 6 | [Smell the flower, blow out the candle](lessons/smell-the-flower/lesson.yaml) | Calming down with slow breaths | An agent |
| 7 | [Two minutes, two times a day](lessons/two-by-two/lesson.yaml) | Brushing teeth for long enough, often enough | An agent |
| 8 | [The tag goes in the back](lessons/tag-in-back/lesson.yaml) | Putting clothes on the right way round | An agent |
| 9 | [Stop, look, listen, think](lessons/stop-look-listen/lesson.yaml) | What to do before crossing a road | An agent |
| 10 | [Eat a rainbow](lessons/eat-a-rainbow/lesson.yaml) | Eating fruit and vegetables of many colors | An agent |
| 11 | [I cut, you choose](lessons/cut-and-choose/lesson.yaml) | Sharing something fairly between two people | An agent |
| 12 | [Start with the bottom button](lessons/bottom-button/lesson.yaml) | Buttoning up so the buttons and holes line up | An agent |
| 13 | [When thunder roars, go indoors](lessons/thunder-indoors/lesson.yaml) | What to do when a thunderstorm is near | An agent |
| 14 | [Short shadow? Seek shade](lessons/short-shadow/lesson.yaml) | Knowing when the sun is strongest | An agent |
| 15 | [Lost? Hug a tree](lessons/hug-a-tree/lesson.yaml) | What to do if you are lost outdoors | An agent |
| 16 | [Fork and left have four letters](lessons/fork-left/lesson.yaml) | Where the fork, knife and spoon go | An agent |
| 17 | [Stop, drop, and roll](lessons/stop-drop-roll/lesson.yaml) | What to do if your clothes catch fire | An agent |
| 18 | [Loop, swoop, and pull](lessons/loop-swoop-pull/lesson.yaml) | Tying shoelaces | The owner |
| 19 | [Angry Elephants In Orange Underpants](lessons/angry-elephants/lesson.yaml) | The five vowels in order | The owner |
| 20 | [A friend to the end](lessons/friend-to-the-end/lesson.yaml) | Spelling the word friend | An agent |
| 21 | [The alligator eats the bigger number](lessons/alligator-mouth/lesson.yaml) | Which way the greater-than and less-than signs point | An agent |
| 22 | [Short hand, hour](lessons/clock-hands/lesson.yaml) | Which clock hand shows the hour and which the minutes | An agent |
| 23 | [ROY G. BIV](lessons/roy-g-biv/lesson.yaml) | The colours of the rainbow in order | The owner |
| 24 | [Never Eat Soggy Waffles](lessons/soggy-waffles/lesson.yaml) | The four compass directions in order | An agent |
| 25 | [Dessert has two S's](lessons/dessert-seconds/lesson.yaml) | Spelling dessert and desert | An agent |
| 26 | [Big Elephants Can Always Understand Small Elephants](lessons/big-elephants/lesson.yaml) | Spelling the word because | An agent |
| 27 | [Knuckles are the long months](lessons/knuckle-months/lesson.yaml) | How many days each month has | The owner |
| 28 | [D has one hump, B has two](lessons/camel-humps/lesson.yaml) | Telling a dromedary from a Bactrian camel | An agent |
| 29 | [Stalactites and stalagmites](lessons/stalactites/lesson.yaml) | Which cave formation hangs down and which grows up | An agent |
| 30 | [My Very Educated Mother Just Served Us Nachos](lessons/planets/lesson.yaml) | The order of the planets from the Sun | The owner |

After the lessons come a chart of all thirty tricks across two pages, with a star to color for each, and a page of notes for grown-ups, which has its own [fact check](research/2026-11-22-notes-for-grown-ups.md).

## Contents of this folder

| Path | Contents |
|---|---|
| [progress.md](progress.md) | Working log: done, next, decisions, spend, waiting on the owner |
| [reviews/](reviews/README.md) | Dated reviews of the whole book. The [top-down review of 2026-11-22](reviews/2026-11-22-top-down/review.md) judges it from the buyer's, the reader's, and the child's side and ends with a plan, which the owner approved. Its folder also holds the owner's [prompt](reviews/2026-11-22-top-down/prompt.md), the [data](reviews/2026-11-22-top-down/data.md) behind it, and the [outcome](reviews/2026-11-22-top-down/outcome.md). A [second-pass review](reviews/2026-11-22-second-pass/review.md) of the same day was approved and carried out: see its [outcome](reviews/2026-11-22-second-pass/outcome.md). |
| [book.yaml](book.yaml) | Title, the owner's text, trim, type, colors, layout, printers, art settings, cover, and page order |
| [lessons/](lessons/) | One folder per lesson: its text, art prompts, and master artwork |
| [matter/](matter/) | Front and back matter pages: the title page, "This book belongs to", a note for grown-ups, the two chart pages, and the notes for grown-ups |
| [art/](art/) | Style text, composition rule, reference images, blank paper, and the image spend ledger |
| [fonts/](fonts/README.md) | Fredoka and its license |
| [previews/](previews/) | Small images of every spread and of the covers, rewritten by each build |
| [images/](images/) | The owner's original artwork: four illustrations and a front cover. Used as style references, not printed. |
| [cover.md](cover.md) | The cover as built, and the earlier proposal |
| [open-decisions.md](open-decisions.md) | Decisions still pending for this book |
| [research/](research/) | Dated research notes specific to this book: the [asset audit](research/2026-11-21-asset-audit.md) of the original artwork, the [fact check of the lesson tricks](research/2026-11-22-lesson-tricks.md), and the fact checks of [Eat a rainbow](research/2026-11-22-eat-a-rainbow.md) and of the [notes for grown-ups](research/2026-11-22-notes-for-grown-ups.md) |

Printer requirements, store requirements, tooling, and the build pipeline are shared across books. They are in [docs/](../../docs/README.md) at the repository root.
