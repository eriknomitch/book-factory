# Data for the top-down review

Gathered: 2026-11-22. This file holds what the [review and plan](review.md) rests on: what was run, what was read, what was measured, and what was searched. It records facts and makes no decisions. The request it answers is in [prompt.md](prompt.md).

## The session

| | |
|---|---|
| Commit reviewed | `0e23d5d`, the merge of pull request 5 |
| Master artwork at the start | Pointer files of 132 bytes. The setup script's Git LFS step had not pulled them. `git lfs pull` fetched them, with no error. |
| Build | `python3 -m factory.build helpful-little-tricks`, 54 seconds |
| Checks | 601 passed, 0 warnings, 2 failed: the author name and the copyright line are empty in [book.yaml](../../book.yaml) |
| Pages | 64: 3 of front matter, 60 of lessons, 1 closing page |
| Interior PDF | 124.3 MB for each printer |
| Cover PDF | 4.4 MB for the Lulu hardcover, 3.5 MB for the KDP paperback |
| EPUB | 20.8 MB. EPUBCheck reported no errors and no warnings. |
| Image spend in the ledger | US$11.93 of a US$60.00 budget. US$48.07 of the budget is left. |
| OpenRouter account | `total_credits` 15, `total_usage` 12.842427167. US$2.16 of credit is left. |
| Image requests made for the review | None |

## What was read

- [progress.md](../../progress.md), [the runbook](../../../../docs/producing-a-book.md), [book.yaml](../../book.yaml), [cover.md](../../cover.md), [open-decisions.md](../../open-decisions.md), and the book's [README](../../README.md).
- [ADR 0011](../../../../docs/adrs/0011-thirty-lessons-and-64-pages-for-helpful-little-tricks.md) and the [fact check of the lesson tricks](../../research/2026-11-22-lesson-tricks.md).
- All 33 spread previews in [previews/](../../previews/), in order, from `spread-01.jpg` to `spread-33.jpg`, and the cover preview for the Lulu hardcover.
- The text of every page, from each `lesson.yaml` and each file in [matter/](../../matter/).
- Two of the owner's originals in [images/](../../images/): `cover/cover.jpg` and `left-from-right--benefits.png`. The other three pages and the cover mockup were resized for viewing and not opened.
- The page template, the stylesheet, the printer profiles, and `factory/book.py`.
- Page-count rules and printing costs in the [print requirements](../../../../docs/research/2026-11-21-print-requirements.md) and the note on [covers, costs, and store rules](../../../../docs/research/2026-11-22-covers-costs-and-store-rules.md).

## The lesson pages as read

The order is the one in `pages` in book.yaml on 2026-11-22. A slash marks a line break. Words and letters in italics are set in the accent colour.

"Chosen by" follows the book's README. "Band" is the reviewer's judgement of who a trick is for, not a measured fact. "New #" is the place the plan proposes.

| # | Pages | Folder | Left page: headline | Left page: caption | Right page: headline | Chosen by | Band | New # |
|---|---|---|---|---|---|---|---|---|
| 1 | 4-5 | `righty-tighty` | Righty tighty, / lefty loosey. | Right makes it tight. Left makes it loose. | I can open jars / and close them *tight!* | Owner | To do, 3 to 6 | 1 |
| 2 | 6-7 | `left-hand-l` | My *left* hand / makes an *L*. | Hold up both hands. The L is your left! | It helps me follow / *directions!* | Owner | To do, 3 to 6 | 2 |
| 3 | 8-9 | `loop-swoop-pull` | Loop, swoop, / and *pull*. | First cross the laces and pull. Then make one loop, / swoop the other lace around it, and pull it through. | I can tie my / own *shoes!* | Owner | To do, 3 to 6 | 3 |
| 4 | 10-11 | `hold-your-cuffs` | Hold your *cuffs*, / then slide right in. | Grip each sleeve end as your arm goes in. | No more / *bunched-up* sleeves! | Owner | To do, 3 to 6 | 4 |
| 5 | 12-13 | `tag-in-back` | The tag goes / in the *back*. | If there is a tag, it goes behind you. | I can get dressed / all by *myself!* | Agent | To do, 3 to 6 | 5 |
| 6 | 14-15 | `bottom-button` | Start with the / *bottom* button. | Bottom button, bottom hole. Then climb up! | My buttons all / line up *straight!* | Agent | To do, 3 to 6 | 6 |
| 7 | 16-17 | `elbow-cough` | Cough and sneeze / into your *elbow*, please. | No tissue? Your elbow catches the germs. | My hands stay clean / for my *friends*. | Agent | To do, 3 to 6 | 8 |
| 8 | 18-19 | `scrub-twenty` | Scrub with soap / for *twenty* seconds. | Hum “Happy Birthday” twice, then rinse. | Clean hands are / ready to *eat!* | Agent | To do, 3 to 6 | 9 |
| 9 | 20-21 | `two-by-two` | *Two* minutes, / *two* times a day. | Brush every morning and every night. | My teeth stay / strong and *shiny!* | Agent | To do, 3 to 6 | 7 |
| 10 | 22-23 | `clock-hands` | *Short* hand, hour. / *Long* hand, minutes. | “Hour” is a short word. “Minutes” is a long one. | I can tell when it is / time for a *snack!* | Agent | To know, 6 to 8 | 18 |
| 11 | 24-25 | `knuckle-months` | *Knuckles* are / the long months. | Say the months across your knuckles and dips. / A knuckle month has 31 days. A dip month has fewer. | I can count the days / to my *birthday!* | Owner | To know, 6 to 8 | 19 |
| 12 | 26-27 | `alligator-mouth` | The alligator eats / the *bigger* number. | Its open mouth always points at more. | I can tell which / side has *more!* | Agent | To know, 6 to 8 | 17 |
| 13 | 28-29 | `angry-elephants` | Very *A*ngry *E*lephants / *I*n *O*range *U*nderpants | The first letters are the vowels: A, E, I, O, U. | I can find the vowels / in every *word!* | Owner | To know, 6 to 8 | 15 |
| 14 | 30-31 | `big-elephants` | *B*ig *E*lephants *C*an *A*lways / *U*nderstand *S*mall *E*lephants | The first letters spell “because.” | I can spell a / *tricky* word! | Agent | To know, 6 to 8 | 16 |
| 15 | 32-33 | `friend-to-the-end` | A fri*end* is a friend / to the *end*. | The word “friend” finishes with “end.” | I can write a card / for my *best friend!* | Agent | To know, 6 to 8 | 14 |
| 16 | 34-35 | `dessert-seconds` | De*ss*ert has two S's. / *S*econds, please! | A desert is dry and sandy. It has only one. | I always know / which one to *eat!* | Agent | To know, 6 to 8 | 12 |
| 17 | 36-37 | `fork-left` | *Fork* and *left* / have four letters. | Knife, spoon and right all have five. | I can set the table / for *dinner!* | Agent | To do, 3 to 6 | 10 |
| 18 | 38-39 | `cut-and-choose` | I *cut*. / You *choose*. | One of us cuts it in two. The other picks first. | Now sharing / is always *fair!* | Agent | To do, 3 to 6 | 13 |
| 19 | 40-41 | `smell-the-flower` | Smell the *flower*. / Blow out the *candle*. | Slowly in through the nose, slowly out the mouth. | It helps me feel / *calm* again. | Agent | To do, 3 to 6 | 25 |
| 20 | 42-43 | `stop-look-listen` | Stop. Look. / Listen. *Think*. | Do all four every time you cross the road. | I can cross the road / *safely*. | Agent | To do, 3 to 6 | 20 |
| 21 | 44-45 | `hug-a-tree` | Lost? / *Hug* a tree. | Stay in one spot. People will come and find you. | I stay put, and / grown-ups can *find* me. | Agent | To do, 3 to 6 | 23 |
| 22 | 46-47 | `short-shadow` | Short shadow? / Seek *shade*. | A shadow shorter than you means strong sun. | I stay *cool* / under a tree. | Agent | To do, 3 to 6 | 21 |
| 23 | 48-49 | `thunder-indoors` | When thunder roars, / go *indoors*. | Go inside right away. Stay in until / the thunder has been quiet for half an hour. | I stay *safe* and dry / until the storm is gone. | Agent | To do, 3 to 6 | 22 |
| 24 | 50-51 | `stop-drop-roll` | Stop, drop, / and *roll*. | Clothes on fire? Cover your face and roll. | I know how to / keep myself *safe*. | Agent | To do, 3 to 6 | 24 |
| 25 | 52-53 | `soggy-waffles` | *N*ever *E*at / *S*oggy *W*affles. | Go around like a clock: North, East, South, West. | I can read / a treasure *map!* | Agent | To know, 6 to 8 | 26 |
| 26 | 54-55 | `port-left` | *Port* means *left*. / Four letters each! | On a boat, port is the left side. It has a red light. | I can help / steer the *boat!* | Agent | To know, 6 to 8 | - |
| 27 | 56-57 | `roy-g-biv` | *ROY G. BIV* / paints the rainbow. | Red, orange, yellow, green, blue, indigo, violet. | I can paint a rainbow / in the right *order!* | Owner | To know, 6 to 8 | 27 |
| 28 | 58-59 | `camel-humps` | *D* has one hump. / *B* has two. | Tip the letters over: Dromedary, Bactrian. | I can name the camels / at the *zoo!* | Agent | To know, 6 to 8 | 28 |
| 29 | 60-61 | `stalactites` | Stala*c*tites: *c*eiling. / Stala*g*mites: *g*round. | C hangs from the ceiling. G grows from the ground. | I can explore a cave / like a *scientist!* | Agent | To know, 6 to 8 | 29 |
| 30 | 62-63 | `planets` | *M*y *V*ery *E*ducated *M*other / *J*ust *S*erved *U*s *N*achos | Mercury, Venus, Earth, Mars, / Jupiter, Saturn, Uranus, Neptune. | I can name every planet / in the *sky!* | Owner | To know, 6 to 8 | 30 |

Counts taken from this table:

| | |
|---|---|
| Words on the 60 lesson pages, headlines and captions | 681, which is 22.7 a spread |
| Right-hand headlines that begin "I can" | 17 of 30 |
| Tricks in the band "to do, 3 to 6" | 17 |
| Tricks in the band "to know, 6 to 8" | 13 |
| Left pages with a two-line caption | 4: the shoelaces, the months, the thunder, the planets |
| Spreads with the friend | 3, on 5 pages: the right page of cough into your elbow, and both pages of a friend to the end and of I cut, you choose |
| Spreads with a grown-up | 3: the road, hug a tree, the firefighter |

The front and back matter as read:

| Page | Text |
|---|---|
| 1, title page | Helpful / Little Tricks. 30 Tricks That Stick for Life! The child waves. |
| 2 | This book belongs to, with a line to write on. Small print: "Set in Fredoka." |
| 3 | A note for / grown-ups. "Every trick in this book is a small thing to say or do that makes a tricky thing easy to remember." "Read the left-hand page aloud, then try the trick together. Turn a real lid. Hold up your hands. Count across your knuckles." "The right-hand page shows what the trick is good for. Ask where else it might help." "There is no need to go in order, and no hurry. One trick a day is plenty. The good ones stick for life." |
| 64, closing page | Now you know / thirty tricks! "Which one will you try first?" The title page's picture again. |
| Back cover | Tricky things / made easy. "Which way does a lid turn? Which hand is my left? How many days are there in June?" "Here are thirty little sayings and tricks to read aloud and try out together, each with a picture of what it is good for." Three pictures: the shoelaces, the elephants, the alligator. |

## Where the artwork begins on each page

Measured to learn whether a line of type fits under the right-hand headline without new artwork.

Method: each master was reduced to 540 px square. A pixel counts as painted when any colour channel differs from the paper colour `#fbf4e9` by more than 28 of 255. The picture begins at the first row from the top in which more than 0.6% of the pixels are painted. The row is converted to inches from the top of the trimmed page: a master is 8.75 in high and 0.125 in of it is bleed.

A one-line caption is set at 1.97 in from the top at 21 pt with 1.25 leading, so it ends at about 2.33 in. "Fits" means the picture begins at 2.45 in or lower. "Tight" means between 2.38 and 2.45 in.

| # | Folder | Left picture begins (in) | Lines of caption on the left page | Right picture begins (in) | A one-line caption fits on the right page |
|---|---|---|---|---|---|
| 1 | `righty-tighty` | 2.78 | 1 | 2.63 | Yes |
| 2 | `left-hand-l` | 2.76 | 1 | 3.20 | Yes |
| 3 | `loop-swoop-pull` | 3.28 | 2 | 2.31 | No |
| 4 | `hold-your-cuffs` | 2.61 | 1 | 3.46 | Yes |
| 5 | `tag-in-back` | 3.21 | 1 | 2.34 | No |
| 6 | `bottom-button` | 2.69 | 1 | 2.09 | No |
| 7 | `elbow-cough` | 2.61 | 1 | 2.56 | Yes |
| 8 | `scrub-twenty` | 2.68 | 1 | 2.71 | Yes |
| 9 | `two-by-two` | 3.70 | 1 | 2.58 | Yes |
| 10 | `clock-hands` | 2.50 | 1 | 3.49 | Yes |
| 11 | `knuckle-months` | 3.47 | 2 | 3.10 | Yes |
| 12 | `alligator-mouth` | 4.82 | 1 | 2.68 | Yes |
| 13 | `angry-elephants` | 3.26 | 1 | 3.02 | Yes |
| 14 | `big-elephants` | 3.21 | 1 | 2.78 | Yes |
| 15 | `friend-to-the-end` | 3.38 | 1 | 2.56 | Yes |
| 16 | `dessert-seconds` | 3.93 | 1 | 2.87 | Yes |
| 17 | `fork-left` | 3.52 | 1 | 2.79 | Yes |
| 18 | `cut-and-choose` | 2.56 | 1 | 2.42 | Tight |
| 19 | `smell-the-flower` | 2.99 | 1 | 3.23 | Yes |
| 20 | `stop-look-listen` | 2.39 | 1 | 3.05 | Yes |
| 21 | `hug-a-tree` | 2.91 | 1 | 2.18 | No |
| 22 | `short-shadow` | 2.89 | 1 | 2.21 | No |
| 23 | `thunder-indoors` | 3.60 | 2 | 3.31 | Yes |
| 24 | `stop-drop-roll` | 3.65 | 1 | 2.50 | Yes |
| 25 | `soggy-waffles` | 3.49 | 1 | 2.84 | Yes |
| 26 | `port-left` | 2.78 | 1 | 4.06 | Yes |
| 27 | `roy-g-biv` | 3.31 | 1 | 2.91 | Yes |
| 28 | `camel-humps` | 3.65 | 1 | 3.29 | Yes |
| 29 | `stalactites` | 2.79 | 1 | 1.93 | No |
| 30 | `planets` | 3.99 | 2 | 2.45 | Yes |

Result: 23 fit, 1 is tight, and 6 do not fit. The seven that need room are the right-hand pages of the shoelaces, the tag, the bottom button, I cut you choose, hug a tree, the short shadow, and the stalactites. On hug a tree the tree trunk runs off the left edge of the page, so that picture cannot be made smaller without showing its edge.

## Pictures and the letters their trick depends on

What each left-hand picture shows, as seen in the previews.

| Trick | What the trick depends on | What the picture has |
|---|---|---|
| Loop, swoop, and pull | Three steps in order | Three shoes and two arrows. No step is named. |
| Short hand, hour | Which hand is which | A clock with dots for hours and two hands. Neither hand is named. |
| Knuckles are the long months | The twelve months, in order, on eight knuckles and the dips | Two fists with yellow knuckles and blue dips. No month. |
| The alligator eats the bigger number | Two numbers and a sign | A large pile of apples, an alligator, a small pile. No number and no sign. |
| Big Elephants Can Always Understand Small Elephants | The word "because" | Right page: the child holds a paper with a star on it, not the word. |
| Dessert has two S's | Two words that differ by one letter | A slice of cake and a sand dune with a cactus. Neither word. |
| Fork and left have four letters | The words fork, left, knife, spoon, right | A place setting with the fork lit in yellow. No word. |
| Stop, drop, and roll | Three steps in order | Three figures and arrows. No step is named. |
| Never Eat Soggy Waffles | N, E, S, W at the four points | A compass rose with the top point red, a clockwise arrow, and a waffle. No letter. |
| Port means left | The words port and left | A boat with a red lantern and a green one. No word. |
| ROY G. BIV | Seven initials matched to seven colours | A rainbow and seven paint pots in order. No letter. |
| D has one hump, B has two | The letters D and B lying on their backs | A camel with one hump and a camel with two. No letter. |
| Stalactites and stalagmites | c for ceiling, g for ground | A cave with spikes above and below. No letter. |
| My Very Educated Mother | Eight initials matched to eight planets | The Sun and eight planets in order. No name and no letter. |

Other things seen in the read-through that the review uses:

- The built front cover shows the child with a cookie jar and the lid held up. Nothing else from inside the book is on it.
- The owner's cover, `images/cover/cover.jpg`, is 2048 x 2560 px. It has an orange "Ages 3+" badge, and five small pictures around the child with a name under four of them: "ROY G. Biv.", "Loop Swoop, & Pull", "The Sleeve Trick", "Days of the Month". Planets float beside the child without a name.
- The owner's page `left-from-right--benefits.png` is 1199 x 1312 px. Its colours are stronger than the built pages', and its headline is painted into the picture.
- "Very Angry Elephants In Orange Underpants": the caption on the page reads "The first letters are the vowels: A, E, I, O, U." The first letter of the saying is V.
- "Fork and left have four letters" and "Port means left. Four letters each!" use the same hook, nine spreads apart.
- Spreads 15 to 18 are the vowels, "because", "friend", and "dessert": four spelling tricks in a row.
- Spreads 22 to 26 are the road, hug a tree, the short shadow, the thunder, and stop, drop, and roll: five safety tricks in a row. The calm breathing trick is on spread 21, before them.

## Searches for comparable books

Made on 2026-11-22 with a web search tool. The tool returns a summary and a list of links. The listings were not opened, and no book was read.

| Query | What came back |
|---|---|
| children's picture book "righty tighty lefty loosey" mnemonics sayings for kids book | One book with the saying in its title: "Fred Flintstone's Adventures with Screws: Righty Tighty, Lefty Loosey", Mark Weakland, 2016, in a series on simple machines. The other results were books about left-handedness. No picture book built on sayings. |
| best selling picture books teaching life skills independence ages 4-8 "I can do it myself" tie shoes get dressed | Lists of story books about doing things alone: "All by Myself" (1983), "I Can Do It Myself", "I Can Help!". No sales ranking. Nothing on shoes or dressing built on a saying. |
| kids book of mnemonics memory tricks elementary "Never Eat Soggy Waffles" "My Very Educated Mother" book for children ages | "Never Eat Soggy Waffles", Patricia J. Murphy, Enslow, 2009, 48 pages, in an elementary series. "365 Cool Ways to Remember Stuff", Lauren Holowaty, ages 9 to 12. "Mrs. Riley Bought Five Itchy Aardvarks", Lerner, grades 4 to 6. "Never Eat Slimy Worms: How to Remember Cool Facts", Scholastic. "How to Remember Everything", Jacob Sager Weinstein. |
| what makes a nonfiction picture book for ages 4-8 sell: interactive read-aloud, re-readability, gift book, parents buying criteria | Publisher and reading-advice pages. They praise text with rhythm, interactive elements, and books that stand repeated reading. No sales data and no survey of buyers. |
| "Angry Elephants In Orange Underpants" vowels mnemonic | The exact phrase was not found. An Elephango lesson on vowels uses "An Elephant In Orange Underpants?". |
| "eat a rainbow" fruit and vegetables children official advice colours, limited to six health sites | Nutrition Australia has an "Eat a rainbow" fact sheet with five colour groups. A British Heart Foundation article asks whether eating a rainbow is worthwhile. An East Lancashire Hospitals NHS Trust leaflet suggests a rainbow chart for children. The World Cancer Research Fund advises children to eat the colours of the rainbow across the week. Nothing from nhs.uk, heart.org, Harvard, or MyPlate. |

Links returned and used in the review:

- [Never Eat Soggy Waffles](https://www.enslow.com/node/121393), Enslow
- [365 Cool Ways to Remember Stuff](https://www.barnesandnoble.com/w/365-cool-ways-to-remember-stuff-lauren-holowaty/1142733356), Barnes and Noble
- [Never Eat Slimy Worms: How to Remember Cool Facts](https://clubs.scholastic.com/never-eat-slimy-worms:-how-to-remember-cool-facts/9781338646054-rco-us.html), Scholastic
- ["Mrs. Riley Bought Five Itchy Aardvarks"](https://lernerbooks.com/shop/show/11207), Lerner
- [How to Remember Everything, reviewed](https://geekdad.com/2021/03/review-how-to-remember-everything/), GeekDad
- [Fred Flintstone's Adventures with Screws](https://bookwire.com/book/USA/Fred-Flintstone-Adventures-with-Screws-9781515727880-Mark-Weakland-54339398), Bookwire
- [8 Great Books for Kids That Teach Life Skills](https://bookriot.com/best-childrens-books-about-life-skills/), Book Riot
- [Books About Independence](https://bookroo.com/books/topics/independence), Bookroo
- [What teachers need to know about new nonfiction](https://www.readingrockets.org/article/what-teachers-need-know-about-new-nonfiction), Reading Rockets
- [Nifty Tips for Reading Nonfiction Aloud to Your Child](https://www.readbrightly.com/nifty-tips-reading-nonfiction-aloud-child), Brightly
- [All About Vowels](https://www.elephango.com/index.cfm/pg/k12learning/lcid/11314/All_About_Vowels), Elephango
- [Eat a rainbow](https://nutritionaustralia.org/fact-sheets/eat-a-rainbow/), Nutrition Australia
- [Should you eat a rainbow of fruits and vegetables?](https://www.bhf.org.uk/informationsupport/heart-matters-magazine/nutrition/5-a-day/colourful-foods), British Heart Foundation
- [5 a day, children](https://www.wcrf.org/eat-move-learn/learn-it/5-a-day-children/), World Cancer Research Fund

## Tricks thought of to replace "Port means left"

None of these was researched. Each is listed with the reason it was or was not put in the plan.

| Trick | Reason |
|---|---|
| Eat a rainbow: fruit and vegetables of many colours | Put in the plan. For every child every day, easy to draw without hands, and it sits between the place setting and the dessert. |
| Fitting a bicycle helmet: two fingers above the eyebrows, a V under each ear, one finger under the chin strap | An adult fits the helmet, and the saying is not catchy |
| Thumb on top when cutting with scissors | A hand in scissors is a hard thing for the image model to draw correctly |
| The coat flip: tag at your toes, arms in, over your head | The book already has a jacket trick, and that one is the owner's |
| Counting seconds with "one Mississippi" | The word differs by country |
| Which shoe goes on which foot | The fact check found no reliable trick |
| "Reach or throw, don't go", for someone in trouble in water | For older children, and one more safety page in a long run of them |

## Not verified

- No comparable book was opened. Ages, page counts, and contents are as the listings and the search summaries gave them.
- That no picture book of this kind exists was not shown. Six searches did not find one.
- "Angry Elephants In Orange Underpants", without "Very", was not found in any source either. The case for it is that every first letter is then a vowel.
- "Eat a rainbow" was not read on any official page. The sources above came from a search summary. It must be fact-checked in a dated research note before it is drawn, as the runbook requires.
- The age bands are a judgement. No child and no parent has read the book.
- Whether "Tricks That Stick for Life" is used by another book or product was not searched, because the search would send the book's title to an outside service.
- The art-start measurement finds the first painted row. It does not know whether that row is hair, a tree, or a sparkle. The seven pages it flags were also looked at.
