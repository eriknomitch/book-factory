# 0031. Image models in one file, with a draft model and a quality model

- Status: Accepted
- Date: 2026-11-28
- Decided by: the owner. The file's place and the override rules were decided by an agent, under [0006](0006-agents-decide-under-delegation.md).

## Context

The image models were named in three places. Each of the four styles carried the same `model` line in its `style.yaml` ([ADR 0028](0028-art-styles-shared-across-books.md)). `factory/art.py` carried a default model and the list that `compare` and `bench` run ([ADR 0030](0030-image-benchmarks-with-their-own-cases-and-ledger.md)). A change of model meant four files and a constant.

One model painted both the 1K draft and the 4K render. A draft is looked at and usually thrown away or repainted, so it does not need the model that paints what is printed. Two benchmarks of cheaper models were run on 2026-11-28 ([budget-models](../../benchmarks/runs/2026-11-28-budget-models/scorecard.md), [budget-models-gouache](../../benchmarks/runs/2026-11-28-budget-models-gouache/scorecard.md)).

## Decision

The image models are named in [image-models.yaml](../../image-models.yaml) at the root of the repository, and nowhere else. The owner set the first two values:

| Key | Value | Used by |
|---|---|---|
| `quality-model` | `google/gemini-nano-banana-2.1` | `finalize`, and the default of `generate` and `model` |
| `draft-model` | `meta/muse-image` | `page` |
| `compare-models` | the eleven models of the owner's list, unchanged | `compare` and `bench`, without `--models` |

- The `model` line is removed from every `style.yaml`. A style no longer holds a model. This replaces that part of [ADR 0028](0028-art-styles-shared-across-books.md); the rest of 0028 stands.
- A style may still set `model` or `draft_model` in its `style.yaml`, and a book `art.model` or `art.draft_model` in its `book.yaml`. The book's wins, then the style's, then the file. None is set today.
- `--model` on `page`, `finalize`, and `generate` still wins over all of them for one call.
- The file is at the root, beside `styles/` and `benchmarks/`, because all three read it and it is the owner's to change.
- Changing a value in the file because of a benchmark is the owner's decision, as a style's model was.

## Alternatives considered

| Alternative | Why not |
|---|---|
| Keep the model in each style and add a `draft_model` line beside it | Eight lines in four files that all say the same thing. |
| Put the file in `factory/`, beside `profiles.yaml` | It is not build code, and the owner changes it. The root is where it is found. |
| Choose the model by resolution (1K the draft model, 4K the quality model) | A draft model may not take a resolution at all: `meta/muse-image` does not. The command says what the picture is for. |
| Let a book's `art.model` change its draft model too | A book that needs another model for print has not said anything about its drafts. |

## Consequences

- One line changes a model for every style and book.
- A draft and its 4K render are now painted by different models. `finalize` sends the draft as the first reference and asks for the same picture, so the composition follows the draft, and the render is the quality model's hand. The render was already reviewed as a new painting; that review matters more now.
- A draft no longer shows how the quality model paints the style. A page that needs that is drafted with `--model`.
- Both benchmarks found left-and-right faults in `meta/muse-image`. A draft of a page where left and right carry the lesson needs that looked at before it is rendered.
- Masters that exist are not changed. Nothing is repainted because of this decision.

## Verification

- The settings of both books were read with the new code: quality model `google/gemini-nano-banana-2.1`, draft model `meta/muse-image`.
- The draft request of a page of Helpful Little Tricks was assembled for `meta/muse-image` without sending it: the model accepts the page's three references and the 1:1 aspect ratio.
- `python3 -m factory.art model` with no id printed the quality model, and every relative link resolves (`just links`).
- Not run: neither book was built after the change. The owner said to skip the builds. The build reads the same settings through `load_config`, and the paper and its colour are untouched.
- Not run: no draft was painted with the draft model and rendered with the quality model. The first page drawn this way is the test.
