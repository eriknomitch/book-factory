# Open decisions

Decisions that are still pending. When one is made, record it as an ADR in [adrs/](../../docs/adrs/README.md) and remove it from this file.

Last updated: 2026-11-28.

| # | Decision | Whose | Blocks |
|---|---|---|---|
| 1 | The author name, the copyright line, and any further legal text | The owner | Publication. The build fails two checks until the first two are set. |
| 2 | The title, ISBNs, prices, and cover finish | The owner | Publication |
| 3 | The art budget | The owner | Nothing now. More pictures later. |

## 1. The author name, the copyright line, and any further legal text

`owner` in [book.yaml](book.yaml) is empty. The title page and the cover keep room for an author line, and page 2 prints the copyright line and any further text once they are there. The first two books print "Erik Nomitch" and "2027". Whether this book does the same is the owner's to say. A line about the AI-made illustrations belongs here too ([ADR 0015](../../docs/adrs/0015-declare-ai-generated-artwork.md)).

## 2. The title, ISBNs, prices, and cover finish

"Brick Bot Puzzles" is a working title. Whether another book or a product has it was not looked up. The rest is as for the first two books.

## 3. The art budget

The owner set none. `art.budget_usd` is a guard of US$8, set under the US$9.45 of credit the OpenRouter account had on 2026-11-28. US$3.67 is spent. About US$5.75 of credit was left on the account when the book was built.
