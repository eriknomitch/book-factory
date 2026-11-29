# 0037. Three Knocks: a story in five chapters, each of which ends one word short

- Status: Accepted
- Date: 2026-11-29
- Decided by: the owner, for the idea of the book. An agent, under [0006](0006-agents-decide-under-delegation.md), for the rest.

## Context

The owner asked: "Create a multi-chapter book where the objective is, for each chapter, to solve a series of small puzzles which all have one-letter answers. At the end of each chapter, the final word of the story is filled in by the solution to the mini-puzzles (e.g., _ _ _ _ _ _ ). Make the last word important to the story arc and give it some ambiguity or 'suspense' until the word is solved." The story, the characters, the age range and the art style were left to the agent, with the aim of a book that many readers would like.

- Books in which a puzzle moves a story forward exist and are aimed at readers of seven and over. Early chapter books for readers of about five to eight are short, have pictures on almost every page, and have short chapters. The sources are in the book's [research note](../../books/three-knocks/research/2026-11-29-the-idea-and-its-readers.md).
- A word that is spelled by puzzle answers shows itself early. After three of six letters in order, a child can guess the rest.
- A picture on the page that holds the gap can give the word away.
- Both printers need at least 24 pages ([print requirements](../research/2026-11-21-print-requirements.md)).
- The account had US$5.73 of image credit on 2026-11-29.

## Decision

The book is [Three Knocks](../../books/three-knocks/README.md), "A Last Word Mystery": a story of about 950 words in five chapters, for readers of six to nine, in 36 pages, painted in the `gouache` style.

**The story.** Nell lives in a lighthouse with her grandfather. On a stormy night something knocks three times at the door. The five last words, in order, are DRAGON, FLAME, TICKLE, MOTHER and FRIEND. Read one after the other they tell the story again, and the book ends by asking the child to write them out.

**Each last word answers the chapter's question, and at least three words fit its boxes.** The chapter's own text supplies the other guesses.

| Chapter | The gap | The word | Other words of the same length that the text offers |
|---|---|---|---|
| 1 | What sat on the step | DRAGON | parrot, lizard, turtle |
| 2 | What the dragon has lost | FLAME | tooth, voice |
| 3 | What lit the dragon again | TICKLE | sneeze (the pepper), hiccup (the soup) |
| 4 | What is out in the dark | MOTHER | father, sister |
| 5 | Who knocks on the last night | FRIEND | dragon |

**A chapter is three openings**: two story spreads, then one spread of puzzles ([ADR 0038](0038-a-spread-of-letter-puzzles-as-a-third-unit-of-content.md)). The second story spread ends with the unfinished sentence, and the puzzle spread repeats it over the boxes.

**The letters do not arrive in the order of the word.** Each box carries the number of the puzzle that fills it, and the numbers are mixed, so that the word is not readable until the last puzzles.

**The next chapter's first words are the answer.** Chapter 2 opens "A dragon!" No answer is on the opening that asks for it. The last word of the book has no next chapter, so all answers are on the last page, printed upside down.

**No picture shows a word before it is solved.** The dragon is not on the cover, the title page, or any page of chapter 1. On the two pages where the door opens, the step is below the edge of the picture.

**Typeface: Andika**, drawn by SIL for people who are learning to read. Its capital I has bars and its letters are hard to mistake for one another, which a book of letter puzzles needs. Text is ranged left at 17 pt.

**Trim, printers and page size** are those of the first three books.

## Alternatives considered

| Alternative | Why not |
|---|---|
| A whodunit, where each last word names a culprit or a clue | The last word of a mystery matters only to the plot. Here the words carry the feeling of the story as well: a stranger at the start, a friend at the end. |
| Letters in the order of the word | The word is guessed halfway through the puzzles, and the rest are solved without suspense |
| One long list of puzzles at the end of the book | The owner asked for a word at the end of each chapter |
| Answers on the puzzle spread, upside down | A child sees them. The next chapter's first words confirm the word at the right moment. |
| A different last word for chapter 4, such as a second DRAGON | MOTHER is easier to guess than the others, and it is what the story needs there |
| The dragon on the cover | It gives away the first word |
| Fredoka, the typeface of the first two books | Rounded and friendly, but made for headlines. This book has running text and single letters that must not be mistaken. |
| `watercolor-pencil` | Night, storm and lamplight want flat, strong colour. Gouache gives a dark sky and a yellow lamp side by side. |

## Consequences

- The book needs a page of small puzzles, which the build did not have: [ADR 0038](0038-a-spread-of-letter-puzzles-as-a-third-unit-of-content.md).
- Every chapter costs four pictures. Twenty-one pictures and a character sheet were planned at about US$3.
- The idea carries to further books under the same subtitle. Each needs five or six words that tell its story.
- A child who turns pages ahead sees the dragon. Nothing can be done about that in a printed book.
- Chapter 4's word is the easiest to guess. This is accepted.

## Verification

- The build checks that every puzzle has exactly one answer and that each chapter's letters spell its word. Run: 2026-11-29, all pass.
- Whether a child of six to nine can solve the puzzles, and whether the last words surprise, is not known. No child has read the book. The `read-aloud` skill gives a prediction, and has not been run.
