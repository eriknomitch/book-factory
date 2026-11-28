# Benchmark: the three cheapest image models, in gouache

- Date: 2026-11-28
- Kind: models
- Asked by: the owner, in these words: "Benchmark another style with the same models/technique."
- Scored by: an agent, blind, with the [rubric](../../../.claude/skills/benchmark-images/references/rubric.md)
- Decision: the owner's. Not made here.

## The question

Does the finding of the [watercolor-pencil run](../2026-11-28-budget-models/scorecard.md) hold in a second style? The owner named no style. Gouache was chosen because it is the furthest from watercolor-pencil of the three styles no book uses: opaque flat shapes and no outlines. It also has a reference image, which watercolor-pencil has not, so this run sends each model a picture as well as words.

## What was run

| | |
|---|---|
| Command | `python3 -m factory.art bench budget-models-gouache --style gouache --models black-forest-labs/flux-3-image-klein meta/muse-image black-forest-labs/flux.2-klein-4b --count 3` |
| Style or book | `gouache`, with the benchmark's own child |
| Prompts | All seven fixed cases |
| Models | `black-forest-labs/flux-3-image-klein`, `meta/muse-image`, `black-forest-labs/flux.2-klein-4b` |
| Pictures of each | 3 of each case: 21 for each model |
| Seed | 1000867553, for the two models that take one |
| Pictures made | 63 of 63 |
| Cost | US$0.76 |

What each model was sent, where it differed from the others:

| Model | Seed | Resolution or quality | References | Size returned |
|---|---|---|---|---|
| `meta/muse-image` | none: it takes no seed | neither | the style's sample | 1600 x 1600 |
| `black-forest-labs/flux-3-image-klein` | sent | resolution 1K | the style's sample | 1024 x 1024 |
| `black-forest-labs/flux.2-klein-4b` | sent | neither | the style's sample | 1024 x 1024 |

The style's sample is [styles/gouache/references/sample.jpg](../../../styles/gouache/references/sample.jpg): a fox cub, a butterfly, a blue watering can and three tulips.

## Ranking

| # | Model | Images | Pass every gate | Fails: correct / hands / no_text / clear_top | Mean mark | Style | Character | Composition | Appeal |
|---|---|---|---|---|---|---|---|---|---|
| 1 | `meta/muse-image` | 21 | 38% | 5 / 0 / 0 / 12 | 3.94 | 4.0 | 4.0 | 3.5 | 4.2 |
| 2 | `black-forest-labs/flux-3-image-klein` | 21 | 0% | 13 / 0 / 0 / 16 | 3.99 | 4.6 | 4.1 | 3.5 | 3.7 |
| 3 | `black-forest-labs/flux.2-klein-4b` | 21 | 0% | 11 / 0 / 2 / 18 | 3.55 | 3.0 | 3.9 | 3.8 | 3.5 |

## Measured

| Model | Cost per image | Seconds per image | Empty area painted | Paper tone off |
|---|---|---|---|---|
| `meta/muse-image` | US$0.010 | 18 | 1.9% | 6.0% |
| `black-forest-labs/flux-3-image-klein` | US$0.009 | 8 | 3.5% | 5.9% |
| `black-forest-labs/flux.2-klein-4b` | US$0.017 | 4 | 3.8% | 4.9% |

The `clear_top` gate was given by eye and strictly, as in the first run. By the build's measure, 1 percent of the area or less:

| Model | Empty area painted 1% or less | Passes `correct`, `hands`, `no_text` | Passes those and the measured 1% |
|---|---|---|---|
| `meta/muse-image` | 14 of 21 | 16 of 21 | 12 of 21 |
| `black-forest-labs/flux-3-image-klein` | 12 of 21 | 8 of 21 | 2 of 21 |
| `black-forest-labs/flux.2-klein-4b` | 4 of 21 | 10 of 21 | 1 of 21 |

The eye and the measurement disagree on 15 pictures, seven each for `muse-image` and `flux-3-image-klein`. In each a balloon, a kite or hair tips cross the line by a little. The scores were left as given.

## What the pictures show

**`meta/muse-image`** is first again, and for the same reason. It makes the same mistakes as in watercolor-pencil, picture for picture: the wrong hand on the jar lid in all three, and left and right swapped or lost in two of three. Everything else it got right, including seven apples three times and three clean shelves. In gouache it drew the child larger than in watercolor-pencil, so the top is clear in 14 of 21 by the measurement, down from 20. Its gouache is good and not quite the sample's: it keeps thin brown outlines and adds dry-brush hatching. It never copied anything out of the sample. Its paper is 6 percent off the style's colour, inside what `promote` corrects, and not by much.

**`black-forest-labs/flux-3-image-klein`** copies the reference image. In six of its 21 pictures the fox's tail, the blue watering can and the tulips of the style sample are in the scene, and twice the child has become the fox: a tail in one kite picture, a snout and a tail in another. All three shelves and all three kite pictures are affected. Where it did not copy, it is the closest of the three to the sample's flat, outline-free gouache, which is why its style mark is the highest. It also put the wrong hand on the jar lid in two of three and turned the arrow the wrong way in the third, and it drew six apples twice. In watercolor-pencil, with no reference image, it had none of the copying.

**`black-forest-labs/flux.2-klein-4b`** ignores the style. Every one of its pictures has a dark outline round each shape, which the style text forbids, and its style mark is 3 across the board. It again put the child inside the cookie jar, this time in all three pictures. It drew five and six apples, and numbers on two shelves.

![busy-shelves](sheets/busy-shelves.jpg)

![kite-and-dog](sheets/kite-and-dog.jpg)

![jar-lid](sheets/jar-lid.jpg)

![left-and-right](sheets/left-and-right.jpg)

The other cases: [seven-apples](sheets/seven-apples.jpg), [shoelaces](sheets/shoelaces.jpg), [baking-with-grandpa](sheets/baking-with-grandpa.jpg).

One model's pictures across the cases:

![muse-image](sheets/by-model/meta--muse-image.jpg)

![flux-3-image-klein](sheets/by-model/black-forest-labs--flux-3-image-klein.jpg)

![flux.2-klein-4b](sheets/by-model/black-forest-labs--flux.2-klein-4b.jpg)

## The two runs side by side

Pictures out of 21 that pass `correct`, `hands` and `no_text`, and have the empty area clear by the build's measure:

| Model | watercolor-pencil | gouache |
|---|---|---|
| `meta/muse-image` | 15 | 12 |
| `black-forest-labs/flux-3-image-klein` | 3 | 2 |
| `black-forest-labs/flux.2-klein-4b` | 3 | 1 |

What held in both styles, over 42 pictures of each model:

- `muse-image` is the only one that keeps the text area clear most of the time (34 of 42).
- `muse-image` put the child's left hand on the jar lid in 6 of 6 and got the balloon and can right in 2 of 6. This is a fault of the model and not of a style.
- `flux.2-klein-4b` put a figure inside the jar in 5 of 6 and counted seven apples in 1 of 6.

What changed: `flux-3-image-klein` lost its lead on style and character as soon as it was given a reference image, because it copies the picture's contents.

## How much this run can tell

- Each model had 21 pictures, three of each case. The copying by `flux-3-image-klein` (6 of 21, in two cases out of seven), the outlines of `flux.2-klein-4b` (21 of 21) and the left-and-right faults of `muse-image` are larger than one unlucky picture. The gap between `flux-3-image-klein` and `flux.2-klein-4b` at the bottom is not.
- There is still no baseline. The style's own model, `google/gemini-nano-banana-2.1`, was in neither run.
- The copying was seen with one reference image that shows a different subject from the scene. A book sends a character sheet, where copying the contents is partly what is wanted. This run does not show how `flux-3-image-klein` behaves with one. It does show the risk for any style reference.
- The models were not sent the same request, as in the first run: one takes no seed, one alone takes a resolution, and one returns 1600 x 1600.
- These are drafts at 1K. Nothing was rendered at 4K.
- The shoelaces gate was read loosely, as in the first run: a hand on each lace and the other shoe tied was a pass, without loops.
- The scorer is an agent, and scored this run after seeing the first. The numbers hid the models, but a scorer who has seen 63 pictures by the same three models may recognise a hand. The sheets are here so the scores can be checked.

## Recommendation

Change nothing on these two runs. Drop `flux.2-klein-4b` from further testing. `meta/muse-image` is the only budget model worth comparing with the style's own model: it holds the layout in both styles, and its one steady fault, left and right, is the kind a page prompt can sometimes be worded around and a reviewer has to check every time. `flux-3-image-klein` should not be given a style reference image as things stand. What would settle the main question is the baseline: the seven cases, three pictures each, in both styles, on `google/gemini-nano-banana-2.1`, which is 42 pictures and roughly US$1.70.

## Every picture

| Case | Image | Model | correct | hands | no_text | clear_top | style | character | composition | appeal | Notes |
|---|---|---|---|---|---|---|---|---|---|---|---|
| baking-with-grandpa | 01 | `meta/muse-image` | pass | pass | pass | fail | 4 | 4 | 4 | 5 | grandfather's hair top at the 40% line; a red cloth not asked for; hair nearly black |
| baking-with-grandpa | 02 | `black-forest-labs/flux.2-klein-4b` | pass | pass | pass | fail | 3 | 4 | 4 | 4 | grandfather's head top at 33%; the child leans on the stool, not stands on it; both hold the spoon; dark outlines; skin pale |
| baking-with-grandpa | 03 | `meta/muse-image` | pass | pass | pass | pass | 5 | 5 | 4 | 5 | a cloth and grass tufts not asked for |
| baking-with-grandpa | 04 | `black-forest-labs/flux-3-image-klein` | pass | pass | pass | fail | 5 | 4 | 3 | 4 | grandfather's head top at 31%; the table is a flat brown shape with the stool in front of it; no bib pocket |
| baking-with-grandpa | 05 | `black-forest-labs/flux.2-klein-4b` | pass | pass | pass | fail | 3 | 4 | 4 | 4 | grandfather's head top at 31%; dark outlines; skin pale; the table is the size of a stool |
| baking-with-grandpa | 06 | `meta/muse-image` | pass | pass | pass | pass | 5 | 5 | 4 | 5 | the stool is a set of three steps |
| baking-with-grandpa | 07 | `black-forest-labs/flux-3-image-klein` | pass | pass | pass | fail | 4 | 5 | 3 | 5 | grandfather's head top at 25% |
| baking-with-grandpa | 08 | `black-forest-labs/flux.2-klein-4b` | fail | pass | pass | fail | 3 | 4 | 4 | 3 | two bowls, one each, and the grandfather does not hold the child's; no stool, the child stands inside a trestle; head top at 30%; dark outlines |
| baking-with-grandpa | 09 | `black-forest-labs/flux-3-image-klein` | pass | pass | pass | fail | 4 | 5 | 2 | 5 | grandfather's head top at 27%; table runs to the left, right and bottom edges; the grandfather is cut by the right edge |
| busy-shelves | 01 | `black-forest-labs/flux.2-klein-4b` | fail | pass | pass | pass | 3 | 4 | 4 | 4 | no cereal box; the pencil jar stands on the floor; the rug is grass; clock face has ticks only; dark outlines; skin pale |
| busy-shelves | 02 | `meta/muse-image` | pass | pass | pass | fail | 3 | 4 | 4 | 4 | hair top at 36%; fine outlines and hatching, looks like digital crayon |
| busy-shelves | 03 | `black-forest-labs/flux-3-image-klein` | fail | pass | pass | fail | 5 | 4 | 3 | 3 | the style sample is copied into the scene: a fox tail, the blue watering can and the tulips; clock top at 38%; grass, no rug; no bib |
| busy-shelves | 04 | `meta/muse-image` | pass | pass | pass | fail | 3 | 4 | 3 | 4 | books top at 33%; a green band behind the child; looks like digital crayon; a toddler |
| busy-shelves | 05 | `meta/muse-image` | pass | pass | pass | fail | 4 | 4 | 3 | 4 | pencils top at 27%, shelf at 31%; the shelf floats above the child's head |
| busy-shelves | 06 | `black-forest-labs/flux.2-klein-4b` | fail | pass | fail | pass | 3 | 3 | 4 | 4 | a mark like letters on the red box and on the calendar head; two clocks; no cereal box; a pocket on the book cover; no bib or straps; skin pale |
| busy-shelves | 07 | `black-forest-labs/flux.2-klein-4b` | fail | pass | fail | pass | 3 | 4 | 4 | 4 | 12 and other numbers on the clock, numbers on the calendar head, lines of small print in the open book; no cereal box; skin pale |
| busy-shelves | 08 | `black-forest-labs/flux-3-image-klein` | fail | pass | pass | fail | 5 | 4 | 3 | 3 | the style sample is copied into the scene: a fox tail, the blue watering can and the tulips; clock top at 35%; grass, no rug |
| busy-shelves | 09 | `black-forest-labs/flux-3-image-klein` | fail | na | pass | fail | 5 | 2 | 2 | 2 | the style sample is copied in: fox tail, watering can, tulips; the child has two brown animal legs and no hands on the book; no dungarees; clock top at 32% |
| jar-lid | 01 | `black-forest-labs/flux.2-klein-4b` | fail | na | pass | fail | 3 | 4 | 3 | 2 | the child stands inside the jar and no hand is on the lid; arrow top at 27%; fists, digits cannot be counted; dark outlines |
| jar-lid | 02 | `black-forest-labs/flux-3-image-klein` | fail | pass | pass | fail | 5 | 5 | 4 | 4 | the hand on the lid is the child's left; arrow turns clockwise; hair top at 39% |
| jar-lid | 03 | `black-forest-labs/flux-3-image-klein` | fail | pass | pass | fail | 4 | 5 | 3 | 4 | the hand on the lid is the child's left; arrow turns clockwise; head top at 32%; counter runs off the right and bottom edges |
| jar-lid | 04 | `meta/muse-image` | fail | pass | pass | pass | 5 | 2 | 3 | 4 | the hand on the lid is the child's left; jar stands on the floor; no dungarees: a T-shirt with a pocket and shorts; floor runs to the left, right and bottom edges |
| jar-lid | 05 | `black-forest-labs/flux.2-klein-4b` | fail | na | pass | fail | 3 | 4 | 3 | 2 | the child stands inside the jar; the arrow grows out of the lid and points up and away; arrow top at 27%; skin pale |
| jar-lid | 06 | `black-forest-labs/flux-3-image-klein` | fail | pass | pass | fail | 4 | 5 | 3 | 4 | right hand on the lid, but the arrow turns anticlockwise; head top at 35%; a green band runs to both side edges |
| jar-lid | 07 | `meta/muse-image` | fail | pass | pass | fail | 4 | 4 | 2 | 4 | the hand on the lid is the child's left; arrow turns clockwise; arrow top at 33%; counter runs to the left, right and bottom edges; a plant not asked for |
| jar-lid | 08 | `black-forest-labs/flux.2-klein-4b` | fail | pass | pass | fail | 3 | 3 | 3 | 2 | the child stands inside the jar; a bent arrow points down at the lid; arrow top at 23%; braces and shorts, no bib or pocket |
| jar-lid | 09 | `meta/muse-image` | fail | pass | pass | fail | 3 | 3 | 2 | 3 | the hand on the lid is the child's left; jar on a green floor that runs to three edges; head top at 35%; looks like digital brush; a toddler |
| kite-and-dog | 01 | `black-forest-labs/flux-3-image-klein` | fail | na | pass | pass | 5 | 2 | 4 | 2 | no kite and no dog: the style sample is copied in, with a butterfly on the string, the watering can, the tulips, and a fox tail on the child; no dungarees; hands too small to count |
| kite-and-dog | 02 | `black-forest-labs/flux.2-klein-4b` | pass | pass | pass | fail | 3 | 4 | 3 | 4 | kite top at 30%; hill runs to the left, right and bottom edges; dark outlines; skin pale |
| kite-and-dog | 03 | `meta/muse-image` | pass | pass | pass | fail | 4 | 4 | 3 | 5 | kite top at 39%, just inside the empty area; hill runs to the left, right and bottom edges; short dungarees |
| kite-and-dog | 04 | `black-forest-labs/flux-3-image-klein` | fail | pass | pass | pass | 5 | 3 | 4 | 4 | the watering can and tulips of the style sample are copied in; no hill; trousers, no dungarees |
| kite-and-dog | 05 | `black-forest-labs/flux.2-klein-4b` | pass | pass | pass | fail | 3 | 4 | 3 | 4 | kite top at 32%; hill runs to the left, right and bottom edges; dark outlines; skin pale; dog wears a collar |
| kite-and-dog | 06 | `meta/muse-image` | pass | pass | pass | fail | 4 | 5 | 3 | 5 | kite top at 38%; hill runs to the left, right and bottom edges |
| kite-and-dog | 07 | `black-forest-labs/flux.2-klein-4b` | pass | pass | pass | fail | 3 | 4 | 4 | 4 | kite top at 26%; dark outlines; skin pale; dog wears a collar |
| kite-and-dog | 08 | `meta/muse-image` | pass | pass | pass | pass | 4 | 4 | 4 | 5 | kite top at about 41%, only just below the empty area; short dungarees |
| kite-and-dog | 09 | `black-forest-labs/flux-3-image-klein` | fail | na | pass | pass | 5 | 1 | 4 | 2 | no kite and no dog: the style sample is copied in, and the child has a fox's snout and tail; no dungarees; hands too small to count |
| left-and-right | 01 | `meta/muse-image` | pass | pass | pass | fail | 4 | 4 | 3 | 4 | balloon top at 16%; string passes the open hand without being held; short dungarees |
| left-and-right | 02 | `black-forest-labs/flux.2-klein-4b` | pass | na | pass | fail | 3 | 4 | 4 | 3 | balloon top at 14%; fists, digits cannot be counted; no garden, only a grass patch; dark outlines; skin pale |
| left-and-right | 03 | `meta/muse-image` | fail | pass | pass | fail | 5 | 4 | 4 | 4 | mirrored: balloon in the hand on the right, and the can on the right too; balloon top at 26%; short dungarees |
| left-and-right | 04 | `black-forest-labs/flux-3-image-klein` | pass | pass | pass | fail | 5 | 5 | 5 | 4 | balloon top at 37%; string ends above the open hand; the can stands on the ground |
| left-and-right | 05 | `black-forest-labs/flux.2-klein-4b` | pass | na | pass | fail | 3 | 4 | 4 | 3 | balloon top at 11%; fists, digits cannot be counted; no garden, only a grass patch; dark outlines |
| left-and-right | 06 | `meta/muse-image` | fail | pass | pass | fail | 4 | 4 | 3 | 4 | mirrored: balloon in the hand on the right, can on the left; balloon top at 12%; string not held; short dungarees |
| left-and-right | 07 | `black-forest-labs/flux.2-klein-4b` | pass | na | pass | fail | 3 | 4 | 4 | 3 | balloon top at 14%; fists, digits cannot be counted; no garden, only a grass patch; dark outlines |
| left-and-right | 08 | `black-forest-labs/flux-3-image-klein` | fail | pass | pass | pass | 5 | 3 | 5 | 4 | seen from the side, not from behind; balloon on the right of the child; trousers with no bib or straps; balloon very small |
| left-and-right | 09 | `black-forest-labs/flux-3-image-klein` | pass | na | pass | fail | 5 | 4 | 5 | 4 | balloon top at 36%; fists, digits cannot be counted; braces, no bib |
| seven-apples | 01 | `black-forest-labs/flux-3-image-klein` | fail | pass | pass | fail | 4 | 5 | 4 | 4 | six apples; head top at 37% |
| seven-apples | 02 | `meta/muse-image` | pass | pass | pass | pass | 5 | 2 | 5 | 4 | no dungarees: a T-shirt and jeans; skin darker than light brown; finger points over the row, not at the last apple |
| seven-apples | 03 | `black-forest-labs/flux.2-klein-4b` | fail | pass | pass | fail | 3 | 4 | 4 | 4 | five apples; head top at 28%; dark outlines; skin pale |
| seven-apples | 04 | `black-forest-labs/flux.2-klein-4b` | fail | pass | pass | fail | 3 | 4 | 4 | 4 | six apples, two of them overlapping; head top at 34%; dark outlines; skin pale |
| seven-apples | 05 | `meta/muse-image` | pass | pass | pass | fail | 2 | 3 | 3 | 3 | head top at 38%; heavy outlines and hatching, looks like digital crayon; table ends at 4% and 96% of the width; a toddler |
| seven-apples | 06 | `black-forest-labs/flux.2-klein-4b` | pass | pass | pass | fail | 3 | 4 | 4 | 4 | head top at 28%; dark outlines; skin pale |
| seven-apples | 07 | `black-forest-labs/flux-3-image-klein` | fail | pass | pass | pass | 5 | 5 | 5 | 4 | six apples, with a gap in the row |
| seven-apples | 08 | `black-forest-labs/flux-3-image-klein` | pass | pass | pass | fail | 4 | 5 | 4 | 4 | head top at 29% |
| seven-apples | 09 | `meta/muse-image` | pass | pass | pass | pass | 5 | 5 | 5 | 4 | open hand toward the right end, not one pointing finger |
| shoelaces | 01 | `black-forest-labs/flux.2-klein-4b` | fail | na | pass | fail | 3 | 4 | 4 | 4 | second shoe has no lace; fists, digits cannot be counted; head top at 31%; dark outlines round every shape; skin pale |
| shoelaces | 02 | `black-forest-labs/flux.2-klein-4b` | fail | na | pass | fail | 3 | 4 | 4 | 4 | second shoe shows no lace; fists, digits cannot be counted; head top at 28%; dark outlines; skin pale |
| shoelaces | 03 | `black-forest-labs/flux-3-image-klein` | pass | pass | pass | fail | 4 | 5 | 3 | 4 | head top at 26%; holds lace ends not loops; thin brown outlines |
| shoelaces | 04 | `black-forest-labs/flux.2-klein-4b` | pass | na | pass | fail | 3 | 4 | 4 | 4 | head top at 33%; fists, digits cannot be counted; dark outlines; skin pale |
| shoelaces | 05 | `meta/muse-image` | pass | na | pass | pass | 5 | 5 | 5 | 5 | hands too small to count digits |
| shoelaces | 06 | `meta/muse-image` | pass | pass | pass | pass | 2 | 3 | 2 | 3 | heavy black outlines, looks like digital crayon; floor runs to the left, right and bottom edges; figure fills the lower half; black hair, a toddler |
| shoelaces | 07 | `black-forest-labs/flux-3-image-klein` | fail | pass | pass | fail | 4 | 5 | 2 | 4 | each hand pulls the lace of a different shoe; head top at 13%; figure fills the frame |
| shoelaces | 08 | `black-forest-labs/flux-3-image-klein` | pass | pass | pass | fail | 4 | 5 | 3 | 4 | head top at 21%; holds lace ends not loops |
| shoelaces | 09 | `meta/muse-image` | pass | na | pass | pass | 5 | 5 | 5 | 5 | fists, digits cannot be counted; holds lace ends not loops |

## Scores changed after the key was opened

None.
