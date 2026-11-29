# Documentation

Documentation shared by every book in the factory. Documentation for a single book is in its folder under [books/](../books/).

## Layout

| Path | Contents | When to edit |
|---|---|---|
| [adrs/](adrs/README.md) | Architecture decision records: one file per decision, numbered, never renumbered | Add a new record when a decision is made or reversed |
| [research/](research/README.md) | Dated research notes: facts gathered from official documentation, with sources | Add a new dated note when requirements are re-checked; do not rewrite old notes |
| [producing-a-book.md](producing-a-book.md) | The runbook: how a book goes from its folder to built files, the artwork review checklist, and what the build checks | Edit when the process or the tools change |
| `books/<book>/open-decisions.md` | Decisions that are still pending for one book, with the options and constraints for each | Remove an entry when it becomes an ADR |
| `books/<book>/reviews/` | Dated reviews of one whole book: the owner's request, the data, the review and plan, and the outcome | Add a folder for each review. Do not rewrite a review once its plan is approved. |
| [../.claude/skills/review-book/](../.claude/skills/review-book/SKILL.md) | The skill that carries out a review, with its document templates and scripts | Edit when the review process changes |
| `books/<book>/readings/` | Dated mock read-throughs of one book by a persona: the persona, the transcript, the marks, and the report | Add a folder for each reading. Do not edit a transcript. |
| [../.claude/skills/read-aloud/](../.claude/skills/read-aloud/SKILL.md) | The skill that reads a book aloud as a persona and reports what it predicts, with the reader's brief, the marks, a reference of listeners by age, and its scripts | Edit when the procedure or the marks change. Add to its `references/calibration.md` when a real reading shows a prediction was wrong. |
| [../.claude/skills/benchmark-images/](../.claude/skills/benchmark-images/SKILL.md) | The skill that benchmarks image models and wording and tests pictures, with its rubric, scorecard template, and tally script | Edit when the benchmark procedure or the rubric changes |
| [../benchmarks/](../benchmarks/README.md) | The fixed benchmark cases, the benchmark spend ledger, and the runs that were written up | Add a run's scorecard and a row to its table after each benchmark |

## Conventions

- Research notes record facts and where they came from. They do not make decisions.
- ADRs record a decision, its context, and its consequences. They link to the research they rely on instead of repeating it.
- Printer and store requirements change. Every research note carries the date it was checked. Re-check the linked official pages before submitting files.
- A fact that could not be confirmed against an official source is listed under "Not verified" in the note it belongs to.

## Current state (2026-11-22)

- Research is filed for print requirements, ebook requirements, tooling, the build environment, image generation APIs, a re-check of the cloud session, and cover sizes, printing cost, and store rules.
- ADRs 0001 to 0019 are recorded. 0006 lets an agent make a book's decisions and record them. 0011 to 0015 are decisions for Helpful Little Tricks: its lessons, printers, ebook stores, cover, and how its AI-generated artwork is declared. 0016 to 0019 came from the top-down review of that book: 0016 replaces 0011 and 0018 replaces 0014, 0017 lets the build set words on pictures, and 0019 numbers each lesson and gives its second page a line for the child. 0020 says how a book is reviewed.
- Art styles that books share are in `styles/` at the repository root ([ADR 0028](adrs/0028-art-styles-shared-across-books.md)). Both books use `watercolor-pencil`.
- The image models are in `image-models.yaml` at the repository root ([ADR 0031](adrs/0031-image-models-in-one-file.md)): one for drafts, one for what is printed, and the list that comparisons and benchmarks run.
- The build is in `factory/` at the repository root. It makes an interior PDF and a cover PDF per printer profile, a fixed-layout EPUB, and an ebook cover image, and runs the checks listed in the runbook.
- One book is in progress: [Helpful Little Tricks](../books/helpful-little-tricks/README.md). All 66 pages and the covers are built, and a top-down [review](../books/helpful-little-tricks/reviews/README.md) of it has been carried out. It waits on the owner's text and the owner's steps. See its [progress.md](../books/helpful-little-tricks/progress.md).
- A second book was started on 2026-11-24: [Erik Mooves In](../books/erik-mooves-in/README.md). ADR 0024 adds a story spread as a second unit of content. ADR 0025 gives the book the first book's format, ADR 0026 records its story, characters, and painting style, and ADR 0027 its cover. All 32 pages and the covers are built. See its [progress.md](../books/erik-mooves-in/progress.md).
- A third book was made on 2026-11-28: [Brick Bot Puzzles](../books/brick-bot-puzzles/README.md). ADR 0034 adds the `technical-drawing` art style, ADR 0035 records the book's puzzles and format, and ADR 0036 says that a picture which carries a puzzle is laid out by a script before it is rendered. All 24 pages and the covers are built. See its [progress.md](../books/brick-bot-puzzles/progress.md).
- A fourth book was made on 2026-11-29: [Three Knocks](../books/three-knocks/README.md). ADR 0037 records its story, its five last words and its format, and ADR 0038 adds a spread of letter puzzles as a third unit of content, with a check that works every answer out again. See its [progress.md](../books/three-knocks/progress.md).
- Not built: CMYK output for IngramSpark, a cover on Lulu's distribution template, Kindle text pop-ups, and anything for reflowable books.
