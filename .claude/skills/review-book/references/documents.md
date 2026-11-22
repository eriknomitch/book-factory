# The documents of a review

A review lives in `books/<book>/reviews/YYYY-MM-DD-<topic>/` and holds four files. Each has one job, and they are kept apart for the same reason research notes and ADRs are: a reader who wants the judgement should not have to dig it out of the facts, and a reader who doubts the judgement should be able to check the facts.

| File | Job | Written |
|---|---|---|
| `prompt.md` | The owner's request and later messages, word for word | At the start, and added to as the owner writes |
| `data.md` | What was run, read, measured, and searched. Facts only. | During stage 1 |
| `review.md` | The judgement, the plan, and the owner's answers | Stage 1. Not rewritten after approval, apart from its status line. |
| `outcome.md` | What was done with the plan | When stage 4 is finished |

`books/<book>/reviews/README.md` is the index. Create it with the first review.

Write all of them the way the repository's other documents are written: short plain sentences, tables for anything with more than two parts, relative Markdown links, dates on facts. Link to ADRs and research notes instead of repeating their figures. After writing, run `scripts/check_links.py`.

If a book already has a review folder, read one as an example of the form. Take the form from it, not the findings.

## Contents

- [prompt.md](#promptmd)
- [data.md](#datamd)
- [review.md](#reviewmd)
- [outcome.md](#outcomemd)
- [reviews/README.md](#reviewsreadmemd)

## prompt.md

```markdown
# The owner's prompt for the <topic> review

Received: YYYY-MM-DD. This is the owner's request, word for word. The [review and plan](review.md) answers it. The [data](data.md) is what the review rests on.

## The prompt

(the request, in a fenced block, unchanged: no fixed typos, no trimmed lines)

## Later messages

(each later message that steers the review, in its own fenced block, in order, with one line before it saying what it answered)
```

Keep a correction as well as the answer it corrects. The record should show what the owner said, including when they changed their mind.

## data.md

```markdown
# Data for the <topic> review

Gathered: YYYY-MM-DD. This file holds what the [review and plan](review.md) rests on: what was run, what was read, what was measured, and what was searched. It records facts and makes no decisions. The request it answers is in [prompt.md](prompt.md).

## The session

| | |
|---|---|
| Commit reviewed | |
| Build | the command, and how long it took |
| Checks | passed, warnings, failed, and why each failure |
| Pages | the count, and what they are |
| Files built | |
| Image spend in the ledger | spent, budget, left |
| Image account | credit left |
| Image requests made for the review | |

## What was read

(the files, the previews, the owner's originals: say which were opened and which were not)

## The pages as read

(the table from `page_text.py <book> --markdown`, with any columns the review needs added: who chose the unit, who it is for, its proposed new place. Say which columns are judgement.)

Counts taken from this table:

| | |
|---|---|

## Measurements

(each with its method, so that someone can repeat it: what was measured, how, and the threshold that was used)

## What the pictures show

(only where a finding depends on it: the page, what its content depends on, what the picture has)

## Searches

| Query | What came back |
|---|---|

(say whether a summary, a listing, or the thing itself was read)

## Options thought of and not taken

| Option | Reason |
|---|---|

## Not verified

(everything above that rests on a summary, a single source, a judgement, or a check that could not be run)
```

Leave out a section the review does not need. Do not leave out "Not verified".

## review.md

```markdown
# Review and plan: <Title>

Written: YYYY-MM-DD, by an agent, at the owner's request. Status: waiting for the owner to approve the plan at the end.

How it was done: (two or three sentences: built, read in order, what else was looked at)

The owner's request is kept word for word in [prompt.md](prompt.md). What was run, read, measured, and searched is in [data.md](data.md).

## The short version

(three short paragraphs: is the idea good and is there room for it, what the book is like now, what kind of change fixes it and what it costs)

## 1. Audience
## 2. Use
## 3. Promise
## 4. Structure
## 5. Arc and flow
## 6. The systems
## 7. Benefit and enjoyment

(one section for each question in the skill, each answered from the book with the page or the count that shows it. Tables where a section compares things.)

## What I would not change

| Kept | Why |
|---|---|

## The plan

Each change is one I am confident makes the book better. Costs are for artwork. Everything else is type and build work.

### Stage 2: the top level

| # | Change | Reason | Art cost |
|---|---|---|---|

(the page count after the changes, and whether each printer accepts it)

### The new order

(only if the order changes: the units in their new places, grouped)

### Stage 3: the parts

(what will be decided unit by unit, and which pages are expected to need the hardest look)

### Stage 4: the small details

(the list)

### Money

| Use | Cost |
|---|---|

(what is available, what the plan uses, what is held back)

## Outside the pages

(price, format, how it is sold, anything the owner should know that the plan does not touch)

## Questions for the owner

1. (each with a recommendation, and whether the thing asked about was the owner's own choice)

## The owner's answers

(added once they are given: the date, a table of question and answer, and the approval)

## Comparable books looked at

(what was found, how it was read, and a link to the searches in data.md)
```

When the owner approves, change the status line to say so and add the answers. When the plan has been carried out, add a link to `outcome.md` to the status line. Change nothing else: a later reader should see the plan as it was approved.

## outcome.md

```markdown
# Outcome of the <topic> review

Written: YYYY-MM-DD, when all four stages were done. The [review](review.md) holds the findings and the plan. The [prompt](prompt.md) holds the owner's request and answers. This file says what was done with them.

## What changed, stage by stage

### Stage 1: the concept, and the book as a whole
### Stage 2: the top level

| Change | Record |
|---|---|

### Stage 3: the parts

| Page | Change | Why |
|---|---|---|

(and how many units were left as they were)

### Stage 4: the small details

| Detail | Fix |
|---|---|

## What was not changed, and why

| Left alone | Why |
|---|---|

(include anything the plan promised that was not done)

## What is still open

| Item | Whose |
|---|---|

## Money

| | Requests | Cost |
|---|---|---|

## Checks

(the build's result on the day, and what has not been checked by anyone)
```

## reviews/README.md

```markdown
# Reviews of <Title>

Reviews of the whole book. Each review has its own folder, named `YYYY-MM-DD-topic`, and is not rewritten once its plan is approved. A later review gets a new folder.

A review judges and proposes. It makes no decision by itself: what is carried out is recorded as ADRs and in the book's [progress.md](../progress.md).

| Date | Review | Status |
|---|---|---|

## What a review folder holds

| File | Contents |
|---|---|
| `review.md` | What works, what does not, what stays, the plan, and the owner's answers |
| `prompt.md` | The owner's request, word for word |
| `data.md` | What was run, read, measured, and searched. Facts only, with a "Not verified" section. |
| `outcome.md` | Written when the plan has been carried out: what changed at each stage, what was left alone and why, and what is still open |
```

Link the review folder from the book's `README.md` and `progress.md` when it is created.
