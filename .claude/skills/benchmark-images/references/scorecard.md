# Benchmark: (what was asked, in a few words)

- Date: YYYY-MM-DD
- Kind: models | wording | outputs
- Asked by: the owner, in these words: "(the request)"
- Scored by: an agent, blind, with the rubric (link it: see the last section of this template)
- Decision: the owner's. Not made here.

## The question

(One or two sentences. What the owner wants to know, and what would count as an answer.)

## What was run

| | |
|---|---|
| Command | `python3 -m factory.art bench ...` |
| Style or book | |
| Prompts | (the cases, the pages, or the prompt files) |
| Models | |
| Pictures of each | |
| Seed | |
| Pictures made | (N of N. List any request that failed.) |
| Cost | US$ |

What each model was sent, where it differed from the others:

| Model | Seed | Resolution or quality | References | Size returned |
|---|---|---|---|---|

## Ranking

(The first table from `tally.py`.)

## Measured

(The second table from `tally.py`.)

## What the pictures show

(A short paragraph for each model, or each wording, that the finding turns on. Name the pictures: "seven-apples: eight apples". Say what it did well and where it failed. Leave out models that did nothing worth saying.)

(One sheet for each case the finding turns on. See the last section of this template for the link.)

## How much this run can tell

(In the terms of this run: how many pictures each model had, which differences are larger than one unlucky picture and which are not, what the models were not sent alike, and what was not tested. See "How much a run can tell" in the skill.)

## Recommendation

(Two or three sentences. What the scorer would do, what it rests on, and what would settle it if it is not settled: usually more pictures of the two or three models still in question. Give the cost of that.)

## Every picture

(The third table from `tally.py`.)

## Scores changed after the key was opened

(None, or each change and why.)

## Links to put in (delete this section)

From `benchmarks/runs/<run>/scorecard.md` the rubric and a sheet are linked like this:

```
[rubric](../../../.claude/skills/benchmark-images/references/rubric.md)
![seven-apples](sheets/seven-apples.jpg)
```
