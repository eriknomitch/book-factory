# 0032. Free images outside any book, saved untracked with their metadata

- Status: Accepted
- Date: 2026-11-28
- Decided by: the owner (that there is a skill, that it asks with AskUserQuestion, that it stays flexible, that the image carries metadata and is written to an ignored path) and an agent, under [0006](0006-agents-decide-under-delegation.md) (the rest)

## Context

Every image command of `factory.art` belonged to a book or to a benchmark. `page`, `generate`, and `compare` need a book and spend from its budget. `bench` shuffles and numbers its pictures for blind scoring ([ADR 0030](0030-image-benchmarks-with-their-own-cases-and-ledger.md)). There was no way to make one picture for its own sake: a try-out of a style, a concept, a character idea.

The OpenRouter plugin's image skill can do that, but [ADR 0010](0010-artwork-requests-only-through-the-art-tool.md) keeps image requests in the art tool, and the plugin knows nothing of the factory's styles or models.

The owner asked on 2026-11-28 for a skill that creates an image, asks for the style, the subject, the model, and the rest with AskUserQuestion, stays flexible, and writes the image with metadata to an ignored path.

## Decision

1. A new command, `python3 -m factory.art image`, paints a free image. It is part of the art tool, so ADR 0010 holds.
2. The style is optional and takes three forms: a folder in `styles/` (the prompt goes in the `{subject}` place of its text, and its references are sent), a book (its whole style, with its characters and references), or free words. With none, the prompt is sent as it is.
3. The model is any model id, or `draft` or `quality` for the two in [image-models.yaml](../../image-models.yaml). Several models paint the same prompt. Without one, the draft model paints.
4. The images go to `build/images/<date>-<name>/`. `build/` is already in `.gitignore`.
5. Each image carries its metadata twice: in the PNG's text chunks, so it travels with the file, and in a `.json` file beside it, so it can be read and searched. It holds the prompt as asked and as sent, the style, the model, the parameters sent, the seed, the references, the size, the cost, and the time.
6. A free image counts against no book's budget and has no cap. There is no ledger: the `.json` files are the record. `--dry-run` shows what would be sent.
7. The [create-image skill](../../.claude/skills/create-image/SKILL.md) carries the procedure. It asks only for what the request leaves open.

## Alternatives considered

| Alternative | Why not |
|---|---|
| Use the OpenRouter plugin's image skill | ADR 0010. It also takes one reference at most and does not know the styles. |
| A script inside the skill's folder | It would repeat the request, retry, and parameter code of `factory/art.py`, or import it from an odd place |
| Reuse `generate` with a book | A free image would spend a book's budget and be logged in its ledger |
| A tracked ledger, like `benchmarks/spend.csv` | Every picture would leave a change to commit, for output that is itself not kept |
| Metadata only in the PNG, or only beside it | A copied PNG loses a side file; text chunks are awkward to search |

## Consequences

- A style can be tried in a minute without touching a book.
- This spending is counted nowhere that lasts. In a cloud session the record goes when the container does. OpenRouter's own activity page remains.
- A seed is now drawn and recorded for every free image, so a picture from a model that takes a seed can be asked for again.
- A style whose text speaks of "the reference images" reads oddly on a model that takes none. The run says how many references were sent.

## Verification

Run on 2026-11-28: a fox in snow, in the gouache style, 3:2, on the draft model. One image at US$0.01, in `build/images/2026-11-28-fox-in-snow/`, with the metadata in the PNG and in the `.json`. `git status` showed no new file. The picture was looked at and matched the style and the prompt.
