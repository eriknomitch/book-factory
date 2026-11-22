# 0006. Agents make book decisions under delegation

- Status: Accepted
- Date: 2026-11-22

## Context

The owner wants to start a book with one prompt and have a coding agent carry it to a publishable state with as little interaction as possible. Before this record, the repository told agents to stop and ask before building on a Proposed ADR and before creating new folders, and each book has a list of open decisions. An agent that follows those rules stops many times in a run.

On 2026-11-22 the owner accepted ADRs 0002 to 0005 and delegated the remaining decisions.

## Decision

An agent working on a book may make that book's open decisions itself, and may make factory decisions the work needs, without asking first.

- Each decision is recorded as an ADR with status Accepted, and states that it was made by an agent under this record.
- Each decision is listed in the book's `progress.md` on the day it is made, so the owner can review them in one place.
- The owner can reverse any of them. A reversal is a new ADR that supersedes the old one, as usual.

The agent still stops and asks for:

| Stop for | Why |
|---|---|
| Spending past the book's art budget (`art.budget_usd` in `book.yaml`) | It is the owner's money |
| The author name, copyright line, dedication, and any legal text | Only the owner knows them |
| ISBN, pricing, and store categories | Purchases and commercial choices |
| Uploading or submitting anything to a printer or store | Outward-facing and hard to reverse |
| Deleting or replacing artwork the owner made by hand | It cannot be regenerated |

## Alternatives considered

| Alternative | Why not |
|---|---|
| Keep asking before every decision | A long unattended run is not possible |
| Let the agent decide without a record | The owner could not see what was decided or why, and ADR 0001 requires a record |
| Put the delegation in each prompt | It would have to be repeated, and a prompt that forgets it stops the run |

## Consequences

- A run can go from prompt to built files without stopping, apart from the cases in the table.
- Decisions pile up faster than the owner reads them. `progress.md` is the review queue.
- An agent's choice of trim, typeface, or printer may not be the owner's. The cost of reversing one is a rebuild, and for artwork decisions a regeneration.
- AGENTS.md carries the short form of this record, because agents read that file first.

## Verification

Run on 2026-11-22: a two-lesson pilot was produced in one session after a single round of questions. ADRs 0007 to 0009 are the first decisions made under this record.
