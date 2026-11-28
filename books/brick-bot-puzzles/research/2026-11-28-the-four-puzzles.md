# The four puzzles: what was checked

- Date: 2026-11-28
- Scope: Brick Bot Puzzles only
- Checked by: an agent, with a script and by eye. No child and no other person has tried the puzzles.

This note records what was checked about each puzzle before and after it was drawn. The decisions are in [ADR 0035](../../../docs/adrs/0035-brick-bot-puzzles-four-puzzles-in-24-pages.md) and [ADR 0036](../../../docs/adrs/0036-puzzle-pictures-laid-out-by-arithmetic.md).

## How the answers were checked

Each puzzle is data in [art/blueprints/make.py](../art/blueprints/make.py). The script asserts the facts below and stops if one is false.

```
python3 books/brick-bot-puzzles/art/blueprints/make.py --check
```

| Puzzle | Answer | What the script asserts |
|---|---|---|
| 1. The view from above | C | Of the three photos taken from above, only C matches the four towers, and it is the only one that matches at any quarter turn of the photo. So a child who turns the book cannot make B or D right. No tower is hidden behind a taller one in the scene. |
| 2. The view from behind | D | Cog holds the flag in his own right claw. From the front that is the reader's left, which is what the scene shows. From behind it is the viewer's right. Only D shows his back with the flag on the right. |
| 3. The missing piece | B | Of the four pieces, only B has the shape of the hole at some quarter turn. One quarter turn to the left does it. A and D fit only when flipped over, which is why the page says a piece may not be flipped. C fits in no way. |
| 4. Zip's program | The magnet | Run from the yellow tile, with Cog facing down the page, the program ends on the magnet's tile. It never leaves the floor and crosses no other thing. |

Photo A of puzzle 1 is not a view from above at all: it is the towers from the front. It is there for the child who draws what they know and not what would be seen.

The three wrong things of puzzle 4 are each where a likely slip ends, so a slip gives an answer and not an empty tile:

| Slip | Ends on |
|---|---|
| Both turns taken from the reader's side, not Cog's | The battery |
| Only the first turn taken from the reader's side | The light bulb |
| The last turn taken the wrong way | The can |

## The things to try, and what page 24 says about them

| Page | Claim | How it was checked |
|---|---|---|
| 9 | A tower drawn from straight above is a square, however tall it is | Follows from puzzle 1 |
| 13 | Two people who face each other and both lift their right hand do not have their hands on the same side: each is across from the other's left | The same fact as puzzle 2, where Cog's right is the reader's left |
| 17 | Four squares joined side to side make seven shapes when a shape may be turned but not flipped, and five when it may be flipped as well | The script builds every such shape and counts them: 19 as they lie, 7 up to turning, 5 up to turning and flipping |
| 21 | None. It asks the child to write a program. | |

## How the pictures were checked

Thirteen masters carry a puzzle or its answer. Each was rendered at 4K from a layout the script drew, or, for the two scenes marked below, drafted from words with a layout as a reference. Each render was compared with the data, item by item.

| Master | From | Compared | Result |
|---|---|---|---|
| `lessons/from-above/trick.jpg` | A draft, with the layout of the plate as a reference | Bricks in each tower: red 4, green 3, blue 2, yellow 1. Places: red back left, green middle right, blue front left, yellow front right. | As the data. The first of two drafts was used. |
| `lessons/from-above/benefit.jpg` | Layout | The colour of every square on B, C and D, and the heights on A | The first render drew C and D on a plate with more studs and made two bricks longer than they are wide. Not used. The layout was drawn again with large photos, and that render is as the data. |
| `story/01-from-above/left.jpg` | Layout | The four squares of the photo | As the data. A first layout also showed the plate with its towers, and its render turned that plate by an eighth of a turn. The plate was taken out of the layout. |
| `lessons/from-behind/trick.jpg` | Layout | Cog's face shows. The flag is on the reader's left. Zip is behind him. | As the data |
| `lessons/from-behind/benefit.jpg` | Layout | Face or back, and the side of the flag, on each photo | The first render put the flag of D on the left, which made D the same as B and left the puzzle with no answer. Not used. The layout was drawn again with large photos, and that render is as the data. |
| `story/02-from-behind/left.jpg` | Layout | Cog's back and key show. The flag is on the right. Zip is seen from behind. | As the data |
| `lessons/missing-piece/trick.jpg` | A draft, with the layout of the pad as a reference | The hole: three squares in a column and one to the right of the front one | Two drafts from words, and three more with the flat top view as a reference, gave five holes, none of them the hole of the puzzle. With a layout of the pad in the scene's own view as a reference, two of three drafts had it. The first render of the chosen draft put studs inside the hole. The second did not, and was used. |
| `lessons/missing-piece/benefit.jpg` | Layout | The four squares of the hole and of each piece | As the data. The render added a faint extra shape above piece A, which was removed with `--fade-top 33`. |
| `story/03-missing-piece/left.jpg` | Layout | Piece B, the curved arrow from tail to head, the turned piece, and the pad with the piece in it | As the data. The arrow runs under the piece from left to right and ends pointing up: a turn to the left. |
| `lessons/program/trick.jpg` | Layout | The screen is empty | As the data. The five lines are type, set by the build. |
| `lessons/program/benefit.jpg` | Layout | 5 by 5 tiles. Cog on the middle tile of the top row, facing the reader. The tile of each thing. | As the data. The render came back larger than the layout and was promoted with `--shrink 78`. Its tiles are a little wider than they are tall. |
| `story/04-program/left.jpg` | Layout, drawn on the master above | The arrow from tail to head: from under Cog, two tiles down, two tiles to the reader's left, down to the magnet's tile | As the data |
| `matter/own-program.jpg` | Layout | 5 by 5 tiles, all empty | As the data |

## What a reader may still trip on

These were seen and left. None changes an answer.

- The blue can on the floor of puzzle 4 was laid out as an oil can and rendered as a watering can. The text names only the magnet. The alt text says "can".
- In the scene of puzzle 1, Zip's lens faces the reader, and a dashed line runs from Zip down to the plate. The words say Zip looks straight down.
- In the scene of puzzle 3, Cog's box of pieces covers part of the right-hand edge of the pad.
- The picture on page 9 shows four towers, two of them blue. The words were changed from "three towers" to "a few towers".
- Cog's wind-up key shows at his shoulder in most scenes where he is seen from the front and a little from the side. In the photos of puzzle 2, where he is seen straight from the front, it does not.
- Cog's chest and Zip's side carry circuit traces on some pages and none on others.

## Not verified

- That a child of eight finds the puzzles neither too easy nor too hard. The order, from easiest to hardest, is an agent's judgement.
- That the hints help. Each names something to do, and none was tried on a reader.
- The title. Whether another book or a product is called "Brick Bot Puzzles" was not looked up.
- The claim on the cover and on page 24 that the puzzles ask for four different ways of picturing space describes the puzzles. It is not a claim from research about learning, and no such research was read.
