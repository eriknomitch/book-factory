# Data for the second-pass review

Gathered: 2026-11-22. This file holds what the [review and plan](review.md) rests on: what was run, what was read, and what was measured. It records facts and makes no decisions. The request it answers is in [prompt.md](prompt.md).

## The session

| | |
|---|---|
| Commit reviewed | `6a0d917` |
| Build | `python3 -m factory.build helpful-little-tricks`, about one minute |
| Checks | 797 passed, 0 warnings, 0 failed. The owner's author name and copyright line are set, so the two owner checks now pass. |
| Pages | 66: a title page, "This book belongs to", a note for grown-ups, 60 lesson pages, a chart on two pages, notes for grown-ups |
| Files built | Interior and cover PDFs for Lulu hardcover and KDP paperback, the EPUB, the ebook cover |
| Image spend in the ledger | US$12.46 of US$60.00, so US$47.54 is left in the budget |
| Image account | US$15.00 bought, US$13.37 used, US$1.63 left. That is about nine finished pages at US$0.18. |
| Image requests made for the review | None |
| Session tools | `just doctor` reported every tool present, and the artwork was already pulled from Git LFS |

## What was read

| Read | How |
|---|---|
| All 34 spreads, in order, with the words | The twelve sheets from `reading_sheets.py`, and the output of `page_text.py` |
| The cover, back and front | `previews/cover-lulu-hardcover.jpg` |
| The first review, its outcome, and its prompt | In full |
| `progress.md`, `README.md`, `book.yaml`, `open-decisions.md`, `matter/copyright.yaml` | In full |
| [ADR 0021](../../../../docs/adrs/0021-lessons-ordered-from-easiest-to-most-advanced-for-helpful-little-tricks.md) | In full. It is the one top-level change made since the first review. |

Not opened in this review: the owner's original images, `cover.md`, the research notes, the first review's `data.md`, the built PDFs and the EPUB. The first review compared the owner's originals and searched for comparable books. Neither was repeated.

## What changed since the first review

| Change | Record |
|---|---|
| The thirty lessons were put in a new order, from easiest to most advanced, at the owner's request. An agent placed each lesson. | ADR 0021 |
| The owner set `owner.author` to "Erik Nomitch" and `owner.copyright` to "2027" | Commit `c12e86c` |

## Counts

Taken from the page table below and from the lesson files, by script.

| | |
|---|---|
| Words inside the book | 1,489 |
| Right-hand lesson pages whose headline begins "I can" | 16 of 30 |
| Right-hand lesson pages with a "Your turn" line | 30 of 30 |
| Words set on pictures (labels) | 55, on 15 pages |
| Labels at 13 pt or smaller | 17: the twelve months (12 and 13 pt), N, E, S, W on the compass (13 pt), and "my friend" on the card (12 pt) |
| Labels at 15 or 16 pt | 16 |
| Labels at 18 pt or larger | 22 |
| Caption size, for comparison | 21 pt |

Where the lessons that the first review called the fun ones now sit:

| Lesson | Number in the first review's order | Number now |
|---|---|---|
| Righty tighty (the cookie jar, and the cover's main picture) | 1 | 11 |
| I cut, you choose (the brownies) | 13 | 9 |
| Angry elephants in orange underpants | 15 | 19 |
| The alligator | 17 | 21 |
| Never Eat Soggy Waffles | 26 | 24 |
| The planets and the nachos | 30 | 30 |

The first nine lessons, by subject:

| # | Lesson | Subject |
|---|---|---|
| 1 | Scrub with soap | Hygiene |
| 2 | Cough into your elbow | Hygiene |
| 3 | Two minutes, two times | Hygiene |
| 4 | The tag goes in the back | Dressing |
| 5 | Hold your cuffs | Dressing |
| 6 | Smell the flower | Calm |
| 7 | Stop, look, listen, think | Road safety |
| 8 | Eat a rainbow | Food |
| 9 | I cut, you choose | Sharing |

The three sayings the back cover leads with are lessons 11, 24, and 13.

## Measurements

Clear paper between the type and the picture on each page, from `art_room.py`. Pages with more than one inch of clear paper under the type:

| Page | Lesson | Clear paper, in |
|---|---|---|
| 8 | Two minutes, two times: trick | 1.36 |
| 34 | Fork and left: trick | 1.19 |
| 36 | Stop, drop, and roll: trick | 1.32 |
| 44 | The alligator: trick | 2.48 |
| 50 | Never Eat Soggy Waffles: trick | 1.15 |
| 52 | Dessert: trick | 1.59 |
| 58 | Camels: trick | 1.32 |
| 62 | The planets: trick | 1.29 |

The script flags two pages as tight: page 16 (0.05 in) and page 33 (the tree trunk, faded, reaches above the type line). Both were like this after the first review.

`kerning_scan.py`: 304 strings checked, and no pair loses half or more of the narrower letter.

## The pages as read

| Page | Source | Headline | Caption | Words on the picture | Alt text |
|---|---|---|---|---|---|
| 1 | `matter/title-page` |  |  |  | The child from the book stands and waves hello. |
| 2 | `matter/copyright` |  |  |  |  |
| 3 | `matter/grown-ups` | A note for / *grown-ups* |  |  |  |
| 4 | `lessons/scrub-twenty:trick` | Scrub with soap / for *twenty* seconds. | Hum “Happy Birthday” twice, then rinse. |  | A child at a sink rubs both hands together inside a big ball of white soap foam. Bubbles float around. |
| 5 | `lessons/scrub-twenty:benefit` | Clean hands! / Now I can *eat!* | Your turn: Pretend to scrub and hum the song. |  | A child at a kitchen table is about to bite a sandwich held in both hands. A plate of apple slices and a glass of milk are on the table. |
| 6 | `lessons/elbow-cough:trick` | Cough and sneeze / into your *elbow*, please. | No tissue? Your elbow catches the germs. |  | A child sneezes with nose and mouth pressed into the bend of a raised elbow, eyes squeezed shut. |
| 7 | `lessons/elbow-cough:benefit` | My hands stay clean / for my *friends*. | Your turn: Do a pretend sneeze into your elbow. |  | A child and a friend kneel on the floor and build a tower of colored wooden blocks together. |
| 8 | `lessons/two-by-two:trick` | *Two* minutes, / *two* times a day. | Brush every morning and every night. | morning, night | A blue toothbrush with a stripe of toothpaste, a sand timer, a smiling sun, and a crescent moon. |
| 9 | `lessons/two-by-two:benefit` | My teeth stay / strong and *shiny!* | Your turn: Show me your shiniest smile! |  | A child grins widely, showing clean white teeth, and holds up a blue toothbrush. |
| 10 | `lessons/tag-in-back:trick` | The tag goes / in the *back*. | If there is a tag, it goes behind you. |  | A striped shirt and a pair of tan pants laid flat. A small white tag inside the back of the shirt collar, and another inside the back of the waistband, are each circled in yellow. |
| 11 | `lessons/tag-in-back:benefit` | I can get dressed / all by *myself!* | Your turn: Can you find the tag in your shirt? |  | A child stands proudly in a bedroom with fists on hips, fully dressed, beside a chest of drawers with a sock hanging out. |
| 12 | `lessons/hold-your-cuffs:trick` | Hold your *cuffs*, / then slide right in. | Pinch your shirt sleeve as your arm goes in. |  | A child putting on a blue winter jacket grips the end of a striped shirt sleeve in a closed fist as that arm goes into the jacket sleeve. |
| 13 | `lessons/hold-your-cuffs:benefit` | No more / *bunched-up* sleeves! | Your turn: Try it with your own coat. |  | A child in a blue winter jacket, red hat and red mittens stands in the snow with arms spread wide, next to a small snowman. |
| 14 | `lessons/smell-the-flower:trick` | Smell the *flower*. / Blow out the *candle*. | Slowly in through the nose, slowly out the mouth. |  | On the left, a big red flower. On the right, a cupcake with one candle, its flame bent sideways by a puff of breath. |
| 15 | `lessons/smell-the-flower:benefit` | It helps me feel / *calm* again. | Your turn: Take three slow breaths with me. |  | A child sits cross-legged on a cushion with eyes closed and a peaceful smile. A flower in a pot and a cupcake sit on either side. |
| 16 | `lessons/stop-look-listen:trick` | Stop. Look. / Listen. *Think*. | Do all four every time you cross the road. |  | Seen from behind, a child stands still at the curb in front of a crosswalk, head turned to look along the empty road, one hand cupped behind an ear. |
| 17 | `lessons/stop-look-listen:benefit` | I can cross the road / *safely*. | Your turn: What can you hear right now? |  | Seen from behind, a child and a grown-up walk hand in hand across a crosswalk on an empty road. |
| 18 | `lessons/eat-a-rainbow:trick` | Eat a / *rainbow*. | Try a fruit or vegetable of every color. |  | A plate with six kinds of fruit and vegetables laid out in an arc like a rainbow: strawberries, carrot sticks, banana slices, broccoli, blueberries, and plum halves. |
| 19 | `lessons/eat-a-rainbow:benefit` | Every color helps / me grow *strong!* | Your turn: What colors did you eat today? |  | A child at a table bites a carrot stick and raises the other arm to show a strong muscle, with a plate of colorful fruit and vegetables in front. |
| 20 | `lessons/cut-and-choose:trick` | I *cut*. / You *choose*. | One of us cuts it in two. The other picks first. |  | A child holding a butter knife has cut a brownie into two halves. A friend across the table points at the half she wants. |
| 21 | `lessons/cut-and-choose:benefit` | Now sharing / is always *fair!* | Your turn: Would you rather cut or choose? |  | A child and a friend sit side by side, each happily eating half a brownie. |
| 22 | `lessons/left-hand-l:trick` | My *left* hand / makes an *L*. | Hold up both hands. The L is your left! |  | Seen from behind a child who holds up both hands with the backs facing us. On the left hand, the pointing finger and thumb glow yellow and make the letter L. The right hand makes a backwards L. |
| 23 | `lessons/left-hand-l:benefit` | It helps me follow / *directions!* | Your turn: Show me your left hand. Now your right! |  | Seen from behind, a child with a backpack stands where a park path splits and holds up the left hand, making an L. A yellow arrow on the ground bends left toward a playground. |
| 24 | `lessons/righty-tighty:trick` | Righty tighty, / lefty loosey. | Right makes it tight. Left makes it loose. | tight, loose | Two yellow jar lids seen from above. On the first, a red arrow turns clockwise, to the right, and the cookie jar below it is closed. On the second, a red arrow turns counter-clockwise, to the left, and the cookie jar below it is open with its lid beside it. |
| 25 | `lessons/righty-tighty:benefit` | I can open jars / and close them *tight!* | Your turn: Find a lid and give it a turn. |  | A smiling child in a striped shirt holds up the yellow lid just twisted off a big glass jar of chocolate chip cookies. |
| 26 | `lessons/bottom-button:trick` | Start with the / *bottom* button. | Bottom button, bottom hole. Then climb up! |  | A red cardigan laid flat. Its lowest button is fastened and glows yellow. A blue arrow points up the row of buttons still to do. |
| 27 | `lessons/bottom-button:benefit` | My buttons all / line up *straight!* | Your turn: Point to the button that goes first. |  | A child stands tall in a neatly buttoned red cardigan with five yellow buttons in a straight row. |
| 28 | `lessons/thunder-indoors:trick` | When thunder roars, / go *indoors*. | Go inside right away. Stay in until / the thunder has been quiet for half an hour. |  | A child runs along a garden path to the open, glowing front door of a small house. Behind, a dark cloud with a lightning bolt. |
| 29 | `lessons/thunder-indoors:benefit` | I stay *safe* and dry / until the storm is gone. | Your turn: Roar like thunder! Now, where do you go? |  | Seen from behind, a child wrapped in a blanket kneels on a window seat with a teddy bear and watches the rain outside. |
| 30 | `lessons/short-shadow:trick` | Short shadow? / Seek *shade*. | A shadow shorter than you means strong sun. |  | A child in a sun hat stands in bright sun and looks down at a short, stubby shadow at their feet. |
| 31 | `lessons/short-shadow:benefit` | I stay *cool* / under a tree. | Your turn: Is your shadow short or long today? |  | A child in a sun hat sits in the shade under a small round tree and drinks from a water bottle. |
| 32 | `lessons/hug-a-tree:trick` | Lost? / *Hug* a tree. | Stay in one spot. People will come and find you. |  | In a forest clearing, a child hugs the trunk of a big tree with both arms, calm and still. A small blue bird watches. |
| 33 | `lessons/hug-a-tree:benefit` | I stay put, and / grown-ups can *find* me. | Your turn: Show me your biggest tree hug. |  | A child standing by a big tree waves to a grown-up who hurries along the forest path with open arms. |
| 34 | `lessons/fork-left:trick` | *Fork* and *left* / have four letters. | Knife, spoon, and right all have five. | fork, knife, spoon | A place setting seen from above. The fork lies to the left of the plate. The knife and the spoon lie to the right. |
| 35 | `lessons/fork-left:benefit` | I can set the table / for *dinner!* | Your turn: Which hand would pick up the fork? |  | Seen from behind, a child at a dinner table lays a fork to the left of a plate. The knife and spoon are on the right. |
| 36 | `lessons/stop-drop-roll:trick` | Stop, drop, / and *roll*. | Clothes on fire? Cover your face and roll. | stop, drop, roll | The same child three times in a row: standing still, lying on the ground with hands over the face, and rolling over on the ground. |
| 37 | `lessons/stop-drop-roll:benefit` | I know how to / keep myself *safe*. | Your turn: Show me how you stop, drop, and roll! |  | A kneeling firefighter in a yellow helmet gives a thumbs-up to a proud child. A small red fire engine stands behind them. |
| 38 | `lessons/loop-swoop-pull:trick` | Loop, swoop, / and *pull*. | First cross the laces and pull. Then make one loop, / swoop the other lace around it, and pull it through. | loop, swoop, pull | Three red sneakers in a row. On the first, the laces are crossed in a knot and one lace is held in a loop. On the second, the other lace wraps around the loop. On the third, the laces are tied in a neat bow. |
| 39 | `lessons/loop-swoop-pull:benefit` | I can tie my / own *shoes!* | Your turn: Find a lace and make one loop. |  | A child jumps for joy. Both red sneakers are tied with neat bows. |
| 40 | `lessons/angry-elephants:trick` | *A*ngry *E*lephants / *I*n *O*range *U*nderpants | The first letters are the vowels: A, E, I, O, U. |  | Two grumpy gray elephants stand side by side, each wearing big orange underpants. |
| 41 | `lessons/angry-elephants:benefit` | I can find the vowels / in every *word!* | Your turn: Is there a vowel in your name? |  | A child lies on a rug reading a picture book that shows an apple, an egg, an igloo, an octopus, and an umbrella. A toy elephant in orange shorts sits nearby. |
| 42 | `lessons/friend-to-the-end:trick` | A fri*end* is a friend / to the *end*. | The word “friend” ends with “end.” |  | Seen from behind, a child and a friend walk along a path with their arms around each other's shoulders, toward a low hill and a setting sun. |
| 43 | `lessons/friend-to-the-end:benefit` | I can write a card / for my *best friend!* | Your turn: Who is your friend to the end? | my friend | A child hands a handmade card with a big red heart on it to a smiling friend. |
| 44 | `lessons/alligator-mouth:trick` | The alligator eats / the *bigger* number. | Its open mouth always points at more. | 10 > 2 | A green alligator opens its jaws wide toward a big heap of apples on the left and turns its tail to just two apples on the right. |
| 45 | `lessons/alligator-mouth:benefit` | I can tell which / side has *more!* | Your turn: Which bowl would the alligator pick? |  | A child hugs a glass bowl heaped with strawberries. A second bowl beside it holds only three. |
| 46 | `lessons/clock-hands:trick` | *Short* hand, hour. / *Long* hand, minutes. | “Hour” is a short word. “Minutes” is a long one. | hour, minutes | A round clock with dots instead of numbers. Its short red hand points to three o'clock. Its long blue hand points straight up. |
| 47 | `lessons/clock-hands:benefit` | I can tell when it is / time for a *snack!* | Your turn: Find a clock. Which hand is short? |  | A child at a small table with an apple and crackers looks up happily at a wall clock showing three o'clock. |
| 48 | `lessons/roy-g-biv:trick` | *ROY G. BIV* / paints the rainbow. | Red, orange, yellow, green, blue, indigo, violet. | R, O, Y, G, B, I, V | A rainbow with seven bands: red on the outside, then orange, yellow, green, blue, indigo, and violet on the inside. Seven paint pots stand under it in the same order. |
| 49 | `lessons/roy-g-biv:benefit` | I can paint a rainbow / in the right *order!* | Your turn: Which color comes after yellow? |  | Seen from behind, a child at an easel paints a rainbow with red on the outside and violet on the inside. |
| 50 | `lessons/soggy-waffles:trick` | *N*ever *E*at / *S*oggy *W*affles | Go around like a clock: North, East, South, West. | N, E, S, W | A compass with four points, the top one red, and an arrow curving clockwise around it. Beside it, a soggy waffle dripping with syrup. |
| 51 | `lessons/soggy-waffles:benefit` | I can read / a treasure *map!* | Your turn: Find the compass on the treasure map. |  | A child kneeling on the grass holds open a treasure map with a dotted path leading past a palm tree to a treasure chest. |
| 52 | `lessons/dessert-seconds:trick` | De*ss*ert has two S's. / *S*econds, please! | A desert is dry and sandy. It has only one. | dessert, desert | On the left, a slice of strawberry shortcake with two strawberries on top. On the right, a sand dune with one cactus under a small sun. |
| 53 | `lessons/dessert-seconds:benefit` | I always know / which one to *eat!* | Your turn: What is your favorite dessert? |  | A child with whipped cream on the nose holds up a spoon over a slice of strawberry shortcake. |
| 54 | `lessons/big-elephants:trick` | *B*ig *E*lephants *C*an *A*lways / *U*nderstand *S*mall *E*lephants | The first letters spell “because.” |  | A big elephant bends down, ear spread wide, to listen to a small elephant that looks up with its trunk raised. A red heart floats between them. |
| 55 | `lessons/big-elephants:benefit` | I can spell a / *tricky* word! | Your turn: Spell it out loud: b-e-c-a-u-s-e. | because | A child at a desk proudly holds up a sheet of paper with a big gold star on it. |
| 56 | `lessons/knuckle-months:trick` | *Knuckles* are / the long months. | Say the months across your knuckles and dips. / A knuckle month has 31 days. A dip month has fewer. | Jan, Feb, Mar, Apr, May, Jun, Jul, Aug, Sep, Oct, Nov, Dec | Two fists side by side with the backs of the hands facing up. Each of the eight knuckles is painted yellow, and each dip between them blue. |
| 57 | `lessons/knuckle-months:benefit` | I can count the days / to my *birthday!* | Your turn: Is your birthday month on a knuckle? |  | A child sits behind a birthday cake with five lit candles, fists raised in excitement, with balloons behind. |
| 58 | `lessons/camel-humps:trick` | *D* has one hump. / *B* has two. | Tip the letters over: Dromedary, Bactrian. | D, B | Two camels side by side. The one on the left has one hump. The one on the right has two humps and shaggier fur. |
| 59 | `lessons/camel-humps:benefit` | I can name the camels / at the *zoo!* | Your turn: How many humps? So is it a D or a B? |  | Seen from behind, a child at a low wooden fence points up at a friendly camel with two humps. |
| 60 | `lessons/stalactites:trick` | Stala*c*tites: *c*eiling. / Stala*g*mites: *g*round. | C hangs from the ceiling. G grows from the ground. | ceiling, ground | A cave cut open to show stone spikes hanging from its ceiling and stone cones rising from its floor. A drop of water falls from one spike. |
| 61 | `lessons/stalactites:benefit` | I can explore a cave / like a *scientist!* | Your turn: Which ones hang from the ceiling? |  | A child in a yellow helmet with a headlamp stands in a cave and looks up in wonder at the stone spikes hanging from the ceiling. |
| 62 | `lessons/planets:trick` | *M*y *V*ery *E*ducated *M*other / *J*ust *S*erved *U*s *N*achos | Mercury, Venus, Earth, Mars, / Jupiter, Saturn, Uranus, Neptune. | M, V, E, M, J, S, U, N | Part of the Sun on the left, then the eight planets in a row in order: Mercury, Venus, Earth, Mars, big striped Jupiter, ringed Saturn, Uranus, and Neptune. |
| 63 | `lessons/planets:benefit` | I can name every planet / in the *sky!* | Your turn: Which planet do we live on? |  | Seen from behind, a child on a grassy hill at night looks through a small telescope at a starry sky with a ringed planet and a crescent moon. |
| 64 | `matter/chart-left` | Now you know / *thirty* tricks! |  | 1 Scrub with soap, 2 Cough in your elbow, 3 Two minutes, twice, 4 Tag in the back, 5 Hold your cuffs, 6 Smell the flower, 7 Stop, look, listen, 8 Eat a rainbow, 9 I cut, you choose, 10 Left hand L, 11 Righty tighty, 12 Bottom button, 13 Thunder roars, 14 Short shadow, 15 Hug a tree | A chart of tricks one to fifteen. Each has a small picture from its page, its number, its name, and an empty star to color in. |
| 65 | `matter/chart-right` | Color a *star* for / each one you can do. |  | 16 Fork on the left, 17 Stop, drop, roll, 18 Loop, swoop, pull, 19 Angry elephants, 20 Friend to the end, 21 Alligator mouth, 22 Clock hands, 23 ROY G. BIV, 24 Soggy waffles, 25 Dessert or desert, 26 Big elephants, 27 Knuckle months, 28 Camel humps, 29 Stalactites, 30 The planets | A chart of tricks sixteen to thirty. Each has a small picture from its page, its number, its name, and an empty star to color in. |
| 66 | `matter/notes` | A little more / for *grown-ups* |  |  |  |

66 pages: 2 chart, 60 lesson, 3 text, 1 title
1489 words inside the book, not counting the cover

## Options thought of and not taken

| Option | Reason |
|---|---|
| Print the four steps of ADR 0021 as headings on the chart | The chart's five rows end 0.1 in above the safety margin. Headings need room it does not have, and the note on page 3 already says the tricks grow harder. |
| Move "Righty tighty" back to number 1 to match the cover | ADR 0021 considered and refused this, and gave a reason that still holds |
| Search again for comparable books | The first review searched on the same day. Nothing about the market has changed since. |
| Move the lesson number off the pictures | The badge sits on artwork on many left-hand pages. It reads as a sticker, and ADR 0019 chose the corner because the top of every page is full. |

## Not verified

- Whether the opening pages are what a store shows as its sample. This is how stores usually work, and it was not checked against KDP's or Lulu's pages.
- Whether a label at 12 or 13 pt can be read on the printed page at arm's length. It was judged from previews at 100 pixels to the inch, not from paper.
- That the order of the first nine lessons puts a child or a buyer off. It is a judgment from reading. No child, parent, or teacher has read the book.
- The count of ten apples on the alligator page, part of which the lesson number now covers. Left for stage 4.
- Whether "2027" alone is enough as a copyright line. That is a legal question and the owner's.
