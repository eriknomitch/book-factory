# Research notes

Facts gathered from official documentation. Each note states the date it was checked and lists its sources.

| Note | Covers |
|---|---|
| [2026-11-21 Print requirements](2026-11-21-print-requirements.md) | KDP, IngramSpark, and Lulu: trim sizes, page counts, bleed, color, PDF, fonts, covers |
| [2026-11-21 Ebook requirements](2026-11-21-ebook-requirements.md) | Apple Books, Kindle, Google Play Books, IngramSpark ebook, EPUB 3.3, accessibility |
| [2026-11-21 Tooling comparison](2026-11-21-tooling-comparison.md) | Design apps and code libraries for print PDF and fixed-layout EPUB |
| [2026-11-22 Build environment](2026-11-22-build-environment.md) | What runs in a Claude Code cloud session: WeasyPrint, EPUBCheck, fonts, Git LFS, and what was tested |
| [2026-11-22 Image generation APIs](2026-11-22-image-generation-apis.md) | Image models compared for picture-book artwork, and what was measured through OpenRouter |
| [2026-11-22 Covers, costs, and store rules](2026-11-22-covers-costs-and-store-rules.md) | Cover sizes for a Lulu casewrap and a KDP paperback, printing cost, rules on AI-generated content, ISBNs, and additions for the ebook stores. Adds to the two 2026-11-21 notes. |
| [2026-11-22 Cloud session re-check](2026-11-22-cloud-session-recheck.md) | A fresh cloud session: the OpenRouter plugin for Claude Code, the key, Git LFS, and what image models accept. Supersedes part of the build environment note. |
| [2026-11-28 Illustration styles](2026-11-28-illustration-styles.md) | Cut-paper collage, gouache, and relief print as picture-book techniques, and what an image model made of each |

## How these notes were produced

- For the 2026-11-21 notes, official pages were fetched that day and the figures were copied from them.
- The IngramSpark File Creation Guide and the Lulu Book Creation Guide are PDFs. Their text was extracted locally and searched for the figures quoted here.
- The covers, costs, and store rules note was gathered by a research agent on 2026-11-22. It marks each fact as read, taken from a template or calculator, or computed.
- The illustration styles note was gathered by an agent on 2026-11-28 from web searches and page fetches. It marks each fact as read, taken from a search summary, or measured.
- Some pages could not be read (HTTP 403 or script-rendered content). Each note lists what was not verified.
- The 2026-11-22 notes also record tests run in the build environment. Each says which figures were measured and which were read.

## Adding a note

Name the file `YYYY-MM-DD-topic.md`. When requirements are re-checked, add a new dated note and link the older one as superseded. Do not edit figures in an old note.
