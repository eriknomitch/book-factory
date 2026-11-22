# 0007. Generated artwork through an image API

- Status: Accepted
- Date: 2026-11-22
- Decided by: an agent, under [0006](0006-agents-decide-under-delegation.md)
- Depends on: [0003](0003-text-free-master-artwork-with-live-text.md)

## Context

The first book's existing illustrations cannot be printed as they are: they are too small, have the headline painted in, and have no background for bleed ([asset audit](../../books/helpful-little-tricks/research/2026-11-21-asset-audit.md)). The cover PSD was inspected on 2026-11-22 and holds no larger or text-free source either. The owner's answer to the artwork source question was to regenerate all of it.

A book of 30 lessons needs about 65 full-page illustrations of the same child in the same style. Image APIs that take reference images and return print-size output are compared in the [image generation note](../research/2026-11-22-image-generation-apis.md).

## Decision

Illustrations are generated with an image model through the OpenRouter image API, by `factory/art.py`, and reviewed before they become masters.

- The default model is `google/gemini-nano-banana-2.1`. A book can name another in `book.yaml`.
- Every request carries the book's style text, the page's own prompt, a composition rule that keeps the headline area empty, and the book's reference images. For the first book the references are a character sheet and two of the original illustrations.
- A page is drafted at 1K, reviewed, and then re-rendered at 4K with the approved draft as a reference. The 4K image is reviewed again.
- A reviewed 4K image is promoted to a master: resized to the book's master size and saved as a JPEG at quality 95 in the lesson folder. Masters are tracked in Git LFS.
- Drafts and rejected candidates stay under `build/` and are not tracked.
- Every request is logged with its cost in the book's `art/spend.csv`. The tool refuses to call the API when the book's budget is used up.
- Arrows, highlights, and other marks that carry the lesson are painted by the model and checked by eye, using the review checklist in [Producing a book](../producing-a-book.md).

## Alternatives considered

| Alternative | Why not |
|---|---|
| Commission an illustrator | Slower and far more expensive than the budget for a first edition. It remains the fallback if generated art does not hold up in a printed proof. |
| Upscale and extend the existing images | Does not remove the painted text, and the two left-hand pages draw the hand in a way that contradicts the lesson |
| Generate at 4K from the start | Costs about twice as much per attempt, and most attempts are discarded |
| Draw lesson marks (arrows, highlights) as vector shapes over the art | Guarantees direction but looks pasted on. Reconsider if models keep getting directions wrong. |
| Call a model vendor's API directly | OpenRouter reaches several vendors with one key, which the owner chose so models can be compared |

## Consequences

- The artwork blocker is removed. Any page can be redone for about 20 US cents.
- The same prompt gives a different picture each time. The master file is the record, not the prompt.
- Review by eye is required for every page. A script cannot tell whether a lid turns the right way.
- Masters are JPEG, not lossless. They are saved once from the model's PNG and never re-saved.
- The model, its price, and the API will change. The note above carries the date it was checked.
- Stores have rules about AI-generated content. KDP asks publishers to declare it. This was not researched and is listed in the book's open decisions.

## Verification

Run on 2026-11-22 for five pages of Helpful Little Tricks. The child and the painting style held across all five. Three art-direction faults were caught in draft review and fixed by changing the prompt. Cost and attempt counts are in the book's `progress.md`. Not run: a printed proof.
