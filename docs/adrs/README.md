# Architecture decision records

One file per decision. A record states the context, the decision, and the consequences, and links to the research it relies on.

## Index

| ADR | Title | Status | Date |
|---|---|---|---|
| [0001](0001-record-architecture-decisions.md) | Record architecture decisions | Accepted | 2026-11-21 |
| [0002](0002-html-css-source-with-one-folder-per-lesson.md) | HTML/CSS source with one folder per lesson | Proposed | 2026-11-21 |
| [0003](0003-text-free-master-artwork-with-live-text.md) | Text-free master artwork with live text | Proposed | 2026-11-21 |
| [0004](0004-weasyprint-interior-pdf-per-printer-profile.md) | WeasyPrint interior PDF per printer profile | Proposed | 2026-11-21 |
| [0005](0005-fixed-layout-epub3-packaged-by-script.md) | Fixed-layout EPUB 3 packaged by script | Proposed | 2026-11-21 |

## Statuses

| Status | Meaning |
|---|---|
| Proposed | Recommended, not yet agreed. Do not build on it without confirming. |
| Accepted | Agreed and in effect. |
| Rejected | Considered and declined. Kept for the record. |
| Superseded | Replaced by a later ADR, which is linked from the record. |

## Adding a record

1. Copy [template.md](template.md) to `NNNN-short-title.md`, using the next unused number.
2. Fill in every section. Keep it to one decision.
3. Add a row to the index above.
4. If the decision resolves an entry in a book's `open-decisions.md` (under `books/<book>/`), remove that entry.

## Rules

- Numbers are never reused or renumbered.
- An accepted record is not edited to change its decision. Write a new record and mark the old one "Superseded by NNNN."
- Fixing a typo or a broken link in an accepted record is fine.
- Facts and figures belong in [research notes](../research/README.md). Link to them.
