# 0038. A spread of letter puzzles as a third unit of content

- Status: Accepted
- Date: 2026-11-29
- Decided by: an agent, under [0006](0006-agents-decide-under-delegation.md)

## Context

[Three Knocks](../../books/three-knocks/README.md) needs pages that hold five or six small puzzles, each with one letter for an answer, and a row of boxes in which the letters spell a word ([ADR 0037](0037-three-knocks-a-story-whose-chapters-end-one-word-short.md)).

- The build knows a lesson and a story spread ([ADR 0024](0024-a-story-spread-as-a-second-unit-of-content.md)). Neither holds more than a headline, a caption and a few lines.
- A puzzle that is wrong, or that has two answers, spoils the word it belongs to. [ADR 0036](0036-puzzle-pictures-laid-out-by-arithmetic.md) already says that a puzzle is written as data and proved by a script.
- Artwork carries no lettering ([ADR 0017](0017-words-on-pictures-are-set-as-live-type.md)), so a puzzle made of letters is set as type.
- A story that is read alone by a child of six to nine needs chapters with titles, and text ranged left.

## Decision

The build gets a third unit of content, a spread of letter puzzles, and two small additions to the story spread.

**A spread of puzzles** is `puzzles/<slug>/puzzles.yaml`, listed in `pages` as `- puzzles: <slug>`. It has a `left` and a `right` page, a `word`, and `boxes`: for each letter of the word, the number of the puzzle that gives it. The puzzles are numbered through the spread. A page may carry a headline, a line under it, the number code A = 1 to Z = 26 (`code: true`), the story's last line over the boxes of the word (`last`), and small pictures cut from masters (`pictures`).

**A puzzle is data, and its kind says how the answer follows.** [factory/puzzles.py](../../factory/puzzles.py) holds ten kinds: a gap in the alphabet, the odd letter out, the letter without a twin, the letter common to several words, the letter in one word and not in another, a number to count or add and read as a letter, a letter changed, a letter added, the first letter of a thing described, and a letter whose name sounds like a word. The same module works the answer out from the data, writes the puzzle's words, and draws what it shows. The page cannot say one thing while the check tests another.

**The build checks** that each puzzle's data gives exactly one letter and that it is the stated answer, that every puzzle fills one box, that the letters in the boxes spell the word, that a spread with a counting puzzle prints the code, and that every puzzle fits its share of the page.

**A story page may open a chapter**: `chapter` and `heading` in `spread.yaml` set a small line and a title above the text. `layout.chapter` gives their sizes and the number of text lines they take.

**A word may be left out of a story line**: `[______]` is set as one short rule for each letter.

**`layout.story_align`** ranges story text left where a book sets it. Without it the text is centred, as before.

All of this is read only when a book's `layout` has `puzzle` or `chapter`. The first three books build as before.

## Alternatives considered

| Alternative | Why not |
|---|---|
| Puzzles as labels on a lesson page | Thirty labels placed by eye on every spread, with no check of any answer |
| Puzzles drawn into the artwork | The artwork carries no lettering, and a render changes letters |
| A script in the book's folder, as in Brick Bot Puzzles | A second book of this kind would copy it. A puzzle made of letters is the same in every book. |
| A box for the answer beside each puzzle | The child would write every letter twice. The boxes of the word carry the puzzle numbers. |
| Free text for each puzzle, with the answer stated | Nothing would connect the words on the page to the check |

## Consequences

- Two kinds, `first` and `sound`, rest on a clue in words. The script checks the letter against the word. A person checks that the clue can mean nothing else.
- A new kind of puzzle is three small functions in one file.
- The stylesheet has grown by about forty lines that only a book with puzzles uses.
- `factory.art` has nothing to paint on a puzzles page. A page with `pictures` is composed by the build from masters that exist.

## Verification

- Three Knocks builds with five spreads of puzzles, 29 puzzles in all, and every check on them passes. Run: 2026-11-29.
- Each kind was tried with a wrong answer and with data that gives two letters, and the check failed both times. Run: 2026-11-29.
- The first three books were built after the change. Run: 2026-11-29. The result is in the book's [progress log](../../books/three-knocks/progress.md).
- The EPUB passes EPUBCheck. It has not been opened in Kindle Previewer or Apple Books, where the table layout of a puzzle and the turned answers may differ.
