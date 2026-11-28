# Progress: Erik Mooves In

The working log for this book. Newest entry first. An agent starting a session reads this file before anything else.

## Where it stands

Last updated: 2026-11-28.

| | |
|---|---|
| Stage | Complete in draft. All 32 pages and the covers are built. An agent has reviewed every picture, and nobody else has. |
| Pages | 32: title page, "This book belongs to", an opening page, fourteen spreads, and a page of words for the adult |
| Build | Runs. 259 checks pass, with no warnings, and none fail. |
| Files built | Interior PDF and cover PDF for Lulu hardcover and for KDP paperback, a fixed-layout EPUB, and a square ebook cover image |
| Image spend | US$6.26 of an agent's guard of US$25, in 77 requests. The owner set no budget. The OpenRouter account had US$11.94 of credit left on 2026-11-24. |
| References | [The cast](art/references/cast.jpg), [Erik](art/references/erik.jpg), [Moomis](art/references/moomis.jpg) |
| Previews | [previews/](previews/contact-sheet.jpg) |

![All spreads](previews/contact-sheet.jpg)

![Cover for the Lulu hardcover](previews/cover-lulu-hardcover.jpg)

The book is not publishable yet. Every check passes, but no printer, store, or reader has seen it, and no Gujarati speaker has read it.

## Next

1. The owner looks through the previews and says what to change. A picture costs about US$0.17 to paint again. A [mock reading](readings/2026-11-28-parent-child-4/report.md) of 2026-11-28 predicts where a parent and a child of four have trouble, proposes four changes, and asks five questions. It is a prediction by an agent, not a reading.
2. A reader who speaks Gujarati reads the text and page 32.
3. The owner completes `owner` in [book.yaml](book.yaml) if "2027" alone is not the copyright notice wanted, and decides whether the title stays.
4. Review the book from the top down with the `review-book` skill. It has not been reviewed as a whole: each page was reviewed as it was made.
5. Upload the interior and cover PDFs to each printer's previewer and read what it reports. Order a printed proof.
6. Open the EPUB in Kindle Previewer and Apple Books.
7. Re-check the printer and store figures against the pages linked from the [research notes](../../docs/research/README.md) before submitting.

## Waiting on the owner

| Item | Why it is needed |
|---|---|
| A look at every spread and the cover | The pictures were chosen and reviewed by the agent that made them |
| A reader who speaks Gujarati | The owner said one would be found. The words, how page 32 says to pronounce them, and the customs were checked by web search only. |
| The back cover text | Written by an agent ([ADR 0027](../../docs/adrs/0027-cover-for-erik-mooves-in.md)) |
| The rest of the legal text, and a dedication if wanted | Page 2 prints "2027" and nothing else of the owner's. A line about the AI-made illustrations belongs here ([ADR 0015](../../docs/adrs/0015-declare-ai-generated-artwork.md)). Its wording is the owner's. |
| Whether the title stays | "Erik Mooves In" is a working title. Whether another book has it was not checked. |
| A read-aloud with a child | No person has read the book. A [mock reading](readings/2026-11-28-parent-child-4/report.md) by an agent does not count. Its report ends with sixteen things to watch for when a person does read it. |
| Answers to the five questions of the mock reading | Each touches something the owner's brief settled: how page 23 shows that Erik is sad, the word "adopted" on page 4, the line on page 3, whose words "ben" and "bhai" are, and whether page 32 names the shrine |
| ISBNs, prices, and cover finish | As for the first book |
| The declarations of AI-generated artwork | Made by the owner when uploading. [ADR 0015](../../docs/adrs/0015-declare-ai-generated-artwork.md) says what to answer. |
| Uploading, the printed proof, and the decision that the book is finished | Only the owner can do these |
| The OpenRouter key on the cloud environment | It is saved twice: as a network secret, which the image tool uses, and in the `OPENROUTER_API_KEY` variable, where any command in a session can read it. The variable can go back to a placeholder. |

Known faults an agent chose to leave. Each is small, and each is a reason to paint a page again if the owner wants it gone.

| Page | What |
|---|---|
| 5 and 29 | Hiral's yellow sneakers have laces. On the character sheet they are not described, and on the cover's back they are the same shoes. Erik's green shoes have two straps on some pages and one on others. |
| 12 and 13 | A rotli lies on Erik's plate on page 12, and on both plates on page 13, where the words say the cow got the first one. Seen in the mock reading of 2026-11-28. |
| 13 | Pappa has no kitchen towel on his shoulder. He is sitting at the table. |
| 16 and 17, 30 and 31 | The bed turns round between the two pages of each night spread: the pillow is at the left on pages 16 and 31 and at the right on pages 17 and 30. The rug changes as well. Seen in the mock reading of 2026-11-28. |
| 21 | Neither rotli in the picture is shaped like a sock or is round: Pappa and Erik each hold a torn piece. The mock reading predicts that a child looks for the sock. |
| 17 | Erik's shoes stand beside his bag. On page 16 they sit on top of it. |
| 19 | Moomis's tail shows beside her shoulder, above the table |
| 21 | The step stool stands in front of Erik, not under him |
| 26 | A crease on Erik's sleeve looks a little like a letter Z. It is under a tenth of an inch on the page. |
| 29 | Erik's arms come down from the top of the picture, with no body above them |
| 31 | Erik lies on top of his quilt, not under it |
| All | The rug in the hallway has narrow stripes on some pages and wide ones on others. Moomis's patches differ a little from page to page. |

## Decisions

Made by an agent under [ADR 0006](../../docs/adrs/0006-agents-decide-under-delegation.md), unless the row says otherwise. The owner can reverse any of them.

| Date | Decision | Record |
|---|---|---|
| 2026-11-24 | A story is made of spreads, each one folder with a left and a right page. Proposed at the owner's request and accepted by an agent after the owner answered "You choose". | [ADR 0024](../../docs/adrs/0024-a-story-spread-as-a-second-unit-of-content.md) |
| 2026-11-24 | The trim and the outputs are the owner's choice. An agent added the typeface, the colours, the paper, and the two printers of the first book. | [ADR 0025](../../docs/adrs/0025-erik-mooves-in-in-the-format-of-helpful-little-tricks.md) |
| 2026-11-24 | Approved by the owner: the manuscript, the page plan, the characters, and the painting style | [ADR 0026](../../docs/adrs/0026-the-story-characters-and-painting-style-of-erik-mooves-in.md) |
| 2026-11-24 | The cover: Erik leaning on Moomis under the title, a back that names the family and says the book is about being adopted, and two pictures from inside | [ADR 0027](../../docs/adrs/0027-cover-for-erik-mooves-in.md) |
| 2026-11-28 | The painting technique, the paper sheet and colour, and the image model moved to the shared style `styles/watercolor-pencil`, which Helpful Little Tricks uses too. The book keeps its palette, the five characters and the house in `art/subject.txt`. The built book did not change. | [ADR 0028](../../docs/adrs/0028-art-styles-shared-across-books.md) |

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
| The pictures are soft-edged, with bare paper round them | The model paints them so, as in the first book, and it looks right. The character sheet and ADR 0026 said a picture reaches the left, right, and bottom edges. The owner was told. |
| Hiral has no mark on her forehead | The first draft of her gave her a red dot the line-up does not have. The owner said to fix it. |
| Page 9 has no shadow | The first draft's shadow on the wall looked like a monster. Erik now looks at something out of the picture. |
| Page 14 is mirrored | Hiral ran toward the right in three drafts, away from Erik and Moomis on the facing page. `promote --mirror` turned the picture, and nothing in it depends on left and right. |
| Pages 6 and 27 were made smaller, to 88% and 91% | Pappa's head was in the text area of page 6. Moomis's face was cut by the edge of page 27. |
| Pages 7 and 22 were faded into paper at the top | The 4K render grew a door and a wall up into the text area. The drafts had stopped short. |
| The title page shows Moomis lying down and looking up at the title | The title is a pun on her. Erik is on the cover. |
| The type on page 32 is 17 pt | At 14 pt the page was half empty |

## Log

### 2026-11-28: a mock reading by a parent and a child of four

The book was read with the new `read-aloud` skill ([ADR 0033](../../docs/adrs/0033-a-simulated-reading-by-a-persona.md)). An agent that had not seen the manuscript or the picture briefs read it aloud as a parent to a tired child of four, one opening at a time, and predicted what both of them did. The files are in [readings/2026-11-28-parent-child-4/](readings/2026-11-28-parent-child-4/report.md). Nothing in the book was changed.

- The story took 8 minutes 20 seconds on the reading's clock, of the ten the two had.
- 26 predicted problems, none above severity 2. The three that matter most: the adult guesses at "Hiral", "dal", "rotli", and "bhai" and finds page 32 too late. The child looks for the sock on page 21 and it is not there. The child takes page 23 for hide and seek.
- 40 good moments. The strongest are the cow's face on page 8 and the four red boots on page 29.
- Every prediction that rests on a page was looked for on the page, and each was there. Three were new faults in the pictures and are now in the table above.
- The report proposes four changes, three of which cost no artwork, and asks the owner five questions. None was carried out.
- It is one reading by one agent, and no child was observed.

### 2026-11-28: the painting style moved to a shared style

The book's `art/style.txt`, `art/paper.jpg`, paper colour and image model moved to [styles/watercolor-pencil](../../styles/README.md), which both books now name as `art.style` ([ADR 0028](../../docs/adrs/0028-art-styles-shared-across-books.md)). The palette, the five characters and the house are in `art/subject.txt`. The book was built before and after: every page and cover looks the same and every check passes. A page drawn again from now on gets slightly different words: "soft watercolor shadows" becomes "soft watercolor shadows under objects". No image was requested.

### 2026-11-24: all 30 pictures, the cover, and the whole book built

70 image requests, US$5.88. The spend so far is US$6.26.

- The owner saved a key for an OpenRouter account with credit. Requests went through from then on.
- Drafted the 28 pages that had no kept draft, four at a time, and looked at every draft. 24 of the book's 30 pictures passed on their first draft. Six were drafted again: page 5 three times before the row held four boots, page 7 for Hiral's red dot, page 9 for a shadow that looked like a monster, page 10 for the rug, page 14 for a faint dot, and page 31 because Erik's hand was on Moomis's head and the text says her side.
- Rendered all 30 at 4K, looked at each, and looked at the hands and faces at full size. No render changed what its draft showed, apart from two that grew a door and a wall into the text area.
- Promoted them. Four needed an option: `--shrink` on pages 6 and 27, `--fade-top` on pages 7 and 22, and a new `--mirror` on page 14.
- Painted the cover picture, chose the second of two drafts, and promoted it at 80% so the title has room. Added the cover to `book.yaml` ([ADR 0027](../../docs/adrs/0027-cover-for-erik-mooves-in.md)).
- Listed every spread in `pages` and built. 259 checks pass and none fail. Looked at the contact sheet, at three spreads at full preview size, and at both covers.
- Corrected four alt texts to say what the final pictures show.
- `art/drafts/` is gone: every draft has its master.

Not done, and not checked:

- Nobody but an agent has seen any picture. No Gujarati speaker has read the text. No child has been read the book.
- The book has not been reviewed as a whole with the `review-book` skill.
- The faults listed under "Waiting on the owner" were left.
- How the night pages and the soft edges print. No proof has been ordered.
- Neither printer's previewer, and no ebook reader, has opened the files.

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
