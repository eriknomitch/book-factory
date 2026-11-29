# book-factory

A repository for producing books from source files. The factory is the shared part: the build pipeline, the page templates, the printer and store requirements, and the decision records. A book is the part that changes per title: its text, its artwork, and the choices specific to it, such as trim size and printer.

The name follows the "software factory" idea: a title should go from source files to finished outputs by a repeatable process, and adding a second title should not mean repeating the work done for the first.

Each book is built into two outputs:

- A print-ready interior PDF and cover PDF for each printer or print-on-demand service
- An EPUB and a cover image for ebook stores

## Status (2026-11-22)

The build exists and the first book has been through it from the first page to the cover.

- The factory builds an interior PDF and a cover PDF per printer profile, a fixed-layout EPUB, and an ebook cover from one set of source files, and checks them.
- Artwork is generated through an image API, reviewed, and stored as text-free masters. All text is live type.
- The first book is [Helpful Little Tricks](books/helpful-little-tricks/README.md). All 66 pages and its covers are built, and a top-down review of the book has been carried out. It waits on the owner's text and the owner's steps.
- ADRs 0001 to 0015 are accepted.
- A second book was started on 2026-11-24: [Erik Mooves In](books/erik-mooves-in/README.md), one continuous story. The owner approved its manuscript the same day, and all 32 pages and its covers were built. A story spread is a second unit of content beside the lesson ([ADR 0024](docs/adrs/0024-a-story-spread-as-a-second-unit-of-content.md)).
- A third book was made on 2026-11-28: [Brick Bot Puzzles](books/brick-bot-puzzles/README.md), four spatial puzzles with two toy robots built from bricks, in a new technical-drawing style ([ADR 0034](docs/adrs/0034-a-technical-drawing-art-style.md)). Its puzzles are proved and laid out by a script before they are drawn ([ADR 0036](docs/adrs/0036-puzzle-pictures-laid-out-by-arithmetic.md)). All 24 pages and its covers are built.
- A fourth book was made on 2026-11-29: [Three Knocks](books/three-knocks/README.md), a story in five chapters for readers of six to nine. Each chapter stops one word short, and the child finds the word by solving small puzzles that each have one letter for an answer ([ADR 0037](docs/adrs/0037-three-knocks-a-story-whose-chapters-end-one-word-short.md)). A spread of letter puzzles is a third unit of content, and the build proves each puzzle's answer ([ADR 0038](docs/adrs/0038-a-spread-of-letter-puzzles-as-a-third-unit-of-content.md)).
- Not built yet: CMYK output for IngramSpark. The research covers picture books only; text-heavy books with reflowable EPUB have not been researched.

![Helpful Little Tricks spreads](books/helpful-little-tricks/previews/contact-sheet.jpg)

## Repository layout

| Path | Scope | Contents |
|---|---|---|
| [books/](books/) | One folder per book | Everything specific to a title: text, artwork, type, page order, open decisions, progress log, and book-specific research |
| [factory/](factory/) | Factory | Build code, page templates, and printer profiles |
| [styles/](styles/README.md) | Factory | Art styles that books share: the painting technique in words, the paper sheet and colour |
| [image-models.yaml](image-models.yaml) | Factory | The image models: one for drafts, one for what is printed, and the list that comparisons and benchmarks run |
| [benchmarks/](benchmarks/README.md) | Factory | Tests of image models and prompt wording: the fixed cases, the spend ledger, and the runs that were written up |
| [docs/](docs/README.md) | Factory | Documentation index and conventions |
| [docs/producing-a-book.md](docs/producing-a-book.md) | Factory | The runbook: the working loop, the artwork review checklist, and what the build checks |
| [docs/adrs/](docs/adrs/README.md) | Factory | Architecture decision records, one file per decision |
| [docs/research/](docs/research/README.md) | Factory | Dated research notes with sources |

A rule for placing new material: if it would be true for a second book, it belongs to the factory. If it is true only for one title, it belongs in that book's folder.

## Building

```
python3 -m factory.build helpful-little-tricks
```

This writes the PDFs, the EPUB, the ebook cover, and a check report to `build/helpful-little-tricks/`, and preview images to the book's `previews/` folder. It needs WeasyPrint, EPUBCheck, and poppler; see [Producing a book](docs/producing-a-book.md).

## Working with a coding agent

The repository is set up so that a coding agent can carry a book forward from one prompt. [AGENTS.md](AGENTS.md) tells the agent what it may decide alone and what it must stop for. Each book's `progress.md` is where it logs what it did and what it needs from the owner.

Four procedures are kept as skills in `.claude/skills/`, each with its scripts:

| Skill | What it does |
|---|---|
| [review-book](.claude/skills/review-book/SKILL.md) | Reviews a book from the top down in four stages, with a plan the owner approves |
| [read-aloud](.claude/skills/read-aloud/SKILL.md) | Tries a book on a reader: an agent that has not seen how the book was made reads it aloud as a persona, such as a parent reading to a child of four, and reports what it predicts both of them do at every opening |
| [benchmark-images](.claude/skills/benchmark-images/SKILL.md) | Compares image models or prompt wording on fixed cases, scored blind |
| [create-image](.claude/skills/create-image/SKILL.md) | Makes a one-off image that belongs to no book |

## Books

| Book | Kind | Stage |
|---|---|---|
| [Erik Mooves In](books/erik-mooves-in/README.md) | Children's picture book, one story | All 32 pages and the covers are built, from a manuscript the owner approved. Waiting on the owner's look and steps. See its [progress log](books/erik-mooves-in/progress.md). |
| [Three Knocks](books/three-knocks/README.md) | Children's chapter story with letter puzzles, ages 6 to 9 | All 36 pages and the covers are built. Waiting on the owner's text, look and steps. See its [progress log](books/three-knocks/progress.md). |
| [Brick Bot Puzzles](books/brick-bot-puzzles/README.md) | Children's puzzle book, four spatial puzzles | All 24 pages and the covers are built. Waiting on the owner's text, look and steps. See its [progress log](books/brick-bot-puzzles/progress.md). |
| [Helpful Little Tricks](books/helpful-little-tricks/README.md) | Children's picture book | All 66 pages and the covers are built. A top-down review has been carried out. Waiting on the owner's text and steps. See its [progress log](books/helpful-little-tricks/progress.md). |

## The factory

### What belongs to the factory and what belongs to a book

| Factory (shared by all books) | Book (one per title) |
|---|---|
| Build pipeline for the print PDF and the EPUB | Text and artwork |
| Page templates | Order of pages, front and back matter |
| Printer profiles: bleed edges, color rules, PDF requirements | Choice of printer, binding, and trim size |
| Store requirements: image limits, accessibility metadata | Choice of ebook stores |
| Research notes and architecture decision records | Typeface, cover text and pictures, ISBN |
| Cover geometry per printer | Its own open decisions and research |
| Validation: EPUBCheck, PDF checks | |

### Pipeline

Accepted on 2026-11-22. ADRs 0002 and 0003 were written while planning the first book, so some of their wording and figures are specific to it: ADR 0002 uses "lesson" as the unit of content, and ADR 0003 gives pixel sizes for an 8.5 x 8.5 in trim.

| ADR | Decision |
|---|---|
| [0002](docs/adrs/0002-html-css-source-with-one-folder-per-lesson.md) | Author each book as HTML/CSS templates filled from data files, with one folder per unit of content |
| [0003](docs/adrs/0003-text-free-master-artwork-with-live-text.md) | Keep one text-free master image per page and set all text as live type |
| [0004](docs/adrs/0004-weasyprint-interior-pdf-per-printer-profile.md) | Render the interior PDF with WeasyPrint, one PDF per printer profile |
| [0005](docs/adrs/0005-fixed-layout-epub3-packaged-by-script.md) | Generate a fixed-layout EPUB 3 with a build script, validated by EPUBCheck |
| [0006](docs/adrs/0006-agents-decide-under-delegation.md) | Let an agent make a book's decisions, record each one, and stop only for a short list of things |
| [0007](docs/adrs/0007-generated-artwork-through-an-image-api.md) | Generate artwork through an image API, draft small, review, then render at print size |

### Research

Dated notes with sources, indexed in [docs/research/](docs/research/README.md):

- [Print requirements](docs/research/2026-11-21-print-requirements.md): KDP, IngramSpark, and Lulu
- [Ebook requirements](docs/research/2026-11-21-ebook-requirements.md): Apple Books, Kindle, Google Play Books, IngramSpark ebook, EPUB 3.3, accessibility
- [Tooling comparison](docs/research/2026-11-21-tooling-comparison.md): design apps and code libraries
- [Build environment](docs/research/2026-11-22-build-environment.md): what runs in a cloud session and what was tested
- [Image generation APIs](docs/research/2026-11-22-image-generation-apis.md): models compared, and what was measured
- [Covers, costs, and store rules](docs/research/2026-11-22-covers-costs-and-store-rules.md): cover sizes, printing cost, rules on AI-generated content, ISBNs
- [Simulated readers](docs/research/2026-11-28-simulated-readers.md): walkthrough methods, how picture books are tested, and how far a language model can stand in for a reader
- [Reading aloud to children](docs/research/2026-11-28-reading-aloud-to-children.md): what children of one to eight do while being read to, and what adults do when they read

Printer and store requirements change. Re-check the linked official pages before submitting files.

### Decision records

One file per decision, in [docs/adrs/](docs/adrs/README.md). ADR 0001 sets the convention: decisions go in ADRs, facts go in dated research notes, and pending decisions stay in an open-decisions list until they are made.

## Next steps

1. The owner supplies the author name and the copyright line for Helpful Little Tricks, and looks through every spread. See the book's [progress log](books/helpful-little-tricks/progress.md).
2. Upload to each printer's previewer and order a printed proof.
3. Open the EPUB in Kindle Previewer and Apple Books.

## Contributing

- Add a book by creating a folder under `books/` with a `README.md`, a `book.yaml`, and a `progress.md`. The first book is the model.
- Record a decision by adding an ADR. See [docs/adrs/README.md](docs/adrs/README.md).
- Record re-checked requirements as a new dated research note. Do not edit figures in an old note. See [docs/research/README.md](docs/research/README.md).
