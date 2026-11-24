# 0025. Erik Mooves In is made in the format of Helpful Little Tricks

- Status: Accepted
- Date: 2026-11-24
- Decided by: the owner, for the trim and the outputs. An agent, under [0006](0006-agents-decide-under-delegation.md), for the rest.

## Context

The owner asked for a second picture book, [Erik Mooves In](../../books/erik-mooves-in/README.md), "with the same outputs as Helpful Little Tricks: a print-ready PDF per printer and a fixed-layout EPUB. Same square trim." The owner also asked for about 32 pages.

A book's `book.yaml` cannot be written without a typeface, colours, a paper tone, and a list of printers, and the brief names none of them.

The figures behind the first book's choices are in the [print requirements](../research/2026-11-21-print-requirements.md), the [ebook requirements](../research/2026-11-21-ebook-requirements.md), and [covers, costs, and store rules](../research/2026-11-22-covers-costs-and-store-rules.md). Both printers accept a book of 24 pages or more.

## Decision

Erik Mooves In takes every format choice of the first book.

| Choice | Value | First decided in |
|---|---|---|
| Trim | 8.5 x 8.5 in | [0008](0008-square-8-5-inch-trim-for-helpful-little-tricks.md). The owner's choice for this book. |
| Typeface | Fredoka, semi-bold and regular | [0009](0009-fredoka-typeface-for-helpful-little-tricks.md) |
| Colours | Blue type with a red accent on cream paper, `#fbf4e9` | 0009 |
| Printers | Lulu hardcover and KDP paperback | [0012](0012-lulu-hardcover-and-kdp-paperback-for-helpful-little-tricks.md) |
| Ebook | One fixed-layout EPUB for four stores | [0013](0013-one-fixed-layout-epub-for-four-stores.md) |
| Artwork | Generated, text-free, declared as AI-generated where a store asks | [0007](0007-generated-artwork-through-an-image-api.md), [0015](0015-declare-ai-generated-artwork.md) |
| Image model and master size | `google/gemini-nano-banana-2.1`, 2700 px | 0007 |

The book copies the first book's font files and its blank paper image into its own folder.

Not decided here: the manuscript, the page plan, the characters, the painting style, the cover, and the art budget. They are in the book's [open decisions](../../books/erik-mooves-in/open-decisions.md).

## Alternatives considered

| Alternative | Why not |
|---|---|
| A quieter typeface for a bedtime story, such as a serif | Fredoka is already licensed, embedded, and checked by both printers' rules, and two books in one typeface look like one publisher's. It can be changed in `book.yaml` before any page is final. |
| A darker or warmer type colour | The blue has a contrast of 6.6:1 on this paper, and the check asks for 4.5:1. Night scenes may need it looked at again. |
| Share the fonts and the paper between books in one folder | Each book's folder holds everything specific to it, and a later book may choose another typeface |

## Consequences

- Nothing about printers, stores, or type has to be researched again for this book.
- Fredoka pulls a capital V into the letter or space before it. The manuscript has no capital V now. A new line that has one needs `kern: false` on its page.
- The printers' and stores' figures were checked on 2026-11-21 and 2026-11-22. They are re-checked before any file of this book is submitted, as for the first book.
- 32 pages is under the 80 pages KDP asks for before a spine carries text, and the 81 Lulu asks for, so the spine is empty.

## Verification

Run on 2026-11-24: the book's three pages without pictures were built for both printers and as an EPUB. 25 checks pass. The four that fail are the two for the owner's text and the two for the printers' minimum of 24 pages, which a book of three pages cannot meet. All 32 pages were built in a copy outside the repository with blank paper for the pictures, and passed every check ([ADR 0024](0024-a-story-spread-as-a-second-unit-of-content.md)).
