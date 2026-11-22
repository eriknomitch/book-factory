# Progress: Helpful Little Tricks

The working log for this book. Newest entry first. An agent starting a session reads this file before anything else.

## Where it stands

Last updated: 2026-11-22.

| | |
|---|---|
| Stage | Pilot built: title page and 2 of 30 lessons |
| Pages | 5 finished, plus 1 blank page of padding. A first edition needs about 66. |
| Build | Runs. 52 checks pass. 2 fail, both for page count below the printer minimum of 24, which is expected until more lessons exist. |
| Image spend | US$1.64 of a US$60 budget, 22 requests |
| Previews | [previews/](previews/contact-sheet.jpg) |

![All spreads](previews/contact-sheet.jpg)

## Next

1. Choose the other 28 lessons. Six more are named in the [README](README.md). Check each trick is true before drawing it.
2. Produce the lessons one at a time, following [Producing a book](../../docs/producing-a-book.md).
3. Front matter: copyright page and a note to grown-ups. Back matter: a closing page.
4. Print cover (front, spine, back) at the square trim.
5. Decide the printer ([open decision 2](open-decisions.md#2-printer-and-binding)) once the page count is known.

## Waiting on the owner

| Item | Why it is needed |
|---|---|
| Author name, copyright line, dedication | Title page, copyright page, cover |
| Image credit for the full book | The OpenRouter account had US$15 of credit on 2026-11-22 and about US$13 is left. The rest of the book is estimated at US$20 to 25. |
| A look at the pilot | The child, the type, and the layout are now set. Changing them later means redoing pages. |
| ISBN and price | Publication |

## Decisions made by the agent

Made under [ADR 0006](../../docs/adrs/0006-agents-decide-under-delegation.md). The owner can reverse any of them.

| Date | Decision | Record |
|---|---|---|
| 2026-11-22 | All artwork is regenerated with an image model, text-free, with the originals as style references | [ADR 0007](../../docs/adrs/0007-generated-artwork-through-an-image-api.md) |
| 2026-11-22 | Trim is 8.5 x 8.5 in | [ADR 0008](../../docs/adrs/0008-square-8-5-inch-trim-for-helpful-little-tricks.md) |
| 2026-11-22 | Type is Fredoka, blue with red accents | [ADR 0009](../../docs/adrs/0009-fredoka-typeface-for-helpful-little-tricks.md) |

Smaller choices, not worth an ADR each:

| Choice | Reason |
|---|---|
| The child wears the blue and cream striped shirt on every page | It is on the cover and on the jar pages. The red sweater on the original left-hand pages is dropped so the child is recognizable. |
| Both left-hand pages show the child from behind | A child facing the reader shows their left hand on the reader's right. From behind, the picture matches what the child sees when holding up their own hands. |
| Trick pages carry a one-line caption under the headline | The headline is the saying. The caption tells the adult reading aloud how to do it. |
| The trick page is the left page and the benefit page the right | A lesson reads as one spread |
| "I can open jars and close them tight!" has "tight!" in red. "My left makes an L." became "My left hand makes an L." | The accent word carries the point of each page. "Hand" was added because the sentence is read aloud to a child. |

## Log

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
