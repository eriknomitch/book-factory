# Simulated readers: walkthrough methods, how books are tested, and what a language model can stand in for

Checked: 2026-11-28. Method: web searches and page fetches made that day by a research agent, for the [read-aloud skill](../../.claude/skills/read-aloud/SKILL.md). The decision this note supports is [ADR 0033](../adrs/0033-a-simulated-reading-by-a-persona.md). A second note of the same day covers [what children and adults do during a read-aloud](2026-11-28-reading-aloud-to-children.md).

Each fact carries a tag that says how it is known:

- **[read]**: the page or paper was opened that day. Most were opened through a fetch tool that returns extracted text, so check a quotation's exact wording against the original before it is printed anywhere. Four papers were read as PDF text or page images: Spencer 2000, Turner & Turner 2011, Chapman & Milham 2006, and the abstract page of Preston & Colman 2000.
- **[abstract]**: only the abstract or a repository's landing page was read.
- **[summary]**: seen only in a search result or in a secondary summary.

A line marked "inference" is the research agent's reading of the facts beside it, not a fact from a source. Some sources carry 2026 dates. They are given as their pages showed them.

The facts are numbered so that the ADR and the skill can point at them.

## A. Inspection and walkthrough methods

### 1. Cognitive walkthrough

- **1a.** The Wharton et al. (1994) method asks four questions at each step, as reproduced in Spencer's Table 1: "Will the user try to achieve the right effect?"; "Will the user notice that the correct action is available?"; "Will the user associate the correct action with the effect that user is trying to achieve?"; "If the correct action is performed, will the user see that progress is being made toward the solution of the task?" Spencer 2000, CHI. [read]
- **1b.** Its target is learnability for a new user. It involves no users. It is run as a workshop by a cross-functional group with a facilitator and a recorder, and a "No" to any question marks the step as a fail. Flaherty, NN/g, 2022, "Evaluate Interface Learnability with Cognitive Walkthroughs". [read]
- **1c.** Its inputs are defined before the session: who the users are, sample tasks, the correct action sequence for each task, and a description of the interface. Spencer 2000, Table 3, "adapted directly from Wharton, et al". [read]
- **1d.** Spencer's streamlined version asks two questions: "Will the user know what to do at this step?" and "If the user does the right thing, will they know that they did the right thing, and are making progress towards their goal?" It has four ground rules: no designing, no defending a design, no debating cognitive theory, and the usability specialist leads. Spencer 2000, Tables 4 and 5. [read]
- **1e.** Spencer names the cost. The streamlined method "trades granularity for coverage": it identifies a problem but often not its cause. Findings should be worded as potential problems, because a walkthrough "lacks the definitiveness of an empirical usability tests". Spencer 2000. [read]
- **1f.** Spencer's validity check, on the part of the interface covered by both a walkthrough and a user test:
  - The user test found 9 problems and the walkthrough had identified 6 of them.
  - Of 13 problems the walkthrough predicted, 7 related directly to user-test findings, 4 indirectly, and 2 not at all.
  - He concludes the method "will probably result in a few false positives". This is one team and one product.
  Spencer 2000. [read]
- **1g.** What it misses: it does not measure general usability and should be paired with user testing. Flaherty, NN/g, 2022. [read]
- **1h.** The evaluator effect persists "even with the strict procedure of cognitive walkthrough" (wording as returned from the abstract page). Hertzum & Jacobsen 2003. [abstract]
- **1i.** History: Lewis and colleagues introduced the method in 1990 for walk-up-and-use interfaces, and Wharton et al.'s 1994 version became the standard. Flaherty, NN/g, 2022. [read]

### 2. Think-aloud protocol

- **2a.** In a thinking-aloud test, participants "use the system while continuously thinking out loud". Nielsen lists three downsides: the situation is unnatural, people filter what they say because they "want to appear smart", and facilitator prompts can "very easily change user behavior". Nielsen, NN/g, 2012, "Thinking Aloud: The #1 Usability Tool". [read]
- **2b.** Ericsson and Simon distinguish three levels of verbalization: saying inner speech (level 1), putting non-verbal thought into words (level 2), and explaining one's reasoning (level 3). They treat levels 1 and 2 as not changing the thought sequence and warn against level 3 for studying thinking. Ericsson & Simon 1980 and 1993, via secondary sources. [summary]
- **2c.** A meta-analysis of 94 studies (about 3,500 participants) found plain think-aloud had an effect on performance near zero. Asking people to describe or explain their thoughts changed performance, and verbal reporting generally lengthened task time. Fox, Ericsson & Best 2011, Psychological Bulletin 137(2). [summary]
- **2d.** Concurrent and retrospective think-aloud revealed comparable sets of problems in one study, but by different routes: retrospective through what people said, concurrent through what the evaluator observed. Thinking aloud while working hurt task performance. van den Haak, de Jong & Schellens 2003, Behaviour & Information Technology 22(5). [summary]
- **2e.** Consequence for a simulation (inference, not a sourced fact): the "inner thoughts" an agent writes are not a verbal report of any kind. They are a prediction, written in the explanatory style of level 3, which is the level the method's authors trust least.

### 3. Heuristic evaluation

- **3a.** Across six projects, "single evaluators found only 35 percent of the usability problems in the interfaces". The advice is three to five evaluators, and at least three. Nielsen, NN/g, 1994, "The Theory Behind Heuristic Evaluations". [read]
- **3b.** "Heuristic evaluation is performed by having each individual evaluator inspect the interface alone." Findings are aggregated only afterwards. An observer adds overhead but reduces the evaluators' workload. Nielsen, NN/g, 1994 (same page). [read]
- **3c.** Current NN/g guidance: "three to five people should independently evaluate" the same interface, should not see each other's evaluations until their own is complete, and should take about 1–2 hours each. "Heuristic evaluations cannot replace user research." Moran & Gordon, NN/g, 2023, "How to Conduct a Heuristic Evaluation". [read]
- **3d.** Merging: the observer synthesizes one list of all problems from the evaluators' comments, and that full list goes back to each evaluator for independent severity rating. Nielsen, NN/g, 1994, "Severity Ratings for Usability Problems". [read]
- **3e.** The method identifies problems. It does not give a systematic way to produce fixes. Nielsen, NN/g, 1994, theory page. [read]

### 4. Severity ratings and the evaluator effect

- **4a.** Nielsen's scale:
  - 0: "I don't agree that this is a usability problem at all"
  - 1: cosmetic problem only
  - 2: minor usability problem
  - 3: major usability problem
  - 4: "Usability catastrophe: imperative to fix this before product can be released"
  Nielsen, NN/g, 1994, severity page. [read]
- **4b.** Severity combines three factors: frequency, impact (how hard it is to overcome), and persistence (met once or repeatedly). Market impact is assessed separately. Nielsen 1994, severity page. [read]
- **4c.** Ratings from a single evaluator are "too unreliable to be trusted". The mean of three evaluators' ratings is satisfactory for many practical purposes. Ratings are collected after the sessions, independently, on the merged list. Nielsen 1994, severity page. [read]
- **4d.** Other scales, as described by Sauro:
  - Rubin: 4 levels, from irritant to unusable.
  - Dumas & Redish: 4 levels, from "prevents task completion" to "subtle issue or enhancement", with global problems ranked above local ones.
  - Wilson: 5 levels, tied to bug tracking.
  - Molich & Jeffries: 3 levels.
  - Sauro's own: 3 levels (minor, moderate, critical) plus a separate "insight / suggestion / positive" category.
  He says three levels are "probably sufficient", that frequency should be reported separately from severity, and that the severity rater should ideally not know the frequency. Sauro, MeasuringU, 2013, "Rating the Severity of Usability Problems". [read]
- **4e.** Evaluator effect: across eleven studies of cognitive walkthrough, heuristic evaluation, and think-aloud, average agreement between any two evaluators "ranges from 5% to 65%". Using several evaluators is "the simplest way of coping with the evaluator effect, which cannot be completely eliminated". Hertzum & Jacobsen 2003, Int. J. Human-Computer Interaction 15(1). [abstract]
- **4f.** A later review of 33 data points found median any-two agreement of 27% (range 4%–75%). It rose to a median of 59% when evaluators watched the same participants. In the CUE-1 study, four teams reported 162 problems and only one was found by all four. Unclear rules for deciding when two reports are "the same problem" are themselves a source of disagreement. Sauro, MeasuringU, 2018, "How Large Is the Evaluator Effect in Usability Testing?". [read]
- **4g.** Evaluators also disagree on severity even with clear level definitions. The suggested practice is several independent ratings, measured for agreement, then averaged. Sauro 2013. [read]

### 5. Pluralistic walkthrough, personas, and the stereotype criticism

- **5a.** In a pluralistic walkthrough (Bias 1994), users, developers, and usability specialists step through a scenario together. Each writes down the action they would take at each screen before any discussion, and users' answers lead. Glossary and course summaries of Bias's chapter. [summary]
- **5b.** A persona is "a fictional, yet realistic, description of a typical or target user of the product". Personas "must be based on user research to accurately represent a product's users". Details that do not affect the design should be left out because they "can overwhelm the relevant ones". Dykes, NN/g, 2025, "Personas Make Users Memorable". [read]
- **5c.** "In Cooper's method, personas are always closely based on ethnographic user research." A survey the authors cite separates personas rooted in data from those built on designers' "experience and intuition". Turner & Turner 2011, Design Studies 32(1). [read]
- **5d.** Pruitt and Adlin give three reasons personas succeed: they counter self-centredness, they help manage users' variety, and they stand in when users are unavailable. They define personas as built from "well-understood, highly specified data about real people". The first claim is from Turner & Turner 2011 [read]. The definition is from a secondary quotation [summary].
- **5e.** Criticism (stereotyping): "The psychological availability and 'cognitive economy' of stereotypes make stereotyping almost inevitable." The same paper notes that user stereotypes may be broadly accurate, which is why it frames the matter as tensions and not a solved problem. Turner & Turner 2011. [read]
- **5f.** Criticism (validity): "Personas cannot be adequately verified or falsified and therefore have no demonstrable validity." Each added attribute shrinks the population a persona stands for. In their worked example, one published persona with 21 attributes would, under simple assumptions, describe about 134 people in the United States. Chapman & Milham 2006, Proc. HFES 50th Annual Meeting. [read]

### 6. Journey maps, emotion curves, and the peak-end rule

- **6a.** A journey map is "a visualization of the process that a person goes through in order to accomplish a goal". It holds an actor, a scenario with expectations, phases, and what the person does, thinks, and feels at each phase, plus opportunities. Emotions are "plotted as a single line across the journey phases". Wang & Gibbons, NN/g, "Journey Mapping 101" (page dated 13 Nov 2026 as shown). [read]
- **6b.** The content should be "grounded in research data". Anticipated scenarios "can be based on assumptions, but these need to be clearly identified". Thoughts should ideally be direct quotes from research. Same page. [read]
- **6c.** Peak-end rule: the most intense moments and the final moments are weighted heavily in how an experience is remembered. In the 1993 cold-water study, most participants chose to repeat the longer trial that ended slightly less cold, despite more total discomfort. Kane, NN/g, 2018, "The Peak–End Rule" [read]; Kahneman, Fredrickson, Schreiber & Redelmeier 1993, Psychological Science 4(6) [summary].
- **6d.** Replication status: a meta-analysis of 174 effect sizes found the peak-end effect on overall evaluations "large (r = 0.581, 95% Confidence Interval = 0.487–0.661)" and robust across boundary conditions. It also found the effect "comparable to the effect of the overall average (mean) score". Duration had essentially no effect. Alaybek et al. 2022, Organizational Behavior and Human Decision Processes 170. [abstract]
- **6e.** Caveat: in a study of vacations, with happiness logged daily and recalled later, the rule "was not an outstandingly good predictor", and several summary measures predicted about as well. Kemp, Burt & Furneaux 2008, Memory & Cognition 36(1). [summary]
- **6f.** Reading 6d and 6e together (inference): peaks and endings matter, but the plain average of the curve predicts memory about as well, so a report should show both.

### 7. First use versus repeated use

- **7a.** A diary study collects "insights about user behaviors, activities, and experiences over time and in context". Such insights "cannot be collected through single-session moderated user-research methods, like usability testing". Flaherty, NN/g, 2024, "Diary Studies". [read]
- **7b.** In a five-week study of six people after buying a phone, early experiences related mostly to hedonic qualities, and prolonged use became tied to how the product became meaningful in the person's life. Karapanos, Zimmerman, Forlizzi & Martens 2009, CHI. [abstract]
- **7c.** For picture books, repeated use is normal: "it is not uncommon for young children to ask for a book (or video) to be repeated". Horst 2013, Frontiers in Psychology 4:149. [read]
- **7d.** Three-year-olds heard either the same three storybooks repeatedly or nine different ones, with equal exposure to the target words. At retention, "only children who had heard the same stories repeated retained the word-object associations". Horst's explanation is that familiar plot and pictures lower the attention the story needs. Horst 2013, reviewing Horst, Parsons & Bryan 2011. [read]
- **7e.** Practitioners name rereading as the test of a picture book: "Read it again! Read it again!" (Mem Fox's site [read]), and a read that holds up "the first time and the hundredth time" (Celia Lee, Simon & Schuster editor, interview snippet [summary]).

## B. How children's books are actually tested

### 8. What publishers, editors, and authors do

- **8a.** On Mem Fox's own advice page:
  - "Read your drafts aloud a lot."
  - "only reading aloud will show us whether the rhythm is perfect"
  - "'almost' is never good enough"
  - "The readers of our words should never stumble or have to re-read."
  memfox.squarespace.com, "Writing Picture Books" (the page carries a site byline). [read]
- **8b.** Same page, on length, repetition, and endings:
  - "The biggest fault of wannabe picture-book writers is to write too much."
  - "Over 500 words means alarm bells should be ringing."
  - "Children love repetition. It helps them remember the words."
  - The last sentence "provides a sense of deep contentment".
  [read]
- **8c.** Same page, on the dummy: make a 32-page mock-up and write the text onto it to test the page turns. "The page-turns are crucial to success", especially the final one. It also advises time away: "A fresh eye will reveal its faults immediately." [read]
- **8d.** Cold read: have someone unfamiliar with the text read it aloud to you. "The passages where readers stumble are the ones you need to revise." Kole, Good Story Company, "Writing Read Aloud Picture Books" (former agent; page undated). [read]
- **8e.** A dummy is a prototype for arranging "text, illustrations, pacing and rhythm". Making one can "reveal opportunities for you to tighten and revise the words and pictures". Cinelli, Highlights Foundation / Boyds Mills, 2019, "How to Craft a Picture Book Dummy". [read]
- **8f.** A bookseller's test is to review young picture books "with the eyes and ears and curiosity of a two-year-old". Warning signs:
  - A sentence split so "you have to turn the page before you're ready".
  - Text broken up so much that the listener does not "have time to look at the pictures".
  A commenter (not the author) adds reading the manuscript to "an unfamiliar audience, preferably of children". Bluemle, Publishers Weekly ShelfTalker, 2018, "A Peril of the Page Turn". [read]
- **8g.** Shulevitz, as quoted on the SCBWI blog from *Writing with Pictures* p. 29: "The more clearly the picture sequence speaks, the more enjoyment the reader will be able to get from it." The book's planning section moves from storyboard to dummy. Wind, SCBWI blog, 2021 [read of the blog, not the book]; storyboard-to-dummy from reviews [summary].
- **8h.** Trade publishers testing with children: no publisher or editor source was found that describes routine testing of picture books with children before publication. What was found is advice to authors to read to children and watch "when they lean in, when they drift". Author how-to sites. [summary] See "Could not verify".
- **8i.** Adjacent practice in children's television:
  - Sesame Street's research team used a "distractor" method: a child watched the programme beside a second screen of slides, and researchers logged when the child looked away. Secondary summary of Palmer's formative research. [summary]
  - In one documented case, children "tended to look at the characters and not the J", and the segment was changed. Fisch, APS Observer, 2001. [read]
- **8j.** Signs practitioners watch for, collected from 8a–8i:
  - The adult reader stumbles or re-reads.
  - A rhythm that is nearly right.
  - A page turn forced mid-thought.
  - No time to look at the picture.
  - Children drifting or looking away.
  - A request to read it again.

### 9. Readability and read-aloud measures

- **9a.** Lexile's AD code means Adult Directed: "Better when read aloud to a student." The other codes are NC, HL, IG, GN, BR, and NP. Lexile Hub, "Lexile Codes for Matching Readers to Books". [read]
- **9b.** An AD picture book can carry a high measure (for example AD580L or a 740L picture book). The measure describes the difficulty of the text for independent reading, not how well it listens. Lexile pages and library guides. [summary]
- **9c.** ATOS (Accelerated Reader) book level reflects "average sentence length, average word length and word difficulty level". "No scientific formula can take into consideration the maturity of the themes addressed." Renaissance Learning, 2016, "What are AR book levels… and what are they not?". [read]
- **9d.** The Flesch-Kincaid grade level was derived in a 1975 U.S. Navy report on readability formulas for Navy enlisted personnel, that is, adults reading technical material silently. Kincaid et al. 1975, via DTIC listing and secondary sources. [summary]
- **9e.** The Dale-Chall formula counts words outside a list of about 3,000 familiar words. Sources disagree on whether the list is words familiar to fourth graders or to 80% of fifth graders. The Fry list is 1,000 high-frequency words. Secondary sources. [summary]
- **9f.** Traditional formulas ignore cohesion, narrative, and discourse structure. In one study, seven of eight formulas were under 49% accurate at predicting difficulty. Secondary summaries. [summary]
- **9g.** Rare words are a normal feature of picture books. A corpus of 100 picture books (68,103 words, mean 680 words per book) had 1.72 times more unique word types than child-directed speech. Montag, Jones & Smith 2015, Psychological Science 26(9). [read] Consequence (inference): a word-list measure will flag as "hard" something that is typical of the genre.
- **9h.** Articulation difficulty: no validated general score was found. Research metrics exist in work on generating tongue-twisters:
  - Phoneme edit distance between adjacent sounds (TwisterLister / TwistList 2.0).
  - A trained classifier (PANCETTA).
  - Human 1–5 ratings of "difficulty of articulation".
  Loakman et al. and Keh et al., arXiv. [summary]

### 10. Rubrics for picture-book or read-aloud quality

- **10a.** The Caldecott Medal criteria:
  - "Excellence of execution in the artistic technique employed"
  - "Excellence of pictorial interpretation of story, theme, or concept"
  - "Appropriateness of style of illustration to the story, theme or concept"
  - "Delineation of plot, theme, characters, setting, mood or information through the pictures"
  - "Excellence of presentation in recognition of a child audience"
  The award is not for didactic intent or popularity. "Children" means up to and including age fourteen. ALSC/ALA Caldecott page. [read]
- **10b.** The Systematic Assessment of Book Reading (SABR) is an observational measure of the adult's behaviour during shared reading. It covers support for print and phonological awareness, vocabulary and oral language, abstract thinking, elaborative responses, and a warm, supportive setting. SABR-2.0 adds child engagement. It rates the reading session, not the book. IES award page [read]; Pentimonti et al. 2012, Early Childhood Research Quarterly 27(3) [summary].
- **10c.** Hoffman, Teale & Yokota (2015) list characteristics of narrative picture books suited to read-aloud discussion, including thematically rich issues and "engaging, complex illustrations" whose meaning is interconnected with the text. They note that book quality has been studied far less than how to read aloud. NAEYC, Young Children. [summary; the page returned 403]

## C. Simulating people with large language models

### 11. What has been shown to work, and how accuracy was measured

- **11a.** Argyle et al. conditioned GPT-3 on thousands of sociodemographic backstories from real U.S. survey participants ("silicon samples") and compared response distributions with the human samples. They call the property "algorithmic fidelity". The claim is about sub-population patterns, not individuals. Argyle et al. 2023, Political Analysis 31(3). [abstract]
- **11b.** Horton et al. argue LLMs "are implicit computational models of humans—a Homo silicus". Re-run classic economics experiments "show qualitatively similar results to the original". This is a working paper, and the authors disclose financial interests in a related company. Horton, Filippas & Manning 2023 (rev. 2026), NBER WP 31122. [abstract]
- **11c.** Aher et al. define a "Turing Experiment" as simulating "a representative sample of participants in human subject research".
  - Replicated with the largest model: Ultimatum Game, garden-path sentences, and Milgram (75 of 100 simulated participants obeyed to the end, against 26 of 40 in Milgram's Experiment 1).
  - Failed: Wisdom of Crowds (see 12j).
  - Results were "highly sensitive to prompt wording" (as summarized), and the models had probably seen descriptions of the experiments.
  Aher, Arriaga & Kalai 2023, ICML. [read]
- **11d.** Park et al., 1,052 real U.S. adults, each with a two-hour interview. The reported numbers changed across versions of the paper:
  - v1 (Nov 2024): agents replicate General Social Survey answers "85% as accurately as participants replicate their own answers two weeks later".
  - v3 (Jun 2026): 83% (interview), 82% (survey), 86% (both) of the test-retest benchmark, against 74% for demographics-only agents.
  - v4 (Nov 2026), raw accuracy: demographic prompts 60.4%, interview 69.4%, survey 69.3%, combined 72.8%, against 79.5% human two-week test-retest.
  Park et al., arXiv:2411.10109. [abstract ×3]
- **11e.** The v4 abstract opens: "AI simulations of people built from demographic prompts often misjudge individuals and distort sample-level patterns."
  - It names eight distortions: biased averages, compressed variance, distorted distributions, over-correlated items, attitudes collapsing onto one dimension, ideological sorting, amplified experimental effects, and hyper-rationality.
  - Rich self-report data closed a median 53.5% of the gap.
  - Models "reduced distortions without erasing them".
  - Prediction of incentivized economic choices did not improve.
  Park et al., v4. [abstract]
- **11f.** Predicting experiment results: across 70 preregistered U.S. survey experiments (469 effects, 119,330 participants), GPT-4-derived predictions "were strongly correlated with actual treatment effects", including for studies not public before the training cutoff. But "predictions systematically overestimated effect sizes". The earlier working paper reported r = 0.85. Ashokkumar, Hewitt, Ghezae & Willer, Nature 656 (2026), per Stanford GSB page [abstract]; r = 0.85 [summary].
- **11g.** LLMs "are better at describing the opinion distribution than simulating" it (as summarized from the abstract): asking a model to state a distribution matched humans better than sampling answers from it. Meister, Guestrin & Hashimoto 2024, arXiv:2411.05403 (NAACL 2025). [abstract]
- **11h.** Aggregation: a "crowd" of twelve different LLMs, aggregated over 31 binary forecasting questions, was statistically indistinguishable from 925 human forecasters. Showing two models the human median improved their accuracy "by between 17% and 28%". Schoenegger, Tuminauskaite, Park & Tetlock 2024, Science Advances / arXiv:2402.19379. [abstract]
- **11i.** Summary of 11a–11h (inference): the supported uses are aggregate patterns such as means, direction of effects, and distributions. They work best when the model is grounded in real data from the people simulated. No source here validates a predicted reaction of one individual at one moment.

### 12. Known failure modes

- **12a.** Reduced variance. "Sampling by ChatGPT is not reliable for statistical inference: there is less variation in responses than in the real surveys." A power calculation from the synthetic data implied about one-tenth of the sample size the real survey required. Bisbee, Clinton, Dorff, Kenkel & Larson 2024, Political Analysis 32(4). [read]
- **12b.** Prompt and version sensitivity. "The distribution of synthetic responses varies with minor changes in prompt wording", and "the same prompt yields significantly different results over a 3-month period". Bisbee et al. 2024. [read]
- **12c.** The "correct answer" effect. In replications of 14 Many Labs 2 studies with GPT-3.5, six could not be analysed because runs answered "with zero or near-zero variation in responses".
  - All 1,030 runs judged pushing the man in the trolley dilemma impermissible, and adding random demographic details did not change it (982 of 982).
  - Reversing the order of answer options flipped political self-identification from 99.6% conservative to 99.3% liberal.
  Park, Schoenegger & Zhu 2024, Behavior Research Methods 56. [read]
- **12d.** Mode collapse in a practitioner test. "Our synthetic respondents collapsed onto a dozen labels; the humans spread across more than 50." Both datasets gave the same headline conclusion. Banawa, NN/g, 2026, "Synthetic Users vs. Human Respondents". [read]
- **12e.** Sycophancy. Asked for feedback on the same text, assistants gave more positive feedback when the user said they liked or wrote it, and more negative when the user disliked it. "Though the quality of a passage depends only on its content, AI assistants consistently tailor their feedback." The study covered five assistants. Sharma et al. 2023, arXiv:2310.13548. [read]
- **12f.** Social desirability. On a Big Five questionnaire, models shifted toward desirable answers once they could tell they were being assessed: "GPT-4's survey responses changing by 1.20 (human) standard deviations". "This bias remains after question order randomization and paraphrasing." Reverse-coding roughly halved it but did not remove it. Salecha et al. 2024, arXiv:2405.06058 (reported as accepted at PNAS Nexus). [read]
- **12g.** Acquiescence. In the forecasting study, mean model predictions were "significantly above 50%" although outcomes were about evenly split. Schoenegger et al. 2024. [abstract]
- **12h.** Caricature. There is "growing concern that these LLM simulations are flattened caricatures of the personas that they aim to simulate". GPT-4 simulations of political and marginalized groups, and on general, uncontroversial topics, were "highly susceptible to caricature". Cheng, Piccardi & Yang 2023, EMNLP ("CoMPosT"). [abstract]
- **12i.** Misportrayal and flattening. An LLM given an identity "will more likely represent what out-group members think of that group" than what members think of themselves, and it erases variation within the group. Tested with 4 LLMs and 3,200 human participants across 16 identities. Inference-time fixes "do reduce, but do not remove, these harms". Wang, Morgenstern & Dickerson, arXiv:2402.01908 (listed as accepted at Nature Machine Intelligence). [read, partial]
- **12j.** Hyper-accuracy. In the Wisdom of Crowds test, "the majority of simulated participants gave perfectly correct estimates to obscure quantities". The authors' own example is a model-written story in which a five-year-old computes travel times to the moon. Aher et al. 2023. [read]
- **12k.** Persona prompts explain little. "Persona variables account for <10% variance in annotations in existing subjective NLP datasets." Adding them by prompt gives "modest but statistically significant improvements". Hu & Collier 2024, ACL. [abstract]
- **12l.** Children, false-belief tasks. GPT-3.5 and GPT-4 were prompted to play children aged 1–6 (1,296 trials). Correctness and language complexity rose with simulated age. But GPT-4 showed "hyper-accuracy under certain conditions", answering correctly even as a one-year-old. With chain-of-thought prompts the personas were "rather experts simulating children than children". "Even slight changes in the prompt can lead to significant variations in outcomes." The comparison is with developmental curves from the literature; no real children were tested. Milička et al. 2024, PLoS One 19(3). [read]
- **12m.** Children, language. Models playing a child in dialogue with a caregiver reproduced developmental trends in word- and utterance-level measures from the CHILDES corpus. But they "struggle to reproduce the child and caregiver's discursive patterns", "exaggerate alignment, and fail to reach the level of diversity shown by humans". Multi-turn simulation diverged further. The study covered ages 2–5, two models, and 40 conversations, and measured linguistic form, not meaning. Liu & Fourtassi 2024/2025, arXiv:2412.09318. [read]
- **12n.** Children, other work:
  - A safety benchmark builds child-persona agents and states that it validates them against CHILDES language data. Murali et al. 2025/2026, arXiv:2510.05484. [abstract]
  - A benchmark of synthesized profiles of children aged 3–6 exists (ChildEval, arXiv:2605.27805). [summary]
  - Instruction-tuned GPT models often outperform real children aged 7–10 on theory-of-mind tests (van Duijn et al. 2023). [summary]
- **12o.** Gap: no study was found that compares LLM-predicted reactions of preschool children to a picture book (attention, laughter, questions, requests to reread) with observed reactions of real children. See "Could not verify".

### 13. Practitioner evaluations of synthetic users

- **13a.** NN/g tested a synthetic-user product and ChatGPT against three studies with real participants. Findings:
  - "Since AI loves to please, every idea is often seen as a good one."
  - Synthetic learners said "Yes, I completed all the courses I mentioned", while real learners often did not finish.
  - "Synthetic users seem to care about everything."
  - "AI can't actually use a product like a human does."
  Rosala & Moran, NN/g, 2024, "Synthetic Users: If, When, and How to Use AI-Generated 'Research'". [read]
- **13b.** NN/g's position: synthetic users are useful for desk research, entering a new domain, piloting an interview guide, and generating hypotheses. "Real user research is essential." Synthetic findings should never be presented as real-user findings. The article gives no percentage of real problems found. Same article. [read]
- **13c.** The 2026 follow-up: "Treat synthetic findings as a starting point rather than as evidence of what users think, say, or do." Banawa, NN/g, 2026. [read]
- **13d.** Baymard gave GPT-4 screenshots of 12 e-commerce pages and compared its 178 suggestions with 257 issues found by six human auditors on the live sites.
  - 80.1% of suggestions were false positives.
  - It found 14.1% of the issues on the live page and 25.5% of those visible in the screenshot.
  - 8.9% of the false positives were judged likely harmful.
  Caveats: a 2023 model, and Baymard sells audits. Holst, Baymard Institute, 2023. [read]
- **13e.** An academic system that runs LLM agents as usability-test participants positions them for refining a study design "before they conduct the real human subject study", not as a replacement. The five UX researchers who reviewed it also voiced concerns. Lu et al. 2025, arXiv:2502.12561 (UXAgent). [abstract]
- **13f.** GPT-4 heuristic evaluation of interface mockups was rated by three design experts over 51 interfaces. Feedback was "sometimes inaccurate", and its usefulness fell over iterations. Duan et al., CHI 2024, arXiv:2403.13139. [summary]
- **13g.** Simulated users in agent testing are reported as "excessively cooperative, stylistically uniform", and lacking realistic frustration, which inflates success rates. "Mind the Sim2Real Gap", arXiv:2603.11245. [summary]

### 14. Mitigations: what has evidence and what is only a recommendation

- **14a.** Ground the persona in real data about real people: **evidence.** Interview- or survey-grounded agents beat demographic-only agents in every version of Park et al. (11d) and closed about half of the distortion gap (11e). Argyle's method (11a) and persona practice (5b, 5c) rest on the same idea. Limit: the distortions were reduced, not erased.
- **14b.** Ask for a distribution instead of one sampled reaction: **evidence.** See 11g.
- **14c.** Several samples, aggregated: **evidence, with a limit.**
  - Aggregating twelve different models matched a human crowd (11h).
  - Consistency across several responses calibrates better than a stated confidence (14g).
  - One evaluation paper reports "low 'inter-sample' agreement" for LLM raters (15d), which argues for more than one pass.
  - Limit: repeated samples from one model are not independent evaluators (12a, 12c, 12d). The human rule of three to five evaluators (3a) assumes independence.
- **14d.** Separate the role-player from the judge: **indirect evidence.** LLM evaluators score their own outputs higher, and the bias grows with their ability to recognize their own text (Panickssery, Bowman & Feng 2024 [abstract]). A judge shown a proposed answer was "misled by the provided answers" in 14 of 20 math gradings (15a). No study tested the separation itself in a persona walkthrough.
- **14e.** Blind evaluation, with no cues about who made the work or what answer is hoped for: **indirect evidence.** Feedback shifted with "I really like" or "I wrote this" (12e). Sauro recommends that severity raters not know frequency (4d). The specific blinding design is a recommendation.
- **14f.** Calibrate against a small human sample: **evidence in survey research, recommendation here.**
  - The "mixed subjects design" treats LLM predictions as possibly informative and human data as the gold standard, combined by prediction-powered inference (Broska, Howes & van Loon 2025, Sociological Methods & Research 54(3)). [summary]
  - Models improved when shown the human median (11h).
  - NN/g says to treat output as hypotheses to test with people (13b).
- **14g.** Verbalized confidence: **evidence that it is unreliable alone.** "LLMs, when verbalizing their confidence, tend to be overconfident." Stated confidences cluster at 80–100%. Consistency across several responses and hybrid methods do better, and no method wins everywhere. Xiong et al. 2024, ICLR [abstract]; the 80–100% detail [summary].
- **14h.** Predict before the outcome is revealed: **recommendation only.** No study of this as a mitigation was found. The nearest evidence is that accuracy held on experiments unpublished at the training cutoff (11f) and that judges anchor on what they are shown (14d).
- **14i.** State base rates before the specific prediction: **recommendation only.** Not checked against any source in this session.
- **14j.** Names in place of identity labels, and higher temperature: **evidence of partial effect.** Both reduced but did not remove misportrayal and flattening. At temperature 1.4 the output became incoherent before reaching human diversity (12i).
- **14k.** Reverse-coded or reordered questions: **evidence of partial effect.** Reverse-coding halved social-desirability bias, and randomizing order had minimal effect (12f). Reversing option order exposed a pure order effect in 12c.
- **14l.** Fix and record the prompt and model version: **follows from evidence.** See 12b and 12l.

### 15. LLM-as-judge rubric scoring

- **15a.** Zheng et al. 2023 (NeurIPS Datasets and Benchmarks, arXiv:2306.05685) [read]:
  - Position bias: when two answers were swapped, GPT-4 gave consistent verdicts in 65.0% of cases, GPT-3.5 in 46.2%, and Claude-v1 in 23.8%.
  - Verbosity bias: an answer padded with a repetitive list fooled GPT-3.5 and Claude-v1 in 91.3% of cases and GPT-4 in 8.7%.
  - Limited reasoning: the default prompt failed on 14 of 20 math gradings.
  - Agreement: GPT-4 agreed with human experts 85% of the time on non-tied votes, against 81% between humans.
- **15b.** Mitigations in the same paper:
  - Swap positions and count a win only if it holds both ways.
  - Few-shot examples raised GPT-4 consistency from 65.0% to 77.5%.
  - Reference-guided judging cut the math failure rate from 70% to 15%.
  - Chain-of-thought helped only partly.
  Zheng et al. 2023. [read]
- **15c.** G-Eval uses "chain-of-thoughts (CoT) and a form-filling paradigm" and reached a Spearman correlation of 0.514 with humans on summarization. The authors flag a "bias towards the LLM-generated texts". Liu et al. 2023, arXiv:2303.16634. [abstract]
- **15d.** Reasons with the score: "asking the LLM to explain its own ratings consistently improves the correlation" with human ratings. Output of a number alone is suboptimal, and G-Eval's automatic chain-of-thought does not always help. Chiang & Lee 2023, EMNLP Findings. [abstract]
- **15e.** Distribution and anchoring: LLM evaluators "show skewed and biased distributions of ratings", "experience anchoring effects for multi-attribute judgments", prefer low-perplexity (familiar) text, and have "low 'inter-sample' agreement". Stureborg, Alikaniotis & Suhara 2024, arXiv:2405.01724. [abstract]
- **15f.** Leniency: across 13 judge models, only the best reached "reasonable alignment with humans". Judges showed "a tendency toward leniency" and sensitivity to prompt length and complexity, and scores could differ "up to 5 points from human-assigned scores". Thakur et al. 2024/2025, arXiv:2406.12624. [abstract] Contested: one study found leniency only with a generic scale and none with a more objective design, and another found the LLM judge stricter than humans. [summary]
- **15g.** Scale granularity: guidance favours coarse scales (binary, three-point, or anchored 1–5) and warns against 1–10. The evidence is thin and mixed:
  - One benchmark reports about 20 points higher human–LLM agreement moving from ternary to binary.
  - Another found a three-level scale carried real signal.
  - A third found 3- and 5-point scales gave the same ranking.
  Practitioner reports and arXiv papers. [summary]
- **15h.** Recommended practice, with support:
  - Per-criterion scoring: follows from the anchoring finding in 15e. The paper's own "recipes" were not read.
  - Reasons before or with the score: 15d.
  - Worked examples at scale points: 15b, few-shot.
  - A reference to judge against: 15b.
  - More than one judging pass: 15e.

## D. Anchored rating scales

### 16. Behaviourally anchored rating scales and number of scale points

- **16a.** BARS attach to each scale point a written example of observable behaviour at that level. They originate in Smith & Kendall 1963, "Retranslation of expectations: An approach to the construction of unambiguous anchors for rating scales", J. Applied Psychology 47. [summary]
- **16b.** Evidence that anchors improve human ratings is weaker than commonly assumed. A review concluded that "BARS is no better or worse than other methods when assessed on a quantitative basis", but has "greater potential when assessed on the utilization and qualitative criteria". Jacobs, Kafry & Zedeck 1980, "Expectations of behaviorally anchored rating scales". [abstract]
- **16c.** Other secondary sources say rating format has little effect on reliability or validity, and that one comparison found only "some evidence" of reduced leniency. [summary] For LLM judges, the nearest evidence for anchors is the few-shot result in 15b.
- **16d.** Number of points, human raters: 149 respondents used scales of 2 to 11 points and a 101-point scale. "The two-point, three-point, and four-point scales performed relatively poorly", and indices rose "up to about 7". Test-retest reliability tended to fall above 10 points. Respondents preferred 10 points, then 7 and 9. Preston & Colman 2000, Acta Psychologica 104. [read]
- **16e.** In usability practice, severity scales have three to five levels (4a, 4d), and the walkthrough itself is pass/fail per question (1b).
- **16f.** Reading 16d against 15g (inference): for human raters, very coarse scales lose information. For LLM judges, coarse scales are recommended for consistency, on thin evidence. A 4- or 5-point anchored scale with a "not a problem" zero sits within both.

## Not verified

**Books and chapters not opened. The claims rest on secondary quotation.**

- Wharton, Rieman, Lewis & Polson 1994. The four questions are from Spencer's Table 1 and NN/g.
- Nielsen & Molich 1990. The 35% figure is from Nielsen's 1994 page.
- Bias 1994.
- Ericsson & Simon 1993.
- Cooper 1999.
- Pruitt & Adlin 2006.
- Dumas & Redish.
- Shulevitz 1985.
- Ann Whitford Paul, *Writing Picture Books*. No passage from it was confirmed, including any advice to have someone else read the text.

**Specific figures or details not confirmed**

- That five heuristic evaluators find about 75% of problems. The page shows a curve but the figure was not confirmed in text.
- The share of user-test problems a cognitive walkthrough finds in Lewis et al. 1990 or Jeffries et al. 1991. The paper link returned 404.
- Kingstrom & Bass 1981 on BARS versus other formats. Only the citation was found.
- The Dolch 220-word list. No source was returned.
- The Dale-Chall list's reference grade. Sources conflict.
- Park et al. 2022 ("Social Simulacra") and 2023 ("Generative Agents: Interactive Simulacra"). Not checked in this session.
- The journal volume and year for Wang, Morgenstern & Dickerson, and the final journal title of Salecha et al.
- The "recipes" in Stureborg et al. 2024, and any direct test of per-criterion separate calls.

**Gaps where nothing was found**

- Whether trade picture-book publishers test with children before publication. Only advice to authors, and the television analogue, were found.
- Any SCBWI page that prescribes a cold read. The cold-read advice found is from a former agent's site.
- Any agent or editor statement that "my children loved it" is discounted in submissions.
- Any validated rubric for the read-aloud quality of a picture-book text. Caldecott judges illustration, SABR rates the adult's reading, and Hoffman et al. was seen only in summary.
- Any study comparing LLM-predicted reactions of preschoolers to a picture book with observed reactions.
- Any published percentage of real usability problems found by synthetic users in NN/g's tests.
- Any controlled test of "predict before reveal", "base rates first", or "separate role-player from judge" as mitigations for persona simulation.
- How a first-read evaluation of a picture book differs from an evaluation after many readings.

**Pages that could not be opened**

- hbook.com and naeyc.org returned 403.
- darcypattison.com returned 503.
- usabilitybok.org did not resolve from this session.

## Sources

**A. Usability methods**

- Spencer, R. (2000). The streamlined cognitive walkthrough method. CHI 2000, 353–359. https://fluidproject.atlassian.net/wiki/download/attachments/11606775/p353-spencer.pdf?api=v2
- Flaherty, K. (2022). Evaluate Interface Learnability with Cognitive Walkthroughs. NN/g. https://www.nngroup.com/articles/cognitive-walkthroughs/
- Nielsen, J. (2012). Thinking Aloud: The #1 Usability Tool. NN/g. https://www.nngroup.com/articles/thinking-aloud-the-1-usability-tool/
- Ericsson, K. A., & Simon, H. A. (1980). Verbal reports as data. Psychological Review. https://www3.nd.edu/~ghaeffel/Ericsson&Simon(1980).pdf
- Fox, M. C., Ericsson, K. A., & Best, R. (2011). Psychological Bulletin 137(2), 316–344. doi:10.1037/a0021663. Seen via https://ifp.nyu.edu/?p=68982
- van den Haak, M., de Jong, M., & Schellens, P. J. (2003). Behaviour & Information Technology 22(5), 339–351. https://research.vu.nl/en/publications/retrospective-vs-concurrent-think-aloud-protocols-testing-the-usa-2/
- Nielsen, J. (1994). The Theory Behind Heuristic Evaluations. NN/g. https://www.nngroup.com/articles/how-to-conduct-a-heuristic-evaluation/theory-heuristic-evaluations/
- Moran, K., & Gordon, K. (2023). How to Conduct a Heuristic Evaluation. NN/g. https://www.nngroup.com/articles/how-to-conduct-a-heuristic-evaluation/
- Nielsen, J. (1994). Severity Ratings for Usability Problems. NN/g. https://www.nngroup.com/articles/how-to-rate-the-severity-of-usability-problems/
- Sauro, J. (2013). Rating the Severity of Usability Problems. MeasuringU. https://measuringu.com/rating-severity/
- Sauro, J. (2018). How Large Is the Evaluator Effect in Usability Testing? MeasuringU. https://measuringu.com/evaluator-effect/
- Hertzum, M., & Jacobsen, N. E. (2003). The evaluator effect. IJHCI 15(1), 183–204. https://forskning.ruc.dk/da/publications/the-evaluator-effect-a-chilling-fact-about-usability-evaluation-m/
- Bias, R. (1994). Pluralistic usability walkthrough. Seen via https://en.wikipedia.org/wiki/Pluralistic_walkthrough and https://facsrv.cdm.depaul.edu/~cmiller/hci460/materials/pw.html
- Dykes, T. (2025). Personas Make Users Memorable. NN/g. https://www.nngroup.com/articles/persona/
- Turner, P., & Turner, S. (2011). Is stereotyping inevitable when designing with personas? Design Studies 32(1), 30–44. doi:10.1016/j.destud.2010.06.002. Copy read: https://cosc-480-ucd-f16.github.io/COSC-480-UCD/files/Turners2011-StereotypesWithPersonas.pdf
- Chapman, C. N., & Milham, R. P. (2006). The personas' new clothes. Proc. HFES 50th Annual Meeting, 634–636. https://quantuxbook.com/papers/Chapman-Milham-Personas-HFES2006-0139-0330.pdf
- Wang, H.-H., & Gibbons, S. Journey Mapping 101. NN/g. https://www.nngroup.com/articles/journey-mapping-101/
- Kane, L. (2018). The Peak–End Rule. NN/g. https://www.nngroup.com/articles/peak-end-rule/
- Kahneman, D., Fredrickson, B., Schreiber, C., & Redelmeier, D. (1993). When more pain is preferred to less. Psychological Science 4(6), 401–405. https://ius.uzh.ch/dam/jcr:5ae9adc9-61ec-4174-b37c-4b752f36c23b/Kahnemann%20et%20al.%20-%20When%20More%20Pain%20is%20Preferred%20to%20Less%20(1993).pdf
- Alaybek, B., et al. (2022). All's well that ends (and peaks) well? OBHDP 170, 104149. https://ideas.repec.org/a/eee/jobhdp/v170y2022ics0749597822000334.html
- Kemp, S., Burt, C., & Furneaux, L. (2008). Memory & Cognition 36(1), 132–138. Seen via https://en.wikipedia.org/wiki/Peak%E2%80%93end_rule
- Flaherty, K. (2024). Diary Studies. NN/g. https://www.nngroup.com/articles/diary-studies/
- Karapanos, E., Zimmerman, J., Forlizzi, J., & Martens, J.-B. (2009). User experience over time. CHI 2009, 729–738. https://research.tue.nl/en/publications/user-experience-over-time-an-initial-framework/
- Horst, J. S. (2013). Context and repetition in word learning. Frontiers in Psychology 4:149. https://www.frontiersin.org/articles/10.3389/fpsyg.2013.00149/full

**B. Children's books**

- Mem Fox site. Writing Picture Books. https://memfox.squarespace.com/advice/writing-picture-books
- Kole, M. Writing Read Aloud Picture Books. Good Story Company. https://goodstorycompany.com/read-aloud-books
- Cinelli, L. (2019). How to Craft a Picture Book Dummy. Highlights Foundation / Boyds Mills. https://boydsmills.org/?p=12445
- Bluemle, E. (2018). A Peril of the Page Turn. Publishers Weekly ShelfTalker. https://blogs.publishersweekly.com/blogs/shelftalker/?p=26422
- Wind, L. (2021). Wisdom from Uri Shulevitz. SCBWI blog. https://scbwi.blogspot.com/2021/07/wisdom-from-uri-shulevitz.html
- Celia Lee interview (snippet). https://www.onlypicturebooks.com/tag/industry-insider/page/5/
- Fisch, S. M. (2001). Science in Educational Media. APS Observer. https://www.psychologicalscience.org/observer/science-in-educational-media-taking-it-to-the-sesame-street
- Sesame Street research (secondary). https://en.wikipedia.org/wiki/Sesame_Street_research
- Lexile Hub. Lexile Codes for Matching Readers to Books. https://hub.lexile.com/?p=1069
- Renaissance Learning (2016). What are AR book levels… and what are they not? https://uk.renaissance.com/books-and-quizzes/ar-book-levels-not/
- Kincaid, J. P., et al. (1975). Derivation of new readability formulas for Navy enlisted personnel. https://apps.dtic.mil/sti/pdfs/ADA006655.pdf
- Dale–Chall formula (secondary). https://en.wikipedia.org/wiki/Dale%E2%80%93Chall_readability_formula
- Reading Rockets, on readability formulas. https://readingrockets.org/resources/resource-library/can-readability-formulas-be-used-successfully-gauge-difficulty-reading
- Montag, J., Jones, M., & Smith, L. (2015). The words children hear. Psychological Science 26(9). https://pmc.ncbi.nlm.nih.gov/articles/PMC4567506
- Loakman et al. Tongue-twister generation. https://arxiv.org/abs/2403.13901 and https://arxiv.org/pdf/2306.03457
- Keh et al. PANCETTA. https://arxiv.org/pdf/2209.06275
- ALSC/ALA. Randolph Caldecott Medal. https://www.ala.org/alsc/awardsgrants/bookmedia/caldecott
- IES. Development and Validation of the Systematic Assessment of Book Reading. https://ies.ed.gov/use-work/awards/development-and-validation-systematic-assessment-book-reading
- Pentimonti, J., et al. (2012). Early Childhood Research Quarterly 27(3), 512–528. Abstract not opened.
- Hoffman, J., Teale, W., & Yokota, J. (2015). The Book Matters! Young Children. https://www.naeyc.org/node/772

**C. LLM simulation**

- Argyle, L., et al. (2023). Out of One, Many. Political Analysis 31(3). https://arxiv.org/abs/2209.06899
- Horton, J., Filippas, A., & Manning, B. (2023, rev. 2026). NBER WP 31122. https://www.nber.org/papers/w31122
- Aher, G., Arriaga, R., & Kalai, A. (2023). ICML, PMLR 202. https://arxiv.org/html/2208.10264v5
- Park, J. S., et al. Generative Agent Simulations of 1,000 People. https://arxiv.org/abs/2411.10109v1 ; https://arxiv.org/abs/2411.10109v3 ; https://arxiv.org/abs/2411.10109v4
- Ashokkumar, A., Hewitt, L., Ghezae, I., & Willer, R. (2026). Nature 656, 115–122, as listed at https://www.gsb.stanford.edu/faculty-research/publications/large-language-models-can-predict-results-social-science-experiments
- Meister, N., Guestrin, C., & Hashimoto, T. (2024). https://arxiv.org/abs/2411.05403
- Schoenegger, P., et al. (2024). Wisdom of the silicon crowd. https://arxiv.org/abs/2402.19379
- Bisbee, J., et al. (2024). Political Analysis 32(4), 401–416. https://www.cambridge.org/core/product/B92267DC26195C7F36E63EA04A47D2FE
- Park, P., Schoenegger, P., & Zhu, C. (2024). Behavior Research Methods 56. https://pmc.ncbi.nlm.nih.gov/articles/PMC11335848
- Sharma, M., et al. (2023). Towards Understanding Sycophancy in Language Models. https://arxiv.org/html/2310.13548v4
- Salecha, A., et al. (2024). https://arxiv.org/html/2405.06058v2
- Cheng, M., Piccardi, T., & Yang, D. (2023). CoMPosT. EMNLP. https://aclanthology.org/2023.emnlp-main.669
- Wang, A., Morgenstern, J., & Dickerson, J. https://arxiv.org/abs/2402.01908
- Hu, T., & Collier, N. (2024). ACL. https://aclanthology.org/2024.acl-long.554
- Milička, J., et al. (2024). PLoS One 19(3), e0298522. https://pmc.ncbi.nlm.nih.gov/articles/PMC10936766/
- Liu, J., & Fourtassi, A. https://arxiv.org/html/2412.09318
- Murali, A., et al. https://arxiv.org/abs/2510.05484
- ChildEval. https://arxiv.org/abs/2605.27805
- van Duijn, M., et al. (2023). https://arxiv.org/pdf/2310.20320
- Rosala, M., & Moran, K. (2024). Synthetic Users. NN/g. https://www.nngroup.com/articles/synthetic-users/
- Banawa, R. (2026). Synthetic Users vs. Human Respondents. NN/g. https://www.nngroup.com/articles/synthetic-users-vs-human-respondents/
- Holst, C. (2023). Testing ChatGPT-4 for "UX Audits". Baymard. https://baymard.com/blog/gpt-ux-audit
- Lu, Y., et al. (2025). UXAgent. https://arxiv.org/abs/2502.12561
- Duan, P., et al. (2024). CHI. https://arxiv.org/abs/2403.13139
- Mind the Sim2Real Gap. https://arxiv.org/abs/2603.11245v2
- Panickssery, A., Bowman, S., & Feng, S. (2024). https://arxiv.org/abs/2404.13076
- Broska, D., Howes, M., & van Loon, A. (2025). Sociological Methods & Research 54(3). https://ideas.repec.org/a/sae/somere/v54y2025i3p1074-1109.html
- Xiong, M., et al. (2024). ICLR. https://arxiv.org/abs/2306.13063
- Zheng, L., et al. (2023). Judging LLM-as-a-Judge. https://arxiv.org/html/2306.05685v4
- Liu, Y., et al. (2023). G-Eval. https://arxiv.org/abs/2303.16634
- Chiang, C.-H., & Lee, H.-y. (2023). https://arxiv.org/abs/2310.05657
- Stureborg, R., Alikaniotis, D., & Suhara, Y. (2024). https://arxiv.org/abs/2405.01724
- Thakur, A. S., et al. (2024/2025). Judging the Judges. https://arxiv.org/abs/2406.12624
- Scale-granularity sources (snippets only): https://arxiv.org/pdf/2511.07685 ; https://arxiv.org/pdf/2608.26623 ; https://arxiv.org/html/2603.22744v1 ; https://github.com/delip/autorubric/blob/main/llm_judge_rubrics_best_practices_report.md
- Leniency counter-evidence (snippets only): https://docs.iza.org/dp18371.pdf ; https://arxiv.org/pdf/2603.04804

**D. Rating scales**

- Smith, P., & Kendall, L. (1963). J. Applied Psychology 47, 149–155. Citation only.
- Jacobs, R., Kafry, D., & Zedeck, S. (1980). Expectations of behaviorally anchored rating scales. https://pure.psu.edu/en/publications/expectations-of-behaviorally-anchored-rating-scales/
- Kingstrom, P., & Bass, A. (1981). Personnel Psychology 34(2), 263–289. Citation only.
- Preston, C., & Colman, A. (2000). Acta Psychologica 104, 1–15. https://www.rangevoting.org/optinumb.pdf
