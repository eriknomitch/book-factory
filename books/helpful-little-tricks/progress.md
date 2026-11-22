# Progress: Helpful Little Tricks

The working log for this book. Newest entry first. An agent starting a session reads this file before anything else.

## Where it stands

Last updated: 2026-11-22.

| | |
|---|---|
| Stage | Complete in draft: all 30 lessons, front matter, closing page, and covers are built. The owner's text and the owner's steps remain. |
| Pages | 64: title page, "This book belongs to", a note for grown-ups, 60 lesson pages, closing page |
| Build | Runs. 601 checks pass. 2 fail, both because the author name and the copyright line are empty in [book.yaml](book.yaml). |
| Files built | Interior PDF and cover PDF for Lulu hardcover and for KDP paperback, a fixed-layout EPUB, and a square ebook cover image |
| Image spend | US$11.93 of a US$60 budget, 142 requests. The OpenRouter account had US$2.84 of credit left. |
| Review | A top-down [review and plan](reviews/2026-11-22-top-down/review.md) was written on 2026-11-22. Its plan waits for the owner's approval. Nothing in the book has been changed yet. |
| Previews | [previews/](previews/contact-sheet.jpg) |

![All spreads](previews/contact-sheet.jpg)

![Cover for the Lulu hardcover](previews/cover-lulu-hardcover.jpg)

The book is not publishable yet. Two checks fail, and no printer, store, or reader has seen it.

## Next

0. The owner reads the [review and plan](reviews/2026-11-22-top-down/review.md), answers its four questions, and approves or changes the plan. The agent then carries it out in stages 2 to 4.
1. The owner fills in `owner` in [book.yaml](book.yaml): author, copyright line, any further legal text, and a dedication if wanted. Then run the build. It should report no failed check.
2. The owner looks through the previews and says what to change. Every page was reviewed by the agent that made it, and by nobody else.
3. Upload the interior and cover PDFs to each printer's previewer and read what it reports. Order a printed proof.
4. Open the EPUB in Kindle Previewer and Apple Books.
5. Re-check the printer and store figures against the pages linked from the [research notes](../../docs/research/README.md) before submitting.

## Waiting on the owner

| Item | Why it is needed |
|---|---|
| Approval of the plan in [review.md](reviews/2026-11-22-top-down/review.md), and answers to its four questions | Stage 2 of the review starts when the plan is approved |
| Author name | Title page and front cover. Room is kept for one line under the catchphrase. |
| Copyright line and any legal text | Page 2. A line about the AI-made illustrations belongs here ([ADR 0015](../../docs/adrs/0015-declare-ai-generated-artwork.md)). Its wording is the owner's. |
| Dedication | Optional. Printed on page 2 if given. |
| A look at every spread | The lessons, their wording, and the pictures were chosen and reviewed by an agent |
| The back cover text | Written by an agent for buyers. The owner may want other words. |
| ISBNs and prices | One ISBN for each printed format sold beyond the printer's own shop, and one for the EPUB if a store needs it. Costs are in [covers, costs, and store rules](../../docs/research/2026-11-22-covers-costs-and-store-rules.md). |
| Cover finish, glossy or matte | Chosen when uploading |
| Whether "30 Tricks That Stick for Life!" is already in use | Not checked |
| The declarations of AI-generated artwork | Made by the owner when uploading. [ADR 0015](../../docs/adrs/0015-declare-ai-generated-artwork.md) says what to answer. |
| Uploading, the printed proof, and the decision that the book is finished | Only the owner can do these |

## Decisions made by the agent

Made under [ADR 0006](../../docs/adrs/0006-agents-decide-under-delegation.md). The owner can reverse any of them.

| Date | Decision | Record |
|---|---|---|
| 2026-11-22 | All artwork is regenerated with an image model, text-free, with the originals as style references | [ADR 0007](../../docs/adrs/0007-generated-artwork-through-an-image-api.md) |
| 2026-11-22 | Trim is 8.5 x 8.5 in | [ADR 0008](../../docs/adrs/0008-square-8-5-inch-trim-for-helpful-little-tricks.md) |
| 2026-11-22 | Type is Fredoka, blue with red accents | [ADR 0009](../../docs/adrs/0009-fredoka-typeface-for-helpful-little-tricks.md) |
| 2026-11-22 | The 22 lessons added to the owner's eight, their order, and 64 pages | [ADR 0011](../../docs/adrs/0011-thirty-lessons-and-64-pages-for-helpful-little-tricks.md) |
| 2026-11-22 | Lulu hardcover and KDP paperback. No IngramSpark for the first edition. | [ADR 0012](../../docs/adrs/0012-lulu-hardcover-and-kdp-paperback-for-helpful-little-tricks.md) |
| 2026-11-22 | One EPUB for Apple Books, Kindle, Google Play Books, and Kobo | [ADR 0013](../../docs/adrs/0013-one-fixed-layout-epub-for-four-stores.md) |
| 2026-11-22 | The cover: the title page's type over the child with the jar, a back with three pictures from inside, an empty spine | [ADR 0014](../../docs/adrs/0014-cover-for-helpful-little-tricks.md) |
| 2026-11-22 | The artwork is declared as AI-generated wherever a store asks | [ADR 0015](../../docs/adrs/0015-declare-ai-generated-artwork.md) |

Smaller choices, not worth an ADR each:

| Choice | Reason |
|---|---|
| The child wears the blue and cream striped shirt on every page | It is on the cover and on the jar pages. The red sweater on the original left-hand pages is dropped so the child is recognizable. |
| Pages that depend on left and right show the child from behind | A child facing the reader shows their left hand on the reader's right. This applies to the left hand, the table setting, and the boat. |
| Trick pages carry a caption under the headline | The headline is the saying. The caption tells the adult reading aloud how to do it. |
| The trick page is the left page and the benefit page the right | A lesson reads as one spread |
| "I can open jars and close them tight!" has "tight!" in red. "My left makes an L." became "My left hand makes an L." | The accent word carries the point of each page. "Hand" was added because the sentence is read aloud to a child. |
| Hands are drawn as fists, in mittens, behind the back, or holding something where the page allows | A hand with the wrong number of fingers is the most common fault in generated art |
| A friend, a parent, and a firefighter appear | Sharing, crossing a road, being found, and fire safety each need a second person |
| "Stop, look, listen" became "Stop. Look. Listen. Think." | The UK and Australian road safety wording has four words |
| The shoelace caption begins with the starting knot | "Loop, swoop, and pull" covers the bow only |
| The tag caption reads "If there is a tag" | Not every garment has one |
| Page 2 has a "This book belongs to" line | The page is otherwise nearly empty until the owner's lines exist |
| The closing page uses the title page's picture again | The child who waved hello waves goodbye. It also saved an image request. |
| The title page child was made 15% smaller | The author line did not fit above the child's hair |
| The cover uses the jar picture from the first lesson, not a new painting | It is the hero cover.md proposed, and it was already reviewed |

## Log

### 2026-11-22: top-down review, stage 1

No page was changed and no image was requested.

- The masters were pointer files again when the session started. `git lfs pull` fetched them. The setup script's Git LFS step has now failed in two sessions.
- Built the book: 601 checks passed and 2 failed, as before.
- Read all 33 spreads in order, the owner's original pages and cover, and listings of comparable books.
- Wrote the [review and plan](reviews/2026-11-22-top-down/review.md). Its main findings: nothing counts the thirty tricks, the pictures of about a dozen tricks lack the letters the trick depends on, the right-hand pages give the child nothing to do, the book has no ending, and the cover no longer shows what kind of tricks these are.
- The plan needs about US$0.50 of artwork, and holds about US$1.00 for stage 3. The OpenRouter account had US$2.16 of credit.
- Waiting for the owner to approve the plan before stage 2.
- At the owner's request the review was moved to a dated folder, [reviews/2026-11-22-top-down/](reviews/README.md), with the owner's [prompt](reviews/2026-11-22-top-down/prompt.md) word for word and the [data](reviews/2026-11-22-top-down/data.md) the review rests on: the pages as read, where the artwork begins on each page, and the searches.

### 2026-11-22: lessons 3 to 30, front and back matter, covers

Done:

- Chose the other 22 lessons and checked all of them against sources before drawing ([fact check](research/2026-11-22-lesson-tricks.md)).
- Wrote the text and art prompts for 28 lessons, and produced their 56 masters at 2700 x 2700 px.
- Added a "This book belongs to" page, a note for grown-ups, and a closing page.
- Built print covers for both printers and a square ebook cover.
- Extended the build: text pages, two-line captions, a headline size for one long saying, covers, a cover image and Kindle entries in the EPUB, and checks for the owner's text, the lesson count, and the covers.
- Extended the art tool: `clear` measures a draft's text area before the 4K render, and `promote` can fade the top of a picture into paper or make a picture smaller.
- Researched cover sizes, printing cost, the stores' rules on AI-generated content, and ISBNs ([covers, costs, and store rules](../../docs/research/2026-11-22-covers-costs-and-store-rules.md)), and recorded ADRs 0011 to 0015.

Caught in review and fixed:

| Fault | Fix |
|---|---|
| Hold your cuffs, trick: the child filled the page and the hair reached the headline. A second draft put a blue rag in the fist. | Third draft asks for a small full figure with the sleeve end pinched in the fist |
| Scrub for twenty seconds, trick: hair in the headline area | Redrafted with a smaller child |
| Knuckles, trick: yellow dots sat on the back of the hand, below the knuckles | Redrafted with the knuckle bumps painted yellow and the dips blue |
| Short shadow, trick: the shadow stood up beside the child like a second figure | Redrafted with the shadow lying flat on the ground |
| Hug a tree, both pages: the 4K render grew the trunk up into the headline, though the drafts had stopped it short | The trunk is faded into the paper when the master is promoted |
| The author line would have sat on the child's hair on the title page and the cover | Found by building once with a made-up name. The title page child and the cover picture were made smaller, and the build now keeps that room clear. |
| Twelve requests sent at once were refused when the credit ran low | Sent three at a time. A refused request costs nothing. |

Known and left as it is:

| Page | What |
|---|---|
| Start with the bottom button | The cardigan has five buttons on the left page and four on the right |
| Short hand, hour, trick | The clock's rim comes within 0.2 in of the bottom trim |
| Port means left, trick | The boat is meant to be seen from behind. Nothing in the picture proves it, apart from the facing page. |
| Stalactites, trick | More than five spikes hang from the ceiling. The prompt asked for five. |
| Smell the flower | The cupcake on the right page is a muffin with a candle |
| Stalactites and the planets, benefit | The picture starts close under the headline |

Image requests for the 56 new pages:

| | Requests | Cost |
|---|---|---|
| 1K drafts | 63 | US$3.19 |
| 4K renders | 57 | US$7.11 |
| Total for this entry | 120 | US$10.30 |

- 50 of the 56 pages were approved on their first draft.
- A finished page cost US$0.18 on average.
- The ledger total is US$11.93. OpenRouter reported US$12.16 used of US$15.00 bought. The difference of US$0.23 was there before this entry.

Not done, and not checked:

- No printer's previewer and no store has seen these files.
- The EPUB was checked by EPUBCheck and in headless Chromium only, not in Apple Books or Kindle Previewer.
- Nothing has been printed. Color and sharpness on paper are unknown.
- No child or parent has read the pages.
- Nobody but the agent has reviewed the artwork.
- A cover for Lulu's Global Distribution, which needs Lulu's own template and a barcode.
- CMYK output for IngramSpark.

### 2026-11-22: tooling after the pilot

No pages were added and no image was requested.

- The masters were pointer files when this session started: the setup script's Git LFS step had failed. They were pulled by hand and the build gave the same result as the pilot, 52 checks passed and 2 failed for page count. The setup script was changed. A fresh session has not yet confirmed it ([re-check note](../../docs/research/2026-11-22-cloud-session-recheck.md)).
- `factory.art` now asks OpenRouter what a model accepts before it sends a request, and `python3 -m factory.art model` prints it.
- The owner decided that artwork is requested only through `factory.art`, and that the OpenRouter plugin is used for lookups ([ADR 0010](../../docs/adrs/0010-artwork-requests-only-through-the-art-tool.md)).
- The account showed US$15.00 of credit bought and US$1.86 used.

### 2026-11-22: setup and two-lesson pilot

Done:

- Accepted ADRs 0002 to 0005 on the owner's word, and recorded the delegation as ADR 0006.
- Verified the toolchain in the cloud container and saved it in the environment's setup script ([build environment note](../../docs/research/2026-11-22-build-environment.md)).
- Compared image models through OpenRouter and chose Gemini Nano Banana 2.1 ([image generation note](../../docs/research/2026-11-22-image-generation-apis.md)).
- Made a character sheet from the cover and two original pages. It is sent with every request.
- Wrote the build: `factory/build.py`, `factory/art.py`, `factory/checks.py`, and one page template for print and ebook.
- Produced five masters at 2700 x 2700 px: the title page, and the trick and benefit pages for "Righty tighty, lefty loosey" and "My left hand makes an L".
- Built an interior PDF for Lulu hardcover and for KDP paperback, and a fixed-layout EPUB that passes EPUBCheck with no errors or warnings.

Caught in review and fixed:

| Fault | Fix |
|---|---|
| First jar diagram drafts put the lids in the headline area | Prompt now asks for the top 40% empty and the diagram in the lower 58% |
| First left-hand trick draft drew pointing fists, with the two hands showing different sides | Prompt now gives the original hands image as a pose reference and asks for open hands seen from the back |
| A left-hand trick draft had a hand with four digits | Rejected. The other draft was used. |
| First left-hand benefit drafts raised an arm that could be read as the right arm | Child is now drawn from directly behind, with the left arm raised on the left of the image |
| The original left-hand benefit page drew the L backwards as the reader sees it | The page was redrawn from behind |
| Text did not appear in the first build | The image was painted over it. Fixed in the template. |
| Captions were too small at 17 pt | Now 21 pt, and shortened to fit one line |
| Paper tone differed slightly from page to page | Every master is corrected to one paper color when promoted |

Image requests per page:

| Page | 1K drafts | 4K renders | Cost |
|---|---|---|---|
| Character sheet (three models compared, at 2K) | 3 | | US$0.28 |
| Title page | 1 | 1 | US$0.17 |
| Righty tighty: trick | 4 | 1 | US$0.33 |
| Righty tighty: benefit | 2 | 1 | US$0.22 |
| Left hand: trick | 3 | 1 | US$0.30 |
| Left hand: benefit | 4 | 1 | US$0.34 |

Not done, and not checked:

- No printer's previewer and no store has seen these files.
- The EPUB was checked by EPUBCheck and in headless Chromium only, not in Apple Books or Kindle Previewer.
- Nothing has been printed. Color and sharpness on paper are unknown.
- No child or parent has read the pages.
