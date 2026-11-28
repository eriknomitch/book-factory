# Illustration styles for picture books

Checked: 2026-11-28. Method: web searches and page fetches made that day, then seven image requests through OpenRouter. Each fact below is marked "read" (the page was fetched and its text was read), "search" (taken from a search result's summary of the page, which was not fetched), or "measured" (from the image requests). The decision this note supports is [ADR 0029](../adrs/0029-three-more-art-styles.md).

## What a style in this factory must allow

These come from the build, not from the web. A candidate technique was dropped if it could not meet them.

- A plain, even paper around the picture. The headline is set as type on empty paper at the top of each page, the build measures that area against the paper colour, and text-only pages use a sheet of the same paper ([styles](../../styles/README.md)).
- No text in the picture ([ADR 0003](../adrs/0003-text-free-master-artwork-with-live-text.md)).
- A look that can be put in words and shown in one reference image, because that is all an image model is given.

## Which media picture books use

- Collage, watercolor, tempera, gouache, acrylic, oil, and crayon are each described as picture-book media in a Penn State course on the art of the picturebook (read).
- Relief printing (woodcut, wood engraving, linocut) in picture books is described, with named books, in a Picture Book Den article (read).
- Illustrators often mix media, for example gouache with coloured pencil and paper collage, and much current work is partly or wholly digital (search: Horn Book, Kindlepreneur, Domestika).

## Cut-paper collage

| Fact | Source |
|---|---|
| Collage is pieces of paper, photographs, fabric and other material arranged and stuck down onto a support | Tate, read |
| Eric Carle cut shapes from tissue paper he had painted with acrylic and glued them to thick white board | Carle Museum, read |
| The shapes are cut freehand or torn, and tearing changes the edge. Tissue is layered on tissue. | Carle Museum, read |
| Ezra Jack Keats and Eric Carle painted their papers before cutting them, and their collages are "relatively flat" | Penn State, read |
| Crayon, marker or pencil can be added on top once the collage is dry | Carle Museum, read |
| Tissue is semi-transparent, so a lower layer shows through an upper one | search (Slap Happy Larry) |

## Gouache

| Fact | Source |
|---|---|
| Gouache is a water-soluble paint that is opaque, so the white of the paper does not show through. It forms a thicker layer on the paper than watercolor. | Tate, read |
| It is made opaque with white pigment or chalk | Tate and Penn State, read |
| Opaque paints reflect light and look more brilliant than watercolor. Gouache "tends to look vivid". | Penn State, read |
| With watercolor a painter must work from light to dark. Opaque paint does not have that limit. | Penn State, read (the first sentence); the second is the consequence of opacity |
| It dries matte, gives flat, even colour with crisp edges, and light colours can be painted over dark | search (Skillshare, Gathered) |

## Relief print (linocut) and printing in few inks

| Fact | Source |
|---|---|
| A linocut is a relief print cut into linoleum. The cut areas stay unprinted and the raised areas take the ink. | Tate, read |
| Lino has no grain and can be cut in any direction. Its slightly textured surface takes ink evenly. | Tate, read |
| Linocut lines are less fine than wood-engraved lines | Picture Book Den, read |
| Tool marks left in cleared areas print as flecks of ink and give a handmade look. Thin ink lets the paper show through. | Picture Book Den, read (on Kazuno Kohara's books) |
| A separate block per colour keeps the colours few. Layers are printed over each other. | Picture Book Den, read (on Farshid Mesghali's The Little Black Fish) |
| Risograph inks are semi-transparent, each colour is a separate pass, and overlapping inks make further colours | search (university print-studio guides: MICA, Texas Tech, Illinois) |
| Risograph layers shift against each other, by up to about 3 mm in one guide | search (same guides) |

## Describing a style to an image model

- Google's guides treat style as one part of a prompt beside subject and context, and say a style can be general ("painting") or specific ("pastel painting", "charcoal drawing") (search: Imagen prompt guide).
- Google advises saying what each reference image is for, such as one for the character and one for the art style (search: Nano Banana Pro tips).

## Measured

Seven requests to `google/gemini-nano-banana-2.1` through OpenRouter, US$0.63 in total, logged in the [spend ledger of Helpful Little Tricks](../../books/helpful-little-tricks/art/spend.csv). Every image was looked at by an agent and by nobody else.

| What | Result |
|---|---|
| One 4K picture per style from words alone, with no reference image: a fox cub, a watering can, tulips | All three came back in the technique described. US$0.121 to 0.125 each. |
| Cut-paper collage, first try | The grass was painted onto the board, not cut from paper. The white board showed faint rectangular panels. |
| Cut-paper collage, second try, after two sentences were added to the style's words | Everything was paper. The panels were gone at normal contrast. The picture looks like a photographed collage, with a faint shadow under some pieces. |
| Paper tone of the empty top quarter, before correction | Collage `#f6f9fb`, gouache `#fbfbf1`, block print `#fbf8ed` |
| One 1K draft per style of a different subject (a child with an umbrella and a duck), with the style's sample as the only reference | All three kept the technique. Nothing from the sample (fox, watering can, tulips) appeared. US$0.046 to 0.047 each. |
| Block print, both pictures | The model added a face to the butterfly in the first. Stray ink flecks appear around the shapes in both, as asked for. |

## Not verified

- No book has been made in any of these styles. One sample and one draft per style do not show whether a character stays the same over 30 pages.
- No 4K render from a draft was made in these styles.
- Whether the build's check of the text area passes for a master in these styles. No master exists yet.
- How these looks print. The block print's bright red and blue were not checked against a printer's colour range.
- The Horn Book article on preseparated art could not be read (HTTP 403).
- The risograph facts come from search summaries only. No print-studio guide was fetched.
- Whether naming a living illustrator in a prompt is allowed or wise was not researched. The styles describe technique and name nobody.

## Sources

- Tate art terms: [collage](https://www.tate.org.uk/art/art-terms/c/collage), [gouache](https://www.tate.org.uk/art/art-terms/g/gouache), [linocut](https://www.tate.org.uk/art/art-terms/l/linocut)
- The Eric Carle Museum of Picture Book Art: [tissue paper and liquid starch collage](https://carlemuseum.org/blogs/making-art/tissue-paper-and-liquid-starch-collage)
- Penn State, LL ED 462, The Art of the Picturebook: [media of picture books, part II](https://courses.worldcampus.psu.edu/welcome/lled462/samplecontent/02_overview_14.html)
- Picture Book Den: [looking at illustration, traditional printmaking](https://picturebookden.blogspot.com/2017/05/looking-at-illustration-traditional.html)
- Search results only: [Slap Happy Larry on collage](https://slaphappylarry.com/eric-carle-esque-collage-in-childrens-illustration), [Skillshare's guide to gouache](https://www.skillshare.com/blog/learn/the-beginners-guide-to-gouache), [Gathered on gouache](https://www.gathered.how/arts-crafts/art/how-to-paint-with-gouache), [Horn Book on hand-crafted and digital art](https://www.hbook.com/story/just-enjoy-pictures-hand-crafted-versus-digital-art), [Kindlepreneur on illustration styles](https://kindlepreneur.com/childrens-book-illustration-styles/), [MICA risograph file preparation](https://www.mica.edu/campus-life-and-resources/places-and-spaces/maker-spaces-fabrication-studios/printmaking-studio/risograph-file-prep/), [Texas Tech riso print guide](https://www.depts.ttu.edu/art/documents/resources/current-students/facilities-technology-risostudio-printguide_ac26.pdf), [University of Illinois riso print guide](https://web.faa.illinois.edu/app/uploads/sites/6/2021/05/riso_print_guide.pdf), [Imagen prompt guide](https://ai.google.dev/gemini-api/docs/imagen-prompt-guide), [Nano Banana Pro prompting tips](https://blog.google/products/gemini/prompting-tips-nano-banana-pro/)
- Could not be read: [Horn Book, illustrating in layers](https://hbook.com/story/the-illustrators-eye-illustrating-in-layers-the-wonder-of-preseparation-art)
