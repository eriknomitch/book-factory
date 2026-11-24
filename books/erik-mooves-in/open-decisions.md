# Open decisions

Decisions that are still pending. When one is made, record it as an ADR in [adrs/](../../docs/adrs/README.md) and remove it from this file.

Last updated: 2026-11-24.

| # | Decision | Whose | Blocks |
|---|---|---|---|
| 1 | The manuscript and the character sheet | The owner asked to approve them | All artwork |
| 2 | The story spread in the factory | The owner asked for a proposal | Building any story page |
| 3 | The art budget | The owner | All artwork |
| 4 | Author and legal text | The owner | Publication |
| 5 | The cover | An agent, under [ADR 0006](../../docs/adrs/0006-agents-decide-under-delegation.md) | The cover files |
| 6 | The title, ISBNs, prices, and cover finish | The owner | Publication |

## 1. The manuscript and the character sheet

[manuscript.md](manuscript.md) and [characters.md](characters.md) are draft 1. The owner asked to see both before any artwork is drafted. The manuscript ends with a table of the choices worth a look. The largest are:

- The line with the word "adopted" on page 4.
- "Bhai", which the brief did not have.
- Page 32, for the adult, which the brief did not ask for.
- Fourteen spreads from twelve beats.

A reader who speaks Gujarati has not seen the text ([research note](research/2026-11-24-gujarati-words-and-customs.md)).

## 2. The story spread in the factory

[ADR 0024](../../docs/adrs/0024-a-story-spread-as-a-second-unit-of-content.md) is Proposed. The code for it is on the same branch, so that it could be tested against both books. If the owner wants it another way, the ADR is rewritten and the code follows.

## 3. The art budget

`art.budget_usd` in [book.yaml](book.yaml) is 0, and the image tool makes no request while it is.

- What the first book cost: about US$0.18 a finished page, and US$12.46 for 66 pages with their retries.
- What this book needs: 30 pictures (29 story pages and the title page), a cover, and about six character sheet images before any of them.
- An estimate: US$10 to US$25. Five characters who must look the same on every page will take more drafts than one child did. This has not been measured.
- The OpenRouter account had US$1.63 of credit left on 2026-11-24. It needs more before the first request, whatever the budget.

## 4. Author and legal text

Only the owner can supply these. They go in `owner` in [book.yaml](book.yaml).

- Author name, as it should appear on the title page and the cover.
- Copyright line and year.
- Any further legal text, including a line about the AI-made illustrations ([ADR 0015](../../docs/adrs/0015-declare-ai-generated-artwork.md)).
- A dedication, if wanted.

## 5. The cover

Not started. `book.yaml` has no `cover` section, so the build makes no cover. The first book's cover repeats its title page and places pictures from inside. Whether this book does the same is decided once the first spreads are painted.

## 6. The title, ISBNs, prices, and cover finish

- "Erik Mooves In" is a working title. Whether another book has it was not checked.
- The book has no subtitle. The title page and the cover have a line for one.
- ISBNs, prices, and finish are as for the first book: see [its open decisions](../helpful-little-tricks/open-decisions.md).
