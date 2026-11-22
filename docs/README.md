# Documentation

Documentation shared by every book in the factory. Documentation for a single book is in its folder under [books/](../books/).

## Layout

| Path | Contents | When to edit |
|---|---|---|
| [adrs/](adrs/README.md) | Architecture decision records: one file per decision, numbered, never renumbered | Add a new record when a decision is made or reversed |
| [research/](research/README.md) | Dated research notes: facts gathered from official documentation, with sources | Add a new dated note when requirements are re-checked; do not rewrite old notes |
| [producing-a-book.md](producing-a-book.md) | The runbook: how a book goes from its folder to built files, the artwork review checklist, and what the build checks | Edit when the process or the tools change |
| `books/<book>/open-decisions.md` | Decisions that are still pending for one book, with the options and constraints for each | Remove an entry when it becomes an ADR |

## Conventions

- Research notes record facts and where they came from. They do not make decisions.
- ADRs record a decision, its context, and its consequences. They link to the research they rely on instead of repeating it.
- Printer and store requirements change. Every research note carries the date it was checked. Re-check the linked official pages before submitting files.
- A fact that could not be confirmed against an official source is listed under "Not verified" in the note it belongs to.

## Current state (2026-11-22)

- Research is filed for print requirements, ebook requirements, tooling, the build environment, image generation APIs, and a re-check of the cloud session.
- ADRs 0001 to 0010 are accepted. 0006 lets an agent make a book's decisions and record them.
- The build exists, in `factory/` at the repository root. It makes an interior PDF per printer profile and a fixed-layout EPUB, and runs the checks listed in the runbook.
- One book is in progress: [Helpful Little Tricks](../books/helpful-little-tricks/README.md). A pilot of two lessons is built. See its [progress.md](../books/helpful-little-tricks/progress.md).
- Not built: covers, CMYK output for IngramSpark, and anything for reflowable books.
