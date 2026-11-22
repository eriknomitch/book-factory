# 0019. Each lesson is numbered, and its second page has a line for the child

- Status: Accepted
- Date: 2026-11-22
- Decided by: the owner, who approved an agent's plan

## Context

A lesson is one spread: the trick on the left, what it is good for on the right ([ADR 0002](0002-html-css-source-with-one-folder-per-lesson.md)). The [review](../../books/helpful-little-tricks/reviews/2026-11-22-top-down/review.md) of the first book found two gaps in that pattern. The cover promised thirty tricks and nothing inside counted them. The right-hand page was read in three seconds and gave the child nothing to do.

## Decision

The first page of each lesson carries the lesson's number in a round badge. The second page carries one line, under its headline, that asks the child to do or answer something now.

- The number is the lesson's place in `pages` in `book.yaml`. The build counts it. Nothing is typed by hand.
- The badge sits at the bottom outside corner of the page. Its place and size are `layout.number` in `book.yaml`.
- The line is `turn` in the second page's entry in `lesson.yaml`. It is set like a caption, after the words in `layout.turn_lead`, which the first book sets to "Your turn:".
- A book that sets neither gets neither.

## Alternatives considered

| Alternative | Why not |
|---|---|
| The number beside the headline | Long headlines fill the line. The top of every page is kept clear for type that is already there. |
| Page numbers instead | A page number does not match the "30" on the cover, and a lesson has two |
| The line in a band at the bottom of the page | It would cover feet, tables, and ground in most pictures |
| Leave the prompt to the adult | The note for grown-ups already asked for that, and gave no words to say |

## Consequences

- The line needs clear paper under the headline on the second page. Six masters of the first book were made a little smaller to give it room, and one new master was promoted smaller.
- The badge covers a corner of the picture. On the first book it covers nothing that matters. A redrawn page must be checked.
- The build fails if some right-hand lesson pages have the line and others do not, if the line is too wide, or if the picture enters the text area.

## Verification

Built on 2026-11-22. All thirty lessons of Helpful Little Tricks have a number and a line. The build's checks for both pass, and every spread was looked at.
