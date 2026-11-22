# 0022. A famous saying opens Helpful Little Tricks

- Status: Accepted
- Date: 2026-11-22
- Decided by: the owner, who chose the opening from choices an agent put to them in the [second-pass review](../../books/helpful-little-tricks/reviews/2026-11-22-second-pass/review.md). Replaces the order of lessons 1 to 11 in [0021](0021-lessons-ordered-from-easiest-to-most-advanced-for-helpful-little-tricks.md). The rest of 0021 stands.

## Context

[0021](0021-lessons-ordered-from-easiest-to-most-advanced-for-helpful-little-tricks.md) put the lessons in order from easiest to most advanced. The book then opened with three hygiene spreads in a row: washing hands, coughing, brushing teeth. The sayings the back cover leads with were lessons 11, 13, and 24, and the cover's main picture came from lesson 11. The review's [data](../../books/helpful-little-tricks/reviews/2026-11-22-second-pass/data.md) has the counts.

The review proposed to reorder the nine everyday habits and keep hand washing first. The owner chose to go further and open with a famous saying.

## Decision

"Righty tighty, lefty loosey" is lesson 1 and "My left hand makes an L" is lesson 2. The nine everyday habits follow as lessons 3 to 11, in an order in which no two of one subject sit side by side. Lessons 12 to 30 keep their places.

| # | Lesson | Subject |
|---|---|---|
| 1 | Righty tighty, lefty loosey | The opening |
| 2 | My left hand makes an L | The opening |
| 3 | Scrub with soap | Hygiene |
| 4 | Hold your cuffs | Dressing |
| 5 | Cough into your elbow | Hygiene |
| 6 | Smell the flower | Calm |
| 7 | Two minutes, two times | Hygiene |
| 8 | The tag goes in the back | Dressing |
| 9 | Stop, look, listen, think | Road safety |
| 10 | Eat a rainbow | Food |
| 11 | I cut, you choose | Sharing |

The numbers in the notes on the last page follow the new order.

## Alternatives considered

| Alternative | Why not |
|---|---|
| Reorder the nine habits only, with hand washing first | The review's first proposal. The owner preferred a famous saying at the front. |
| Left hand L first, then Righty tighty | Offered to the owner. It keeps the rule that a trick follows the one it depends on. The owner chose the cover's picture as the first spread. |
| Righty tighty first, and Left hand L left at lesson 11 | Offered to the owner. The jar would come ten spreads before left and right are taught. |
| Leave the order of 0021 | Offered to the owner |

## Consequences

- The first spread is the cover's picture and the first saying on the back cover. It is also the owner's own first lesson.
- "Righty tighty" comes one spread before the lesson that teaches left and right. 0021 refused this. A child can still do the trick by trying the lid both ways, and the next spread gives the names.
- No picture and no lesson page changed. The numbers in the badges, the chart, and the notes moved.
- No child, parent, or teacher has tested the order.

## Verification

`python3 -m factory.build helpful-little-tricks` checks that the chart shows every lesson once, in order. Run on 2026-11-22: no check failed. An agent looked at the contact sheet of all 34 spreads, and at the chart and the notes. Nobody else has.
