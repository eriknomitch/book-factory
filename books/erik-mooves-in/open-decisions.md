# Open decisions

Decisions that are still pending. When one is made, record it as an ADR in [adrs/](../../docs/adrs/README.md) and remove it from this file.

Last updated: 2026-11-24.

| # | Decision | Whose | Blocks |
|---|---|---|---|
| 3 | Credit on the OpenRouter account | The owner | All further artwork |
| 4 | The rest of the legal text | The owner | Publication |
| 5 | The cover | An agent, under [ADR 0006](../../docs/adrs/0006-agents-decide-under-delegation.md) | The cover files |
| 6 | The title, ISBNs, prices, and cover finish | The owner | Publication |

Numbers are kept from the first version of this list. Decided since then:

| # | Decision | Record |
|---|---|---|
| 1 | The manuscript and the character sheet | [ADR 0026](../../docs/adrs/0026-the-story-characters-and-painting-style-of-erik-mooves-in.md): approved by the owner as drafted |
| 2 | The story spread in the factory | [ADR 0024](../../docs/adrs/0024-a-story-spread-as-a-second-unit-of-content.md): accepted by an agent, after the owner answered "You choose" |

## 3. Credit on the OpenRouter account

The owner set no art budget. `art.budget_usd` in [book.yaml](book.yaml) is an agent's guard of US$25, and US$0.38 of it is spent.

On 2026-11-24 the owner approved spending the estimate below ("Go ahead and spend that"). The account's credit had not changed when that was read, and it refused two more requests.

The account is the limit that binds. On 2026-11-24 it had US$1.25 left of the US$15 bought, and it refused every request from then on, a 1K draft and a 4K render alike, with "This request's maximum cost exceeds your available credits". The last request it accepted was made with US$1.30 left. Credit is added at https://openrouter.ai/settings/credits.

- What is left to paint: 26 drafts, 30 renders at 4K, and a cover.
- An estimate from this book's own prices: US$0.05 a draft and US$0.13 a render, so about US$5.50 if every page passes on its first draft, and US$8 to US$12 with retries. The first five drafts all passed or can be used.

## 4. The rest of the legal text

The owner gave the author name and "Copyright 2027" on 2026-11-24. Page 2 prints "2027" as the copyright line, as the first book does. Still the owner's to give:

- A full copyright notice, if "2027" alone is not what is wanted.
- Any further legal text, including a line about the AI-made illustrations ([ADR 0015](../../docs/adrs/0015-declare-ai-generated-artwork.md)).
- A dedication, if wanted.

## 5. The cover

Not started. `book.yaml` has no `cover` section, so the build makes no cover. The first book's cover repeats its title page and places pictures from inside. Whether this book does the same is decided once the first spreads are final.

## 6. The title, ISBNs, prices, and cover finish

- "Erik Mooves In" is a working title. Whether another book has it was not checked.
- The book has no subtitle. The title page and the cover have a line for one.
- ISBNs, prices, and finish are as for the first book: see [its open decisions](../helpful-little-tricks/open-decisions.md).
