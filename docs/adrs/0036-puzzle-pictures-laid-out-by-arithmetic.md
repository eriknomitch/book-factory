# 0036. A picture that carries a puzzle is laid out by arithmetic, then rendered

- Status: Accepted
- Date: 2026-11-28
- Decided by: an agent, under [0006](0006-agents-decide-under-delegation.md)

## Context

[Brick Bot Puzzles](../../books/brick-bot-puzzles/README.md) is a book of spatial puzzles. A puzzle is wrong if one square is out of place, if a flag is in the other claw, or if a shape is the mirror image of the one meant. A wrong puzzle is worse than no puzzle: the child who thinks hardest is the one who is told they are wrong.

The loop in the [runbook](../producing-a-book.md) drafts a picture from words and checks it by eye. For a lesson about a jar lid that is enough. For a grid of 25 tiles with five things on it, words leave too much open, and an eye that already knows the answer sees what it expects.

`factory.art finalize` asks the quality model to repaint a draft and keep it the same picture. It takes any image as the draft.

## Decision

A picture on which a puzzle's answer depends is not drafted from words. Its layout is computed, and the quality model renders the layout.

1. **The puzzle is data.** A script in the book's folder holds each puzzle as data: where the towers stand, which side the flag is on, the squares of each piece, the program and the floor. For this book it is [art/blueprints/make.py](../../books/brick-bot-puzzles/art/blueprints/make.py).
2. **The script proves the answer.** It asserts that exactly one choice is right, and that each wrong choice is wrong for the reason it was put there. It fails loudly if not.
3. **The script draws the layout.** From the same data it draws a flat diagram at the size of a page, in inches from the trim, and prints where the letters of the choices go. Figures of the characters are cut from the book's character sheet.
4. **The quality model renders it.** `python3 -m factory.art finalize <book> <target> <layout>.png`. No draft is painted.
5. **The render is compared with the data, item by item,** before it is promoted: every square, every side, every arrow from tail to head.
6. **A scene around a puzzle** is drafted in the usual way, with the layout of its exact part as a page reference (`references` in the page's YAML). Its render is checked the same way.

An answer page that shows the puzzle page again is laid out on top of the puzzle page's master, so that the two agree.

## Alternatives considered

| Alternative | Why not |
|---|---|
| Draft from words, as for every other page | Five drafts of a landing pad, from words and from words with its flat top view as a reference, gave five different holes, none the one meant |
| Print the script's diagram as the master | It would be exact. But every master is painted by the quality model through the art tool ([0010](0010-artwork-requests-only-through-the-art-tool.md)), and a diagram beside rendered pages looks like another book. |
| Check by eye only | The render of one layout moved a flag to the other claw on the card that held the right answer. An eye caught it because the data said where to look. |
| A check in the build that reads the picture | Reading squares and sides out of a painted picture needs a model of its own, and would be trusted more than it deserves |

## Consequences

- A puzzle can be changed by changing its data. The proof and the layout follow.
- The render is still a new picture. On 2026-11-28 two of the first nine renders changed the puzzle: one drew the bricks of the right answer at another size, one moved a flag. Both layouts held four small pictures. Drawn large, to fill the layout, both rendered exactly, and were promoted with `--shrink`.
- A render may come back larger than its layout. `--shrink` puts it back, and the letters are then placed on the master, not on the layout.
- A render may add things: a faint extra shape in an empty corner on one page, studs inside a hole on another. `--fade-top` removed the first. The second was rendered again.
- The layouts are tracked in the book, beside the script that draws them.
- The script is the book's, not the factory's. A second puzzle book will show what is worth moving to the factory.

## Verification

Run on 2026-11-28 for all four puzzles. Thirteen masters were rendered from layouts, or from scenes with a layout as a reference. Each was compared with the data and the result is in the book's [research note](../../books/brick-bot-puzzles/research/2026-11-28-the-four-puzzles.md). The comparison was made by the agent that made the pictures, and by nobody else.
