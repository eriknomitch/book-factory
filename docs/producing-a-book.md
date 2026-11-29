# Producing a book

How a book goes from its folder to built files. Written for a coding agent working with little or no supervision, and for a person who wants to know what the agent will do.

What an agent may decide alone, and what it must stop for, is in [ADR 0006](adrs/0006-agents-decide-under-delegation.md).

## Starting a run

A prompt like this is enough:

> Take Helpful Little Tricks from where it is to a complete, publishable book. Follow docs/producing-a-book.md. Log progress in the book's progress.md and send me previews as you go.

The agent reads the book's `progress.md` first. It says what is finished, what is next, and what is waiting on the owner.

## What a session needs

| Need | Where it comes from | If it is missing |
|---|---|---|
| WeasyPrint, fontTools, EPUBCheck | The cloud environment's setup script | Run `pip install -r requirements.txt`, and install EPUBCheck to `/opt/epubcheck` from its GitHub release, or put an `epubcheck` command on the PATH (`brew install epubcheck` on a Mac) |
| An OpenRouter key | A network secret for `openrouter.ai` on the cloud environment. The proxy adds it to requests, and the `OPENROUTER_API_KEY` variable there holds a placeholder. Outside a cloud session, the variable holds the key. | Ask the owner. Never ask for the key in chat. |
| `just` (optional, runs the `justfile`) | The setup script | Install a release from https://github.com/casey/just. Every recipe is a plain `python3` command, so nothing needs it. `just doctor` reports what is missing. |
| Master artwork | Git LFS, pulled by the setup script | `git lfs pull`. A master that is a few lines of text is a pointer that was not pulled. |
| The OpenRouter plugin | The setup script | `claude plugin install openrouter --marketplace OpenRouterTeam/skills`. It loads when Claude Code next starts. Nothing in the build needs it. |

If `git lfs pull` fails with "Git credentials not found", an earlier failed pull has left a setting behind. Remove it and pull again:

```
git config --unset-all "lfs.$(git remote get-url origin).git/info/lfs.access"
git lfs pull
```

What was tested, and how, is in the [build environment note](research/2026-11-22-build-environment.md) and the [re-check of a fresh session](research/2026-11-22-cloud-session-recheck.md).

## Layout of a book folder

```
books/<book>/
  book.yaml              Title, the owner's text, trim, type, colors, layout, printers, art settings,
                         cover, page order
  progress.md            Log of the work: done, next, decisions, spend, waiting on the owner
  open-decisions.md      Decisions still pending
  lessons/<slug>/
    lesson.yaml          Headline, caption, "turn" line, labels, alt text and art prompt for the two pages,
                         and the lesson's entry on the chart
    trick.jpg            Master artwork (Git LFS)
    benefit.jpg
  story/<slug>/          A book that tells one story has these in place of lessons
    spread.yaml          The text, alt text and art prompt of a left and a right page
    left.jpg             Master artwork (Git LFS)
    right.jpg
  puzzles/<slug>/        A book with letter puzzles has these as well
    puzzles.yaml         The puzzles of a left and a right page, as data, and the word their answers spell
  matter/
    <page>.yaml          One front or back matter page: template (title, text or chart), text, art prompt
    <page>.jpg           Its master artwork, if it has any. A page may name another page's image.
  art/
    subject.txt          The book's palette, characters and places, in words
    layout.txt           The composition rule that keeps the headline area empty
    references/          Images sent with every request so the characters stay the same
    paper.jpg            Only if the book overrides its style's paper (art.paper in book.yaml)
    spend.csv            Every image request and its cost
  fonts/                 Font files and their license
  research/              Dated research notes that concern this book only
  reviews/               Dated reviews of the whole book: the review, the owner's request, and its data
  readings/              Dated mock read-throughs by a persona: the persona, the transcript, the marks, the report
  listing.yaml           The store listing: description, keywords, recommended categories and prices, and
                         the pictures for the product page. Optional.
  previews/              Small images of every spread, of the covers, and of the listing's pictures,
                         rebuilt by each build
```

Build outputs and art candidates go to `build/<book>/`, which is not tracked.

The painting style is not in the book folder. A book names a shared style in `book.yaml` as `art.style`, and the style's folder under [styles/](../styles/README.md) holds the painting technique in words, the paper sheet, and the paper colour ([ADR 0028](adrs/0028-art-styles-shared-across-books.md)). The image models are in [image-models.yaml](../image-models.yaml) at the root, for every style and book ([ADR 0031](adrs/0031-image-models-in-one-file.md)): `draft-model` paints the drafts of step 2 and `quality-model` paints the 4K render of step 3. For a new book, pick a style there, or add one, before writing `art/subject.txt`.

## The loop

Work one lesson at a time, and finish it before starting the next. A book that tells one story works a spread at a time in the same way: see "A story spread" below.

### 1. Write the lesson

Create `lessons/<slug>/lesson.yaml`. Add the lesson to `pages` in `book.yaml` once both of its masters exist: the build stops if a page's master is missing.

- Check the trick itself is true before drawing it. A mnemonic that is wrong, or that only works in one country, does not belong in the book. Record what was found, with sources, in a dated note in the book's `research/` folder.
- Headline: at most two lines. `*word*` sets a word in the accent color, and `*N*ever` sets one letter. If a saying is too long for the book's headline size, give that page a smaller `headline_pt`.
- Kerning: if the typeface pulls two letters together until one disappears, give that page `kern: false`. Its headline and caption are then set without kerning, and the build measures them that way. A line without kerning is wider, so it may need a smaller `headline_pt`.
- Caption: one short line, on the trick page. It says how to do the trick. A second line is allowed. Give the page a larger `clear_top` when it has one.
- Turn: one short line on the benefit page, in `turn`. It asks the child to do or answer something now. The build sets the book's `layout.turn_lead` before it, such as "Your turn:" ([ADR 0019](adrs/0019-numbered-lessons-and-a-line-for-the-child.md)).
- Number: nothing to write. The build numbers the lessons in page order and prints the number in a badge on the trick page. If the badge hides something the picture needs, such as one of the things a page counts, give the trick page `number_bottom`: the badge's distance in inches from the bottom trim.
- Chart: if the book has a chart page, give the lesson a `chart` entry: a short `name`, which `page` the small picture is cut from, and the `crop` as four fractions of the master.
- Alt text: what the picture shows, for a reader who cannot see it.
- Labels: where the trick lives in letters or numbers, the picture cannot carry them, because the artwork has no lettering. Add them as `labels` once the master exists: see "Words on a picture" below.
- Prompt: describe the scene only. The style (with the book's `subject.txt`) and the composition rule are added by the tool. Spell out anything that carries the lesson: which way an arrow turns, which hand, how many of something.

### 2. Draft the art at 1K

```
python3 -m factory.art page <book> lessons/<slug>:trick --count 2
python3 -m factory.art page <book> lessons/<slug>:benefit --count 2
```

Measure the text area of every draft, then look at it with the review checklist below:

```
python3 -m factory.art clear <book> lessons/<slug>:trick build/<book>/art/lessons/<slug>/trick/<draft>.png
```

If a draft fails, change the prompt and draft again. Do not render a failed draft at 4K hoping it improves.

One draft per page is usually enough: in the first book, 50 of 56 pages passed on the first, and in the second, a story with five recurring characters, 24 of 30. Draft several pages at once, and look at them side by side.

The tool asks OpenRouter what the model accepts and sends only that. A resolution, aspect ratio, or number of references the model would refuse stops the run before anything is spent. To see what a model accepts and costs:

```
python3 -m factory.art model <model>
```

To see how other image models paint the same page, run its prompt on several at once:

```
python3 -m factory.art compare <book> lessons/<slug>:trick
python3 -m factory.art compare <book> <name> --prompt-file <file> --models <model> <model> --seed 7
```

The first form sends the page's prompt and references, as `page` builds them. The second sends a text file as the whole prompt. Without `--models` the models are the `compare-models` list in [image-models.yaml](../image-models.yaml). Each model gets the same prompt, references, aspect ratio, and seed, as far as it accepts them. A seed is sent only to a model that takes one, and the report says which did. On 2026-11-28 five of the eleven default models took a seed: the Flux models, except `flux-3-image`. A model that takes fewer references gets the first ones it has room for, and a model that would refuse the request is left out while the others run. An OpenAI model is sent quality `high` unless `--quality` says otherwise.

The images, the prompt, and a labelled `sheet.jpg` that shows them side by side are written to `build/<book>/art/<name>/compare/<run>-seed<seed>/`. Every image is counted against the budget and logged, like a draft. A picture from `compare` is a comparison, not a draft of the book: a draft is painted with the draft model, and a master with the quality model.

`compare` is a quick look at one page. To find out which model or which wording is better, with several prompts, scores, and a written result, use the `benchmark-images` skill in [.claude/skills/benchmark-images/](../.claude/skills/benchmark-images/SKILL.md). Its pictures are logged in [benchmarks/](../benchmarks/README.md) and count against no book's budget ([ADR 0030](adrs/0030-image-benchmarks-with-their-own-cases-and-ledger.md)).

For a picture that is not a page of any book, such as a try-out of a style, use the `create-image` skill in [.claude/skills/create-image/](../.claude/skills/create-image/SKILL.md). It saves the image with its metadata under `build/images/`, which is not tracked, and spends from no book's budget ([ADR 0032](adrs/0032-free-images-outside-any-book.md)).

### 3. Render the approved draft at 4K

```
python3 -m factory.art finalize <book> lessons/<slug>:trick build/<book>/art/lessons/<slug>/trick/<draft>.png
```

The 4K image is a new painting that follows the draft. It is painted by the quality model, which is not the model that painted the draft, so expect the hand to change as well as the detail. Measure its text area with `clear` and review it again, at full size around hands and faces, and wherever the lesson counts or orders things.

The render sometimes finishes what the draft left open. A tree trunk that faded out below the headline can come back as a whole trunk. See `--fade-top` under step 4.

### 4. Promote it to a master

```
python3 -m factory.art promote <book> build/<book>/art/lessons/<slug>/trick/final/<file>.png lessons/<slug>/trick.jpg
```

This corrects the paper tone to the book's paper color, resizes to the master size, and saves the JPEG.

Three options change the picture, and each leaves it a 300 ppi master:

| Option | What it does | When |
|---|---|---|
| `--fade-top 30` | Fades the picture into blank paper above 30% of its height | A render grew a trunk or a wall into the headline area |
| `--shrink 85` | Makes the whole picture 85% of its size, standing on the bottom edge | The type needs more room than the picture left |
| `--mirror` | Flips the picture left to right | A figure runs or looks the wrong way across a spread. Never where the page depends on left and right: a hand, a turning lid, a towel on one shoulder. |

Look at the result. A fade through a face or a hand is not a fix.

### 5. Build and check

```
python3 -m factory.build <book>
```

This writes one interior PDF and one cover PDF per printer, the EPUB, the ebook cover image, the previews, and `build/<book>/checks.txt`. The exit code is 1 if a check fails. Fix every failure before moving on, with these exceptions while the book is unfinished: the page count minimum, the lesson count, and the two checks for the owner's text.

### 6. Look at the previews

Open `books/<book>/previews/`. The checks do not see what a reader sees: type sitting on hair, two facing pages that clash, a caption that reads badly aloud.

### A story spread

A book that tells one continuous story is made of story spreads, not lessons ([ADR 0024](adrs/0024-a-story-spread-as-a-second-unit-of-content.md)). The loop is the same, with these differences.

- Write `story/<slug>/spread.yaml`, with a `left` and a `right` page. A spread with only one of the two is a single page, such as the right-hand page a story opens on.
- Text: a few lines, in `text`. They are set as written, one line of the file to one line of the page, where a lesson has its headline. The book's `layout.story_pt` is the size and `layout.story_lines` the most lines a page may have. A page may have no text.
- There is no headline, caption, "turn" line, number, or chart entry.
- Until a page has a picture, say what it will show in `picture`. The build does not read it. Write `alt` and `prompt` from it.
- A page with one or two lines needs less bare paper than the book's `art.clear_top`. Give it a smaller `clear_top` so the picture can be taller.
- The art tool's targets are `story/<slug>:left` and `story/<slug>:right`.
- Add the spread to `pages` in `book.yaml` as `- story: <slug>` once its masters exist.
- The front matter still has an odd number of pages: the build checks that every `left` page is a left-hand page.
- Read the whole text aloud after any change to it. A story is judged by how it sounds from the first page to the last, and no check does that.

### A puzzle

A book of puzzles is made of the two units above, with no third ([ADR 0035](adrs/0035-brick-bot-puzzles-four-puzzles-in-24-pages.md)). A puzzle is a lesson, which asks, followed by a story spread, which answers. The answer is then never on the opening that asks the question. Set `layout.turn_lead` to "Hint:" and the lesson's second page gives a hint where another book gives the child a turn.

A picture on which the answer depends is not drafted from words ([ADR 0036](adrs/0036-puzzle-pictures-laid-out-by-arithmetic.md)).

- Write the puzzle as data in a script in the book's folder, and have the script assert that exactly one choice is right. [books/brick-bot-puzzles/art/blueprints/make.py](../books/brick-bot-puzzles/art/blueprints/make.py) is one such script.
- Have the script draw the layout: a flat diagram at the size of a page. Render it with `python3 -m factory.art finalize <book> <target> <layout>.png`. No draft is painted.
- Compare the render with the data, item by item, before promoting it. A render is a new picture: one moved a flag to the other claw.
- Draw small pictures large. Four photos on one page were redrawn loosely at their printed size and exactly when the layout was filled with them. Promote such a render with `--shrink`, and place the letters on the master.
- For a scene around a puzzle, draft as usual and give the layout of its exact part as a reference: `references: [art/blueprints/<layout>.png]` in the page's YAML.
- Run the script again after any change to a puzzle, and check that it exited without an error before rendering anything from its layouts.

### A spread of letter puzzles

A book may carry spreads of small puzzles whose answers are one letter each and together spell a word ([ADR 0038](adrs/0038-a-spread-of-letter-puzzles-as-a-third-unit-of-content.md)). [Three Knocks](../books/three-knocks/README.md) ends each chapter with one: the word is the last word of the chapter, which the story leaves out.

- Write `puzzles/<slug>/puzzles.yaml` and list it in `pages` as `- puzzles: <slug>`. It needs `layout.puzzle` in `book.yaml`. No master is needed: the page is type on the book's paper.
- `word` is the word. `boxes` gives, for each letter of the word from left to right, the number of the puzzle that supplies it. Mix them, so that the word cannot be read before the last puzzles.
- Each puzzle is data with a `kind` and an `answer`. The kinds, and the data each needs, are listed at the top of [factory/puzzles.py](../factory/puzzles.py). The build writes the puzzle's words from the data, works the answer out again, and fails if the data gives no letter, two letters, or another letter than `answer`.
- `first` and `sound` puzzles rest on a clue in words. Read each clue and ask what else it could mean. The build cannot.
- `code: true` on a page prints the number code, A = 1 to Z = 26, at its foot. A spread with a `count` puzzle must have it.
- `last` on a page is the story's unfinished last line, set over the boxes of the word. `last_end` is what follows the boxes, such as a full stop and a closing quotation mark.
- `pictures` places small pictures cut from masters on the page: `{art, crop, width, x, y}`, as on a cover. A page with pictures needs `alt`.
- In the story, write the missing word as `[______]`, one underscore for each letter. It is set as short rules to write on.
- A story page that opens a chapter has `chapter` and `heading` in its `spread.yaml`. Their sizes are `layout.chapter` in `book.yaml`, and `lines` there is the number of text lines the title takes the room of.
- Keep the word out of the pictures on the opening that asks for it, and off the cover. The next chapter's first words can be the answer.
- Check that at least three words fit the boxes and the story. If only one does, the puzzles are a formality.

### Words on a picture

A page may carry labels: words the build sets in the book's typeface on top of the picture ([ADR 0017](adrs/0017-words-on-pictures-are-set-as-live-type.md)).

```
labels:
  - {text: "N", x: 2.45, y: 4.345, pt: 13, color: "paper"}
  - {text: "de*ss*ert", x: 2.5, y: 3.6, pt: 22}
  - {text: "D", x: 1.8, y: 3.58, pt: 76, color: "red", rotate: -90}
```

- `x` and `y` are in inches from the top-left of the trimmed page, at the centre of the label. On a preview image, 100 pixels are one inch.
- `width` is the width in inches of the box the label is centred in, 3 in unless given. A long line needs a wider one. `regular: true` sets the lighter weight.
- `color` is `blue`, `red`, or `paper`. `plate: true` puts a paper-coloured patch behind the word. `*word*` takes the accent colour.
- Set them by eye. Build, look at the preview, and move them. Keep them 0.5 in inside the trim: the build checks that.
- Keep them large enough to read. If the book sets `layout.label_min_pt`, the build warns about each label under it ([ADR 0023](adrs/0023-a-lower-size-limit-for-words-on-pictures.md)). A warning that cannot be fixed with type is listed in `progress.md`.
- Look at them again whenever the master is redrawn or made smaller. The build cannot tell that a label has slid off the thing it names.

### 7. Log, commit, push

Add an entry to `progress.md`, commit the lesson with its masters and previews, and push. The container is temporary, and a pushed commit is the only thing that survives it. Send the owner the new spread.

## Reviewing a book

The loop above makes pages. It does not ask whether the book is good. Once a book has pages, review it from the top down with the `review-book` skill in [.claude/skills/review-book/](../.claude/skills/review-book/SKILL.md) ([ADR 0020](adrs/0020-books-are-reviewed-top-down-in-four-stages.md)).

- It works in four stages: the whole book and a plan the owner approves, the top-level changes, the parts, the small details.
- Each review is filed in `books/<book>/reviews/YYYY-MM-DD-topic/`.
- Its scripts are useful outside a review as well: `quick_pages.py` renders a few pages in seconds, `zoom.py` cuts a region of a master with inch rulers, `art_room.py` shows how much clear paper each page has, and `kerning_scan.py` finds letter pairs the typeface pulls too close.

## Reading a book aloud

A build and a review do not go through a book the way it is used: one opening at a time, aloud, to a child. Once a book has pages, try it on a reader with the `read-aloud` skill in [.claude/skills/read-aloud/](../.claude/skills/read-aloud/SKILL.md) ([ADR 0033](adrs/0033-a-simulated-reading-by-a-persona.md)).

- An agent that has not seen how the book was made reads it as a persona, such as a parent reading to a child of four at bedtime. What the request does not say about the persona is drawn at random.
- It predicts what the reader and the listener do, say, and think at every stop, marks each stop on seven attributes, and logs each stumble, question, and laugh.
- Each reading is filed in `books/<book>/readings/YYYY-MM-DD-persona/`, with a report that ranks the predicted problems and lists what to watch for in a real reading.
- It is a prediction. It does not replace a person reading the book to a child, which is one of the owner's steps. When that has happened, what was seen is set against the prediction.
- Its `sound_check.py` is useful while writing: it lists long sentences, lines that break inside a phrase, and every line that names a number, a side, or a colour the picture has to agree with.

## Front matter, back matter, and the owner's text

A page under `matter/` uses one of three templates.

| Template | What it holds |
|---|---|
| `title` | The book's title, subtitle, and author, over a picture |
| `text` | Any of: a headline, body paragraphs, a line to write on (`write_in`), small print at the foot, and a picture. A page with much text may set its own `body_pt`, `body_top`, `body_margin`, `body_leading`, `body_gap`, and `body_align`. |
| `chart` | A headline and one cell for each lesson from `first` to `last`: a small picture cut from a master, the lesson's number, a star to color, and the lesson's short name. Sizes are `layout.chart` in `book.yaml`. |

The author name, the copyright line, further legal text, and a dedication are the owner's. They go in `owner` in `book.yaml` and nowhere else. A text page prints them when it lists them under `owner_small`. Do not write them yourself, and do not put placeholder words in `book.yaml`.

The room for the author line is kept clear whether or not a name is set. To see where the owner's lines will land, build once with made-up text outside the repository and look. That is how the first book's title page was found to have no room for an author.

Lessons must start on a left-hand page, so the front matter has an odd number of pages. The build checks this.

## Covers

The build makes a cover when `book.yaml` has a `cover` section.

- Each printer's cover is one PDF: back panel, spine, front panel. Its size is computed from the trim, the page count, and `covers` in `factory/profiles.yaml`.
- The front panel repeats the title page's type. `cover.front` places one picture under it.
- `cover.front.pictures` places small pictures cropped from masters around it. They must stay out of the type area.
- `cover.back` holds a headline, body paragraphs, a small line such as an age range, and small pictures cropped from masters.
- The ebook cover is the front panel alone.

A cover is met first as a picture about an inch across, in a row of others, on a white page. Four features make a cover work at that size and at the size of a product page ([ADR 0040](adrs/0040-a-cover-on-a-band-of-colour.md)). Each is type set by the build, and each has a check.

| In `cover` | What it does |
|---|---|
| `band: {color, bottom, dip, title, accent, text}` | A field of colour behind the title, across the back, the spine, and the front. `bottom` is where it ends at a panel's sides, in inches from the top of the trimmed page, and `dip` is how much lower its edge is in the middle. The other three are the colours of the type on it. |
| `front.title_top`, `title_pt`, `subtitle_top`, `subtitle_pt`, `author_top`, `author_pt` | The front panel's own type positions. Without them it uses the title page's. |
| `caption` on a picture in `front.pictures` | One or two lines centred under the picture, `front.caption_gap` below it. `*word*` takes the accent colour. A caption that touches any picture fails the build. |
| `front.bubble: {lines, x, y, width, pt, tail}` | Words in a speech bubble. `tail` is the top-left corner of its tail, which points down and to the left. |
| `front.badge: {lines, x, y, size, pt}` | A round mark with a few words, such as an age range |
| `back.lead`, `lead_top`, `lead_pt`, `band_text_bottom` | Lines set on the band under the back panel's headline, and where the band's text ends |
| `erase` on a picture | Boxes, in fractions of the master, painted over with paper before the picture is cut. For a neighbour that the crop cannot leave out. Look at the result. |

Do not judge a cover at full size only. Shrink the ebook cover to 160 px and set it on white. To learn which of several designs a shopper would tap, test them blind on fresh agents, as the [will-it-sell review](../books/helpful-little-tricks/reviews/2026-11-29-will-it-sell/data.md) did. That is a prediction, like a mock reading.

Cover figures come from the [covers, costs, and store rules](research/2026-11-22-covers-costs-and-store-rules.md) note. Lulu's two descriptions of a casewrap cover disagree in detail. The profile follows Lulu's generated template.

## The store listing

A book may have a `listing.yaml` beside its `book.yaml`: the words a shop shows next to the cover, and the pictures under them ([ADR 0041](adrs/0041-a-listing-kit-for-each-book.md)). The build checks it and writes `build/<book>/listing/`: `listing.md` with every field ready to paste, `description.html`, and one picture for each entry of `images`. A sheet of the pictures goes to `previews/listing-images.jpg`.

| In `listing.yaml` | Notes |
|---|---|
| `description` | HTML, in the tags the store takes. Every claim must be one the book keeps. A page count, a size in inches, or an age range in it is checked against the book. |
| `keywords` | Up to seven phrases a buyer might type. None repeats the title. |
| `age`, `grade`, `series` | As the store's setup page asks |
| `categories.recommended`, `price.formats` | Recommendations, each with its reason. The owner decides both. |
| `ai_line`, `author_bio` | The owner's words. Leave them empty. |
| `images` | `{name, kind, size, page or pages}`. `kind` is `page`, `spread`, or `banner`, which sets a `headline` on one of the book's colours beside its pages. A page is named as the build names it: `lessons/<slug>:trick`, `story/<slug>:left`, `matter/<page>`. |
| `aplus` | The rows under the description: the store's module, the images by name, a headline, and a text |

The title and the subtitle are not in the file. They come from `book.yaml`, because the store wants them to match the cover.

The store's limits are in `stores` in `factory/profiles.yaml`. As of 2026-11-29 none of them was read on the store's own page ([selling a picture book](research/2026-11-29-selling-a-picture-book.md)). Confirm each before a listing is entered.

## Review checklist for artwork

A draft must pass every line that applies.

| Check | How |
|---|---|
| The lesson is drawn correctly | Trace each arrow from tail to head. Name which hand is which from the child's body, not from the side of the image. Count the things the lesson counts. |
| Hands | Five digits on every hand. Zoom in. |
| The child | Same hair, face, and clothes as the character sheet |
| No text | No letters or numbers anywhere, including on signs, calendars, and clothing |
| Headline area | Empty paper. The build measures this, but look as well. |
| Edges | Nothing important within 0.5 in of the trim. Faces and hands are not cut by the page edge. |
| Style | The book's style, like the references. For `watercolor-pencil`: watercolor and pencil on cream paper, not glossy, not 3D. |
| Nothing that belongs to someone else | No brand names, logos, or recognizable characters or toys |
| Sense | A child of five would know what is happening in the picture |

Mirror-image mistakes are the most common fault. A child facing the reader shows their left hand on the reader's right. When a lesson depends on left and right, draw the child from behind so the picture matches what the child sees.

## What the build checks

| Check | Limit |
|---|---|
| Master artwork | Exists, is square, and is at least the book's master size |
| Headline area of each master | No more than 1% of it is painted |
| Headline, caption, and "turn" line | Fit their lines at the set type size. At most two lines each. If one right-hand lesson page has a "turn" line, all have. |
| Labels | Inside a 0.5 in safety margin. A warning for each one smaller than the book's `label_min_pt`. |
| Lesson numbers | The badge is inside the safety margin, on a page that moves it as well |
| Owner's text | Author name and copyright line are set in `book.yaml` |
| Lessons | The first lesson page is a left-hand page. The number of lessons matches a number in the subtitle. |
| Story pages | A `left` page is a left-hand page and a `right` page a right-hand one. No page has more lines than the book's `story_lines`, and each line fits at `story_pt`. A chapter's title fits its line and takes the room of some lines. The picture leaves that page's lines clear. |
| Letter puzzles | The data of each puzzle gives exactly one letter, and it is the stated answer. Every puzzle fills one box, and the letters in the boxes spell the word. A spread with a counting puzzle prints the number code. Each puzzle fits its share of the page, and the last line, the boxes and the code fit. |
| Chart | Shows every lesson once, in order. Ends inside the safety margin. Each name fits two lines. Each small picture is at least 300 ppi. |
| Text pages | The body ends above the small print |
| Title page and front cover | The picture leaves the title, subtitle, and author line clear |
| Alt text | Present for every image |
| Text contrast on the paper color | 4.5:1 for the main color, 3:1 for the accent |
| PDF page size | Matches the printer profile |
| PDF page count | Even, and at least the printer's minimum |
| PDF fonts | All embedded |
| PDF images | At least 300 ppi |
| Type | Inside the safety margin, and at least 7 pt |
| EPUB | EPUBCheck reports no errors. Images are under 3.2 million pixels. |
| Cover PDF | Page size matches the computed size. One page. Fonts embedded. Images at 300 ppi. Type inside the safety margin. Nothing in the barcode area. No spine text on a thin spine. |
| Cover with a band, captions, a bubble, or a badge | The front type is on the band, and the back panel's band text ends on it. No caption sits on a picture. Captions, bubble, and badge are inside the safety margin. The bubble's and the badge's words fit. The badge is clear of the title. |
| Ebook cover | At least 1600 px on the shorter side |
| Store listing | Title and subtitle, description, keywords, and categories are within the store's limits. The description uses only tags the store takes, and closes each. No keyword repeats the title. No claim the store forbids. A page count, a size, or an age range in it is the book's. Each picture is under the store's file size, and every picture a module names is made. |

Printer profiles are in `factory/profiles.yaml`. Their figures come from the [print requirements](research/2026-11-21-print-requirements.md) and must be re-checked before files are submitted.

## Money

Each image request is logged in `art/spend.csv`. `python3 -m factory.art spend <book>` prints the total. The tool stops at `art.budget_usd` in `book.yaml`. Raising the budget is the owner's decision.

A finished page cost about US$0.30 in the pilot and US$0.18 over the rest of the first book: about US$0.05 for a 1K draft and US$0.13 for a 4K render.

OpenRouter holds back credit for every request in flight. With a few dollars left, twelve requests at once were refused, and some gave up after eight tries. A refused request costs nothing. Send three at a time when the credit is low.

The budget is the book's limit. The credit on the OpenRouter account is a separate limit, and it can run out first. In a cloud session this prints the credit bought and used:

```
curl -s -H "Authorization: Bearer proxy-injected" https://openrouter.ai/api/v1/credits
```

## The OpenRouter plugin

The plugin `openrouter@openrouter` adds skills for the OpenRouter platform to Claude Code. What it holds and how it behaves in a cloud session is in the [re-check note](research/2026-11-22-cloud-session-recheck.md). The rule for using it is [ADR 0010](adrs/0010-artwork-requests-only-through-the-art-tool.md).

| Use it for | Skill |
|---|---|
| Finding a model's exact id, and comparing models and prices | `openrouter-models` |
| Rankings of image models, as evidence for a research note | `openrouter-benchmarks` |
| Listing image models and their parameters | `openrouter-images`, its `discover.ts` script only. `python3 -m factory.art model` gives the same for one model. |

Do not use its `generate.ts` or `edit.ts` scripts for a book's artwork. Those requests are not counted against the budget, are not logged, and carry neither the style text nor the references.

The plugin's scripts are TypeScript and call the API with Node's own `fetch`. In a cloud session that needs `NODE_USE_ENV_PROXY=1` in front of the command, according to the container's proxy notes. This has not been tried.

## What only the owner can do

- Give the author name, the copyright line, any further legal text, and any dedication.
- Look through every spread. An agent's review is the only one the pages have had.
- Buy or assign an ISBN, and set the price.
- Upload files to a printer or store, and read what its previewer reports.
- Order a printed proof and judge the color and sharpness on paper.
- Declare AI-generated content where a store asks.
- Decide that the book is finished.

A book is ready for the steps after the first two when the build passes every check, every page has passed the review checklist, and `progress.md` lists nothing as unfinished.
