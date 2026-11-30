# Reviews of Helpful Little Tricks

Reviews of the whole book. Each review has its own folder, named `YYYY-MM-DD-topic`, and is not rewritten once its plan is approved. A later review gets a new folder.

A review is carried out with the `review-book` skill in [.claude/skills/review-book/](../../../.claude/skills/review-book/SKILL.md), which was written from the first review here ([ADR 0020](../../../docs/adrs/0020-books-are-reviewed-top-down-in-four-stages.md)).

A review judges and proposes. It makes no decision by itself: what is carried out is recorded as ADRs in [docs/adrs/](../../../docs/adrs/README.md) and in the book's [progress.md](../progress.md).

| Date | Review | Status |
|---|---|---|
| 2026-11-22 | [Top-down review and plan](2026-11-22-top-down/review.md) | Approved by the owner and carried out in four stages on 2026-11-22. See its [outcome](2026-11-22-top-down/outcome.md). |
| 2026-11-22 | [Second-pass review and plan](2026-11-22-second-pass/review.md) | Written after the lessons were re-ordered. Approved by the owner, with a different opening from the one proposed, and carried out the same day. See its [outcome](2026-11-22-second-pass/outcome.md). |
| 2026-11-29 | [Will-it-sell review and plan](2026-11-29-will-it-sell/review.md) | The owner asked for a bestselling book and gave freedom in advance. Carried out the same day: a new cover chosen by a blind test, a store listing, and four pictures painted again. See its [outcome](2026-11-29-will-it-sell/outcome.md). |

## What a review folder holds

| File | Contents |
|---|---|
| `review.md` | What works, what does not, what stays, and the plan |
| `prompt.md` | The owner's request, word for word |
| `data.md` | What was run, read, measured, and searched. Facts only, with a "Not verified" section. |
| `outcome.md` | Written when the plan has been carried out: what changed at each stage, what was left alone and why, and what is still open |

For the first review of 2026-11-22: [review.md](2026-11-22-top-down/review.md), [prompt.md](2026-11-22-top-down/prompt.md), [data.md](2026-11-22-top-down/data.md), [outcome.md](2026-11-22-top-down/outcome.md).

For the second pass of 2026-11-22: [review.md](2026-11-22-second-pass/review.md), [prompt.md](2026-11-22-second-pass/prompt.md), [data.md](2026-11-22-second-pass/data.md), [outcome.md](2026-11-22-second-pass/outcome.md).

For the will-it-sell review of 2026-11-29: [review.md](2026-11-29-will-it-sell/review.md), [prompt.md](2026-11-29-will-it-sell/prompt.md), [data.md](2026-11-29-will-it-sell/data.md), [outcome.md](2026-11-29-will-it-sell/outcome.md). Its folder also holds the two sheets of cover designs that were tested: [round 1](2026-11-29-will-it-sell/cover-test-round-1.jpg) and [round 2](2026-11-29-will-it-sell/cover-test-round-2.jpg).
