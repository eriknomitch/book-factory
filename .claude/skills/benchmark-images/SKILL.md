---
name: benchmark-images
description: Benchmark and test generated images - run the same prompts on several image models, or several wordings on one model, score every image blind against a written rubric, and write a ranked scorecard with the cost, speed, and side-by-side sheets for the owner to decide from. Also tests single drafts or renders against the same rubric. Use this whenever someone asks to benchmark, compare, rank, evaluate, test, or score image models, art styles, prompts, or image outputs, asks which image model is best or cheapest or whether a new model is better, asks whether a style's wording works, or asks whether a picture is good enough, even if they do not say "benchmark". Not for drafting a book's pages (follow docs/producing-a-book.md) and not for reviewing a whole book (use review-book).
argument-hint: <what to benchmark, e.g. "models", "gouache wording", or a path to images>
---

# Benchmark and test image outputs

The request is `$ARGUMENTS`.

A benchmark here answers one question with pictures that were all asked for the same way, scored by one rubric, by someone who did not know which picture came from where. The agent scores. The owner decides.

## First, settle what is being asked

There are three kinds of run. If the request does not make the kind clear, ask the owner which one they want, and ask nothing else until that is answered. Do not guess between them: they cost different amounts and answer different questions.

| Kind | Question | What varies | What stays fixed |
|---|---|---|---|
| Models | Which image model should paint this style, or this book? | The model | The prompts, the style, the references |
| Wording | Which version of a style text or a page prompt works better? | The prompt | The model |
| Outputs | Are these pictures good enough? | Nothing. Images that exist are scored. | |

Then settle these, from the request or by asking once, all together:

- **The style, or the book.** A style in `styles/` uses the benchmark's own child. A book uses its characters, palette, and references.
- **The models**, for a run of models. Without a list they are `compare-models` in [image-models.yaml](../../../image-models.yaml).
- **The prompts.** The fixed cases in [benchmarks/cases.yaml](../../../benchmarks/cases.yaml), some of them, real pages of a book, or all three.
- **How many pictures of each.** One picture is one sample. See "How much a run can tell" below.

Say what the run will cost before it starts. Use `--dry-run` for the count, and [the price list](#the-commands) for the prices. Benchmarks have no cap ([ADR 0030](../../../docs/adrs/0030-image-benchmarks-with-their-own-cases-and-ledger.md)), which makes the estimate the only brake there is. A full run of the fixed cases on the default models is 77 pictures and about US$3.50 at 1K.

## The commands

All artwork requests go through `factory.art` ([ADR 0010](../../../docs/adrs/0010-artwork-requests-only-through-the-art-tool.md)). Do not use the OpenRouter plugin's image skill.

```
python3 -m factory.art bench <name> --dry-run                         What would be sent. Spends nothing.
python3 -m factory.art bench <name>                                   The fixed cases, default models, watercolor-pencil
python3 -m factory.art bench <name> --style gouache --cases shoelaces seven-apples
python3 -m factory.art bench <name> --book <book> --pages story/<slug>:left lessons/<slug>:trick
python3 -m factory.art bench <name> --no-cases --prompt-file a.txt b.txt --models <model> --count 3
python3 -m factory.art bench-spend                                    Benchmark spend so far
python3 -m factory.art model <model>                                  What a model accepts and costs
python3 .claude/skills/benchmark-images/scripts/tally.py build/benchmarks/<run>
```

`just bench <name> <flags>` wraps the second form.

A run writes to `build/benchmarks/<date>-<name>/`:

| File | What it is |
|---|---|
| `<case>/01.png`, `02.png`, ... | The pictures, under numbers. The order is shuffled for each case. |
| `<case>/sheet.jpg` | The pictures of one case side by side, labelled with numbers. Score from this. |
| `<case>/prompt.txt` | The whole prompt that was sent |
| `scores.csv` | One empty row per picture. The scorer fills it in. |
| `results.csv` | The key: which model painted which number, its cost, seconds, size, and two measurements |
| `named/<case>.jpg` | The same sheet, labelled with model names |
| `named/by-model/<model>.jpg` | One model's pictures across the cases. For the "character" mark, and for the owner. |

`build/` is not tracked and the container is temporary. A run that is not written up is lost.

## A run of models, or of wordings

### 1. Plan it, and say the cost

Run the command with `--dry-run`. It shows the number of pictures and what each model will be sent: a seed or none, a resolution or a quality, and how many of the references it has room for. Read it. A model that takes no references cannot be compared fairly on a book's pages, and the scorecard has to say so.

For a run of wordings, write each version to a text file. Each file is a whole prompt: the style text, the scene, and the layout text. Start from a `prompt.txt` of an earlier run, or from the files in `styles/<name>/` and `benchmarks/`, and change one thing in each version. Two versions that differ in three ways tell you nothing about any of the three. Use one model and `--count 3` or more.

Tell the owner the count and the estimated cost in one line, then run it. Do not wait for an answer unless the run is far larger than what was asked for.

### 2. Score blind

Score every picture before opening `results.csv` or anything in `named/`. This is the point of the numbers: an agent that knows which picture is the expensive model's will see what it expects to see.

Read [references/rubric.md](references/rubric.md) first, in full. Then, case by case:

1. Read the case's `look_for` in `benchmarks/cases.yaml`. For a real page, read the page's prompt.
2. Look at `<case>/sheet.jpg` for the overall impression.
3. Open each numbered picture by itself. A sheet is too small to count fingers on.
4. Fill in the picture's row of `scores.csv`: four gates (`pass`, `fail`, or `na`), four marks (1 to 5), and a note that says what was wrong, in a few words, for every fail and every mark under 3.

Score one case across all its pictures before moving to the next case. That keeps the standard the same within a case.

The "character" mark is given against the description, not against the other pictures: the subject text at the top of `prompt.txt`, and for a book its reference images. Have them open while scoring.

### 3. Open the key, and tally

```
python3 .claude/skills/benchmark-images/scripts/tally.py build/benchmarks/<run>
```

It refuses to run while a score is missing. It prints three Markdown tables: the ranking, what was measured, and every picture with its model. For a run of wordings, add `--by case`.

Now look at `named/by-model/` for each model. Do not change a score because of the name on it. If a picture was scored wrongly, say so in the scorecard and say what changed.

Two columns of `results.csv` are measurements, not judgements:

- `top_painted` is the share of the area that was to stay empty that is painted. The build allows a master 1 percent of its text area. The benchmark's area is larger than a page's text area, so a picture a little over 1 percent is not certain to fail a build. Use it to check the `clear_top` gate you gave by eye, and look again where the two disagree.
- `paper_off` is how far the empty paper is from the style's paper colour. `promote` corrects up to 8 percent and refuses more.

### 4. Write the scorecard

Copy [references/scorecard.md](references/scorecard.md) to `benchmarks/runs/<date>-<name>/scorecard.md` and fill it in. Copy the sheets in beside it:

```
mkdir -p benchmarks/runs/<run>/sheets
cp build/benchmarks/<run>/named/*.jpg benchmarks/runs/<run>/sheets/
cp build/benchmarks/<run>/results.csv build/benchmarks/<run>/scores.csv benchmarks/runs/<run>/
```

Copy the `by-model` sheets as well when the character mark matters to the finding. The single pictures stay in `build/`.

The scorecard ends with a recommendation and what it rests on. It does not end with a decision. Add a row to the table in [benchmarks/README.md](../../../benchmarks/README.md), run `just links`, commit, and push.

### 5. Give it to the owner

Send the owner the ranking table, the recommendation in two or three sentences, and the sheets. Say how many pictures each model had. Then stop.

Do not change `image-models.yaml` (the quality model, the draft model, the list for comparisons), a style's `model`, a book's `art.model`, or a style's text on the strength of a benchmark. The owner chose to decide these. When the owner has decided, the change is ordinary work: a model is changed in `image-models.yaml`, and a style's text is changed as [styles/README.md](../../../styles/README.md) describes, with an ADR.

## A test of outputs

When the pictures exist already (drafts, 4K renders, masters, or files the owner supplies), nothing is generated and nothing is spent.

1. Find out what each picture is meant to show: the page's prompt in its `lesson.yaml`, `spread.yaml`, or matter file, or ask.
2. Score each picture with the gates and marks of [references/rubric.md](references/rubric.md). Open each one at full size.
3. For a page of a book, measure the text area the way the build does: `python3 -m factory.art clear <book> <target> <image>`. That result, not the eye, settles the `clear_top` gate.
4. Report a table with one row per picture: each gate, each mark, and a note. Say which pictures pass every gate. For each fail, say what to change in the prompt.

A test of a few pictures is reported in the conversation. Write it to `benchmarks/runs/` only when the owner asks, or when it covers a whole book.

This is the same judgement as the [review checklist for artwork](../../../docs/producing-a-book.md#review-checklist-for-artwork) in the runbook, with marks added. Where the two disagree, the runbook wins for a book's pages.

## How much a run can tell

Say this in every scorecard, in the terms of that run.

- **One picture per model and prompt is one sample.** The same model on the same prompt gives a different picture each time. With `--count 1`, a model that fails one case out of seven may have been unlucky. A difference of one failed picture between two models is not a finding. Use `--count 3` on the cases that matter before recommending a change of model.
- **A seed makes a run repeatable only for the models that take one.** On 2026-11-28 that was five of the eleven defaults. A seeded model given `--count 3` is sent three different seeds.
- **The models are not sent the same request.** Some take a resolution, some a quality, some neither, and they return different pixel sizes. Some take fewer references. `results.csv` records what each was sent, and the scorecard repeats it.
- **The fixed cases use a child described in words**, with no character sheet. They test whether a model keeps a described child the same. They do not test whether it follows a reference image. For that, run with `--book`.
- **A draft at 1K is not a master.** A model that wins at 1K has not been shown to hold up at 4K, and several models have no 4K. Check `python3 -m factory.art model <model>` before recommending a model for a book.
- **The scorer is an agent.** It scores blind, and it can still be wrong, most often about fingers and about left and right. The sheets go to the owner so the scores can be checked.

## Traps

- **Opening the key first.** Even a glance at `results.csv` to "check the run worked" ends the blind scoring. The run prints what worked.
- **Scoring from the sheet.** A tile on a sheet is 768 pixels high. A sixth finger is three pixels.
- **Mirror-image mistakes.** Name each hand from the figure's body, not from the side of the picture. A child facing the reader has their left hand on the reader's right.
- **Changing a fixed case.** Runs are compared over time through the cases. Add a case under a new id. Do not edit the prompt of one that a written-up run used.
- **Calling a comparison a draft.** A picture from a benchmark is not a page of a book, whatever it scored. A master is painted with the quality model in `image-models.yaml`, unless the book or its style sets another.
- **Running everything because there is no cap.** Start with the cases that bear on the question and the models that are in doubt. Widen the run when the first one leaves the question open.
- **Ranking on price alone, or ignoring it.** A master costs one draft and one 4K render. Over a 32-page book the price difference between two models is a few dollars. Say what it comes to for a book, and let the pictures carry the argument.
