# Open decisions

Decisions that are still pending. When one is made, record it as an ADR in [adrs/](../../docs/adrs/README.md) and remove it from this file.

Last updated: 2026-11-29.

| # | Decision | Whose | Blocks |
|---|---|---|---|
| 1 | The author name, the copyright line, and any further legal text | The owner | Publication. The build fails two checks until the first two are set. |
| 2 | The title, the series name, ISBNs, prices, and cover finish | The owner | Publication |
| 3 | The art budget | The owner | Nothing now. More pictures later. |
| 4 | Whether the puzzle pages get small pictures | An agent, after the owner's look | Nothing |

## 1. The author name, the copyright line, and any further legal text

`owner` in [book.yaml](book.yaml) is empty. The title page and the cover keep room for an author line, and page 2 prints the copyright line and any further text once they are there. Two of the other books print "Erik Nomitch" and "2027". Whether this book does the same is the owner's to say. A line about the AI-made illustrations belongs here too ([ADR 0015](../../docs/adrs/0015-declare-ai-generated-artwork.md)).

## 2. The title, the series name, ISBNs, prices, and cover finish

"Three Knocks" is a working title, and "A Last Word Mystery" a working name for the idea. One search found *Goldilocks and the Three Knocks* (HarperCollins, 2022) and no book called only *Three Knocks*, and several adult mysteries called *The Last Word* ([research note](research/2026-11-29-the-idea-and-its-readers.md)). Trademarks were not looked up. The rest is as for the other books.

## 3. The art budget

The owner set none. `art.budget_usd` is a guard of US$5, set under the US$5.73 of credit the OpenRouter account had on 2026-11-29. What is spent is in [progress.md](progress.md).

## 4. Whether the puzzle pages get small pictures

The ten puzzle pages are type on plain paper. The build can place small pictures cut from the masters on them (`pictures` in a `puzzles.yaml`), and none is placed: the pages are full, and a picture of the dragon on chapter 1's puzzles would give its word away. If the owner finds the pages bare, a lantern, a kettle or the dragon's tail in a corner is a few lines each.
