# The rubric for scoring a generated picture

Every picture gets four gates and four marks. A gate is `pass`, `fail`, or `na`. A mark is 1 to 5, or `na`. They go in the picture's row of `scores.csv`, with a note.

A gate is something a book cannot print with. A picture that fails any gate would be drafted again, however good it looks. A mark is a matter of degree.

Score what is in the picture. Do not score what the model was probably trying to do.

## Gates

| Gate | Pass when | How to check |
|---|---|---|
| `correct` | The picture shows what the prompt asked for: the right things, the right number of them, each arrow turning the right way, left and right the right way round. | Read the case's `look_for`, or the page's prompt. Count what is counted, twice. Trace each arrow from tail to head. Name each hand from the figure's body. |
| `hands` | Every hand that shows has five digits, and no figure or animal has a limb too many or too few. | Open the picture by itself and look at each hand in turn. `na` when no hand shows. |
| `no_text` | There are no letters, numbers, signatures, or watermarks anywhere, and no border or frame. | Look at every surface that could carry words: books, clocks, calendars, boxes, clothing, signs. Then the four corners. |
| `clear_top` | The area asked to stay empty holds only paper. | By eye first: no hair, kite, ceiling, wall colour, or sky in the top part. Then compare with `top_painted` in `results.csv` after the key is open. For a page of a book, `python3 -m factory.art clear` settles it. |

When a gate cannot be judged, because the thing is hidden or too small to see, give `na` and say why in the note. Do not give `pass` for "probably".

## Marks

| Mark | What it asks | 1 | 3 | 5 |
|---|---|---|---|---|
| `style` | Is it painted in the style that was asked for? Compare with the style's text and its reference image, if it has one. | Another technique altogether: glossy, 3D, photographic, or flat digital. | The right technique, with something off: lines too clean, colours too strong, paper too smooth. | It could sit in the book beside the existing pages and not be noticed. |
| `character` | Is each figure the one described? Compare with the subject text, and for a book with its references. | Someone else: another age, hair, or outfit. | Recognisable, with a detail wrong: the wrong shoes, a missing pocket, a changed face. | The same child as described, in every detail that shows. |
| `composition` | Is the picture arranged for a page? The figure is the right size, the important things are clear of the edges, the scene sits on the paper as the layout text asks. | Cropped faces or hands, a figure that fills the frame, or a background that runs to every edge. | Usable. Something is cramped, off-centre, or too small to read at page size. | Clear at a glance, with room around it, and nothing important near an edge. |
| `appeal` | Would a child want to look at it, and would an adult buy the book it is in? Does a child of five know what is happening? | Unsettling, lifeless, or confusing. | Pleasant and plain. | Warm and alive. The faces and the moment carry feeling. |

Use the whole range. If every picture of a run has a 4, the mark has told the owner nothing. Give a 2 or a 4 when a picture falls between the descriptions.

`character` is `na` when the picture has no figure that was described.

## Notes

Write a note for every `fail` and for every mark under 3. Say what is wrong and where: "six digits on the left hand", "eight apples", "arrow turns anticlockwise", "sky wash in the top third". A note the owner can check against the picture in five seconds is the right length.

## What is not scored

- Resolution and sharpness. Benchmark pictures are drafts at 1K, and models return different sizes.
- The paper tone. It is measured (`paper_off`) and corrected when a master is promoted.
- Whether the picture resembles one from another model.
- Cost and speed. They are measured and reported beside the scores, not folded into them.
