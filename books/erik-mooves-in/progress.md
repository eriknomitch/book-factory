# Progress: Erik Mooves In

The working log for this book. Newest entry first. An agent starting a session reads this file before anything else.

## Where it stands

Last updated: 2026-11-24.

| | |
|---|---|
| Stage | The owner approved the manuscript and the character sheet. The character sheets are painted. Every page has its prompt. Four of 30 pages were drafted at 1K, and two of those drafts are kept. No page is final. |
| Blocked by | Credit on the OpenRouter account. The owner approved the spending on 2026-11-24, but the account still has US$1.25 left and refuses every request. See [open decisions](open-decisions.md#3-credit-on-the-openrouter-account). |
| Pages | 32 planned: title page, "This book belongs to", an opening page, fourteen spreads, and a page of words for the adult. The text of all of them is written and approved. |
| Build | Runs. With no masters it builds three pages, passes 28 checks, and fails two: the printers' page minimum. |
| Image spend | US$0.38 of an agent's guard of US$25, in 7 requests. The owner set no budget. |
| References | [The cast](art/references/cast.jpg), [Erik](art/references/erik.jpg), [Moomis](art/references/moomis.jpg) |
| Drafts | Kept for their 4K render: [page 3](art/drafts/00-before-right.jpg) and [page 6](art/drafts/02-hello-left.jpg). Pages 7 and 10 were drafted and are to be drafted again. |

The book is not publishable. It has no finished pictures.

## Next

Every page now has its alt text, its prompt, and the share of clear paper to ask for. Nothing is left to write before drafting.

1. The owner adds credit to the OpenRouter account. Nothing below can start before that. Check with the `curl` line under "Money" in [Producing a book](../../docs/producing-a-book.md).
2. Render the two drafts in `art/drafts/` at 4K, review each, and promote it:
   `python3 -m factory.art finalize erik-mooves-in story/00-before:right books/erik-mooves-in/art/drafts/00-before-right.jpg`.
   Promote page 6, `story/02-hello:left`, with `--shrink 88`: Pappa's head is in the text area, and at 88% it is clear.
3. Draft pages 7 and 10 again, `story/02-hello:right` and `story/04-moomis:left`. Their first drafts were good pictures with one fault each, and the style text now rules both faults out: see the table below.
4. Draft page 11, `story/04-moomis:right`, the first page with three characters.
5. Add `- story: 00-before`, `- story: 02-hello`, and `- story: 04-moomis` to `pages` in [book.yaml](book.yaml) when their masters exist, and build. Send the owner the spreads.
6. Draft the other eleven spreads a spread at a time, following [Producing a book](../../docs/producing-a-book.md), then the title page, `matter/title-page`.
7. The cover.

What the first drafts showed, and what was done about it on 2026-11-24. The owner was told of each and answered "Yes, fix".

| Thing | What was seen | What was done |
|---|---|---|
| Hiral's red dot | The draft of page 7 gave her a small red dot on the forehead. The line-up does not have it. | `art/style.txt` now says her forehead is plain. Page 7 is to be drafted again. |
| The hallway rug | Striped in many colours on pages 6 and 7, patterned in rust and teal on page 10 | `art/style.txt` now describes the house: the striped runner with its colours, the living room rug, and Erik's room. Page 10 is to be drafted again. |
| The pictures do not reach the page edges | Each draft is a soft-edged picture with bare paper round it, as in the first book. The character sheet and ADR 0026 say a picture reaches the left, right, and bottom edges. | The pictures stay as they are. `art/layout.txt` now asks for what the model paints. This departs from one sentence of ADR 0026. |
| Pappa's height | Standing, his head reaches into the text area of a page with two lines | `art/layout.txt` says a standing adult is drawn small, bending, crouching, or sitting. Each later prompt places Mummy and Pappa low. |

Not yet seen, and worth a close look on the first draft of each:

| Page | Risk |
|---|---|
| 5 and 29 | The row of shoes is counted: three pairs and four boots on page 5, four pairs and four boots on page 29, in a fixed order |
| 8 | Only part of Moomis's face shows. The model may paint all of her. |
| 12, 27, 29 | A hand or an arm with no body. Count the fingers. |
| 15 | The shrine is asked for with nothing shown inside it. Check that nothing odd has been painted there. |
| 16, 17, 30, 31 | Night. The top of each picture must still be bare cream paper, or `promote` cannot correct the paper tone. |
| 23 and 24 | Erik is asked for as a tuft of hair and two socks. The model may paint him whole. |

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

### 2026-11-24: fixes from the first drafts, and a prompt for every page

No image was requested successfully and nothing was spent.

- The owner approved spending what the rest of the book needs, and answered "Yes, fix" to what the first drafts showed.
- The account had the same US$1.25 as before. Two more requests were tried and refused: the draft of page 11 with all three references, and a draft of page 10 with one. The refusal does not depend on the number of references. Nothing more was sent.
- Fixed in the style text: Hiral's forehead is plain, and the house is described once for every page. Fixed in the composition rule: it asks for the soft-edged picture the model paints, and for adults drawn low. The two drafts with a fault were taken out of `art/drafts/`.
- Wrote the alt text, the prompt, and the clear paper to ask for, for the 24 story pages that had none and for the title page. All 29 story pages and the title page are ready to draft.
- The title page will show Moomis lying at the bottom of the page and looking up at the title.

Not done, and not checked:

- None of the 25 new prompts has been tried. The table under "Next" lists the pages most likely to need a second draft.
- The fixes to the style text have not been tried either.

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
