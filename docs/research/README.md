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
| [2026-11-28 Simulated readers](2026-11-28-simulated-readers.md) | Walkthrough and inspection methods, how picture books are tested in practice, readability measures, and how far a language model can stand in for a reader or a child |
| [2026-11-28 Reading aloud to children](2026-11-28-reading-aloud-to-children.md) | What children of one to eight do and follow while being read to, what adults do when they read aloud, and the picture book as a form |
| [2026-11-29 Selling a picture book](2026-11-29-selling-a-picture-book.md) | What Amazon asks of a listing (categories, keywords, description, A+ Content, reviews), what sellers say works, books that stand beside ours, and how books with AI-made pictures have been received. Search summaries only: no page was opened. |

## How these notes were produced

- For the 2026-11-21 notes, official pages were fetched that day and the figures were copied from them.
- The IngramSpark File Creation Guide and the Lulu Book Creation Guide are PDFs. Their text was extracted locally and searched for the figures quoted here.
- The covers, costs, and store rules note was gathered by a research agent on 2026-11-22. It marks each fact as read, taken from a template or calculator, or computed.
- The illustration styles note was gathered by an agent on 2026-11-28 from web searches and page fetches. It marks each fact as read, taken from a search summary, or measured.
- The two notes on simulated readers and on reading aloud were each gathered by a research agent on 2026-11-28 from web searches and page fetches. Each fact is tagged as read, read in the abstract only, or seen in a summary only, and the facts are numbered so that the skill and its ADR can point at them.
- The selling note was gathered by an agent on 2026-11-29 from fourteen web searches. It opened no page: every fact is tagged as seen in a summary.
- Some pages could not be read (HTTP 403 or script-rendered content). Each note lists what was not verified.
- The 2026-11-22 notes also record tests run in the build environment. Each says which figures were measured and which were read.

## Adding a note

Name the file `YYYY-MM-DD-topic.md`. When requirements are re-checked, add a new dated note and link the older one as superseded. Do not edit figures in an old note.
