# 0002. HTML/CSS source with one folder per lesson

- Status: Accepted
- Date: 2026-11-21 (proposed), 2026-11-22 (accepted by the repository owner)

## Context

The book needs two outputs: a print-ready PDF and a fixed-layout EPUB. Lessons will be added over time, and each lesson has the same shape: a "trick" page and a "benefits" page (see the [asset audit](../../books/helpful-little-tricks/research/2026-11-21-asset-audit.md)).

A fixed-layout EPUB is made of one XHTML document per page ([ebook requirements](../research/2026-11-21-ebook-requirements.md)). Several print PDF tools take HTML/CSS as input ([tooling comparison](../research/2026-11-21-tooling-comparison.md)). The project already lives in a code repository.

## Decision

Author the book as HTML/CSS templates filled from per-lesson data, with one folder per lesson.

- Each lesson folder holds its artwork and a small text file with the headline, the benefit line, and alt text for each page.
- One page template defines the layout for all lesson pages.
- The book order is a single list of lesson folders plus front and back matter.
- Adding a lesson means adding a folder and one line in the order list.

The exact folder names and data file format are left to the implementation.

## Alternatives considered

| Alternative | Why not |
|---|---|
| Affinity | Free and exports PDF with bleed, but each lesson is laid out by hand and its EPUB export type is not confirmed |
| InDesign | US$22.99/mo, and its EPUB and PDF export details could not be verified |
| Apple Pages | Exports fixed-layout EPUB but its PDF export has no bleed options |
| Typst | Supports bleed, but has no EPUB output and its HTML export is experimental, so the ebook would need a second source |

## Consequences

- One source feeds both outputs, so text and layout changes are made once.
- Layout is written in CSS, not arranged visually. Fine visual adjustments take longer than in a design app.
- Every lesson shares one layout. A lesson that needs a different layout needs a second template.
- The cover is not covered by this decision. It is in [open decisions](../../books/helpful-little-tricks/open-decisions.md).
- If this is rejected in favor of a design app, ADRs 0004 and 0005 no longer apply.

## Verification

Partly run on 2026-11-22. Two lessons were built from data files with one page template ([build environment note](../research/2026-11-22-build-environment.md)). Still to run: add a third lesson and confirm that no template or build code changes.
