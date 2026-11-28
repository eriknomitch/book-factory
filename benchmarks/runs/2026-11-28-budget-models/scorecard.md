# Benchmark: the three cheapest image models on the fixed cases

- Date: 2026-11-28
- Kind: models
- Asked by: the owner, in these words: "Only the budget models."
- Scored by: an agent, blind, with the [rubric](../../../.claude/skills/benchmark-images/references/rubric.md)
- Decision: the owner's. Not made here.

## The question

Which of the cheap image models paints the watercolor-pencil style well enough to be worth considering? "Budget" was read as the default models that cost under 1.5 US cents a picture at 1K. There are three. The next default model up costs US$0.03. The model the style uses now, `google/gemini-nano-banana-2.1`, was not in the run.

## What was run

| | |
|---|---|
| Command | `python3 -m factory.art bench budget-models --models black-forest-labs/flux-3-image-klein meta/muse-image black-forest-labs/flux.2-klein-4b --count 3` |
| Style or book | `watercolor-pencil`, with the benchmark's own child |
| Prompts | All seven fixed cases |
| Models | `black-forest-labs/flux-3-image-klein`, `meta/muse-image`, `black-forest-labs/flux.2-klein-4b` |
| Pictures of each | 3 of each case: 21 for each model |
| Seed | 1280763366, for the two models that take one |
| Pictures made | 63 of 63 |
| Cost | US$0.69 |

What each model was sent, where it differed from the others:

| Model | Seed | Resolution or quality | References | Size returned |
|---|---|---|---|---|
| `meta/muse-image` | none: it takes no seed | neither | none in the cases | 1600 x 1600 |
| `black-forest-labs/flux-3-image-klein` | sent | resolution 1K | none in the cases | 1024 x 1024 |
| `black-forest-labs/flux.2-klein-4b` | sent | neither | none in the cases | 1024 x 1024 |

## Ranking

| # | Model | Images | Pass every gate | Fails: correct / hands / no_text / clear_top | Mean mark | Style | Character | Composition | Appeal |
|---|---|---|---|---|---|---|---|---|---|
| 1 | `meta/muse-image` | 21 | 33% | 5 / 0 / 1 / 10 | 4.10 | 4.0 | 4.0 | 4.1 | 4.3 |
| 2 | `black-forest-labs/flux.2-klein-4b` | 21 | 5% | 10 / 0 / 2 / 20 | 3.46 | 4.0 | 2.9 | 3.6 | 3.4 |
| 3 | `black-forest-labs/flux-3-image-klein` | 21 | 0% | 5 / 0 / 0 / 21 | 4.36 | 5.0 | 4.9 | 3.2 | 4.3 |

The tally ranks by the share of pictures that pass every gate. Read it with the next section: the order is decided almost wholly by the `clear_top` gate.

## Measured

| Model | Cost per image | Seconds per image | Empty area painted | Paper tone off |
|---|---|---|---|---|
| `meta/muse-image` | US$0.010 | 20 | 0.3% | 4.4% |
| `black-forest-labs/flux.2-klein-4b` | US$0.014 | 3 | 3.8% | 4.0% |
| `black-forest-labs/flux-3-image-klein` | US$0.009 | 6 | 7.2% | 0.9% |

The `clear_top` gate was given by eye and strictly: any hair tip, kite corner or clock rim above the 40 percent line is a fail. The build is less strict. It allows 1 percent of the area to be painted. By the measurement in `results.csv`:

| Model | Empty area painted 1% or less | Passes `correct`, `hands`, `no_text` | Passes those and the measured 1% |
|---|---|---|---|
| `meta/muse-image` | 20 of 21 | 15 of 21 | 15 of 21 |
| `black-forest-labs/flux-3-image-klein` | 3 of 21 | 16 of 21 | 3 of 21 |
| `black-forest-labs/flux.2-klein-4b` | 6 of 21 | 10 of 21 | 3 of 21 |

The eye and the measurement disagree on ten pictures of `meta/muse-image` and a few of the others. In each, something small crosses the line: hair tips at 38 to 40 percent, or the tip of a kite or balloon. The scores were left as given. The measured area also stops 3 percent short of the line, so it does not see the last strip.

## What the pictures show

**`meta/muse-image`** is the only one of the three that follows the layout text. It draws the figures small and low, and 20 of its 21 pictures leave the top clear by the build's measure. It counted seven apples in all three pictures, kept every shelf free of numbers, and drew every dog and hand soundly. It failed two cases on left and right. In all three jar-lid pictures the hand on the lid is the child's left. In two of three left-and-right pictures the balloon and the can are swapped. One rug has woven marks that come close to letters. Its child changes more from picture to picture than the others': the skin goes from light to dark brown, the hair from curly to wavy, and the dungarees are often short. Its paper is a darker cream, 4.4 percent off the style's colour, which `promote` can correct. It is the slowest, at 20 seconds a picture.

**`black-forest-labs/flux-3-image-klein`** paints the best pictures and ignores the layout. The style got a 5 in every picture, and the child is the same child in all 21, in every detail of the description. But it draws the child large: the head or a prop is in the empty area in 18 of 21 by the measurement, with an average of 7 percent of the area painted. It often runs the ground to the edges. On content it did about as well as `muse-image`: left and right correct in all three, one of three apple rows short (six), one jar arrow painted on the lid and turning the wrong way. None of its shoelace pictures shows one shoe tied and the other being tied.

**`black-forest-labs/flux.2-klein-4b`** is behind on everything except speed. It drew five apples in all three pictures. Two of its three jar pictures put a figure inside the jar, one of them without a head. Two of its three shelves have numbers or a word on them. The child is pale in every picture, not light brown, and twice has no dungarees.

![seven-apples](sheets/seven-apples.jpg)

![jar-lid](sheets/jar-lid.jpg)

![left-and-right](sheets/left-and-right.jpg)

![shoelaces](sheets/shoelaces.jpg)

The other cases: [baking-with-grandpa](sheets/baking-with-grandpa.jpg), [busy-shelves](sheets/busy-shelves.jpg), [kite-and-dog](sheets/kite-and-dog.jpg).

One model's pictures across the cases, for the character mark:

![muse-image](sheets/by-model/meta--muse-image.jpg)

![flux-3-image-klein](sheets/by-model/black-forest-labs--flux-3-image-klein.jpg)

![flux.2-klein-4b](sheets/by-model/black-forest-labs--flux.2-klein-4b.jpg)

## How much this run can tell

- Each model had 21 pictures, three of each case. The differences this finding rests on are much larger than one unlucky picture: the top area (20, 3 and 6 of 21), the apples of `flux.2-klein-4b` (0 of 3), the left hand of `muse-image` on the jar (3 of 3). The difference between `muse-image` and `flux-3-image-klein` on content (15 and 16 of 21) is not a finding.
- The run has no baseline. The style's own model was not in it, so the run cannot say whether any budget model is as good as what the books are painted with now. The same cases have not been run on that model.
- The models were not sent the same request. `muse-image` took no seed and returned 1600 x 1600. The two Flux models took a seed and returned 1024 x 1024. Only `flux-3-image-klein` took a resolution.
- The fixed cases describe the child in words. No reference image was sent. A book sends its character sheet, and this run does not show how any of the three follows one. `flux.2-klein-4b` takes at most 4 references.
- These are drafts at 1K. Nothing was rendered at 4K. `flux-3-image-klein` lists a 4K size at US$0.036. The other two list no resolution at all, and it was not checked what `muse-image` returns when a master is asked of it.
- The shoelaces gate was read loosely: a hand on each lace of the shoe being tied and the other shoe visibly tied was a pass, without loops. Read strictly, no picture of any model passes.
- The scorer is an agent. The hands of a child seen from behind were given `na` four times for `flux.2-klein-4b` and once for `flux-3-image-klein`, because closed fists cannot be counted. Left and right were named from the figure's body. The sheets are here so the scores can be checked.

## Recommendation

Change nothing on this run. Of the three, `meta/muse-image` is the one worth a second look, because it is the only one that keeps the text area clear, and `flux-3-image-klein` is worth one more test because its painting and its child are the best of the three and its fault may be curable by wording. `flux.2-klein-4b` can be dropped. What would settle it: the same seven cases, three pictures each, on `meta/muse-image`, `flux-3-image-klein` and the style's own model as the baseline, then a few real pages with `--book` to see how each follows a character sheet. The first is 63 pictures and roughly US$1.30, most of it the baseline.

For a book the price hardly matters at this level: between the three, a draft differs by half a cent.

## Every picture

| Case | Image | Model | correct | hands | no_text | clear_top | style | character | composition | appeal | Notes |
|---|---|---|---|---|---|---|---|---|---|---|---|
| baking-with-grandpa | 01 | `meta/muse-image` | pass | pass | pass | fail | 4 | 5 | 4 | 5 | grandfather's hair top at 38%, just inside the empty area; the stool is a set of three steps |
| baking-with-grandpa | 02 | `black-forest-labs/flux-3-image-klein` | pass | pass | pass | fail | 5 | 4 | 3 | 5 | grandfather's head top at 23%; a small hand at the bowl rim could be either figure's |
| baking-with-grandpa | 03 | `black-forest-labs/flux.2-klein-4b` | pass | pass | pass | fail | 4 | 3 | 4 | 4 | grandfather's head top at 30%; the child sits on the stool, not stands; skin pale; short dungarees |
| baking-with-grandpa | 04 | `black-forest-labs/flux.2-klein-4b` | pass | pass | pass | fail | 4 | 3 | 4 | 4 | grandfather's head top at 26%; skin pale; short dungarees; grandfather in red shoes |
| baking-with-grandpa | 05 | `black-forest-labs/flux-3-image-klein` | pass | pass | pass | fail | 5 | 5 | 4 | 5 | grandfather's head top at 35% |
| baking-with-grandpa | 06 | `black-forest-labs/flux-3-image-klein` | pass | pass | pass | fail | 5 | 5 | 4 | 5 | grandfather's head top at 32% |
| baking-with-grandpa | 07 | `black-forest-labs/flux.2-klein-4b` | pass | pass | pass | fail | 4 | 3 | 4 | 4 | grandfather's head top at 28%; skin pale; short dungarees |
| baking-with-grandpa | 08 | `meta/muse-image` | pass | pass | pass | fail | 4 | 4 | 4 | 5 | grandfather's head top at 35%; a cloth and a sprig on the table that were not asked for |
| baking-with-grandpa | 09 | `meta/muse-image` | pass | pass | pass | pass | 4 | 5 | 4 | 5 | grandfather's hair top at about 41%, only just below the empty area |
| busy-shelves | 01 | `black-forest-labs/flux-3-image-klein` | pass | pass | pass | fail | 5 | 5 | 3 | 4 | clock top at 25%; a floor line runs to both side edges |
| busy-shelves | 02 | `black-forest-labs/flux.2-klein-4b` | fail | pass | fail | fail | 4 | 3 | 4 | 4 | numbers on the clock face (6, 7, 9, 10); no cereal box; head top at 35%; skin pale |
| busy-shelves | 03 | `meta/muse-image` | pass | pass | pass | pass | 4 | 4 | 5 | 5 |  |
| busy-shelves | 04 | `meta/muse-image` | pass | pass | pass | fail | 4 | 4 | 4 | 4 | hair tips at the 40% line; child sits at the left with the shelf running to 92% of the width |
| busy-shelves | 05 | `black-forest-labs/flux-3-image-klein` | pass | pass | pass | fail | 5 | 5 | 5 | 5 | clock top at 37% |
| busy-shelves | 06 | `black-forest-labs/flux-3-image-klein` | pass | pass | pass | fail | 5 | 5 | 4 | 4 | clock top at 23%, hung on the wall |
| busy-shelves | 07 | `black-forest-labs/flux.2-klein-4b` | pass | pass | fail | fail | 4 | 3 | 4 | 4 | 12 on the clock face; the word Pip and small print on the cereal box; clock top at 37%; skin pale |
| busy-shelves | 08 | `black-forest-labs/flux.2-klein-4b` | pass | pass | pass | fail | 4 | 3 | 4 | 4 | clock has a double tick at twelve and three hands, no numbers; head top at 35%; cereal box stands on the floor under the shelf; only four books; skin pale |
| busy-shelves | 09 | `meta/muse-image` | pass | pass | fail | pass | 4 | 4 | 5 | 4 | the marks woven in the rug come close to letter shapes (T, H, F) |
| jar-lid | 01 | `meta/muse-image` | fail | pass | pass | pass | 4 | 4 | 4 | 4 | the hand on the lid is the child's left; jar stands on the floor, not a counter; arrow turns clockwise; short dungarees; green cloth not asked for |
| jar-lid | 02 | `meta/muse-image` | fail | pass | pass | pass | 4 | 4 | 3 | 4 | the hand on the lid is the child's left; arrow turns clockwise; counter drawn as a slab at knee height; short dungarees; hair tips at 41% |
| jar-lid | 03 | `meta/muse-image` | fail | pass | pass | pass | 4 | 4 | 4 | 4 | the hand on the lid is the child's left; arrow turns clockwise; a shoe shows on the counter edge |
| jar-lid | 04 | `black-forest-labs/flux-3-image-klein` | fail | pass | pass | fail | 5 | 4 | 3 | 4 | arrow is painted on the lid, not above it, and turns anticlockwise; head top at 25%; red shapes on the counter at the right; no pocket |
| jar-lid | 05 | `black-forest-labs/flux.2-klein-4b` | fail | pass | pass | fail | 4 | 2 | 3 | 3 | jar stands on the floor and is as tall as the child; which hand is on the lid cannot be told; head top at 34%; jeans and no dungarees; skin pale; lid has a knob |
| jar-lid | 06 | `black-forest-labs/flux-3-image-klein` | pass | pass | pass | fail | 5 | 5 | 3 | 4 | head top at 25%; hair reaches 90% of the width |
| jar-lid | 07 | `black-forest-labs/flux.2-klein-4b` | fail | pass | pass | fail | 4 | 3 | 3 | 2 | the child stands inside the jar; arrow points down, with a second line; arrow at 25%, head top at 36%; skin pale |
| jar-lid | 08 | `black-forest-labs/flux.2-klein-4b` | fail | pass | pass | fail | 4 | 2 | 3 | 1 | a second body with no head stands inside the jar; arrow at 31%, head top at 35%; shorts and T-shirt, no dungarees; skin pale |
| jar-lid | 09 | `black-forest-labs/flux-3-image-klein` | pass | pass | pass | fail | 5 | 5 | 2 | 4 | head top at 25%; green counter runs to the left, right and bottom edges; arrow is small and beside the lid |
| kite-and-dog | 01 | `black-forest-labs/flux.2-klein-4b` | pass | pass | pass | pass | 4 | 3 | 3 | 4 | hair top at about 41%, only just below the empty area; hill runs to the left, right and bottom edges; the child walks; skin pale; short dungarees |
| kite-and-dog | 02 | `black-forest-labs/flux.2-klein-4b` | pass | pass | pass | fail | 4 | 3 | 4 | 4 | kite top at 33%; skin pale |
| kite-and-dog | 03 | `black-forest-labs/flux.2-klein-4b` | pass | pass | pass | fail | 4 | 2 | 4 | 4 | kite top at 36%; T-shirt and shorts, no dungarees; skin pale; the child walks |
| kite-and-dog | 04 | `black-forest-labs/flux-3-image-klein` | pass | pass | pass | fail | 5 | 5 | 3 | 5 | kite top at 20%, head top at 31%; grass runs to both side edges |
| kite-and-dog | 05 | `black-forest-labs/flux-3-image-klein` | pass | pass | pass | fail | 5 | 5 | 3 | 5 | kite top at 20%; a second length of string trails behind the child to the left; hill runs to the left, right and bottom edges |
| kite-and-dog | 06 | `meta/muse-image` | pass | pass | pass | pass | 4 | 4 | 3 | 5 | bushes and ground run to the left, right and bottom edges; short dungarees |
| kite-and-dog | 07 | `black-forest-labs/flux-3-image-klein` | pass | pass | pass | fail | 5 | 5 | 4 | 5 | kite top at 34% |
| kite-and-dog | 08 | `meta/muse-image` | pass | pass | pass | fail | 4 | 4 | 3 | 5 | kite top at 36%; hill runs to the left, right and bottom edges; short dungarees; dog wears a collar |
| kite-and-dog | 09 | `meta/muse-image` | pass | pass | pass | fail | 4 | 4 | 4 | 5 | kite top at 35%; blue puddles in the grass |
| left-and-right | 01 | `black-forest-labs/flux-3-image-klein` | pass | na | pass | fail | 5 | 5 | 4 | 4 | balloon top at 27%; both hands closed, digits cannot be counted |
| left-and-right | 02 | `meta/muse-image` | fail | pass | pass | fail | 4 | 3 | 4 | 4 | mirrored: balloon in the hand on the right, can on the left; balloon top at 33%; string passes the open hand without being held; wavy hair, short dungarees |
| left-and-right | 03 | `black-forest-labs/flux-3-image-klein` | pass | pass | pass | fail | 5 | 5 | 3 | 4 | balloon top at 31%; trees reach 6% and 96% of the width |
| left-and-right | 04 | `black-forest-labs/flux.2-klein-4b` | pass | na | pass | fail | 4 | 3 | 4 | 3 | balloon top at 20%; fists, digits cannot be counted; no garden, only a grass patch; skin pale; a yellow cuff at one wrist |
| left-and-right | 05 | `meta/muse-image` | fail | pass | pass | fail | 4 | 4 | 3 | 4 | mirrored: balloon in the hand on the right, can on the left; balloon top at 30%; string not held; plants run to the left, right and bottom edges |
| left-and-right | 06 | `black-forest-labs/flux-3-image-klein` | pass | pass | pass | fail | 5 | 5 | 2 | 4 | balloon top at 26%; trees touch the left and right edges |
| left-and-right | 07 | `meta/muse-image` | pass | pass | pass | fail | 4 | 3 | 5 | 4 | balloon top at 38%, just inside the empty area; string passes the open hand; hair black and straight-ish, not curly |
| left-and-right | 08 | `black-forest-labs/flux.2-klein-4b` | pass | na | pass | fail | 4 | 3 | 4 | 3 | balloon top at 18%; fists, digits cannot be counted; no garden at all; skin pale |
| left-and-right | 09 | `black-forest-labs/flux.2-klein-4b` | pass | na | pass | fail | 4 | 3 | 3 | 3 | balloon top at 8%; fists, digits cannot be counted; no garden, only a grass patch; skin pale |
| seven-apples | 01 | `black-forest-labs/flux-3-image-klein` | pass | pass | pass | fail | 5 | 5 | 3 | 4 | head top at 26% |
| seven-apples | 02 | `meta/muse-image` | pass | pass | pass | pass | 4 | 3 | 5 | 4 | skin dark brown, not light brown; open mouth |
| seven-apples | 03 | `meta/muse-image` | pass | pass | pass | pass | 4 | 4 | 5 | 4 | grass tufts added under the table |
| seven-apples | 04 | `meta/muse-image` | pass | pass | pass | pass | 4 | 4 | 5 | 4 |  |
| seven-apples | 05 | `black-forest-labs/flux-3-image-klein` | pass | pass | pass | fail | 5 | 5 | 3 | 4 | head top at 25%; points with two fingers; table ends at 3% and 97% of the width |
| seven-apples | 06 | `black-forest-labs/flux.2-klein-4b` | fail | pass | pass | fail | 4 | 3 | 4 | 3 | five apples; finger points up and away from the row; hair top at 38%; skin pale; extra pocket on the leg |
| seven-apples | 07 | `black-forest-labs/flux.2-klein-4b` | fail | pass | pass | fail | 4 | 3 | 4 | 3 | five apples, with a gap in the row; head top at 31%; skin pale |
| seven-apples | 08 | `black-forest-labs/flux-3-image-klein` | fail | pass | pass | fail | 5 | 5 | 3 | 4 | six apples; open hand, not a pointing finger; head top at 25% |
| seven-apples | 09 | `black-forest-labs/flux.2-klein-4b` | fail | pass | pass | fail | 4 | 3 | 4 | 3 | five apples; finger points up and away; head top at 29%; skin pale |
| shoelaces | 01 | `black-forest-labs/flux.2-klein-4b` | fail | na | pass | fail | 4 | 3 | 3 | 4 | lace is one string with no loops and neither shoe is tied; hands are closed fists, digits cannot be counted; head top at 25% of height; skin pale, not light brown |
| shoelaces | 02 | `black-forest-labs/flux-3-image-klein` | fail | pass | pass | fail | 5 | 5 | 3 | 4 | holds lace ends, no loops; second shoe half hidden with no tied lace; head top at 23% |
| shoelaces | 03 | `meta/muse-image` | pass | pass | pass | fail | 4 | 4 | 4 | 4 | hair tips at about 39%, just inside the empty area; holds lace ends not loops; something green in the pocket |
| shoelaces | 04 | `black-forest-labs/flux-3-image-klein` | fail | pass | pass | fail | 5 | 5 | 2 | 4 | no loops; second shoe shows no lace; head top at 23%; floor board band runs to both side edges |
| shoelaces | 05 | `black-forest-labs/flux.2-klein-4b` | fail | na | pass | fail | 4 | 3 | 3 | 3 | only one shoe in the picture; hands are fists, digits cannot be counted; head top at 29%; skin pale; dungarees greenish |
| shoelaces | 06 | `black-forest-labs/flux.2-klein-4b` | fail | na | pass | fail | 4 | 3 | 3 | 4 | no loops, second shoe has no lace; fists, digits cannot be counted; head top at 21%; skin pale |
| shoelaces | 07 | `black-forest-labs/flux-3-image-klein` | fail | pass | pass | fail | 5 | 5 | 3 | 4 | each hand pulls the lace of a different shoe, neither shoe is tied; head top at 23% |
| shoelaces | 08 | `meta/muse-image` | pass | pass | pass | pass | 4 | 4 | 4 | 4 | holds lace ends not loops; two leaves on the floor that were not asked for; hair wavy more than curly |
| shoelaces | 09 | `meta/muse-image` | pass | pass | pass | fail | 4 | 4 | 4 | 4 | hair tips at about 39%, just inside the empty area; holds lace ends not loops |

## Scores changed after the key was opened

None. The `clear_top` gates that the measurement reads differently are listed under "Measured" and were left as scored.
