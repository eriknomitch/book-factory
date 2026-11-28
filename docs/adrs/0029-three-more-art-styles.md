# 0029. Three more art styles: cut-paper collage, gouache, block print

- Status: Accepted
- Date: 2026-11-28
- Decided by: an agent, under [0006](0006-agents-decide-under-delegation.md), at the owner's request

## Context

The owner asked for research and three new art styles. The library in [styles/](../../styles/README.md) held one, `watercolor-pencil`, which both books use ([ADR 0028](0028-art-styles-shared-across-books.md)).

A style here has to leave plain paper around the picture, because the headline is type on empty paper and the build measures that area. It has to be something words and one reference image can carry to an image model. The facts about each technique, their sources, and what was measured are in the [illustration styles note](../research/2026-11-28-illustration-styles.md).

This is a factory decision: a style is shared by books.

## Decision

Three styles are added to the library. No book uses them yet, and neither existing book changes.

| Style | Look | Paper |
|---|---|---|
| [cut-paper-collage](../../styles/cut-paper-collage/style.txt) | Hand-painted paper, cut or torn, glued flat on white board. Brush marks inside each piece, no outlines. | White, `#fcfbf8` |
| [gouache](../../styles/gouache/style.txt) | Opaque, matte paint in flat shapes with hand-painted edges. Details painted on top, no outlines. | Warm off-white, `#fbfaf0` |
| [block-print](../../styles/block-print/style.txt) | A relief print in a few flat inks. Overlaps make extra colours, layers sit slightly out of register, details are carved out. | Off-white, `#fbf8ed` |

They were chosen to differ from the first style and from each other in how a shape gets its edge: a pencil line (the first style), a cut or a tear, a brush, a knife.

Each style has:

- `style.txt`, which describes the technique and names no illustrator.
- `references/sample.jpg`, one picture in the style with no book's characters in it, listed in `style.yaml` so it is sent with every page. The first style has no such image because each book's character sheet shows it.
- `paper.jpg`, made from the empty top of the sample with `factory.art paper`.
- The same image model as the first style, `google/gemini-nano-banana-2.1`.

One change to the build code comes with them. The prompt for a 4K render ended with "Only add finer watercolor and colored-pencil detail and crisp paper grain", for every book. That phrase is now `detail` in each style's `style.yaml`.

## Alternatives considered

| Alternative | Why not |
|---|---|
| Crayon or oil pastel | Close to the first style: a drawn line with soft colour |
| Pen line with a loose wash | Also close to the first style |
| Full-page painted scenes in acrylic or oil | The picture covers the page, and the headline needs plain paper |
| Flat digital vector art | Has no paper or texture to match on text-only pages, and every existing style text asks the model not to paint it |
| Risograph as its own style, beside linocut | The two differ mainly in edge and grain. One print style is enough until a book asks for the other. |
| Naming well-known illustrators in the style text | A style is a technique. Whether naming a person is allowed was not researched. |
| No reference image, words only | Words alone drifted between two pictures of the collage. The first style holds its look through a reference too. |
| A different image model per style | Only one model has been used for masters, at 4K. A book can set `art.model`. |

## Consequences

- A new book can choose among four looks by setting `art.style`.
- A book in one of the new styles writes its own `art/layout.txt`. The layout texts of the two existing books say "cream paper", which is wrong for these.
- The block print works with few inks. A book that uses it should name three or four ink colours in its `art/subject.txt`, not a full palette.
- The sample is sent with every page of a book in that style, and adds a reference image to each request.
- The styles are untested beyond two pictures each. The first book made in one should expect to adjust its words, and should record what it changed.

## Verification

Run on 2026-11-28:

- One 4K picture per style from words alone and one 1K draft per style of a different subject with the sample as reference. An agent looked at all seven. The results are in the research note.
- The 4K render prompt for `watercolor-pencil` was compared before and after the change to the build code. It is the same text.
- `python3 -m factory.build helpful-little-tricks` and `python3 -m factory.build erik-mooves-in` pass every check after the change (853 and 259 checks).

Not run: a page target of a real book in a new style, a 4K render from a draft, and a build of a book that uses one.
