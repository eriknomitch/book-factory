# The documents of a reading

A reading lives in `books/<book>/readings/YYYY-MM-DD-<persona>/`. The reader writes three kinds of file and the stage manager writes the rest. They are kept apart for the same reason research notes and ADRs are: the transcript is the record of the sitting, the report is a judgement of it, and someone who doubts the report can go back to the record.

| File | Job | Written by |
|---|---|---|
| `persona.md` | The owner's request, word for word, and the persona card with its seed | The stage manager, before the reading |
| `transcript.md` | The sitting, stop by stop, as it was predicted | The reader. Not edited afterwards. |
| `scores.csv`, `events.csv`, `book.csv` | The marks at each stop, each thing that happened, and the marks for the whole book | The reader. A value the stage manager corrects is listed in the report. |
| `report.md` | What the reading predicts, what was checked, and what to change | The stage manager |
| `observed.md` | What happened when a person read the book to a child | The stage manager, from what the person reports. Only once that has happened. |

`books/<book>/readings/README.md` is the index. Create it with the first reading.

A panel is one folder, `YYYY-MM-DD-<persona>-panel/`, with `reading-1/`, `reading-2/`, and so on inside it, each holding the reader's files and its own `persona.md`, and one `report.md` over all of them.

A reading of a book that is not in `books/`, made with `reading_pack.py --pdf`, is filed where the owner says. Without a place it stays in `build/readings/`, which is not tracked.

Write the report the way the repository's other documents are written: short plain sentences, tables for anything with more than two parts, relative Markdown links, dates on facts. After writing, check the links.

## Contents

- [persona.md](#personamd)
- [report.md](#reportmd)
- [observed.md](#observedmd)
- [readings/README.md](#readingsreadmemd)

## persona.md

`cast.py` prints the card. Put the request above it and the seed below it. This file goes into the pack, so it must say nothing about the book.

```markdown
# Persona: <the persona, in a few words>

## The request

(the owner's request, in a fenced block, unchanged. Leave out any sentence that describes the book or says what the owner hopes: the reader reads this file.)

## The reader

| | |
|---|---|
| Who | |
| Tonight | |
| How they read | |
| Reading aloud | |
| Pace | |
| Knows the book | |

## The listener

| | |
|---|---|
| Age | |
| Temperament | |
| Tonight | |
| The book's subject | |
| Books at home | |
| While being read to | |

## The sitting

| | |
|---|---|
| When and where | |
| Around them | |
| Which reading | |
| Time they have | |

## Where each line came from

| Line | From |
|---|---|
| (each line) | the request, the owner (a real person they described), or the draw |

Seed: (the number `cast.py` printed)
```

If a sentence of the request has to be left out of this file, keep the whole request in the report.

## report.md

```markdown
# A reading of <Title>: <the persona, in a few words>

Read: YYYY-MM-DD. This is a prediction. An agent played the reader and the listener described below. Nobody has read the book to a child for this report. Its results are predicted problems, to be checked by a person, and the last sections say how.

Status: (filed, waiting for the owner. Later: what was done about it, with links, and whether a real reading has been set against it.)

The sitting itself is in [transcript.md](transcript.md). The persona is in [persona.md](persona.md). The marks are in [scores.csv](scores.csv), [events.csv](events.csv), and [book.csv](book.csv).

## The short version

(three short paragraphs: how the sitting went and how long it took; the three predicted problems most worth acting on, each with its page; the three good moments most worth protecting, each with its page)

## Who read, and how

| | |
|---|---|
| The request | (word for word) |
| The reader | |
| The listener | |
| The sitting | |
| From the request, and from the draw | (which lines of the persona were given and which were drawn, and the seed) |
| The book as read | the commit, the build's result, the number of stops and pages |
| Was the reader cold? | (yes: a fresh agent given only the pack. Or no, and why.) |
| How many readings | (one, or a panel of N) |
| Changed by the stage manager | (each mark or event corrected in step 5, with the reason. "Nothing" if nothing.) |

## The sitting in numbers

(the table from `tally.py`. One sentence setting the time in all against the time the persona had.)

## The sitting, told

(a few sentences for each part of the book: what the two of them did. Take it from the transcript. Quote what the listener said where it shows something.)

## Stop by stop

(the table from `tally.py`. Add a last column, "What happened", with a few words per stop, and link each stop's number to its preview.)

## Predicted problems, ranked

(the table from `tally.py`, with two columns added by the stage manager:)

| # | Stop | Page | Kind | Severity | How many readings | Comes back | Rests on | What happened | Evidence | Checked on the page | Fix |
|---|---|---|---|---|---|---|---|---|---|---|---|

(Checked on the page: "confirmed", "not on the page", or "cannot be checked on a page". For a panel, add how many of the readings found it.)

### Taken out

| Stop | What the reader said | What the page shows |
|---|---|---|

(each prediction that rested on the page and was not there. Say whether the page is easy to misread.)

## Good moments to protect

(the table from `tally.py`. Say which of them a proposed fix could put at risk.)

## The marks

(the tables from `tally.py`: the marks, by section, the low points and any sag, the peak and the end, the whole book. One or two sentences under each that say what the table shows. Do not explain a number the table already gives.)

## The fifth reading, and the next day

(from the end of the transcript: what wears, what grows, what the listener remembers, what the reader would tell another adult)

## What the makers meant, and what arrived

| Where | What was meant | Source | What happened in the reading | |
|---|---|---|---|---|
| (page) | (the joke, the detail to find, the line that comes back, the feeling) | (the file that says so) | | arrived, partly, missed, or misread |

(Count each of the four. Then list anything that worked and was not planned.)

## What the sound check adds

(only the lines of `sound_check.py` that bear on a predicted problem, or that the reader read straight through and the stage manager, saying them, did not. Counts and colours checked against the pictures go in the ranked table, not here.)

## What to change

Proposals. Nothing in the book was changed by this reading.

| # | Change | Kind | Answers problem | Puts at risk | Artwork cost |
|---|---|---|---|---|---|

(Kind is words, type, picture, or order. Put first the changes that cost no artwork. A change you are not confident of is a question for the owner, listed under the table.)

## What to watch for in a real reading

Each line is a prediction that a person can check in a minute, with the book and a child.

| # | Page | Watch for | The reading predicts | Rests on |
|---|---|---|---|---|

(Lead with the guesses and with the problems of severity 3 and 4: those are the ones a real reading settles. Include the good moments the report relies on.)

## How much this reading can tell

(the lines of the skill's section of the same name, in the terms of this reading: one reader or a panel, how the marks were spread, how many predictions rest on the page and how many on a guess, what the persona's draw made harder or easier)

## Not verified

(everything above that rests on a guess, on one reading, or on a check that could not be run. Every `page` prediction that was not opened and looked at.)
```

Leave out a section the reading does not need. Do not leave out the first paragraph, "What to watch for in a real reading", "How much this reading can tell", or "Not verified".

## observed.md

```markdown
# What happened: <Title>, read to <who>

Read: YYYY-MM-DD, by (who, as the owner describes them), to (the child's age, and anything the owner says about them). Reported by the owner on YYYY-MM-DD. This file sets a real reading against the [prediction](report.md).

## The report, as given

(what the person said, in a fenced block, unchanged)

## Against the predictions

| # | Page | Predicted | What happened | |
|---|---|---|---|---|
| (the number in "What to watch for") | | | (in the person's words) | held, did not hold, or not seen |

## What nobody predicted

| Page | What happened |
|---|---|

## The count

| | |
|---|---|
| Predictions that held | |
| Predictions that did not hold | |
| Predictions nobody could check | |
| Things that happened and were not predicted | |

## What it changes

(which proposals of the report are now stronger, weaker, or withdrawn. Which lines were added to the skill's `references/calibration.md`.)
```

One child on one evening is one sample. Say so, and do not turn one evening into a rule.

## readings/README.md

```markdown
# Readings of <Title>

Mock read-throughs of the book, each by a persona. A reading is a prediction made by an agent with the `read-aloud` skill in [.claude/skills/read-aloud/](../../../.claude/skills/read-aloud/SKILL.md) ([ADR 0033](../../../docs/adrs/0033-a-simulated-reading-by-a-persona.md)). It is not a record of a person reading. Where a person has read the book to a child, the reading's folder holds an `observed.md` that sets the two side by side.

A reading changes nothing in the book. What is carried out is recorded in [progress.md](../progress.md).

| Date | Persona | Readings | Report | Set against a real reading |
|---|---|---|---|---|

## What a reading folder holds

| File | Contents |
|---|---|
| `report.md` | What the reading predicts, what was checked on the page, what to change, and what to watch for in a real reading |
| `persona.md` | The owner's request, and who read to whom: what was given and what was drawn |
| `transcript.md` | The sitting, stop by stop |
| `scores.csv`, `events.csv`, `book.csv` | The marks at each stop, each thing that happened, and the marks for the whole book |
| `observed.md` | Only where a person has read the book to a child: what happened, against the predictions |
```
