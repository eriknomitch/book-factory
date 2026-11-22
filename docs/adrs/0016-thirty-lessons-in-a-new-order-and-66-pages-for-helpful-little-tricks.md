# 0016. Thirty lessons in a new order, and 66 pages, for Helpful Little Tricks

- Status: Accepted. Its order of lessons is superseded by [0021](0021-lessons-ordered-from-easiest-to-most-advanced-for-helpful-little-tricks.md).
- Date: 2026-11-22
- Decided by: the owner, who approved an agent's plan. Supersedes [0011](0011-thirty-lessons-and-64-pages-for-helpful-little-tricks.md).

## Context

A top-down [review](../../books/helpful-little-tricks/reviews/2026-11-22-top-down/review.md) of the finished draft found five faults in the book as a whole:

- Nothing counted the thirty tricks or helped a reader find one again.
- Four spelling spreads came in a row, and five safety spreads came in a row and ended on fire.
- The calm breathing trick sat before the frightening pages.
- The book had no ending: its last page repeated the title page's picture.
- One lesson, "Port means left", served neither of the book's two age bands and reused the hook of "Fork and left have four letters".

The facts the review rests on are in its [data file](../../books/helpful-little-tricks/reviews/2026-11-22-top-down/data.md). The owner answered four questions and approved the plan on 2026-11-22 ([answers](../../books/helpful-little-tricks/reviews/2026-11-22-top-down/review.md#the-owners-answers)).

## Decision

The book keeps thirty lessons of two pages each, changes one lesson and one saying, takes a new order, and ends with a chart and a page of notes. It has 66 pages.

| Pages | Contents |
|---|---|
| 1 | Title page |
| 2 | "This book belongs to", and the copyright lines once the owner supplies them |
| 3 | A note for grown-ups |
| 4 to 63 | The 30 lessons, in the order of `pages` in the book's `book.yaml` |
| 64 and 65 | A chart of all thirty tricks: a small picture, the number, the name, and a star to color for each |
| 66 | "A little more for grown-ups": short notes on the tricks that need one |

The lessons:

- "Port means left" is removed. "Eat a rainbow" takes its place. Its [fact check](../../books/helpful-little-tricks/research/2026-11-22-eat-a-rainbow.md) is filed with the book.
- "Very Angry Elephants In Orange Underpants" loses "Very", so that every first letter is a vowel. The lesson and its pictures stay.

The order, in seven groups. The groups are not printed. They are comments in `book.yaml`.

| # | Group | Lessons |
|---|---|---|
| 1 to 6 | My clever hands | Righty tighty. Left hand L. Loop, swoop, pull. Hold your cuffs. Tag in the back. Bottom button. |
| 7 to 9 | Clean and fresh | Two minutes, two times. Cough into your elbow. Scrub for twenty seconds. |
| 10 to 13 | At the table | Fork and left. Eat a rainbow. Dessert has two S's. I cut, you choose. |
| 14 | Friends | A friend to the end |
| 15 to 19 | Letters and numbers | Angry elephants. Big elephants. The alligator. Short hand, long hand. Knuckle months. |
| 20 to 25 | Safe and calm | Stop, look, listen, think. Short shadow. Thunder. Hug a tree. Stop, drop, roll. Smell the flower. |
| 26 to 30 | The wide world | Soggy waffles. ROY G. BIV. Camels. Stalactites. Planets. |

The notes on page 66 follow a second [fact check](../../books/helpful-little-tricks/research/2026-11-22-notes-for-grown-ups.md).

## Alternatives considered

| Alternative | Why not |
|---|---|
| Keep "Port means left" | See the context. The owner chose to replace it. |
| Remove the angry elephants | The owner's first answer, corrected by the owner in the next message. It is the funniest page in the book. |
| The chart at the front, as a contents page | The front matter would need two more pages, and the book would still have no ending |
| The chart on one page, to stay at 64 pages | Thirty cells on one page leave stars too small for a child to color |
| Printed section headings | A heading on each spread is clutter. The number on each spread and the chart do the same work. |
| A new painting for the ending | The chart's small pictures are cut from the pages, which cost nothing and show every trick |

## Consequences

- 66 pages is even and under 85, so the Lulu spine stays 0.25 in. The KDP spine grows by 0.005 in. Neither printer allows spine text.
- The chart needs a short name and a crop for each lesson. They are in `chart` in each `lesson.yaml`.
- The folder `lessons/port-left/` and the page `matter/closing.yaml` are deleted. Their files remain in the repository's history.
- The build fails if the chart does not show every lesson once, in order.
- The closing page's line "Now you know thirty tricks!" moved to the chart, which still states the number in words. It must change if the number of lessons does.

## Verification

`python3 -m factory.build helpful-little-tricks` checks the lesson count against the subtitle, the chart against the lessons, that lessons start on a left-hand page, and that the page count is even. Run on 2026-11-22: 790 checks passed and 2 failed, both for the owner's text. All 34 spreads were then read in order by the agent. No reader has seen them.
