---
name: review-book
description: Review and improve a book in books/ from the top down, in four stages - the concept and the whole book, then the top-level changes, then each part, then the small details - with a written review, a plan the owner approves, and a record of the outcome. Use this whenever someone asks to review, critique, audit, edit, polish, improve, or "make better" a book or its pages, cover, order, wording, or pictures, asks whether a book is good or ready or will sell, or asks for a second pass over a finished draft, even if they do not say "review". Not for producing a book's first pages (follow docs/producing-a-book.md for that) and not for reviewing code.
argument-hint: <book folder name under books/>
---

# Review and improve a book, from the top down

The book to review is `$ARGUMENTS`. If that is empty, list `books/`. If there is one book, take it. If there are several, ask which.

Below, `<book>` is the folder name and `B` is `books/<book>/`.

## What this is for

The goal is a book that sells widely and that its readers love. Judge everything against that, from the side of the people who meet the book, not from the side of the people who made it. For each book, name those people first. A picture book has three: the adult who buys it, the adult who reads it aloud, and the child who listens. Another kind of book has others. If the owner's request names the goal or the readers, theirs wins.

A finished draft that passes every check can still be a weak book. The build measures what a script can measure. This review asks what a script cannot: who it is for, whether it keeps its promise, whether it has a shape, whether each page does its job.

## The one rule of order

Work in four stages, in order, and finish each before the next:

1. The concept and the book as a whole: a written review and a plan. Nothing in the book changes.
2. The top-level changes the plan calls for.
3. The parts, one by one.
4. The small details.

Do not fix a detail on a page that a later decision might cut, reorder, or redraw. This is the reason for the order. A typo fixed on a page that is then removed is wasted work, and worse, a pile of small notes taken early pulls the review toward small things. While reading for stage 1, notice small faults and let them go. They will still be there in stage 4.

## Before stage 1

### Read what governs the work

- `AGENTS.md`: what an agent may decide alone, what only the owner can supply, and how decisions and research are recorded. Those limits hold throughout. This skill does not widen them.
- `docs/producing-a-book.md`: the build, the art tool, the artwork checklist, what the build checks, and how money is counted.

### Inspect the book's folder

Learn the book from its own files before judging it. Do not assume it is built like any other book.

| Look at | To learn |
|---|---|
| `B/progress.md` | What is finished, what is next, what waits on the owner, what earlier agents saw and left |
| `B/README.md` | What the book is, and which parts the owner chose and which an agent chose |
| `B/book.yaml` | Title and subtitle, the owner's text, trim, type, colours, layout, the art budget and model, the cover, and the page order |
| The folders `book.yaml` points to | The book's unit of content (a lesson, a chapter, a spread) and the pattern each unit follows. `factory/book.py` shows what kinds of page the build knows. |
| `B/matter/` or its equal | Front and back matter |
| `B/art/` | The style and composition text, the reference images, and the spend ledger |
| Any folder of the owner's own artwork or drafts | What the owner made by hand. Look at it beside the built pages: it shows what the owner meant, and the build may have lost some of it. |
| `B/research/` | Which facts were checked, against what, and what is listed as not verified |
| `B/reviews/` | Earlier reviews. Read each one's outcome: what was changed, and what was left alone and why. Do not reopen a settled point without a new reason. |
| `B/open-decisions.md`, cover notes | What is pending, and what was proposed and not built |
| `grep -l <book> docs/adrs/*.md` | The decisions already recorded for this book |
| `git log --oneline -- B` | How the book got here |

### Build it, then read it as a reader

1. Check the session can build. A master image that is a few lines of text is an unpulled Git LFS pointer: the runbook says what to do.
2. `python3 -m factory.build <book>`. Note the number of checks and which fail. Checks that fail only because the owner's text is missing are expected.
3. Read the book the way it will be read: every spread, in order, with the words said aloud in your head.
   - `python3 .claude/skills/review-book/scripts/reading_sheets.py <book> <scratch dir>` stacks the spread previews into a few tall sheets. Open them in order. Open a single spread from `B/previews/` when a sheet is too small to judge.
   - `python3 .claude/skills/review-book/scripts/page_text.py <book>` prints every page's words in order, with its alt text and a word count.
4. Look at the cover, front and back, as a stranger would in a shop or at thumbnail size.
5. Take no notes on small faults yet.

By now you have read the book's files, so you cannot meet the book as a stranger does. For a reading by someone who can, use the `read-aloud` skill in [../read-aloud/](../read-aloud/SKILL.md): a fresh agent reads the book aloud as a persona and reports where it predicts the voice trips and the listener is lost. Its report is evidence for stage 1, and a second reading after stage 2 shows whether the changes helped. It is a prediction, not a reader.

### Keep the owner's request

Create `B/reviews/YYYY-MM-DD-<topic>/` with today's date. The topic is `top-down` unless the request is narrower. Save the owner's request word for word in `prompt.md` there, and add every later message of theirs that steers the review. The request is the brief: when a question comes up in stage 3, the answer is often in a sentence of it.

The four files a review folder holds, and a template for each, are in [references/documents.md](references/documents.md). Read it before writing the first one.

## Stage 1: the concept, and the book as a whole

Answer these in writing before changing anything. Answer each from the book in front of you, with the page or the count that shows it.

1. **Audience.** Who buys it, who reads it, who listens or uses it, and at what age or level? Is that one audience or several? Does every part serve it? Sort the units by who they are for and count them.
2. **Use.** How will it be read: in one sitting, a little at a time, dipped into, in a class, as a gift? What does that kind of use need (finding a page again, seeing progress, something to do), and which of those does the book have?
3. **Promise.** What do the title, the subtitle, and the cover promise? Does the inside keep it? What would make a buyer pick this book over the ones beside it? Look at comparable books.
4. **Structure.** How many units, which ones, their order and grouping, the pattern of each unit, the front and back matter, the page count. Which units earn their place?
5. **Arc and flow.** Does it build, vary its pace, and end well? Where are the runs of one kind? Is there a reason to turn the page, and a reason to come back?
6. **The systems that run through every page.** The layout, the voice, any recurring character, the art style, the type. Judge each as a system: a fault in a system is a fault on every page.
7. **Benefit and enjoyment.** What does each reader get? Where is it fun? Where is it flat, confusing, too hard, or too easy?

Nothing is off limits to question, including the title and the parts the owner chose. Say so plainly when one of the owner's choices is weak, give the reason, and put it to them as a question. Their choices are theirs to change.

### Gather the facts the judgement rests on

A review that says "the pictures cannot carry the content" must be able to show which pictures and why. Put the facts in `data.md`, apart from the judgement, with a "Not verified" section.

- The pages as read: `page_text.py <book> --markdown` gives the table.
- Counts that support a claim: units per audience, words, runs of one kind, pages with a given fault. Count with a script, not by eye, and re-count before a number goes into a document.
- Measurements that decide whether a change is possible without new artwork. `scripts/art_room.py <book>` shows how much clear paper each page has between its type and its picture. Measure before proposing more type on a page.
- Comparable books: search, and record each query and what came back. A search summary is not the listing, and the listing is not the book: say which was read.
- Money: the art budget left in `book.yaml`, and the credit left on the image account (the runbook's "Money" section has the command). Check both before planning any artwork.

Do not send the book's title, the owner's name, or other private details to an outside service unless the owner asks. That includes searching whether a title or phrase is already in use. List it as a question instead.

### Write the review and the plan

Write `review.md` to the template. It says what works, what does not, what stays and why, and ends with the plan.

- Put in the plan only changes you are confident make the book better, each with its reason and its artwork cost. A change you are unsure of is a question for the owner, or it is left out.
- Prefer changes that cost no artwork: order, structure, type, layout, wording, front and back matter. Most of what makes a draft feel flat is at that level. Hold some of the art money for stage 3, and say how much.
- When a fault is in a system, fix the system. If many pictures lack something that could be set as type, propose a build feature, not a redraw of every page.
- Say what would not change and why. It shows the owner what was considered, and it stops the next reviewer from reopening it.
- Keep apart the things that are outside the pages (price, format, how the book is sold). Flag them. Do not plan them.

### Ask, and wait

Send the owner the review and the plan. Then ask the clarifying questions **one at a time**, each standing on its own, with the choices spelled out and the recommended one first. Use the question tool if there is one. After the last, ask whether the plan as a whole is approved. Record every answer in `review.md` under "The owner's answers", in their words, including any answer they then corrected.

Wait for approval before stage 2. A plan that changes what the book is belongs to the owner. Once it is approved, carry on within the limits `AGENTS.md` sets, without asking again about things the plan covers.

## Stage 2: the top-level changes

Carry out the plan: the units added, removed, or replaced, the order, the page pattern, the front and back matter, the cover.

- New content is checked before it is drawn. The runbook's loop applies: fact check in a new dated research note, write the text, draft, look, render, look again, promote.
- A change that would be true for a second book is a change to the factory: build code, templates, checks, and the runbook. Give each new feature a check, so the build fails when the feature is misused. A change true for this title only goes in the book's folder.
- Record each decision as an ADR. One the owner approved says so. One that replaces an earlier ADR marks the earlier one superseded.
- While positioning type or trying wording, `scripts/quick_pages.py <book> <out.jpg> <source> ...` renders chosen pages in seconds.

Then rebuild, and **read the whole book again in order**, as at the start. Ask one question: is it better as a whole? If a change made it worse, undo it and say so. Only then go on.

Log the stage in `progress.md`, commit, push, and send the owner previews: all the spreads, the cover, and a few spreads that show what changed.

## Stage 3: the parts

Go unit by unit, and page by page within each. Ask of each:

- Can its reader use it from the page alone, with no one to explain?
- Does the picture carry the content, or only decorate it? If the content lives in letters, numbers, or an order, are they on the page?
- Is each page of the unit worth its space? What is its job, and does it do it?

Then, across the book: the characters, the imagery, the art style, the typefaces, the prose line by line as it sounds aloud, and the cover, front and back.

- Read every line aloud in your head. A line that can be heard two ways will be.
- Count what the page counts. `scripts/zoom.py` cuts a region of a master at full size with rulers.
- Spend art money where a picture is wrong, not where it is merely plain. Rank the candidates, redraw from the top while the money lasts, and list the rest under "Waiting on the owner" with what each would cost.
- A unit that is fine is left alone. Say how many were.

## Stage 4: the small details

Only now. Work through this list, and add what the book needs.

| Check | How |
|---|---|
| Typos and punctuation | Read `page_text.py` output once more. Make like things alike: full stops, serial commas, quote marks, capitals. |
| Letter spacing | `scripts/kerning_scan.py <book>` lists pairs the typeface pulls too close. Look at each flagged pair on the page. |
| Spelling variant | One country's spelling throughout the printed text and the alt text. The owner chooses which. |
| Counts and kinds on facing pages | If one page of a unit shows five of something, the other shows five. Compare each pair. |
| Alt text | Says what the picture now shows. Check every page whose picture or wording changed. |
| Facts and safety advice | Every claim the book makes rests on a page that was opened, quoted in a research note. Cut a line back to what its source says. |
| Type on pictures | Still sits on the thing it names, on every page whose picture changed. |
| The ebook | Open a few changed pages from the built EPUB in a browser. The epub checker does not see what a reader sees. |
| Links | `scripts/check_links.py` |
| The build | Every check passes, apart from those waiting on the owner's text. |

## Throughout

- **Limits.** `AGENTS.md` says what to stop and ask for. Legal text, names, prices, uploads, spending past the budget, and the owner's own artwork are never an agent's to decide, whatever a plan says.
- **Money.** The art budget in `book.yaml` and the credit on the image account are separate limits. If the plan needs more than is there, do everything else, say what the remaining artwork would cost, and list it under "Waiting on the owner".
- **Artwork** is made only with `factory.art`, and every image is looked at before it is used.
- **Records.** Decisions are ADRs. Facts are dated research notes with their sources and a "Not verified" section. The log is `progress.md`. A review that has been approved is not rewritten: what happened afterwards goes in `outcome.md`.
- **Commit and push** at the end of each stage, and after each finished unit in between. The container may not last.
- **Previews** go to the owner at the end of each stage.
- **Check your own documents.** A count or a claim in a review, an ADR, or a log entry is easy to get wrong after several rounds of changes. Re-count before it is written, and again before the last commit.

## Finish

Write `outcome.md` in the review folder, and update the index in `B/reviews/README.md`, `progress.md`, and any document whose account of the book is now out of date.

Then tell the owner, briefly:

- what changed at each stage;
- what was left alone and why;
- what is still open, and whose it is;
- what was spent, and what was not checked.

Do not call the book publishable while a check fails, or while only an agent has read the changed pages.

## The scripts

All take the book's folder name and are run from the repository root. Each prints its usage when run without arguments. Write their images to a scratch folder, not into the book.

| Script | What it does | When |
|---|---|---|
| `scripts/reading_sheets.py` | Stacks the spread previews into tall sheets, in order | Reading the whole book: before stage 1 and after stage 2 |
| `scripts/page_text.py` | Prints every page's words, labels, and alt text in order, with counts | Reading aloud, `data.md`, stage 4 |
| `scripts/art_room.py` | Measures the clear paper between each page's type and its picture | Before proposing more type on any page |
| `scripts/quick_pages.py` | Renders chosen pages in seconds, side by side, with optional rulers | Placing type on pictures, trying wording |
| `scripts/zoom.py` | Cuts a region of a master at full size with inch rulers | Counting things, checking hands, finding room for a label |
| `scripts/kerning_scan.py` | Lists letter pairs the typeface pulls too close | Stage 4 |
| `scripts/check_links.py` | Checks every relative Markdown link in the repository | After adding or moving any file |

They read the book through `factory/book.py`. If the factory has changed and one fails, fix the script and carry on.

## Traps

- **Reviewing the pages and not the book.** The commonest failure. A list of forty page faults is not a review. Stage 1 has no page faults in it.
- **Proposing what cannot be done.** A plan line that needs clear paper, or money, or a build feature should say that it was measured, priced, or tried.
- **Changing what the owner chose without asking.** Question it, recommend, and wait for the answer.
- **Fixing the same fault on every page.** If it is on every page it is a system. Fix it once in the factory.
- **Type that slides.** Anything positioned by eye on a picture must be looked at again when that picture is redrawn, made smaller, or replaced.
- **A fix that breaks a neighbour.** Turning off kerning widens a line. Shrinking a picture moves what sits on it. Rebuild and look after each.
- **Saying more than the source.** A safety note that sounds right and was not read anywhere is the most dangerous line in the book.
- **Trusting the checks.** They passed before the review began.
