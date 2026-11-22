# 0023. A lower size limit for words on pictures

- Status: Accepted
- Date: 2026-11-22
- Decided by: the owner, who approved the plan of the [second-pass review](../../books/helpful-little-tricks/reviews/2026-11-22-second-pass/review.md) of Helpful Little Tricks. An agent chose the details, under [0006](0006-agents-decide-under-delegation.md).

## Context

[0017](0017-words-on-pictures-are-set-as-live-type.md) lets the build set words on a picture, where what the page teaches lives in letters. Each label is placed and sized by hand to fit the room the picture leaves. Nothing stopped a label from being made too small to read. In the first book, 17 of 55 labels were 13 pt or smaller, on the pages that depend on them most ([data](../../books/helpful-little-tricks/reviews/2026-11-22-second-pass/data.md)).

## Decision

A book may set `layout.label_min_pt` in its `book.yaml`. The build then warns about each label smaller than that size. It is a warning and not a failure.

## Alternatives considered

| Alternative | Why not |
|---|---|
| A failed check | Some pictures leave no room for a larger word, and the fix is then a new picture, which costs money. The build should say so without blocking the book. |
| One fixed size in the build code | The right size depends on the trim and on who reads the page. That belongs to the book. |
| No check, and a line in the runbook | The fault was made once already with the runbook open |

## Consequences

- A book that sets no limit gets no warnings.
- A warning that stays is a known fault. It should be listed in the book's `progress.md` with the reason.
- The limit is a point size. It does not judge contrast: a pale word on a pale picture still has to be looked at.

## Verification

Run on 2026-11-22 with `label_min_pt: 14` in Helpful Little Tricks: the build gave 17 warnings, one for each label under 14 pt, and failed no check. All 17 were then made 14 pt or larger and looked at on the page, and the build gave no warning.
