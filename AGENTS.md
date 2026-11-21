# AGENTS.md

This file provides guidance to coding agents when working in this repository.

## What this repository is

A "book factory": shared tooling and documentation for producing books, plus one folder per book. Each book is meant to be built into a print-ready PDF and an EPUB.

As of 2026-11-21 the repository contains only Markdown documents and PNG artwork. There is no code, no build, no linter, and no tests, so there are no commands to run. Do not assume WeasyPrint, EPUBCheck, or any other tool named in the docs is installed: none has been installed or tested for this project.

## Factory and book are separate

- `docs/` is the factory: material shared by every book (ADRs in `docs/adrs/`, research notes in `docs/research/`).
- `books/<book>/` holds everything specific to one title: its `README.md`, `open-decisions.md`, `images/`, and book-specific `research/`.

Placement rule: if a fact or file would be true for a second book, it belongs to the factory. If it is true for one title only, it belongs in that book's folder.

`books/helpful-little-tricks/` is the only book. Folders for layouts, copy, and metadata do not exist yet, and their names and formats are not decided. Do not create them without asking.

## Decisions: check the status before building on one

The pipeline (HTML/CSS source, text-free master artwork, WeasyPrint PDF, scripted fixed-layout EPUB 3) is described in ADRs 0002 to 0005. All four are **Proposed**, not Accepted. `docs/adrs/README.md` defines Proposed as "Do not build on it without confirming." Check the status column in that index before implementing anything an ADR describes, and ask if it is still Proposed.

Each book's `open-decisions.md` lists its pending decisions in the order they block each other. For Helpful Little Tricks, the artwork source question blocks the rest.

## Documentation conventions

These are defined in `docs/README.md`, `docs/adrs/README.md`, and `docs/research/README.md`. The parts that are easy to violate:

- Three kinds of document, kept apart: research notes record facts and their sources and make no decisions; ADRs record one decision and link to research instead of repeating figures; open decisions list what is pending.
- Research notes are named `YYYY-MM-DD-topic.md` and are not rewritten. When requirements are re-checked, add a new dated note and mark the old one superseded. Do not edit figures in an old note.
- A fact that could not be confirmed against an official source goes under "Not verified" in its note.
- ADR numbers are never reused. An Accepted ADR is not edited to change its decision: write a new ADR and mark the old one "Superseded by NNNN". Typo and broken-link fixes are allowed.
- To add an ADR: copy `docs/adrs/template.md`, add a row to the index in `docs/adrs/README.md`, and remove the entry it resolves from the book's `open-decisions.md`.
- Printer and store requirements change. Figures in the research notes carry the date they were checked and should be re-checked against the linked official pages before files are submitted.

## Links

All cross-references are relative Markdown links, and files in `books/` and `docs/` link to each other in both directions. After moving or renaming a file, check every relative link in every `.md` file.

## Known inconsistencies

- ADR 0001 (Accepted) says pending decisions are kept in `docs/open-decisions.md`. That file now lives at `books/<book>/open-decisions.md`.
- ADRs 0002 and 0003 are factory decisions but were written for the first book: 0002 uses "lesson" as the unit of content, 0003 gives pixel sizes for an 8.5 x 8.5 in trim, and both link into `books/helpful-little-tricks/`.
- The research so far covers picture books only (fixed-layout EPUB, full-page artwork with bleed). Reflowable, text-heavy books have not been researched.
