# Documentation

Documentation shared by every book in the factory. Documentation for a single book is in its folder under [books/](../books/).

## Layout

| Path | Contents | When to edit |
|---|---|---|
| [adrs/](adrs/README.md) | Architecture decision records: one file per decision, numbered, never renumbered | Add a new record when a decision is made or reversed |
| [research/](research/README.md) | Dated research notes: facts gathered from official documentation, with sources | Add a new dated note when requirements are re-checked; do not rewrite old notes |
| `books/<book>/open-decisions.md` | Decisions that are still pending for one book, with the options and constraints for each | Remove an entry when it becomes an ADR |

## Conventions

- Research notes record facts and where they came from. They do not make decisions.
- ADRs record a decision, its context, and its consequences. They link to the research they rely on instead of repeating it.
- Printer and store requirements change. Every research note carries the date it was checked. Re-check the linked official pages before submitting files.
- A fact that could not be confirmed against an official source is listed under "Not verified" in the note it belongs to.

## Current state (2026-11-21)

- Research is filed for print requirements, ebook requirements, and tooling.
- ADR 0001 is accepted. ADRs 0002 to 0005 are proposed and await review.
- One book is in progress: [Helpful Little Tricks](../books/helpful-little-tricks/README.md). Seven of its decisions are open. See its [open-decisions.md](../books/helpful-little-tricks/open-decisions.md).
- Nothing has been built yet.
