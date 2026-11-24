# Progress: Erik Mooves In

The working log for this book. Newest entry first. An agent starting a session reads this file before anything else.

## Where it stands

Last updated: 2026-11-24.

| | |
|---|---|
| Stage | The owner approved the manuscript and the character sheet. The character sheets are painted. Four of 30 pages are drafted at 1K. No page is final. |
| Blocked by | Credit on the OpenRouter account. It has US$1.25 left and refuses every request. See [open decisions](open-decisions.md#3-credit-on-the-openrouter-account). |
| Pages | 32 planned: title page, "This book belongs to", an opening page, fourteen spreads, and a page of words for the adult. The text of all of them is written and approved. |
| Build | Runs. With no masters it builds three pages, passes 28 checks, and fails two: the printers' page minimum. |
| Image spend | US$0.38 of an agent's guard of US$25, in 7 requests. The owner set no budget. |
| References | [The cast](art/references/cast.jpg), [Erik](art/references/erik.jpg), [Moomis](art/references/moomis.jpg) |
| Drafts | [Page 3](art/drafts/00-before-right.jpg), [page 6](art/drafts/02-hello-left.jpg), [page 7](art/drafts/02-hello-right.jpg), [page 10](art/drafts/04-moomis-left.jpg) |

The book is not publishable. It has no finished pictures.

## Next

1. The owner adds credit to the OpenRouter account. Nothing below can start before that.
2. Render the four drafts in `art/drafts/` at 4K, review each, and promote it:
   `python3 -m factory.art finalize erik-mooves-in story/00-before:right books/erik-mooves-in/art/drafts/00-before-right.jpg`.
   Promote page 6 with `--shrink 88`: Pappa's head is in the text area, and at 88% it is clear.
3. Draft page 11, `story/04-moomis:right`. Its prompt is written. Then decide about Hiral's red dot, below.
4. Add `- story: 00-before`, `- story: 02-hello`, and `- story: 04-moomis` to `pages` in [book.yaml](book.yaml) when their masters exist, and build. Send the owner the spreads.
5. Write `alt`, `clear_top`, and `prompt` for the other eleven spreads from each page's `picture`, and draft them a spread at a time, following [Producing a book](../../docs/producing-a-book.md). Ask for 30 percent clear for one or two lines of text, 34 for three, and 40 for four.
6. The title page, then the cover.

Things to settle when drafting goes on:

| Thing | What was seen |
|---|---|
| Hiral's red dot | The draft of page 7 gave her a small red dot on the forehead. The line-up does not have it. Either every page of hers has it or none does. If page 11 comes back without one, redraft page 7 and add "no mark on her forehead" to her line in `art/style.txt`. |
| The hallway rug | It is striped in many colours on pages 6 and 7 and patterned in rust and teal on page 10. The prompts all say "a long striped runner rug". Redraft page 10, or name the colours in every hallway prompt. |
| The pictures do not reach the page edges | Each draft is a soft-edged picture with bare paper round it, as in the first book. The character sheet says a picture reaches the left, right, and bottom edges. `art/layout.txt` asks for that and the model did not do it. It looks right as it is. Change the words or the pictures, not both. |
| Pappa's height | Standing, his head reaches into the text area of a page with two lines. Draw him further back, or sitting, or promote with `--shrink`. |

## Waiting on the owner

| Item | Why it is needed |
|---|---|
| Credit on the OpenRouter account | It refuses every request. An estimate of what the rest needs is in [open decisions](open-decisions.md#3-credit-on-the-openrouter-account). |
| A look at the character sheets and the four drafts | They set the look of every page that follows. It is cheapest to change them now. |
| A reader who speaks Gujarati | The owner said one would be found. The words, how page 32 says to pronounce them, and the customs were checked by web search only. |
| The rest of the legal text, and a dedication if wanted | Page 2 prints "2027" and nothing else of the owner's |
| Whether the title stays | "Erik Mooves In" is a working title |

## Decisions

Made by an agent under [ADR 0006](../../docs/adrs/0006-agents-decide-under-delegation.md), unless the row says otherwise. The owner can reverse any of them.

| Date | Decision | Record |
|---|---|---|
| 2026-11-24 | A story is made of spreads, each one folder with a left and a right page. Proposed at the owner's request and accepted by an agent after the owner answered "You choose". | [ADR 0024](../../docs/adrs/0024-a-story-spread-as-a-second-unit-of-content.md) |
| 2026-11-24 | The trim and the outputs are the owner's choice. An agent added the typeface, the colours, the paper, and the two printers of the first book. | [ADR 0025](../../docs/adrs/0025-erik-mooves-in-in-the-format-of-helpful-little-tricks.md) |
| 2026-11-24 | Approved by the owner: the manuscript, the page plan, the characters, and the painting style | [ADR 0026](../../docs/adrs/0026-the-story-characters-and-painting-style-of-erik-mooves-in.md) |

Smaller choices, not worth an ADR each. Those about the story are in the table at the end of [manuscript.md](manuscript.md).

| Choice | Reason |
|---|---|
| The story text is 26 pt, regular weight, centred, at most four lines a page | The longest line is 500 pt wide at that size and the page has 526 pt. Four lines end 2.4 in below the top trim, which is the room the first book's pictures leave. |
| Line breaks are written by hand in each `spread.yaml` | A line of a picture book is read as one breath |
| The spread folders are numbered | A story has one order, and the folders list in it |
| Each `spread.yaml` has a `picture` entry | It says what the page shows before there is a picture. The alt text and the prompt are written from it. |
| The art budget is a guard of US$25 | The owner answered "No set budget". The tool needs a number, and US$25 is the top of the first estimate. Raising it is the owner's decision. |
| The copyright line is "2027" | The owner gave "Copyright 2027". The first book prints the year alone, and this one does the same. |
| The blank paper is the first book's | Same paper colour |
| Three reference sheets: the cast, Erik, and Moomis | Erik and Moomis are on nearly every page and are seen from every side. Mummy, Pappa, and Hiral are in the line-up only, which saved two requests. |
| The first book's pictures were sent as style references for the line-up, and for nothing after it | Three of its pictures with no child in them set the painting style. Every later request is sent this book's own sheets. |
| The model sheets were made at 2K, 16:9 | A reference is sent at 1536 px at most, so 4K would be paid for and not used |
| Erik rides in a booster seat on page 3 | A four-year-old in a car is in a child's seat |
| Approved 1K drafts are kept in `art/drafts/` | `build/` is not tracked, and the account ran out of credit before they could be rendered at 4K. Delete each when its master exists. |

## Log

### 2026-11-24: approvals, character sheets, and the first four drafts

Seven image requests, US$0.38.

- The owner approved the manuscript and the character sheet as drafted, left the story spread to an agent, set no budget, said a Gujarati reader would be found, and gave the author name and "Copyright 2027".
- ADR 0024 is Accepted. [ADR 0026](../../docs/adrs/0026-the-story-characters-and-painting-style-of-erik-mooves-in.md) records what the owner approved. The owner's two lines are in `book.yaml`, and the build's two checks for them pass.
- Wrote `art/style.txt`, with the five characters in words, and `art/layout.txt`.
- Painted the cast line-up, then model sheets of Erik and of Moomis with the line-up as their reference. Each passed on its first request: no lettering, five fingers on each hand, and the same five characters across all three. They are `art.references`. What they changed from the written sheet is at the end of [characters.md](characters.md#the-painted-sheets).
- Wrote the alt text and the prompts of five pages, and drafted four at 1K: page 3 (Erik in the car), page 6 (Mummy and Pappa), page 7 (Hiral and Erik), and page 10 (Moomis). All four show the characters of the sheets. Three leave their text area clear. On page 6 Pappa's head is in it, 9.7% painted, and a shrink to 88% clears it.
- The account then refused the draft of page 11 and a 4K render of page 3, with US$1.25 of credit left. No request was sent after that.
- Set the text over the four drafts in a copy outside the repository, with each draft enlarged in place of its master. 26 pt blue reads well on the bare paper above each picture. That copy is a mock-up: an enlarged draft is not a master.

Not done, and not checked:

- No 4K render, no master, and no build with a real story picture.
- Hands and faces at full size. A draft is 1024 px.
- Page 11, which is the first page with three characters together.
- Whether the characters hold over 30 pages. Four pages is a start.
- The four things in the table under "Next".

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
