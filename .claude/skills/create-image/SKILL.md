---
name: create-image
description: Create a one-off image that belongs to no book - ask the owner for the style, the subject, the model, and the shape with AskUserQuestion, then paint it with the art tool and save it, with its metadata, under build/images/, which is not tracked. Use this whenever someone asks to create, generate, make, paint, draw, or try out an image, picture, illustration, or sketch that is not a page of a book - a style try-out, a concept, a character idea, a gift picture - even if they do not say "skill". Not for a book's pages or covers (follow docs/producing-a-book.md), not for comparing models with scores (use benchmark-images), and in place of the OpenRouter plugin's image skill.
argument-hint: <what to create, and anything already decided, e.g. "a fox in snow, gouache, 3:2">
---

# Create an image

The request is `$ARGUMENTS`.

This makes a free image: one that belongs to no book, counts against no book's budget, and is saved where Git does not track it ([ADR 0032](../../../docs/adrs/0032-free-images-outside-any-book.md)). It goes through `factory.art`, like every image request in this repository ([ADR 0010](../../../docs/adrs/0010-artwork-requests-only-through-the-art-tool.md)). Do not use the OpenRouter plugin's image skill.

If the picture is for a book's page or cover, stop and follow [docs/producing-a-book.md](../../../docs/producing-a-book.md) instead.

## 1. Find out what is wanted

Read the request first. Everything it already settles stays settled: do not ask about it again. Ask about the rest with **one** `AskUserQuestion` call, which holds up to four questions. If the request settles everything, ask nothing and go on.

The owner can always choose "Other" and type an answer. Treat a typed answer as free: a style in their own words, a model id, an aspect ratio, a longer description. Put the recommended option first and mark it "(Recommended)".

**What to create.** The one thing that cannot be guessed. If the request does not say, ask for it in plain text, before the other questions, and wait. If it says roughly ("a fox"), do not interrogate: offer two or three fuller readings as options ("A fox sitting in snow, looking up", ...), and let "Other" take the owner's own words.

**Style.** Build the options from what exists now, not from this file:

```
ls styles/            # the factory's styles; each style.yaml has a one-line description
ls books/             # a book's style comes with its characters, palette and references
```

Offer at most four: the styles that fit the request best, and "No style" (the prompt is sent as it is, for a photo, a diagram, or anything that is not a picture-book painting). When there are more styles than places, name the others in the question text so the owner can type one. A style in the owner's own words ("a 1960s travel poster") is passed with `--style-text`. A book's name is passed with `--book`, and is the choice when the picture should show that book's characters.

**Model.** Read [image-models.yaml](../../../image-models.yaml) for the names. The usual options:

- The draft model (Recommended): cheap and fast, right for a first look.
- The quality model: what the books are printed from. Slower and dearer.
- Several models, side by side: name two or three from `compare-models`.

For a price or for what a model accepts, run `python3 -m factory.art model <id>`. Put the price in the option's description when you know it.

**Shape and number.** Ask for the aspect ratio (1:1, 3:2 landscape, 2:3 portrait, 16:9) and, if it matters, how many variations. Without an answer: 1:1, one image, at the model's standard size. Ask about resolution, quality, a seed, or reference images only when the request hints at them: they have good defaults.

## 2. Write the prompt

Describe the picture in plain sentences: who or what, doing what, where, the mood, the light, the colours if the owner named any. Say what is in the picture, not how it is painted: with `--style` or `--book` the style's own text carries the technique, and painting words in the prompt fight it. Keep the owner's words where they gave them.

For a prompt longer than a couple of sentences, write it to a file in the scratchpad and pass `--prompt-file`.

## 3. Paint it

```
python3 -m factory.art image <name> --prompt "<what to paint>" [options]
```

| Option | What it does | Default |
|---|---|---|
| `--prompt TEXT` or `--prompt-file FILE` | What to paint. One of the two is required. | |
| `--style STYLE` | A folder in `styles/`. The prompt goes into the style's text and the style's references are sent. | No style |
| `--book BOOK` | A book's whole style, with its characters, palette and references | |
| `--style-text TEXT` | A style in free words, put before everything else. Works alone or with `--style`. | |
| `--model ID ...` | One or more model ids, or `draft` or `quality` | `draft` |
| `--ref IMG` | A reference image. May be repeated. Sent before the style's own. | |
| `--aspect` | An aspect ratio the model accepts | `1:1` |
| `--resolution`, `--quality` | Sent only to models that take them | `1K`, the model's own |
| `--seed N` | Sent to models that take a seed | Drawn at random and recorded |
| `--count N` | Images per model | 1 |
| `--dry-run` | Show the whole prompt and what each model would be sent. Spends nothing. | |

`<name>` is a short name for the output folder, such as `fox-in-snow`. `just image <name> <options>` wraps the command.

Before a run of more than a few images, or one on a dear model, run it with `--dry-run` and tell the owner what it will cost. There is no cap on this spending, so the estimate is the only brake. A single image on the draft model needs no announcement.

A value the model does not accept (an aspect ratio, a quality tier) stops the run before anything is spent, and the message lists what it does accept. A model that takes fewer references than were given gets the first ones, and the run says so.

## 4. What is written

```
build/images/<date>-<name>/
  01-<model>.png     the image, with its metadata in the PNG's text chunks
  01-<model>.json    the same metadata, to read or search
```

`build/` is in `.gitignore`. Nothing here is tracked, and the container is temporary: the image lasts as long as the session unless the owner saves it. A second run with the same name on the same day adds to the folder and continues the numbers.

The metadata holds: the file name, when it was made, the name, the model, the prompt as asked, the style, the style text, the book, the whole prompt that was sent, the references, the parameters sent (aspect ratio, resolution, quality, seed, as far as the model takes them), the width and height, the cost in US dollars, and the seconds it took. The `.json` files are the only record of what was spent.

## 5. Look, show, and offer the next step

- Look at every image with the Read tool before showing it. Check that it shows what was asked, that hands and faces are right, and that no stray lettering crept in.
- Send the images to the owner with `SendUserFile`, with a one-line caption: the model, the cost, and anything wrong that you saw. Say where the files are.
- Then offer what follows naturally, in a line: another variation (`--count`, or a new `--seed`), a change to the wording, the same prompt on another model, or the quality model once a draft is liked. To change a picture that exists, pass it with `--ref` and say in the prompt what to keep and what to change.

## Keep in mind

- A free image is not a draft of a book. To use one in a book, give the page its own prompt and make it with `page`, `finalize` and `promote`, as the runbook describes.
- Do not copy an image out of `build/` into a tracked folder unless the owner asks.
- Do not change `image-models.yaml` or a style's text because one picture came out well. To learn which model or wording is better, use the `benchmark-images` skill.
