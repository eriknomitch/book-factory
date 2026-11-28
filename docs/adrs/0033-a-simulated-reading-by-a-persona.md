# 0033. A simulated reading of a book by a persona, with a skill

- Status: Accepted
- Date: 2026-11-28
- Decided by: the owner (that there is a skill, that a persona reads the book page by page and "out loud", that the reactions and inner thoughts of the readers are predicted at every step, that each section is scored on several attributes, and that it ends in a detailed report) and an agent, under [0006](0006-agents-decide-under-delegation.md) (the rest)

## Context

The build checks what a script can measure. The [review-book skill](../../.claude/skills/review-book/SKILL.md) judges a book from above: its audience, its promise, its shape ([ADR 0020](0020-books-are-reviewed-top-down-in-four-stages.md)). Neither goes through a book the way it is used: one opening at a time, aloud, by a tired adult, to a child who may have wanted another book. Both books list "a read-aloud with a child" as waiting on the owner, and that has not happened for either.

The owner asked on 2026-11-28 for a skill that acts as a reader of any book with a persona, such as a parent reading to a child of a given age, goes through each page reading it aloud, predicts the reactions and inner thoughts of the readers at every step, scores each section on several attributes, and ends in a detailed report that can be evaluated. The stated aim is a mock run as close to real life as possible.

Two research notes of the same day record what is known. [Simulated readers](../research/2026-11-28-simulated-readers.md) covers the inspection methods this borrows from, how picture books are tested in practice, and how far a language model can stand in for a person. [Reading aloud to children](../research/2026-11-28-reading-aloud-to-children.md) covers what children of each age do while being read to, and what adults do when they read. The facts that shaped the decision, by their numbers in the first note:

- A walkthrough without users finds likely problems, misses some, and invents some (1e, 1f).
- Authors and editors test a picture book by having someone who has not seen it read it aloud, and by watching where children look away (8a to 8f, 8i).
- A language model playing a young child is too accurate, too agreeable, and too uniform, and no study has compared such predictions with real children's reactions to a book (12j, 12l, 12m, 12o).
- Simulated users lean positive, and a single evaluator finds about a third of what is there (3a, 12e, 13a).

This is a factory decision: the procedure is the same for every book.

## Decision

A book is read through with the skill in [.claude/skills/read-aloud/](../../.claude/skills/read-aloud/SKILL.md). The skill holds the procedure, the reader's brief, the marks and their anchors, a reference of what listeners of each age do, the document templates, and four scripts. It holds nothing about any one book.

1. **Two roles.** The agent running the skill is the stage manager. The reading itself is done by a second agent, started fresh, that is given only the pack and the persona. It is not told who made the book or what anyone hopes to learn.
2. **A pack.** `reading_pack.py` cuts the built PDFs into stops (the front cover, page 1, each pair of facing pages, the back cover) and writes the printed words of each with a reading time. It leaves out the alt text, the picture briefs, the prompts, and the manuscript.
3. **A persona that is partly drawn.** The request fixes what it names. `cast.py` draws the rest at random from fixed tables, with a seed: the listener's temperament, how tired each of them is, whether the listener wanted this book, how the adult reads, and where the sitting happens. A draw is not re-drawn.
4. **One stop at a time, with a prediction before each page turn.** At each stop the reader writes what the listener expects, opens the stop, says the words as someone who has not seen the sentence before, and writes what the reader and the listener do, say, and think, and what each prediction rests on: the page, the listener's age, the persona's draw, or a guess.
5. **Seven marks at every stop, from 1 to 5, each read off behaviour.** Attention, follows, feels (the listener), says, picture, turn (the page as the two use it), and reader (the adult's own time). Eight marks for the whole book: cover, opening, length, ending, again, rereads, talk, keeps. Every value has a written anchor.
6. **Events.** Each stumble, question, wrong idea, look away, laugh, and thing found is a row: its kind, its severity from 1 to 4, how many sittings in ten it would happen in, whether it comes back at every reading, what it rests on, the evidence, and the smallest fix.
7. **A debrief after the reading.** The stage manager checks every prediction that rests on the page against the page, runs a sound check of the words, and sets the reading against what the makers meant, place by place.
8. **A report that says it is a prediction.** It is filed in `books/<book>/readings/YYYY-MM-DD-<persona>/` with the persona, the transcript, and the marks. It ranks the predicted problems, lists the good moments to protect, proposes changes, and ends with what to watch for when a person reads the book to a child.
9. **A panel when it matters.** Three readers with three different listeners, merged afterwards, when a report will decide what is changed.
10. **A record of where readings were wrong.** When a person reads the book to a child, what happened is set against the predictions in `observed.md`, and misses that would repeat are added to the skill's `references/calibration.md`, which every later reader sees.
11. **A reading changes nothing in the book.** What is done about its predictions is separate work, under the limits in `AGENTS.md`.

## Alternatives considered

| Alternative | Why not |
|---|---|
| Add a read-aloud step to the review-book skill | A review is done by an agent that has read every source file. It cannot meet the book cold. The review skill now points here for its two read-throughs. |
| The agent that made or reviewed the book plays the reader | It knows what each page is for and will see it work. Authors are told to hand the text to someone who has not seen it (research, 8d). |
| Let the reader choose the listener | A reader left to choose casts an attentive child who likes the book. Simulated people lean agreeable and alike (12a, 12e, 13a). A draw from fixed tables is crude and at least not kind. |
| One overall score for the book | It cannot be acted on. A mark per stop and per attribute points at a page and at a kind of fix. |
| Marks as the reader's opinion of each page | Language-model judges cluster at the top of a scale and score better with reasons written first (15d, 15f). A mark read off written behaviour can be checked against the transcript. |
| Score with readability formulas | They describe silent reading by the child, not listening, rhythm, or page turns, and rare words are normal in picture books (9c to 9g). The sound check lists places to say aloud and gives no score. |
| Call the output findings | Nobody was observed. Practitioners who compared synthetic users with real ones say to treat the output as hypotheses (13b, 13c). |
| Always run three or more readers | One evaluator finds about a third of the problems (3a), which argues for it. It also triples the time, and three readers that are the same model are not independent (12a, 12c). It is the stage manager's choice, with the reason stated in the skill. |
| Record the model that read, in each report | A reading can change with the model (12b), so the note recommends it. Model names are kept out of what is pushed to this repository. The report says instead that a reading is not repeatable. |
| A text-to-speech pass, to hear the words | It would say every sentence without stumbling. The stumble is the thing looked for. |

## Consequences

- A book can be tried on a reader before the owner has time to read it to a child, and again after each change, at no image cost.
- The report can be checked. Each prediction says what it rests on, and the last table turns each one into something a person can see or hear in a minute.
- The method's own error is unknown until real readings are set against it. `calibration.md` is empty on the day of this decision.
- The reader's side (how the words go in the mouth, whether a count matches a picture, how long the sitting takes) can be confirmed on the page. The listener's side cannot, and is the weakest part.
- The scripts depend on `factory/book.py`, `factory/build.py`, and `factory/cover.py`. A change to the page model may break one. The skill says to fix the script and carry on.
- `reading_pack.py --pdf` makes a pack from any PDF, so a book outside `books/` can be read. Its words then come from `pdftotext`, which does not know what is small print.
- A book gets a `readings/` folder beside `reviews/`. The runbook's layout of a book folder lists it.
- The skill does not widen what an agent may decide. `AGENTS.md` still governs.
- The tables `cast.py` draws from are an agent's estimates. The skill's `references/personas.md` says what each leans on, and which of them rest on nothing that was checked.

## Verification

Run on 2026-11-28.

- `reading_pack.py` made a pack for each book: 19 stops for Erik Mooves In and 36 for Helpful Little Tricks. The cover crops and the single first and last pages were looked at. With `--pdf` it made a pack of 17 stops from a built interior PDF.
- `sound_check.py` ran on both books. `cast.py` drew one card and a panel of three. `tally.py` refused an unfinished pack and listed what was missing, and printed its tables for a finished reading and, with made-up marks, for a panel of three.
- The skill was run once from start to finish, on Erik Mooves In, with a parent and a child of four. The reader was a fresh agent that did not write the skill and was given only the brief's two lines. It read all 19 stops in about 15 minutes and wrote a transcript, the marks, and 66 events. The [report](../../books/erik-mooves-in/readings/2026-11-28-parent-child-4/report.md) is filed.
- Every prediction of that reading that rested on a page was looked for on the page by the stage manager. Each was there. One was a fault the makers had already listed and the reader had not seen listed. Three were faults in the pictures that nobody had listed.
- The run changed the skill in four ways, listed at the end of that report: each stop's words are now in a file of their own, the brief expects the reader to have seen `AGENTS.md`, a listener who leaves after the story is over is no longer a severity 4, and `tally.py` no longer mistakes the back cover for the end of the story.

Not run:

- No reading has been set against a person reading a book to a child. The method's error is unknown, and `calibration.md` is empty.
- No panel of three real readings was run. `tally.py`'s panel tables were tested on made-up marks only.
- The skill was not run on Helpful Little Tricks, on a group, on a child reading alone, or on an adult choosing a book. Those kinds of reader are described in the skill and have not been tried.
- The reader in the trial worked from the pack as it was before the four changes. The changed brief and pack have not been through a reading.
- `python3 -m factory.build` passed for both books on the same day: 259 checks and 853 checks, none failing. Nothing in `factory/` was changed.
