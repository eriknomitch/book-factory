# 0021. Lessons ordered from easiest to most advanced, for Helpful Little Tricks

- Status: Accepted. Its order of lessons 1 to 11 is superseded by [0022](0022-a-famous-saying-opens-helpful-little-tricks.md).
- Date: 2026-11-22
- Decided by: the owner asked for the order to run from the most basic, easiest, and most important trick to the most advanced. An agent chose the place of each lesson, under [0006](0006-agents-decide-under-delegation.md). Replaces the order of lessons in [0016](0016-thirty-lessons-in-a-new-order-and-66-pages-for-helpful-little-tricks.md). The rest of 0016 stands.

## Context

[0016](0016-thirty-lessons-in-a-new-order-and-66-pages-for-helpful-little-tricks.md) put the thirty lessons in seven groups by subject. Within that order a hard trick could come before an easy one: tying shoelaces was number 3 and washing hands number 9. The book is for ages 4 to 8, and the owner asked for an order a child can grow through.

## Decision

The lessons run in four steps, from what a four-year-old needs every day to what an eight-year-old learns at school. The steps are not printed. They are comments in the book's `book.yaml`.

| # | Step | Lessons |
|---|---|---|
| 1 to 9 | Everyday habits: nothing to read, done every day | Scrub with soap. Cough into your elbow. Two minutes, two times. Tag in the back. Hold your cuffs. Smell the flower. Stop, look, listen, think. Eat a rainbow. I cut, you choose. |
| 10 to 18 | Left and right, hands that need practice, and rules for rare days | Left hand L. Righty tighty. Bottom button. Thunder. Short shadow. Hug a tree. Fork and left. Stop, drop, roll. Loop, swoop, pull. |
| 19 to 27 | Letters, numbers, and time: for a child who reads | Angry elephants. A friend to the end. The alligator. Short hand, long hand. ROY G. BIV. Soggy waffles. Dessert. Big elephants. Knuckle months. |
| 28 to 30 | The wide world: long words and facts from school | Camels. Stalactites. Planets. |

How a lesson was placed:

- A trick that needs no reading and is used every day comes first. Health and road safety lead, because they matter most.
- A trick comes after the one it depends on. "My left hand makes an L" comes before "Righty tighty" and "Fork and left", which both need left and right.
- Tying a bow is the hardest thing for the hands, so it ends the second step.
- Among the letter tricks, a short word comes before a long one: the vowels, then "friend", then "dessert", then "because".
- The frightening pages are kept apart where the order allows. The calm breathing trick comes before all of them, and the fire page is followed by the shoelaces.

The note for grown-ups on page 3 now says that the tricks start easy and grow harder. The numbers in the notes on page 66 follow the new order.

## Alternatives considered

| Alternative | Why not |
|---|---|
| Keep "Righty tighty" first, because its picture is on the cover | It needs left and right, which a child learns from the lesson before it. The cover does not depend on the lesson's number. |
| Order strictly by age, ignoring subject | Four safety spreads would fall in a row. 0016 moved them apart for a reason that still holds. |
| Keep the seven groups and sort within each | Shoelaces would still come before hand washing |

## Consequences

- No picture and no lesson page changed. Only the numbers in the badges, the chart, and the notes moved.
- The opening spread is now hand washing. The cover's main picture comes from lesson 11.
- The order is a judgment by an agent. No child, parent, or teacher has tested it.

## Verification

`python3 -m factory.build helpful-little-tricks` checks that the chart shows every lesson once, in order. Run on 2026-11-22: 797 checks passed and none failed. The agent looked at the contact sheet of all 34 spreads. Nobody else has.
