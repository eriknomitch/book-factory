# Producing a book

How a book goes from its folder to built files. Written for a coding agent working with little or no supervision, and for a person who wants to know what the agent will do.

What an agent may decide alone, and what it must stop for, is in [ADR 0006](adrs/0006-agents-decide-under-delegation.md).

## Starting a run

A prompt like this is enough:

> Take Helpful Little Tricks from where it is to a complete, publishable book. Follow docs/producing-a-book.md. Log progress in the book's progress.md and send me previews as you go.

The agent reads the book's `progress.md` first. It says what is finished, what is next, and what is waiting on the owner.

## What a session needs

| Need | Where it comes from | If it is missing |
|---|---|---|
| WeasyPrint, fontTools, EPUBCheck | The cloud environment's setup script | Run `pip install -r requirements.txt`, and install EPUBCheck to `/opt/epubcheck` from its GitHub release |
| An OpenRouter key | A network secret for `openrouter.ai` on the cloud environment. The proxy adds it to requests, and the `OPENROUTER_API_KEY` variable there holds a placeholder. Outside a cloud session, the variable holds the key. | Ask the owner. Never ask for the key in chat. |
| Master artwork | Git LFS, pulled by the setup script | `git lfs pull`. A master that is a few lines of text is a pointer that was not pulled. |
| The OpenRouter plugin | The setup script | `claude plugin install openrouter --marketplace OpenRouterTeam/skills`. It loads when Claude Code next starts. Nothing in the build needs it. |

If `git lfs pull` fails with "Git credentials not found", an earlier failed pull has left a setting behind. Remove it and pull again:

```
git config --unset-all "lfs.$(git remote get-url origin).git/info/lfs.access"
git lfs pull
```

What was tested, and how, is in the [build environment note](research/2026-11-22-build-environment.md) and the [re-check of a fresh session](research/2026-11-22-cloud-session-recheck.md).

## Layout of a book folder

```
books/<book>/
  book.yaml              Title, trim, type, colors, layout, printers, art settings, page order
  progress.md            Log of the work: done, next, decisions, spend, waiting on the owner
  open-decisions.md      Decisions still pending
  lessons/<slug>/
    lesson.yaml          Headline, caption, alt text and art prompt for the two pages
    trick.jpg            Master artwork (Git LFS)
    benefit.jpg
  matter/
    <page>.yaml          One front or back matter page: template, text, art prompt
    <page>.jpg           Its master artwork, if it has any
  art/
    style.txt            The painting style and the recurring character, in words
    layout.txt           The composition rule that keeps the headline area empty
    references/          Images sent with every request so the look stays the same
    paper.jpg            Blank paper, the background of text-only pages
    spend.csv            Every image request and its cost
  fonts/                 Font files and their license
  previews/              Small images of every spread, rebuilt by each build
```

Build outputs and art candidates go to `build/<book>/`, which is not tracked.

## The loop

Work one lesson at a time, and finish it before starting the next.

### 1. Write the lesson

Create `lessons/<slug>/lesson.yaml` and add the lesson to `pages` in `book.yaml`.

- Check the trick itself is true before drawing it. A mnemonic that is wrong, or that only works in one country, does not belong in the book.
- Headline: at most two lines. `*word*` sets a word in the accent color.
- Caption: one short line, on the trick page only. It says how to do the trick.
- Alt text: what the picture shows, for a reader who cannot see it.
- Prompt: describe the scene only. The style and the composition rule are added by the tool. Spell out anything that carries the lesson: which way an arrow turns, which hand, how many of something.

### 2. Draft the art at 1K

```
python3 -m factory.art page <book> lessons/<slug>:trick --count 2
python3 -m factory.art page <book> lessons/<slug>:benefit --count 2
```

Look at every draft with the review checklist below. If a draft fails, change the prompt and draft again. Do not render a failed draft at 4K hoping it improves.

The tool asks OpenRouter what the model accepts and sends only that. A resolution, aspect ratio, or number of references the model would refuse stops the run before anything is spent. To see what a model accepts and costs:

```
python3 -m factory.art model <model>
```

### 3. Render the approved draft at 4K

```
python3 -m factory.art finalize <book> lessons/<slug>:trick build/<book>/art/lessons/<slug>/trick/<draft>.png
```

The 4K image is a new painting that follows the draft. Review it again, at full size around hands and faces.

### 4. Promote it to a master

```
python3 -m factory.art promote <book> build/<book>/art/lessons/<slug>/trick/final/<file>.png lessons/<slug>/trick.jpg
```

This corrects the paper tone to the book's paper color, resizes to the master size, and saves the JPEG.

### 5. Build and check

```
python3 -m factory.build <book>
```

This writes one interior PDF per printer, the EPUB, the previews, and `build/<book>/checks.txt`. The exit code is 1 if a check fails. Fix every failure before moving on, except the page count minimum while the book is still short.

### 6. Look at the previews

Open `books/<book>/previews/`. The checks do not see what a reader sees: type sitting on hair, two facing pages that clash, a caption that reads badly aloud.

### 7. Log, commit, push

Add an entry to `progress.md`, commit the lesson with its masters and previews, and push. The container is temporary, and a pushed commit is the only thing that survives it. Send the owner the new spread.

## Review checklist for artwork

A draft must pass every line that applies.

| Check | How |
|---|---|
| The lesson is drawn correctly | Trace each arrow from tail to head. Name which hand is which from the child's body, not from the side of the image. Count the things the lesson counts. |
| Hands | Five digits on every hand. Zoom in. |
| The child | Same hair, face, and clothes as the character sheet |
| No text | No letters or numbers anywhere, including on signs, calendars, and clothing |
| Headline area | Empty paper. The build measures this, but look as well. |
| Edges | Nothing important within 0.5 in of the trim. Faces and hands are not cut by the page edge. |
| Style | Watercolor and pencil on cream paper, like the references. Not glossy, not 3D. |
| Nothing that belongs to someone else | No brand names, logos, or recognizable characters or toys |
| Sense | A child of five would know what is happening in the picture |

Mirror-image mistakes are the most common fault. A child facing the reader shows their left hand on the reader's right. When a lesson depends on left and right, draw the child from behind so the picture matches what the child sees.

## What the build checks

| Check | Limit |
|---|---|
| Master artwork | Exists, is square, and is at least the book's master size |
| Headline area of each master | No more than 1% of it is painted |
| Headline and caption | Fit their lines at the set type size |
| Alt text | Present for every image |
| Text contrast on the paper color | 4.5:1 for the main color, 3:1 for the accent |
| PDF page size | Matches the printer profile |
| PDF page count | Even, and at least the printer's minimum |
| PDF fonts | All embedded |
| PDF images | At least 300 ppi |
| Type | Inside the safety margin, and at least 7 pt |
| EPUB | EPUBCheck reports no errors. Images are under 3.2 million pixels. |

Printer profiles are in `factory/profiles.yaml`. Their figures come from the [print requirements](research/2026-11-21-print-requirements.md) and must be re-checked before files are submitted.

## Money

Each image request is logged in `art/spend.csv`. `python3 -m factory.art spend <book>` prints the total. The tool stops at `art.budget_usd` in `book.yaml`. Raising the budget is the owner's decision.

A finished page cost about US$0.30 in the pilot. OpenRouter refuses parallel requests when the account's credit is low. The tool waits and retries.

The budget is the book's limit. The credit on the OpenRouter account is a separate limit, and it can run out first. In a cloud session this prints the credit bought and used:

```
curl -s -H "Authorization: Bearer proxy-injected" https://openrouter.ai/api/v1/credits
```

## The OpenRouter plugin

The plugin `openrouter@openrouter` adds skills for the OpenRouter platform to Claude Code. What it holds and how it behaves in a cloud session is in the [re-check note](research/2026-11-22-cloud-session-recheck.md). The rule for using it is [ADR 0010](adrs/0010-artwork-requests-only-through-the-art-tool.md).

| Use it for | Skill |
|---|---|
| Finding a model's exact id, and comparing models and prices | `openrouter-models` |
| Rankings of image models, as evidence for a research note | `openrouter-benchmarks` |
| Listing image models and their parameters | `openrouter-images`, its `discover.ts` script only. `python3 -m factory.art model` gives the same for one model. |

Do not use its `generate.ts` or `edit.ts` scripts for a book's artwork. Those requests are not counted against the budget, are not logged, and carry neither the style text nor the references.

The plugin's scripts are TypeScript and call the API with Node's own `fetch`. In a cloud session that needs `NODE_USE_ENV_PROXY=1` in front of the command, according to the container's proxy notes. This has not been tried.

## What only the owner can do

- Give the author name, the copyright line, and any dedication.
- Buy or assign an ISBN, and set the price.
- Upload files to a printer or store, and read what its previewer reports.
- Order a printed proof and judge the color and sharpness on paper.
- Declare AI-generated content where a store asks.
- Decide that the book is finished.

A book is ready for these steps when the build passes every check, every page has passed the review checklist, and `progress.md` lists nothing as unfinished.
