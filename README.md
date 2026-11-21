# book-factory

A repository for producing books from source files. The factory is the shared part: the build pipeline, the page templates, the printer and store requirements, and the decision records. A book is the part that changes per title: its text, its artwork, and the choices specific to it, such as trim size and printer.

The name follows the "software factory" idea: a title should go from source files to finished outputs by a repeatable process, and adding a second title should not mean repeating the work done for the first.

Each book is built into two outputs:

- A print-ready PDF for a printer or print-on-demand service
- An EPUB for ebook stores

## Status (2026-11-21)

Nothing has been built yet. The repository holds research, decision records, and the planning files and first artwork for one book.

- The factory has one accepted decision (ADR 0001) and four proposed ones (ADRs 0002 to 0005) that await review.
- One book is in progress: [Helpful Little Tricks](books/helpful-little-tricks/README.md).
- The research so far covers picture books: fixed-layout EPUB and full-page artwork with bleed. Text-heavy books with reflowable EPUB have not been researched.

## Repository layout

| Path | Scope | Contents |
|---|---|---|
| [books/](books/) | One folder per book | Everything specific to a title: metadata, description, layouts, images, copy, open decisions, and book-specific research |
| [docs/](docs/README.md) | Factory | Documentation index and conventions |
| [docs/adrs/](docs/adrs/README.md) | Factory | Architecture decision records, one file per decision |
| [docs/research/](docs/research/README.md) | Factory | Dated research notes with sources |

A rule for placing new material: if it would be true for a second book, it belongs to the factory. If it is true only for one title, it belongs in that book's folder.

## Books

| Book | Kind | Stage |
|---|---|---|
| [Helpful Little Tricks](books/helpful-little-tricks/README.md) | Children's picture book | Planning. Four illustrations exist. Blocked on the artwork source question. |

A book folder currently looks like this. Folders for layouts, copy, and metadata do not exist yet; their names and formats are not decided.

```
books/helpful-little-tricks/
  README.md            What the book is, its lessons, and its status
  open-decisions.md    Decisions still pending for this book
  images/              Artwork
  research/            Dated research notes specific to this book
```

## The factory

### What belongs to the factory and what belongs to a book

| Factory (shared by all books) | Book (one per title) |
|---|---|
| Build pipeline for the print PDF and the EPUB | Text and artwork |
| Page templates | Order of pages, front and back matter |
| Printer profiles: bleed edges, color rules, PDF requirements | Choice of printer, binding, and trim size |
| Store requirements: image limits, accessibility metadata | Choice of ebook stores |
| Research notes and architecture decision records | Typeface, cover, ISBN |
| Validation: EPUBCheck, PDF checks | Its own open decisions and asset audit |

### Proposed pipeline

These are proposals, not agreed decisions. They were written while planning the first book, so some of their wording and figures are specific to it: ADR 0002 uses "lesson" as the unit of content, and ADR 0003 gives pixel sizes for an 8.5 x 8.5 in trim.

| ADR | Proposal |
|---|---|
| [0002](docs/adrs/0002-html-css-source-with-one-folder-per-lesson.md) | Author each book as HTML/CSS templates filled from data files, with one folder per unit of content |
| [0003](docs/adrs/0003-text-free-master-artwork-with-live-text.md) | Keep one text-free master image per page and set all text as live type |
| [0004](docs/adrs/0004-weasyprint-interior-pdf-per-printer-profile.md) | Render the interior PDF with WeasyPrint, one PDF per printer profile |
| [0005](docs/adrs/0005-fixed-layout-epub3-packaged-by-script.md) | Generate a fixed-layout EPUB 3 with a build script, validated by EPUBCheck |

### Research

Dated notes with sources, indexed in [docs/research/](docs/research/README.md):

- [Print requirements](docs/research/2026-11-21-print-requirements.md): KDP, IngramSpark, and Lulu
- [Ebook requirements](docs/research/2026-11-21-ebook-requirements.md): Apple Books, Kindle, Google Play Books, IngramSpark ebook, EPUB 3.3, accessibility
- [Tooling comparison](docs/research/2026-11-21-tooling-comparison.md): design apps and code libraries

Printer and store requirements change. Re-check the linked official pages before submitting files.

### Decision records

One file per decision, in [docs/adrs/](docs/adrs/README.md). ADR 0001 sets the convention: decisions go in ADRs, facts go in dated research notes, and pending decisions stay in an open-decisions list until they are made.

## Next steps

1. Accept or reject ADRs 0002 to 0005.
2. Answer the artwork source question for Helpful Little Tricks. See its [open decisions](books/helpful-little-tricks/open-decisions.md).
3. Build the pipeline against that book once its artwork question is answered.

## Contributing

- Add a book by creating a folder under `books/` with a `README.md`.
- Record a decision by adding an ADR. See [docs/adrs/README.md](docs/adrs/README.md).
- Record re-checked requirements as a new dated research note. Do not edit figures in an old note. See [docs/research/README.md](docs/research/README.md).
