# 0020. Books are reviewed from the top down in four stages, with a skill

- Status: Accepted
- Date: 2026-11-22
- Decided by: the owner, who asked for the skill

## Context

The first book was finished in draft and passed every check the build could run. The owner then asked for a review of it from the top down, in four stages, judged from the side of the people who meet the book. The review changed the book's order, its ending, its cover, and what every page carries. None of that would have been found by the build. What was done, and in what order, is in that review's [folder](../../books/helpful-little-tricks/reviews/README.md).

The owner asked that the process be kept as a skill that works for any book in `books/`, with nothing in it that belongs to the first book.

## Decision

A book is reviewed with the skill in `.claude/skills/review-book/`, in four stages, each finished before the next:

1. The concept and the book as a whole: a written review and a plan. Nothing in the book changes, and the owner approves the plan.
2. The top-level changes.
3. The parts, one by one.
4. The small details.

Each review is filed in the book's folder as `reviews/YYYY-MM-DD-topic/`, with four files: the owner's request word for word, the data the review rests on, the review and plan with the owner's answers, and the outcome. A review is not rewritten once its plan is approved.

The skill holds the process, templates for the four documents, and scripts for reading a book through, printing its words, measuring room on a page, rendering a few pages quickly, looking closely at a master, scanning the kerning, and checking links. It holds nothing about any one book.

## Alternatives considered

| Alternative | Why not |
|---|---|
| Add the process to the runbook | The runbook says how pages are produced. A review is a different job with its own order, and the runbook is already long. |
| Put the scripts in `factory/` | They are aids for a reviewer, not part of the build. They read the book through `factory/book.py` and can live beside the instructions that say when to use them. |
| Leave it to each prompt | The order of the stages and the rule against early detail work are what made the first review work, and both are easy to drop. |

## Consequences

- The skill's scripts depend on `factory/book.py`, `factory/build.py`, and `factory/checks.py`. A change to the page model may break one. The skill says to fix the script and carry on.
- The skill does not widen what an agent may decide. `AGENTS.md` still governs.
- A cloud session loads the skill only if Claude Code loads project skills from `.claude/skills/` there. That has not been seen in a fresh session.

## Verification

On 2026-11-22 each script was run against the first book and ran without error. `art_room.py` gave the same picture positions the review had measured, and `kerning_scan.py` found no fault left on a page where kerning is on. The skill has not yet been used to review a second book, and has not been run from start to finish by an agent that did not write it.
