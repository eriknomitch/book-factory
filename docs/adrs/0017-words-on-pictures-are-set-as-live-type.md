# 0017. Words on pictures are set as live type by the build

- Status: Accepted
- Date: 2026-11-22
- Decided by: the owner, who approved an agent's plan

## Context

The artwork carries no lettering ([ADR 0003](0003-text-free-master-artwork-with-live-text.md)). That rule holds for printing and for the ebook stores. Its cost showed in the first book: where a trick lives in letters, the picture could not carry it. The compass had no N, E, S, W. The knuckles had no months. The planets had no names. The camels had no D and B. The list is in the [review data](../../books/helpful-little-tricks/reviews/2026-11-22-top-down/data.md#pictures-and-the-letters-their-trick-depends-on).

## Decision

A page may carry labels: words the build sets in the book's typeface on top of the picture, at a position given in the page's YAML.

- A label has `text`, and `x` and `y` in inches from the top-left of the trimmed page, at the label's centre.
- It may have `pt`, `color` (`blue`, `red`, or `paper`), `rotate` in degrees, `plate` (a paper-coloured patch behind the word), and `regular` for the lighter weight. `*word*` inside the text takes the accent colour.
- Labels are the same live text in the PDF and in the EPUB. The masters stay text-free.
- The default size is `layout.label_pt` in the book's `book.yaml`.

## Alternatives considered

| Alternative | Why not |
|---|---|
| Ask the image model to paint the letters | Against ADR 0003, and generated lettering is often wrong |
| Put the letters in the caption only | The caption is read by the adult. The child looks at the picture. |
| Composite the letters into the master image | The words could not be corrected, translated, or read aloud by a screen reader |

## Consequences

- Label positions are set by eye and must be checked in the previews whenever a master is redrawn, made smaller, or replaced.
- The build checks that each label lies inside a 0.5 in safety margin and is not smaller than the printer's minimum type size. It cannot check that a label sits on the right thing.
- A label over a painted area needs a colour that reads on it. `paper` is for dark paint, and `plate` is for busy paint.

## Verification

Thirteen pages of Helpful Little Tricks carry labels as of 2026-11-22. Each was rendered and looked at. The build's label checks pass. EPUBCheck reports no errors.
