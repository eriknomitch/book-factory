# Architecture decision records

One file per decision. A record states the context, the decision, and the consequences, and links to the research it relies on.

## Index

| ADR | Title | Status | Date |
|---|---|---|---|
| [0001](0001-record-architecture-decisions.md) | Record architecture decisions | Accepted | 2026-11-21 |
| [0002](0002-html-css-source-with-one-folder-per-lesson.md) | HTML/CSS source with one folder per lesson | Accepted | 2026-11-22 |
| [0003](0003-text-free-master-artwork-with-live-text.md) | Text-free master artwork with live text | Accepted | 2026-11-22 |
| [0004](0004-weasyprint-interior-pdf-per-printer-profile.md) | WeasyPrint interior PDF per printer profile | Accepted | 2026-11-22 |
| [0005](0005-fixed-layout-epub3-packaged-by-script.md) | Fixed-layout EPUB 3 packaged by script | Accepted | 2026-11-22 |
| [0006](0006-agents-decide-under-delegation.md) | Agents make book decisions under delegation | Accepted | 2026-11-22 |
| [0007](0007-generated-artwork-through-an-image-api.md) | Generated artwork through an image API | Accepted | 2026-11-22 |
| [0008](0008-square-8-5-inch-trim-for-helpful-little-tricks.md) | Square 8.5 inch trim for Helpful Little Tricks | Accepted | 2026-11-22 |
| [0009](0009-fredoka-typeface-for-helpful-little-tricks.md) | Fredoka typeface for Helpful Little Tricks | Accepted | 2026-11-22 |
| [0010](0010-artwork-requests-only-through-the-art-tool.md) | Artwork requests only through the art tool | Accepted | 2026-11-22 |
| [0011](0011-thirty-lessons-and-64-pages-for-helpful-little-tricks.md) | Thirty lessons and 64 pages for Helpful Little Tricks | Superseded by 0016 | 2026-11-22 |
| [0012](0012-lulu-hardcover-and-kdp-paperback-for-helpful-little-tricks.md) | Lulu hardcover and KDP paperback for Helpful Little Tricks | Accepted | 2026-11-22 |
| [0013](0013-one-fixed-layout-epub-for-four-stores.md) | One fixed-layout EPUB for Apple Books, Kindle, Google Play Books, and Kobo | Accepted | 2026-11-22 |
| [0014](0014-cover-for-helpful-little-tricks.md) | Cover for Helpful Little Tricks | Superseded by 0018 | 2026-11-22 |
| [0015](0015-declare-ai-generated-artwork.md) | Declare the artwork as AI-generated wherever a store asks | Accepted | 2026-11-22 |
| [0016](0016-thirty-lessons-in-a-new-order-and-66-pages-for-helpful-little-tricks.md) | Thirty lessons in a new order, and 66 pages, for Helpful Little Tricks | Accepted. Order superseded by 0021 | 2026-11-22 |
| [0017](0017-words-on-pictures-are-set-as-live-type.md) | Words on pictures are set as live type by the build | Accepted | 2026-11-22 |
| [0018](0018-cover-with-pictures-from-inside-for-helpful-little-tricks.md) | A cover with pictures from inside, for Helpful Little Tricks | Superseded by 0040 | 2026-11-22 |
| [0019](0019-numbered-lessons-and-a-line-for-the-child.md) | Each lesson is numbered, and its second page has a line for the child | Accepted | 2026-11-22 |
| [0020](0020-books-are-reviewed-top-down-in-four-stages.md) | Books are reviewed from the top down in four stages, with a skill | Accepted | 2026-11-22 |
| [0021](0021-lessons-ordered-from-easiest-to-most-advanced-for-helpful-little-tricks.md) | Lessons ordered from easiest to most advanced, for Helpful Little Tricks | Accepted. Order of lessons 1 to 11 superseded by 0022 | 2026-11-22 |
| [0022](0022-a-famous-saying-opens-helpful-little-tricks.md) | A famous saying opens Helpful Little Tricks | Accepted | 2026-11-22 |
| [0023](0023-a-lower-size-limit-for-words-on-pictures.md) | A lower size limit for words on pictures | Accepted | 2026-11-22 |
| [0024](0024-a-story-spread-as-a-second-unit-of-content.md) | A story spread as a second unit of content | Accepted | 2026-11-24 |
| [0025](0025-erik-mooves-in-in-the-format-of-helpful-little-tricks.md) | Erik Mooves In is made in the format of Helpful Little Tricks | Accepted | 2026-11-24 |
| [0026](0026-the-story-characters-and-painting-style-of-erik-mooves-in.md) | The story, the characters, and the painting style of Erik Mooves In | Accepted | 2026-11-24 |
| [0027](0027-cover-for-erik-mooves-in.md) | Cover for Erik Mooves In | Accepted | 2026-11-24 |
| [0028](0028-art-styles-shared-across-books.md) | Art styles shared across books | Accepted | 2026-11-28 |
| [0029](0029-three-more-art-styles.md) | Three more art styles: cut-paper collage, gouache, block print | Accepted | 2026-11-28 |
| [0030](0030-image-benchmarks-with-their-own-cases-and-ledger.md) | Image benchmarks with their own cases and ledger, scored blind | Accepted | 2026-11-28 |
| [0031](0031-image-models-in-one-file.md) | Image models in one file, with a draft model and a quality model | Accepted | 2026-11-28 |
| [0032](0032-free-images-outside-any-book.md) | Free images outside any book, saved untracked with their metadata | Accepted | 2026-11-28 |
| [0033](0033-a-simulated-reading-by-a-persona.md) | A simulated reading of a book by a persona, with a skill | Accepted | 2026-11-28 |
| [0034](0034-a-technical-drawing-art-style.md) | A technical-drawing art style | Accepted | 2026-11-28 |
| [0035](0035-brick-bot-puzzles-four-puzzles-in-24-pages.md) | Brick Bot Puzzles: four puzzles, each a puzzle spread and an answer spread, in 24 pages | Accepted | 2026-11-28 |
| [0036](0036-puzzle-pictures-laid-out-by-arithmetic.md) | A picture that carries a puzzle is laid out by arithmetic, then rendered | Accepted | 2026-11-28 |
| [0037](0037-three-knocks-a-story-whose-chapters-end-one-word-short.md) | Three Knocks: a story in five chapters, each of which ends one word short | Accepted | 2026-11-29 |
| [0038](0038-a-spread-of-letter-puzzles-as-a-third-unit-of-content.md) | A spread of letter puzzles as a third unit of content | Accepted | 2026-11-29 |
| [0039](0039-helpful-little-tricks-is-the-book-to-sell-first.md) | Helpful Little Tricks is the book to sell first | Accepted | 2026-11-29 |
| [0040](0040-a-cover-on-a-band-of-colour.md) | A cover on a band of colour, with its pictures named | Accepted | 2026-11-29 |
| [0041](0041-a-listing-kit-for-each-book.md) | A store listing kept with each book, and checked by the build | Accepted | 2026-11-29 |

## Statuses

| Status | Meaning |
|---|---|
| Proposed | Recommended, not yet agreed. Do not build on it without confirming. An agent working under [0006](0006-agents-decide-under-delegation.md) may accept its own proposal and records that it did. |
| Accepted | Agreed and in effect. |
| Rejected | Considered and declined. Kept for the record. |
| Superseded | Replaced by a later ADR, which is linked from the record. |

## Adding a record

1. Copy [template.md](template.md) to `NNNN-short-title.md`, using the next unused number.
2. Fill in every section. Keep it to one decision.
3. Add a row to the index above.
4. If the decision resolves an entry in a book's `open-decisions.md` (under `books/<book>/`), remove that entry.

## Rules

- Numbers are never reused or renumbered.
- An accepted record is not edited to change its decision. Write a new record and mark the old one "Superseded by NNNN."
- Fixing a typo or a broken link in an accepted record is fine.
- Facts and figures belong in [research notes](../research/README.md). Link to them.
