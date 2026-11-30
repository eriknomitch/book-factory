# AGENTS.md

This file provides guidance to coding agents when working in this repository.

## What this repository is

A "book factory": shared tooling and documentation for producing books, plus one folder per book. Each book is built into a print-ready PDF per printer and a fixed-layout EPUB.

There are four books.

`books/erik-mooves-in/` is a story of 32 pages. As of 2026-11-24 all 32 pages and the covers are built, from a manuscript and a character sheet the owner approved, and the build passes every check. An agent has reviewed every picture and nobody else has. It waits on the owner's look, a Gujarati reader, and the owner's steps.

`books/helpful-little-tricks/` is the first book, and the one the factory puts on sale first ([ADR 0039](docs/adrs/0039-helpful-little-tricks-is-the-book-to-sell-first.md)). All 66 pages and the covers are built, and three reviews have been carried out ([reviews](books/helpful-little-tricks/reviews/README.md)). The third, on 2026-11-29, asked whether it will sell: it gave the book a cover chosen by a blind test on simulated shoppers, a store listing, and a [plan for putting it on sale](books/helpful-little-tricks/launch.md). The author is set and the build passes every check. It waits on the owner's look, the owner's words, and the owner's steps.

`books/brick-bot-puzzles/` is a puzzle book for children of about eight: four spatial puzzles with two toy robots built from bricks, in the `technical-drawing` style. As of 2026-11-28 all 24 pages and the covers are built. A script, `art/blueprints/make.py`, proves that each puzzle has one right answer and draws the layouts its pictures were rendered from ([ADR 0036](docs/adrs/0036-puzzle-pictures-laid-out-by-arithmetic.md)). The build fails the two checks for the owner's text, which is empty. An agent has reviewed every picture and nobody else has, and no child has tried the puzzles.

`books/three-knocks/` is a story in five chapters for readers of six to nine, in the `gouache` style. Each chapter stops one word short, and the child finds the word by solving five or six small puzzles that each have one letter for an answer ([ADR 0037](docs/adrs/0037-three-knocks-a-story-whose-chapters-end-one-word-short.md)). The build works every puzzle's answer out again from its data ([ADR 0038](docs/adrs/0038-a-spread-of-letter-puzzles-as-a-third-unit-of-content.md)). As of 2026-11-29 all 36 pages and the covers are built, with 29 puzzles. The build fails the two checks for the owner's text, which is empty. An agent has reviewed every picture and nobody else has, and no child has read it.

## Start here

1. Read the book's `progress.md`. It says what is finished, what is next, and what is waiting on the owner.
2. Follow [docs/producing-a-book.md](docs/producing-a-book.md). It has the working loop, the artwork review checklist, and the list of what the build checks.
3. To review or improve a book that already has pages, use the `review-book` skill in [.claude/skills/review-book/](.claude/skills/review-book/SKILL.md) ([ADR 0020](docs/adrs/0020-books-are-reviewed-top-down-in-four-stages.md)). It works in four stages, from the whole book down to the small details, and files each review in the book's `reviews/` folder.
4. To benchmark image models or prompt wording, or to test whether pictures are good enough, use the `benchmark-images` skill in [.claude/skills/benchmark-images/](.claude/skills/benchmark-images/SKILL.md) ([ADR 0030](docs/adrs/0030-image-benchmarks-with-their-own-cases-and-ledger.md)). The agent scores the pictures blind and the owner decides.
5. To try a book on a reader before a person has read it to a child, use the `read-aloud` skill in [.claude/skills/read-aloud/](.claude/skills/read-aloud/SKILL.md) ([ADR 0033](docs/adrs/0033-a-simulated-reading-by-a-persona.md)). A fresh agent that has not seen how the book was made reads it aloud as a persona, such as a parent reading to a child of four, one opening at a time. It predicts what both of them do, marks every stop, and files a report in the book's `readings/` folder. The report is a prediction, and says so.
6. To create a one-off image that is not a page of a book, use the `create-image` skill in [.claude/skills/create-image/](.claude/skills/create-image/SKILL.md) ([ADR 0032](docs/adrs/0032-free-images-outside-any-book.md)). It asks for the style, the subject, and the model, and saves the image with its metadata under `build/images/`.

## Commands

```
python3 -m factory.build <book>                           Build PDFs, covers, EPUB, previews; run all checks
python3 -m factory.art page <book> lessons/<slug>:trick   Draft an illustration at 1K, with the draft model
python3 -m factory.art page <book> story/<slug>:left      The same, for a page of a story spread
python3 -m factory.art compare <book> <target>            Run one prompt on several image models, side by side
python3 -m factory.art clear <book> <target> <image>      Measure a draft's or a render's text area
python3 -m factory.art finalize <book> <target> <draft>   Re-render an approved draft at 4K, with the quality model
python3 -m factory.art promote <book> <candidate> <path>  Make a reviewed 4K image a master
python3 -m factory.art spend <book>                       Image spend so far
python3 -m factory.art model [<model>]                    What an image model accepts and costs
python3 -m factory.art bench <name> [--dry-run]           A benchmark: several prompts on several models, numbered for blind scoring
python3 -m factory.art bench-spend                        Benchmark spend so far
python3 -m factory.art image <name> --prompt "..."         A free image for no book, in any style, on any model, saved untracked with metadata
```

The `justfile` at the root wraps these (`just` lists the recipes; `just build`, `just draft lessons/<slug>:trick 2`, `just compare lessons/<slug>:trick`, `just spend`), and adds `just doctor` to check a session's tools and `just links` to check every relative link in the `.md` files.

`compare` sends a page's prompt and references, or a text file with `--prompt-file`, to each model in `compare-models` in [image-models.yaml](image-models.yaml), or to the models named with `--models`. It writes the images and a labelled `sheet.jpg` to `build/<book>/art/<name>/compare/`. Each model gets the same prompt, references, aspect ratio, and seed, as far as it accepts them. As of 2026-11-28 five of the eleven default models accept a seed: the Flux models, except `flux-3-image`. The details are in step 2 of the runbook.

`bench` is for a benchmark, and belongs to no book. It runs the fixed cases in `benchmarks/cases.yaml`, pages of a book, or prompt files, on several models, and writes numbered images, sheets, and a key to `build/benchmarks/<date>-<name>/`. Its spending is logged in `benchmarks/spend.csv` and has no cap: the owner set none on 2026-11-28. Run it with `--dry-run` first and say what the run will cost. Use it through the `benchmark-images` skill.

`image` is for a picture that belongs to no book. The style is a folder in `styles/` (`--style`), a book's (`--book`), free words (`--style-text`), or none. The models are ids, or `draft` or `quality`. It writes each PNG and a `.json` of its metadata to `build/images/<date>-<name>/`, which is not tracked. It has no ledger and no cap. Use it through the `create-image` skill.

A book with a `listing.yaml` gets its store listing from the same build: `build/<book>/listing/listing.md` with every field ready to paste, and pictures for the product page cut from the built pages ([ADR 0041](docs/adrs/0041-a-listing-kit-for-each-book.md)).

There is no linter and no test suite. The build's checks are the tests: `python3 -m factory.build <book>` exits 1 if any fails.

The cloud environment's setup script installs WeasyPrint, fontTools, EPUBCheck, `just`, and the OpenRouter plugin for Claude Code, and pulls the artwork from Git LFS. If a tool is missing, or a master image turns out to be a few lines of text, see "What a session needs" in the runbook. Image requests need the OpenRouter key that is saved on the cloud environment. The key is added by the network proxy and is not visible in the container. The `OPENROUTER_API_KEY` variable holds a placeholder, not the key.

## You may decide. Record it.

The owner has delegated decisions ([ADR 0006](docs/adrs/0006-agents-decide-under-delegation.md)). Do not stop to ask about a book's open decisions, folder names, layout, wording, or art direction. Decide, write an ADR marked Accepted and "Decided by: an agent, under 0006", and list it in the book's `progress.md`.

Stop and ask only for:

- Spending past `art.budget_usd` in the book's `book.yaml`.
- Changing a model in `image-models.yaml`, a style's model, a book's model, or a style's text because of a benchmark. The agent recommends and the owner decides.
- The author name, copyright line, dedication, and any legal text.
- ISBN, pricing, and store categories. A book's `listing.yaml` may hold a recommendation for each, with its reason.
- Uploading or submitting anything to a printer or store.
- Deleting or replacing artwork the owner made by hand. The files in `books/helpful-little-tricks/images/` are the owner's originals. Keep them.

When something only the owner can supply is missing, carry on with everything else and list it under "Waiting on the owner" in `progress.md`.

## While working

- Make and edit artwork only with `factory.art`. The OpenRouter plugin has an image skill that offers itself when an illustration is asked for. Do not use it for a book: it skips the budget, the spend ledger, the style text, and the reference images ([ADR 0010](docs/adrs/0010-artwork-requests-only-through-the-art-tool.md)). The plugin is for looking things up, as described in the runbook.
- `compare` spends from the book's budget like any draft: one image per model, and the OpenAI models at quality `high` unless `--quality` says otherwise. A picture from `compare` is a comparison, not a draft of the book. A draft is painted with the draft model and a master with the quality model.
- A puzzle whose answer is a letter is written as data in a `puzzles.yaml`, never as free words with an answer beside them. The build proves it ([ADR 0038](docs/adrs/0038-a-spread-of-letter-puzzles-as-a-third-unit-of-content.md)). Read the clue of every `first` and `sound` puzzle yourself: the build checks the letter, not the clue.
- A word that the reader is to find is not shown in a picture on the opening that asks for it, or on the cover.
- A picture on which a puzzle's answer depends is laid out by a script and rendered with `finalize`, not drafted from words. Compare the render with the script's data, item by item: a render has moved a flag to the other claw ([ADR 0036](docs/adrs/0036-puzzle-pictures-laid-out-by-arithmetic.md)).
- Look at every image you generate before using it. A script cannot tell whether an arrow turns the right way or a hand has five fingers. Use the review checklist in the runbook.
- A cover is judged at the size of a search result first: 160 px, on white, in a row. Words on a cover's pictures are set with `caption`, never by eye: the build fails a caption that touches a picture ([ADR 0040](docs/adrs/0040-a-cover-on-a-band-of-colour.md)).
- A test of covers on simulated shoppers is a prediction by agents, like a mock reading. Do not report it as what buyers think.
- A listing says only what the book keeps. `ai_line` and `author_bio` in a `listing.yaml` are the owner's words: leave them empty.
- Send the owner preview images as spreads are finished. Previews are written to `books/<book>/previews/` by every build.
- Add to `progress.md`, commit, and push after each finished lesson. The container is temporary.
- The owner's text goes in `owner` in the book's `book.yaml`. Leave it empty until the owner supplies it. The build fails two checks while it is empty, and that is the correct result.
- A reading made with the `read-aloud` skill is a prediction by an agent. Do not report it as what readers think, and do not count it as the read-aloud with a child that each book waits for.
- Do not say a book is publishable while a check fails or a page has not been reviewed. The owner's steps (printer previewer, printed proof) still come after.

## Factory and book are separate

- `factory/` is the build code and page templates. `docs/` is the shared documentation: ADRs in `docs/adrs/`, research notes in `docs/research/`.
- `benchmarks/` is the image benchmark: the fixed cases, the spend ledger, and the runs that were written up ([ADR 0030](docs/adrs/0030-image-benchmarks-with-their-own-cases-and-ledger.md)).
- `.claude/skills/` holds the skills: reviewing a book, reading it aloud as a persona, benchmarking images, and making a free image. A skill holds a procedure and its scripts, and nothing about any one book.
- `image-models.yaml` names the image models for every style and book: `quality-model` paints what is printed (`finalize`), `draft-model` paints drafts (`page`), and `compare-models` is the list `compare` and `bench` run ([ADR 0031](docs/adrs/0031-image-models-in-one-file.md)). A style or a book may set its own.
- `styles/<name>/` is a painting style that books share: the technique in words, the paper sheet and colour. A book names it as `art.style` and keeps its own palette and characters in `art/subject.txt` ([ADR 0028](docs/adrs/0028-art-styles-shared-across-books.md)). A change to a style reaches every book that uses it.
- `books/<book>/` holds everything specific to one title. Its layout is described in the runbook.

Placement rule: if a fact or file would be true for a second book, it belongs to the factory. If it is true for one title only, it belongs in that book's folder. Type sizes, colors, and page order are in the book's `book.yaml`, not in the templates.

## Documentation conventions

These are defined in `docs/README.md`, `docs/adrs/README.md`, and `docs/research/README.md`. The parts that are easy to violate:

- Three kinds of document, kept apart: research notes record facts and their sources and make no decisions; ADRs record one decision and link to research instead of repeating figures; open decisions list what is pending.
- Research notes are named `YYYY-MM-DD-topic.md` and are not rewritten. When requirements are re-checked, add a new dated note and mark the old one superseded. Do not edit figures in an old note.
- A fact that could not be confirmed against an official source goes under "Not verified" in its note.
- ADR numbers are never reused. An Accepted ADR is not edited to change its decision: write a new ADR and mark the old one "Superseded by NNNN". Typo and broken-link fixes are allowed.
- To add an ADR: copy `docs/adrs/template.md`, add a row to the index in `docs/adrs/README.md`, and remove the entry it resolves from the book's `open-decisions.md`.
- Printer and store requirements change. Figures in the research notes carry the date they were checked and should be re-checked against the linked official pages before files are submitted.

## Links

All cross-references are relative Markdown links, and files in `books/` and `docs/` link to each other in both directions. After moving or renaming a file, check every relative link in every `.md` file.

## Known inconsistencies

- ADR 0001 (Accepted) says pending decisions are kept in `docs/open-decisions.md`. That file now lives at `books/<book>/open-decisions.md`.
- ADRs 0002 and 0003 are factory decisions but were written for the first book: 0002 uses "lesson" as the unit of content, 0003 gives pixel sizes for an 8.5 x 8.5 in trim, and both link into `books/helpful-little-tricks/`. The build code knows three units of content: a lesson with a "trick" and a "benefit" page, a story spread with a `left` and a `right` page ([ADR 0024](docs/adrs/0024-a-story-spread-as-a-second-unit-of-content.md)), and a spread of letter puzzles ([ADR 0038](docs/adrs/0038-a-spread-of-letter-puzzles-as-a-third-unit-of-content.md)). Front and back matter use a `title`, a `text`, or a `chart` page.
- ADR 0004 expects fonts embedded in full. WeasyPrint 70.0 subsets them even with `full_fonts=True`. They are embedded, which is what the printers require.
- The research so far covers picture books only (fixed-layout EPUB, full-page artwork with bleed). Reflowable, text-heavy books have not been researched.
- `.claude/settings.json` turns on the OpenRouter plugin, but a cloud session does not load plugins from that file. In cloud sessions the plugin comes from the environment's setup script. As of 2026-11-22 that has not been seen to work in a fresh session ([re-check note](docs/research/2026-11-22-cloud-session-recheck.md)).
- The cover image the owner made is portrait, has toy bricks in the jar, and has the title painted in. The cover that is built is square, has cookies in the jar, and sets the title as type ([ADR 0018](docs/adrs/0018-cover-with-pictures-from-inside-for-helpful-little-tricks.md)). The owner's image is kept and not printed.
- Lulu describes a casewrap cover in two ways that disagree on board size, wrap, and hinge. `factory/profiles.yaml` follows Lulu's generated template ([covers, costs, and store rules](docs/research/2026-11-22-covers-costs-and-store-rules.md)).
- Three masters of Helpful Little Tricks were changed when they were promoted, with `--fade-top` or `--shrink`: both hug-a-tree pages and the title page. Their 4K sources are in `build/`, which is not tracked, so those three cannot be re-promoted in a fresh session without rendering them again. Six more right-hand masters were made smaller on 2026-11-22 by promoting the master itself with `--shrink`, to make room for the "Your turn" line. The larger versions are in the repository's history.
- Fredoka's kerning table pulls a capital V into the letter or space before it. "BIV" lost its I, and "My Very" and ", Venus" lost their space. Two lesson pages of Helpful Little Tricks set `kern: false` for that. Check any new line that has a capital V after an I or after a space.
- The stylesheet styles lesson pages for every book. A story book's `book.yaml` therefore carries `caption_pt`, `caption_top`, `caption_margin`, and `number` in its `layout`, and uses none of them.
- A puzzles page reuses the lesson's caption settings for the line under its headline, and the stylesheet's class for it, so `caption_margin` positions that line in Three Knocks.
- The draft model paints a picture higher than the composition rule asks, in the `gouache` and `technical-drawing` styles. Masters of those books were promoted with `--shrink`.
- Every limit under `stores` in `factory/profiles.yaml` was seen in a search summary or recalled by an agent. None was read on the store's own page ([selling a picture book](docs/research/2026-11-29-selling-a-picture-book.md)).
- Only Helpful Little Tricks has the cover of ADR 0040 and a store listing. The other three books have neither, and their covers were never tested.
- The front of Helpful Little Tricks' cover no longer repeats the title page's type: it sets its own positions in `cover.front`.
- The `justfile` recipes default to the first book. For another, name it: `just build erik-mooves-in`, or `just book=erik-mooves-in promote ...`.
- A lesson is numbered and called a lesson in the build's checks and messages. In Brick Bot Puzzles a lesson is a puzzle, and its second page's line is led by "Hint:", not "Your turn:".
- Label positions in a `lesson.yaml` are tied to the master they were set on. A master that is redrawn or made smaller needs its labels looked at again ([ADR 0017](docs/adrs/0017-words-on-pictures-are-set-as-live-type.md)).
