# 0034. A technical-drawing art style

- Status: Accepted
- Date: 2026-11-28
- Decided by: the owner, for the look ("Make the art style technological and robotic"). An agent, under [0006](0006-agents-decide-under-delegation.md), for the words and the paper.

## Context

The owner asked for a third book, [Brick Bot Puzzles](../../books/brick-bot-puzzles/README.md): spatial puzzles with toy robots built from bricks. An agent was about to use one of the painted styles in [styles/](../../styles/README.md) when the owner said: "Make the art style technological and robotic".

The four styles in the library are all hand-made looks: watercolor, cut paper, gouache, a relief print. Each of their texts tells the model not to draw digital or vector art. None is technological.

[ADR 0029](0029-three-more-art-styles.md) turned flat digital vector art down for two reasons: it has no paper or texture to match on text-only pages, and every style text then asked the model not to paint it. The first reason does not hold for a flat sheet: a text-only page of one flat colour matches a picture on the same flat colour. The second is a property of the other styles' texts, not of this one.

A puzzle book also gains from the look. A spatial puzzle is read square by square, and ruled edges and flat colours show which square a brick stands on better than a wash does.

This is a factory decision: a style is shared by books.

## Decision

A fifth style, [technical-drawing](../../styles/technical-drawing/style.txt), is added to the library.

| | |
|---|---|
| Look | A crisp technical illustration, like the building instructions of a toy construction set crossed with a robot engineer's drawing |
| Line | One thin, even, dark navy outline on every shape. Ruled edges, square corners, true circles. |
| Colour | Flat and solid, with exactly one darker tone on shaded sides. No gradients, no brush marks, no paper grain. |
| View | Solid, blocky forms from slightly above, with parallel edges kept parallel |
| Details | Bolts, panel seams, vents, glowing cyan lights, a few teal circuit traces |
| Sheet | One flat, very pale cool grey-white, `#f3f6f8` |
| Detail a 4K render adds | Sharper ruled edges, cleaner even outlines, finer bolts, seams and circuit traces |

- `style.txt` describes the technique and names no brand, no product and no illustrator.
- `references/sample.jpg` is one picture in the style with no book's characters in it: a toy crane truck built from bricks. It is sent with every page.
- `paper.jpg` was made from the empty top of the first master of Brick Bot Puzzles with `factory.art paper`.
- The image models are the factory's. The style sets none.
- The last line of the style text says "Any human hand has five fingers", where the other styles say "Every hand". A robot's claw is not a hand.

## Alternatives considered

| Alternative | Why not |
|---|---|
| A blueprint: pale lines on a dark blue sheet | Coloured bricks have to be told apart, and a puzzle is solved by their colours. A dark page also needs light type, heavy ink on every page, and a dark sheet behind every text page. |
| A glossy 3D render of plastic bricks | It looks like a photograph of a branded toy. The puzzles need flat, countable squares. |
| Pixel art | Fits robots, but studs and small bricks turn into single pixels at the size of a page |
| One of the painted styles with robots in it | The owner asked for a technological look |
| Words only, no sample image | The other three new styles drifted without one ([0029](0029-three-more-art-styles.md)) |

## Consequences

- A book can now choose among five looks.
- The style suits pictures laid out by arithmetic: a flat diagram drawn by a script is already close to it, and a render keeps it nearly as drawn ([ADR 0036](0036-puzzle-pictures-laid-out-by-arithmetic.md)).
- The models add circuit traces and bolts where they like. Those are decoration, and differ from page to page.
- A render does not always keep the sheet one flat tone: some came back a little lighter in the middle. Promotion corrects the tone at the top of the picture only.
- The draft model ignores the empty area at the top in this style, as it did in gouache. Every scene of the first book was promoted with `--shrink`.

## Verification

Run on 2026-11-28. The sample and the character sheet of Brick Bot Puzzles were painted with the quality model from the style's words alone, and both came back in the look described. All 21 pictures of that book were then made in the style, and the build measures the text area of each as clear. The style has been used on one book and on no people: a child or an adult has not been drawn in it.
