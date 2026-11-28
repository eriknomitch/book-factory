# Image benchmarks

Tests of image models and of prompt wording, kept apart from every book. They belong to the factory: a finding about a model or a style is true for every book that uses it ([ADR 0030](../docs/adrs/0030-image-benchmarks-with-their-own-cases-and-ledger.md)).

To run one, use the `benchmark-images` skill in [.claude/skills/benchmark-images/](../.claude/skills/benchmark-images/SKILL.md). It runs the pictures with `python3 -m factory.art bench`, scores them blind against a [rubric](../.claude/skills/benchmark-images/references/rubric.md), and writes a scorecard here. The owner decides what follows from it.

## What is here

| File | What it is |
|---|---|
| [cases.yaml](cases.yaml) | The fixed cases: seven scenes, each built around something image models get wrong |
| [subject.txt](subject.txt) | The child of the fixed cases, in words. It takes the place of a book's `art/subject.txt`. |
| [layout.txt](layout.txt) | The composition rule of the fixed cases. It takes the place of a book's `art/layout.txt`. |
| [spend.csv](spend.csv) | Every benchmark picture and its cost. There is no cap. |
| `runs/<date>-<name>/` | One written-up run: `scorecard.md`, the sheets, `results.csv`, and `scores.csv` |

The pictures themselves are written to `build/benchmarks/`, which is not tracked.

## The fixed cases

| Case | Tests |
|---|---|
| `shoelaces` | Hands: two hands close up, with fingers that cross |
| `seven-apples` | Counting: an exact number of things, in a row |
| `jar-lid` | Arrows: a curved arrow that has to turn the right way |
| `left-and-right` | Left and right, on a figure seen from behind |
| `baking-with-grandpa` | Two figures of different sizes, and an adult who must stay below the empty area |
| `busy-shelves` | No text, in a room full of things that usually carry words and numbers |
| `kite-and-dog` | The empty area outdoors, where a sky wants to fill it, and an animal |

Every case also tests the empty area at the top, the style, and whether the child stays the same.

A case is painted in a style from [styles/](../styles/README.md), with the child of `subject.txt`, or with `--book` in a book's style with that book's characters and references. With a book, "the child" in a case is whoever the book's subject text describes.

Do not change the prompt of a case that a written-up run has used. Runs are compared over time through the cases. Add a case under a new id and note here which runs have it.

## Runs

| Run | Question | Finding |
|---|---|---|
| [2026-11-28 budget-models](runs/2026-11-28-budget-models/scorecard.md) | Which of the three cheapest models paints watercolor-pencil well enough to consider? | `meta/muse-image` is the only one that keeps the text area clear (20 of 21). `flux-3-image-klein` paints the best child and style and fills the text area (18 of 21). `flux.2-klein-4b` fails on counting and text. The style's own model was not in the run. |
| [2026-11-28 budget-models-gouache](runs/2026-11-28-budget-models-gouache/scorecard.md) | Does the finding hold in gouache, with a style reference image? | `meta/muse-image` is first again, with the same left-and-right faults. `flux-3-image-klein` copies the reference image's contents into the scene (6 of 21). `flux.2-klein-4b` outlines every shape. Still no baseline. |

All seven fixed cases were in both runs. On 2026-11-28 four pictures were made to test the tool (two cases, two models, US$0.04). They were not scored and are not a benchmark.

## Spending

Benchmark pictures are logged in `spend.csv` and count against no book's budget. The owner set no cap on 2026-11-28. `python3 -m factory.art bench-spend` prints the total, and `--dry-run` shows the size of a run before anything is sent.
