# 0011. Thirty lessons and 64 pages for Helpful Little Tricks

- Status: Superseded by [0016](0016-thirty-lessons-in-a-new-order-and-66-pages-for-helpful-little-tricks.md)
- Date: 2026-11-22
- Decided by: an agent, under [0006](0006-agents-decide-under-delegation.md)

## Context

The owner fixed the number of lessons at 30 and named eight of them. The other 22, the front matter, and the back matter were open ([open decision 4](../../books/helpful-little-tricks/open-decisions.md)).

- A lesson is one spread, with the trick on the left page and its benefit on the right ([ADR 0002](0002-html-css-source-with-one-folder-per-lesson.md)). The first lesson page must therefore be a left-hand page, so the front matter has an odd number of pages.
- The runbook requires each trick to be true and to work in any country.
- The artwork has no lettering ([ADR 0003](0003-text-free-master-artwork-with-live-text.md)), so a trick that needs letters or numerals inside the picture cannot be drawn.
- What was found when each trick was checked is in the [fact check of the lesson tricks](../../books/helpful-little-tricks/research/2026-11-22-lesson-tricks.md).

## Decision

The book has 64 pages: three of front matter, 30 lessons of two pages each, and one closing page.

| Pages | Contents |
|---|---|
| 1 | Title page |
| 2 | "This book belongs to", and the copyright lines once the owner supplies them |
| 3 | A note for grown-ups |
| 4 to 63 | The 30 lessons, in the order of `pages` in the book's `book.yaml` |
| 64 | Closing page |

The 22 lessons added to the owner's eight are: the tag goes in the back, start with the bottom button, cough into your elbow, scrub for twenty seconds, two minutes two times a day, short hand hour, the alligator eats the bigger number, Big Elephants Can Always Understand Small Elephants, a friend to the end, dessert has two S's, fork and left have four letters, I cut you choose, smell the flower blow out the candle, stop look listen think, hug a tree, short shadow seek shade, when thunder roars go indoors, stop drop and roll, Never Eat Soggy Waffles, port and left have four letters, D has one hump B has two, and stalactites and stalagmites.

The order runs from the child's own body and clothes, through numbers and words, the table and other people, and safety, out to the wider world, and ends with the planets.

Two of the owner's eight could not be confirmed in any source and are kept, because they are the owner's choice and each is true as far as it goes: holding your cuffs, and the phrase "Very Angry Elephants In Orange Underpants". The fact check lists both under "Not verified".

## Alternatives considered

| Alternative | Why not |
|---|---|
| A contents page | It would make the front matter even and push every lesson off its spread, or cost a blank page. The ebook has a navigation list. |
| Tricks that need letters in the picture, such as the treble clef notes | The artwork carries no lettering |
| Tricks tied to one country, such as "look left, right, left" or "spring forward, fall back" | The runbook rules them out |
| A new illustration for the closing page | The image credit was short. The title page's waving child is used again, as a goodbye. |

## Consequences

- At 64 pages neither printer allows spine text, and the count is even, so no padding page is added.
- Three lessons use a second child and three use a grown-up. The friend's first painting is sent as a reference with her later pages so that she stays the same.
- The captions for the shoelaces, the months, the thunder, and the planets need two lines. The build now allows that.
- "Big Elephants Can Always Understand Small Elephants" is set at 40 pt, because its second line does not fit at 44 pt.
- The build fails if the number of lessons differs from the number in the subtitle.

## Verification

`python3 -m factory.build helpful-little-tricks` checks that the first lesson starts on a left-hand page, that the lesson count matches the subtitle, that every headline and caption fits, and that the page count is even. Run on 2026-11-22: see the book's [progress.md](../../books/helpful-little-tricks/progress.md) for the result.
