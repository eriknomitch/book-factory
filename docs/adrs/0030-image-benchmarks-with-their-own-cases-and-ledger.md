# 0030. Image benchmarks with their own cases and ledger, scored blind

- Status: Accepted
- Date: 2026-11-28
- Decided by: the owner (that there is a skill, that the agent scores and the owner decides, that the prompts are a fixed set plus book pages, that no budget applies) and an agent, under [0006](0006-agents-decide-under-delegation.md) (the rest)

## Context

`python3 -m factory.art compare` runs one prompt on several image models and writes a side-by-side sheet. It belongs to a book: it needs a book's page or a book's name, and it spends from that book's budget. It scores nothing, and its output is in `build/`, which is not tracked.

The owner asked for a skill for benchmarking and testing image outputs, and answered four questions on 2026-11-28:

- What it should help decide is left open. When a request does not make that clear, the agent asks.
- The agent scores the pictures. The owner decides.
- A benchmark runs on a fixed set of prompts and, when wanted, on pages of a book.
- No budget applies to benchmark spending.

This is a factory decision: which model paints a style is true for every book that uses the style ([ADR 0028](0028-art-styles-shared-across-books.md)).

## Decision

1. Benchmarks have a folder of their own, [benchmarks/](../../benchmarks/README.md), at the root of the repository. It holds seven fixed cases, the child they share, their composition rule, a spend ledger, and the runs that have been written up.
2. A new command, `python3 -m factory.art bench`, runs several prompts on several models. It is part of the art tool, so [ADR 0010](0010-artwork-requests-only-through-the-art-tool.md) holds.
3. Benchmark spending is logged in `benchmarks/spend.csv`. It counts against no book's budget and has no cap. `--dry-run` shows the size of a run before anything is sent, and the skill has the agent state the cost first.
4. The pictures are saved under numbers, in an order shuffled for each case. The agent scores every picture before it opens the key.
5. Scoring follows one [rubric](../../.claude/skills/benchmark-images/references/rubric.md): four gates a book cannot print without (drawn correctly, hands, no text, empty area), and four marks from 1 to 5 (style, character, composition, appeal). Cost, time, the painted share of the empty area, and the paper tone are measured and reported beside the scores.
6. A run ends in a scorecard in `benchmarks/runs/`, with a recommendation. The agent does not change a style's model, a book's model, the default models of `compare`, or a style's text because of a benchmark.
7. The [benchmark-images skill](../../.claude/skills/benchmark-images/SKILL.md) carries the procedure. It covers three kinds of run: models, wording, and a test of pictures that exist.

`compare` stays as it is, for a quick look at one page of a book.

## Alternatives considered

| Option | Why not |
|---|---|
| Extend `compare` | It is tied to a book and its budget. A fixed set of cases belongs to no book. |
| Count benchmark spending against a book's budget | The owner chose no budget. A benchmark of a style is also not one book's cost. |
| A cap on benchmark spending, set by an agent | Spending limits are the owner's, and the owner set none. |
| Score with the model names showing | A scorer who knows which picture is the expensive model's sees what it expects. Numbering costs nothing. |
| Score by script | A script cannot tell whether an arrow turns the right way or a hand has five fingers. The two things a script can measure are measured. |
| The agent picks the winner and changes the style | The owner chose to decide. |
| Fixed cases that use a book's character sheet | The cases would change whenever that book did, and would not run without it. `--book` covers this when it is wanted. |

## Consequences

- A full run of the fixed cases on the eleven default models is 77 pictures, about US$3.50 at 1K. Nothing stops a larger one. The estimate the agent gives before a run is the only brake.
- The fixed cases describe their child in words. They do not test whether a model follows a reference image. A run with `--book` does.
- A case's prompt cannot be changed once a written-up run has used it, or runs stop being comparable. New cases get new ids.
- One picture per model and prompt is one sample. A scorecard has to say how much its run can tell.
- The rubric and the runbook's review checklist for artwork cover the same ground. For a book's pages the runbook wins.
- Sheets of written-up runs are tracked, through Git LFS.

## Verification

- `python3 -m factory.art bench smoke --dry-run` listed 77 pictures and what each of the eleven models would be sent, and spent nothing. A dry run with `--book erik-mooves-in`, one case, and one page listed the book's three references and the page's own empty area.
- A run of two cases on `meta/muse-image` and `black-forest-labs/flux-3-image-klein` made four pictures for US$0.04. It wrote the numbered pictures and sheets, the named sheets, `results.csv`, an empty `scores.csv`, and four rows in `benchmarks/spend.csv`. These four were looked at to check the sheets. They were not scored and are not a benchmark.
- `tally.py` refused the empty `scores.csv`, and printed its three tables once placeholder scores were filled in.
- No full benchmark has been run, and the skill has not been followed from start to finish by an agent that did not write it.
- `python3 -m factory.build` passed for both books after the change to `factory/art.py`, and `just links` found no broken link.
