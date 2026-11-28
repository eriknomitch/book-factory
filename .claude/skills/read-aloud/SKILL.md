---
name: read-aloud
description: Run a mock read-through of a book as a persona, such as "a parent reading to their child of 4 at bedtime" - a cold reader goes through the book one opening at a time, says the words aloud, and predicts what the reader and the listener do, say, and think at every step, then marks every stop on seven attributes and files a report of the predicted stumbles, confusions, lost attention, and good moments, ranked, with what to change. Use this whenever someone asks to read a book aloud, read it as a parent, child, teacher, or any other reader, simulate or mock a reading, test or try a book on a reader, do a run-through or walkthrough of a book, predict how a child or a reader will react, find where a book loses its listener or trips its reader, or asks how a book reads aloud, even if they do not say "persona" or "simulate". Not for judging the book's concept or structure (use review-book), not for scoring pictures (use benchmark-images), and not for making pages (follow docs/producing-a-book.md).
argument-hint: <book folder under books/> <persona, e.g. "parent reading to a child of 4, bedtime">
---

# Read a book aloud as a persona, and report what happened

The request is `$ARGUMENTS`: a book, and who reads it to whom. If no book is named, list `books/`. If there is one book, take it. If there are several, ask which.

Below, `<book>` is the folder name, `B` is `books/<book>/`, and `S` is `.claude/skills/read-aloud/scripts/`.

## What this is

A reading is a sitting with the book, lived through from the inside. A reader who has never seen the book takes on a persona, opens the cover, and goes through one opening at a time. At each one they say the words aloud, and write down what the reader and the listener do, say, and think. They mark each opening, and log each stumble, question, and laugh. The result is a transcript of the sitting, the marks, and a report.

It answers what a build and a review cannot: where the voice trips, where a child of four stops listening, which picture gets pointed at, what question the parent cannot answer, and whether anyone wants the book again tomorrow.

It is a prediction. No child and no adult was observed. Every report says so, calls its results predicted problems, and ends with a list of things to watch for when a person reads the book to a child. What the method can and cannot tell is in ["How much a reading can tell"](#how-much-a-reading-can-tell). The evidence behind that section is in two research notes: [simulated readers](../../../docs/research/2026-11-28-simulated-readers.md) and [reading aloud to children](../../../docs/research/2026-11-28-reading-aloud-to-children.md).

A reading changes nothing in the book.

## The five rules

Each one is there because the reading goes wrong without it.

1. **The reader meets the book cold.** They get the pages and the persona, and nothing about how the book was made: no manuscript, no picture briefs, no alt text, no notes. A reader who knows what a page is meant to do will see it done.
2. **One stop at a time, forwards only.** Before each page turn the reader writes what the listener expects. Then they turn. A surprise, a confusion, and a page that falls flat can only be told apart against an expectation that was written down first.
3. **Behaviour first, then the mark.** A mark is a label for something written in the transcript, read off a table of anchors. It is not an opinion of the page.
4. **The persona is fixed before the book is opened, and a draw decides what the request leaves open.** Left to choose, a reader casts a calm, curious child who likes the book. Real listeners are tired, or wriggly, or wanted another book.
5. **Nobody tells the reader what to hope for.** The reader is not told who made the book, what anyone thinks of it, or what the reading is meant to find.

## Two roles

| Role | Who | Knows | Does |
|---|---|---|---|
| The stage manager | You, the agent running this skill | Everything | Builds the book, makes the pack, casts the persona, hands over, checks, debriefs, writes the report |
| The reader | Another agent, started fresh for this reading | The pack, the persona, and four reference files | Reads the book as the persona and writes the transcript, the marks, and the events |

If you have a tool that starts another agent, the reader is always another agent, even when you have not looked at the book yourself. If you have none, you are both. Then do the reading before you open any file in `B` beyond its previews and `book.yaml`, and if you have already read the book's sources in this session, do the reading anyway and say in the report that the reader was not cold.

## 1. Settle who reads, to whom, and how many times

Take these from the request. Do not ask about anything the request or the book answers.

| What | If the request does not say |
|---|---|
| The reader | A parent |
| The listener's age | The middle of the age range the book gives itself: its back cover, or `B/README.md` |
| The sitting | Leave it to the draw in step 2 |
| Which reading | The first |
| How many readings | One |

[references/personas.md](references/personas.md) describes the kinds of reader this skill covers and what changes for each: a parent and a child, an adult and a group, a child reading alone, an adult deciding whether to buy.

**One reading or a panel.** One reading is one reader's view, and one reader finds only part of what is there. Use a panel of three when the report will decide what is changed in the book, or when the owner asks how sure the result is. A panel is three readers of the same kind with three different listeners, each started fresh. Say what a panel will cost in time before starting one: it is three readings.

Save the owner's request, word for word, at the top of `persona.md` in step 2.

## 2. Cast the persona

```
python3 S/cast.py "<the persona as the request gave it>" --age <age>
```

It prints a persona card with every line drawn at random: how the reader is tonight and how they read, the listener's temperament, how tired they are, whether they wanted this book, what they do while being read to, and where the sitting happens.

1. Replace a draw with what the request says, on every line the request settles. Mark those lines "from the request".
2. Keep every other draw as it fell. Do not re-draw because a draw looks unkind to the book. An unkind draw is the point.
3. Add what the owner has told you about a real child or a real reader, in their words, marked "from the owner". A persona built from a real person is worth more than any draw.
4. Add nothing else. Each extra detail makes the persona stand for fewer real people.
5. Write the card as `persona.md`, with the request above it and the seed below it. The template is in [references/documents.md](references/documents.md). The card says nothing about the book: it goes into the pack in the next step.

For a panel, `cast.py ... --panel 3` draws three cards with three different temperaments. In the next step, make three copies of the pack, with one card in each.

## 3. Build the book and make the pack

```
python3 -m factory.build <book>
python3 S/reading_pack.py <book> <pack dir> --wpm <pace>
```

Put the pack in a scratch folder, not in the book. It holds one image per stop, each page alone and larger, the printed words of each stop in a file of its own with a reading time, and the three empty files the reader fills in. A stop is what lies open at one time: the front cover, page 1, each pair of facing pages, the back cover.

The pack leaves out everything a reader at home would not have. Do not add to it.

`--wpm` is the reader's pace from the persona card. Copy `persona.md` into the pack. For a book that is not in `books/`, `reading_pack.py --pdf FILE.pdf <pack dir>` makes a pack from any PDF.

Note the commit of the book that was read: `git rev-parse --short HEAD`.

## 4. Hand the book to the reader

Start a fresh agent for each reading and give it this, with the paths filled in and nothing added:

> Read `.claude/skills/read-aloud/references/reader-brief.md` and follow it exactly. Your pack is `<pack dir>`. Do not open any other folder of this repository.

Do not describe the book. Do not say who made it, what you think of it, or what you want to learn. Do not paste the persona into the message: it is in the pack. For a panel, start the readers at the same time, and give none of them another's pack.

An agent started in this repository is given `AGENTS.md`, which says a line or two about each book. The brief tells the reader to use none of it and to say what it knew. Put what it says it knew in the report.

The reader writes `transcript.md` in the pack and fills in `scores.csv`, `events.csv`, and `book.csv`. The brief tells it to:

- write a prediction before each page turn;
- say the words as a reader who has not seen the sentence before;
- write what the listener and the reader do, say, and think, and what each prediction rests on;
- mark seven attributes at every stop from the anchors in [references/attributes.md](references/attributes.md), and log every event;
- after the last page, look ahead to the fifth reading and to the next day, and mark the whole book.

## 5. Check the reading

Before you use it, and before you open the book's sources if you have not yet.

```
python3 S/tally.py <pack dir>
```

It stops and lists what is missing if a mark, a note, or a field of an event is not filled in. Send the list back to the reader, or fill in what the transcript plainly supports and say that you did. It also warns when four marks in five are a 4 or a 5, or when no problem was recorded.

Then read the whole transcript, and check four things:

| Check | What to do when it fails |
|---|---|
| Every mark has a behaviour behind it in that stop's entry | Lower or raise the mark to the anchor the entry supports. List each change in the report. |
| The listener speaks and thinks like a child of that age ([references/listeners-by-age.md](references/listeners-by-age.md)) | Strike the line and anything that rests on it. If it happens at many stops, the reading is not usable: run it again with a fresh reader. |
| The reader stayed inside the pack | If the transcript knows something the pages do not show, beyond the line or two in `AGENTS.md`, the reading was not cold. Run it again. |
| Each stop's entry was written before the next was opened | A prediction that fits the next page too well, at every stop, is a sign that it was not. Say so in the report. |

Do not improve the transcript. It is the record. Corrections go in the report, with the reason.

## 6. The debrief

Now open what the reader was not allowed to see, and set the reading against it.

**Check every prediction that rests on the page.** A reader can miscount, and can mistake left for right. For each event whose `basis` is `page`, open the larger page image, or cut the master with `python3 .claude/skills/review-book/scripts/zoom.py`, and look. Mark it confirmed or not. A claim about the page that is not on the page is taken out of the ranking and listed apart: sometimes it shows that the page is easy to misread, which is worth a line.

**Run the sound check.**

```
python3 S/sound_check.py <book>
```

It lists long sentences, lines that break inside a phrase, runs of the same sound, every line that names a number, a side, or a colour, the speeches without a speaker, the lines that come twice, and the book's words. None of these is a fault by itself: a script cannot hear, and picture books are meant to hold words a child does not know yet. Use it two ways. Where the reader stumbled, see whether the list shows why. Where the list shows a mouthful and the reader read straight through, say the line yourself and decide.

**Set the reading against what the makers meant.** Read the manuscript or the unit files, the picture briefs, any table of what the pictures tell, the alt text, and the known faults in `B/progress.md`. For each thing the makers planted (a joke on a page turn, a detail for the child to find, a line that comes back changed, a feeling a page is meant to give), find what happened at that place in the reading. Write a row: what was meant, what arrived, and one of `arrived`, `partly`, `missed`, `misread`. A thing that was meant and missed is a finding, even where no event was logged. A thing that arrived and was not planned is worth knowing as well.

**For a panel, merge.** `python3 S/tally.py <pack 1> <pack 2> <pack 3>` prints the spread of each mark and the problems that more than one reading found. Treat two events as the same problem when they are at the same stop and have the same cause. Give the merged problem the mean of the severities. Report how many readings found each.

## 7. Write the report

Create `B/readings/YYYY-MM-DD-<persona>/`, with today's date and a short name for the persona, such as `parent-child-4`. Copy `persona.md`, `transcript.md`, `scores.csv`, `events.csv`, and `book.csv` from the pack into it. Write `report.md` there, to the template in [references/documents.md](references/documents.md). A panel gets one folder with a subfolder for each reading and one report over all of them.

The tables come from `tally.py`. The rest is yours:

- **The short version**: how the sitting went, the three predicted problems most worth acting on, and the three good moments most worth protecting.
- **The sitting, told**: a few sentences per part of the book, so that the owner can see the evening.
- **The predicted problems, ranked**: each with its page, what happened, the evidence, what the prediction rests on, and whether you confirmed it on the page. Lead with what rests on the page. List guesses last.
- **What the makers meant, and what arrived.**
- **What to change**: the smallest change for each problem worth acting on, grouped as words, type, picture, or order, with the artwork cost of any that needs a picture. These are proposals. Do not make them here.
- **What to watch for in a real reading**: each prediction turned into something a person can see or hear in a minute, with the page. This is how the report gets checked.
- **How much this reading can tell**, and **Not verified**.

Write it the way the repository's documents are written: short plain sentences, tables, relative links, dates on facts. Link a stop to its preview: stop N of a book in `books/` is `B/previews/spread-NN.jpg`.

## 8. File it and tell the owner

1. Add a row to `B/readings/README.md`. Create it from the template with the first reading.
2. Add an entry to `B/progress.md`, and link the readings folder from `B/README.md` when it is new.
3. `python3 .claude/skills/review-book/scripts/check_links.py`, or `just links`.
4. Commit and push.
5. Send the owner the short version, the ranked problems, the list of what to watch for, and the previews of the two or three stops the report leans on. Say in the first line that it is a prediction and that nobody has read the book to a child.

Then stop. What is done about the predicted problems is separate work: small changes of wording and layout follow [the runbook](../../../docs/producing-a-book.md) under the limits in `AGENTS.md`, and anything that changes what the book is goes through the `review-book` skill. Do not call the book publishable on the strength of a reading. A good reading does not replace the owner's look, a real reader, or a real child.

## 9. When a person reads the book to a child

This is the step that makes the method better. When the owner, or anyone, reports a real reading:

1. Write `observed.md` in the reading's folder, to the template: for each line of "What to watch for", what happened, in their words. Add what happened that no reading predicted.
2. Count: predictions that held, predictions that did not, and things that were missed.
3. Add a line to [references/calibration.md](references/calibration.md) for each place the reading was wrong in a way that would be wrong again for another book: the listener's age, what was predicted, what happened. The reader of every later reading sees that file.
4. Update the row in `B/readings/README.md`.

One real child is one child. Do not rewrite [references/listeners-by-age.md](references/listeners-by-age.md) on the strength of one. Record it, and let the lines add up.

## How much a reading can tell

Say this in every report, in the terms of that reading. Each line rests on the [research note](../../../docs/research/2026-11-28-simulated-readers.md), whose fact numbers are in brackets.

- **It predicts. It does not observe.** A walkthrough finds likely problems without users, and misses some and invents others. In the one comparison found for a human walkthrough, it had six of the nine problems a user test found, and two of its thirteen predictions matched nothing (1f). No such figure exists for a simulated reading of a picture book (12o).
- **The simulated child is the weakest part.** Language models playing young children are too accurate, too agreeable, and too alike. They answer correctly when a child of one would not, and they "exaggerate alignment" with the adult (12j, 12l, 12m). The draw, the age reference, and the checks in step 5 push against this. They do not remove it.
- **The reader's side is stronger.** How a sentence goes in the mouth, whether a line count matches a picture, and how long the sitting takes are things a careful reader can find on the page. Authors and editors test picture books the same way: someone who has not seen the text reads it aloud, and the places where they stumble are revised (8a, 8d).
- **One reader finds part of what is there.** Single human evaluators found about a third of the problems in an interface, and two evaluators often agree on less than half (3a, 4e, 4f). A panel finds more. Three readers that are the same model are not three independent people (12a, 12c), so a problem that all three found is likely real, and a problem that one found is not thereby wrong.
- **It leans kind.** Simulated users like most things and care about everything (13a). The tally warns when the marks are all high. A report with no severe problem says less than it seems to.
- **A first reading is not the fifth.** The look ahead to the fifth reading is a prediction about a prediction. Children ask for the same book again and learn more from it each time (7c, 7d), and what wears on an adult shows only with real repetition.
- **Cold, with one leak.** The reader has not seen the manuscript, the picture briefs, or the alt text. It has seen `AGENTS.md`, as every agent here has, so it knows a book's page count and state before it opens the cover. A reader at home knows neither.
- **Another day, another reading.** The same request can give a different result when the model or the wording changes (12b). The seed fixes the draw, not the reader. Do not compare two readings as if one book had been measured twice.
- **Severity from one reader is rough.** One evaluator's severity ratings are not reliable by themselves (4c). Rank by what rests on the page first.

## The scripts

All are run from the repository root. Each prints its usage with `--help`.

| Script | What it does | When |
|---|---|---|
| `scripts/cast.py` | Draws the parts of a persona the request left open, and prints a persona card | Step 2 |
| `scripts/reading_pack.py` | Cuts the built book into stops, writes the printed words of each with a reading time, and the empty mark files | Step 3 |
| `scripts/tally.py` | Checks the marks and events, and prints the tables of the report. With several folders, a panel. | Steps 5 and 6 |
| `scripts/sound_check.py` | Lists the places a voice or an ear may trip, and every line the picture has to agree with | Step 6. Never before the reading: it is not what a reader sees. |

They read the book through `factory/book.py`, `factory/build.py`, and `factory/cover.py`. If the factory has changed and one fails, fix the script and carry on.

A reading makes no image request and spends nothing from any budget. It sends nothing about the book to an outside service.

## Traps

- **Reading it yourself when you made it.** You know what page 9 is for. You will see it work. Hand it over.
- **Telling the reader about the book.** One kind sentence in the hand-over ("a warm story about...") and the reader has been told what to feel.
- **Re-drawing the persona.** A tired child who wanted another book is a fair test of a bedtime book. Keep the draw.
- **A clever child.** A listener who explains the theme, counts to eleven, or reads the words is an adult in a small chair. Check the age reference and strike the line.
- **A child who notices everything.** Real listeners miss most of a picture the first time. A reading in which every planted detail is found has been written by someone who knew where they were planted.
- **Marks without behaviour.** "Attention 5" beside an entry that says only that the page is charming. Go back to what the listener did.
- **Treating a guess as a finding.** "She might be frightened" rests on nothing. It goes last, and it goes on the list of what to watch for.
- **Fixing during the reading.** The reader does not propose rewrites in the transcript, and the stage manager does not touch the book. The `fix` column is a pointer for later.
- **Trusting a count read off a small image.** Open the page alone, and count from the figure's own left and right.
- **Using the sound check as a verdict.** A long sentence can be the best line in the book. Say it aloud.
- **Reporting a reading as what readers think.** Nobody has read it. Say "the reading predicts", never "children find".
