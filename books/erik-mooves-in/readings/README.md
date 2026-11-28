# Readings of Erik Mooves In

Mock read-throughs of the book, each by a persona. A reading is a prediction made by an agent with the `read-aloud` skill in [.claude/skills/read-aloud/](../../../.claude/skills/read-aloud/SKILL.md) ([ADR 0033](../../../docs/adrs/0033-a-simulated-reading-by-a-persona.md)). It is not a record of a person reading. Where a person has read the book to a child, the reading's folder holds an `observed.md` that sets the two side by side.

A reading changes nothing in the book. What is carried out is recorded in [progress.md](../progress.md).

| Date | Persona | Readings | Report | Set against a real reading |
|---|---|---|---|---|
| 2026-11-28 | A parent reading to a tired child of four at the kitchen table, a first reading. A parent and the age are the owner's example. The rest was drawn. | One | [Report](2026-11-28-parent-child-4/report.md). 26 predicted problems, none above severity 2, and 40 good moments. Waiting for the owner. | No |

## What a reading folder holds

| File | Contents |
|---|---|
| `report.md` | What the reading predicts, what was checked on the page, what to change, and what to watch for in a real reading |
| `persona.md` | The owner's request, and who read to whom: what was given and what was drawn |
| `transcript.md` | The sitting, stop by stop |
| `scores.csv`, `events.csv`, `book.csv` | The marks at each stop, each thing that happened, and the marks for the whole book |
| `observed.md` | Only where a person has read the book to a child: what happened, against the predictions |

For the reading of 2026-11-28: [report.md](2026-11-28-parent-child-4/report.md), [persona.md](2026-11-28-parent-child-4/persona.md), [transcript.md](2026-11-28-parent-child-4/transcript.md).
