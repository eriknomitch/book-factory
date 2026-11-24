# Progress: Erik Mooves In

The working log for this book. Newest entry first. An agent starting a session reads this file before anything else.

## Where it stands

Last updated: 2026-11-24.

| | |
|---|---|
| Stage | Manuscript and character sheet written. Both wait for the owner's approval. No artwork. |
| Pages | 32 planned: title page, "This book belongs to", an opening page, fourteen spreads, and a page of words for the adult. The text of all of them is written. |
| Build | Runs. With no artwork it builds three pages, passes 25 checks, and fails four: the two for the owner's text and the two for the printers' page minimum. |
| Image spend | US$0. The budget is not set. |
| Previews | [previews/](previews/contact-sheet.jpg): the three pages that exist |

The book is not publishable. It has no pictures.

## Next

1. The owner reads [manuscript.md](manuscript.md) and [characters.md](characters.md) and approves them or says what to change.
2. The owner accepts or changes [ADR 0024](../../docs/adrs/0024-a-story-spread-as-a-second-unit-of-content.md), the story spread.
3. The owner sets `art.budget_usd` in [book.yaml](book.yaml) and adds credit to the OpenRouter account.
4. Then, and not before: write `art/style.txt` and `art/layout.txt` from the character sheet, paint the character sheets, and review them. They become `art.references`.
5. Draft the pages a spread at a time, following [Producing a book](../../docs/producing-a-book.md). Start with spread 4, where Moomis is first seen whole, and spread 2, which has all four people.
6. Add each spread to `pages` in `book.yaml` when both its masters exist. The planned order is there as comments.

## Waiting on the owner

| Item | Why it is needed |
|---|---|
| Approval of the manuscript | The owner asked for it before any artwork. The choices worth a look are in a table at the end of [manuscript.md](manuscript.md). |
| Approval of the character sheet | Every picture follows it |
| A yes or no to the story spread | [ADR 0024](../../docs/adrs/0024-a-story-spread-as-a-second-unit-of-content.md) is Proposed |
| The art budget, and credit on the OpenRouter account | It is the owner's money. An estimate is in [open decisions](open-decisions.md). |
| A reader who speaks Gujarati | The words, how page 32 says to pronounce them, and the customs were checked by web search only |
| Author name, copyright line, any legal text, a dedication | Only the owner knows them. The build fails two checks until the first two are set. |
| Whether the title stays | "Erik Mooves In" is a working title |

## Decisions

Made by an agent under [ADR 0006](../../docs/adrs/0006-agents-decide-under-delegation.md), unless the row says otherwise. The owner can reverse any of them.

| Date | Decision | Record |
|---|---|---|
| 2026-11-24 | Proposed, not accepted: a story is made of spreads, each one folder with a left and a right page | [ADR 0024](../../docs/adrs/0024-a-story-spread-as-a-second-unit-of-content.md) |
| 2026-11-24 | The trim and the outputs are the owner's choice. An agent added the typeface, the colours, the paper, and the two printers of the first book. | [ADR 0025](../../docs/adrs/0025-erik-mooves-in-in-the-format-of-helpful-little-tricks.md) |

Smaller choices, not worth an ADR each. Those about the story are in the table at the end of [manuscript.md](manuscript.md).

| Choice | Reason |
|---|---|
| The story text is 26 pt, regular weight, centred, at most four lines a page | The longest line is 500 pt wide at that size and the page has 526 pt. Four lines end 2.4 in below the top trim, which is the room the first book's pictures leave. |
| Line breaks are written by hand in each `spread.yaml` | A line of a picture book is read as one breath |
| The spread folders are numbered | A story has one order, and the folders list in it |
| Each `spread.yaml` has a `picture` entry | It says what the page shows before there is a picture. The alt text and the prompt are written from it. |
| The art budget is 0 | Only the owner sets it |
| The blank paper is the first book's | Same paper colour, and nothing of this book's is painted yet |

## Log

### 2026-11-24: brief, manuscript, character sheet, and the story spread

No image was requested and nothing was spent.

- The owner gave the [brief](README.md#the-brief) and asked for three things before any artwork: the manuscript, a character sheet, and a proposal for the smallest change to the factory that supports a continuous story.
- Wrote the manuscript: 342 words on an opening page and fourteen spreads, each spread between 13 and 29 words. It is in the `story/` folders, and [manuscript.md](manuscript.md) is the reading copy.
- Wrote the [character sheet](characters.md) in words: the five characters, their sizes, the house, and the painting style.
- Checked the Gujarati words, the customs, and the cow by web search, and filed a [research note](research/2026-11-24-gujarati-words-and-customs.md). It lists what was not verified.
- Proposed the story spread as [ADR 0024](../../docs/adrs/0024-a-story-spread-as-a-second-unit-of-content.md) and wrote the code for it on the same branch.
- Tested it. Helpful Little Tricks was built before and after: 853 checks pass both times, the check reports are identical, the files inside the EPUB are identical apart from the build time, and all 66 pages render to the same pixels.
- Tested this book in a copy outside the repository, with blank paper in place of the 29 pictures: 32 pages, 239 checks pass, EPUBCheck reports nothing. A line too long, a fifth line, a spread starting on a right-hand page, and paint in the text area each failed its check.

Not done, and not checked:

- No artwork, no style text, no references. They wait for the approvals above.
- Whether five characters stay the same across 30 generated pictures. The first book had one child.
- Whether 26 pt reads well over pictures. It has been seen on blank paper only.
- No Gujarati speaker and no adoptive parent has read the text. No child has been read it.
- The cover.
