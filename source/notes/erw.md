@unit FOUNDATIONS OF SCHOLARLY RESEARCH WRITING
@topic Role of scholarly writing
**Scholarly writing** tells other researchers what we did, how we did it and what we found, so that they can check it and build on it.

| Why it matters | Example |
|---|---|
| Shares knowledge | others use our method for their own data |
| Gives proof | the result can be repeated |
| Gives credit | our name stays with the idea |
| Helps the career | M.E. thesis, Ph.D. admission, promotion |

**In industry too**: white papers, design documents, patents.

**Exam tip.** Define it in one line, then four uses with examples.

@topic Features of formal research English
| Feature | Avoid | Write |
|---|---|---|
| Formal words | The results got a lot better | The results improved significantly |
| Exact | many users | 240 users |
| Objective | I feel the method is great | The method reduced the error by 12% |
| No short forms | doesn't, can't | does not, cannot |
| Careful | This proves | This suggests |

**Tense guide.** Known facts: present ("TCP controls congestion"). What we did: past ("We collected 500 samples"). What the paper shows: present ("Table 2 shows").

**Exam tip.** Give the table with your own two examples and the tense rule.

@topic Types of research papers
| Type | What it does | Example |
|---|---|---|
| Empirical | collects and analyses data | speed test of two routing protocols |
| Theoretical | builds a model or proof, no new data | proof that a scheduler never starves |
| Review | compares many papers, finds the gap | survey of intrusion detection from 2018 to 2025 |
| Case study | studies one case deeply | how one hospital moved to the cloud |

**How to choose.** Data in hand: empirical. New idea with mathematics: theoretical. New to the area: start with a review.

**Exam tip.** Compare by purpose, data and result.

@topic Academic integrity and plagiarism tools
**Academic integrity** is honesty in study and research.

**Wrong acts**: *fabrication* (making up data), *falsification* (changing data), *plagiarism* (using words or ideas without credit), *salami slicing* (cutting one study into many papers), sending one paper to two journals together.

**Tools**: Turnitin, iThenticate, DrillBit (used in many Indian universities). They show a **similarity %**, not guilt. Read the report: common phrases and references also match.

**In India** the UGC rules of 2018 allow up to 10% similarity without penalty.

**To stay safe**: note the source while reading, write from memory, then cite.

**Exam tip.** List the wrong acts and explain why similarity is not the same as plagiarism.

@topic Finding and refining a research problem
A topic is wide. A **problem** is one question that can be answered.

```dot
rankdir=TB; a[label="Topic: machine learning in farming"];b[label="Narrow: finding leaf disease from photos"];c[label="Gap: models fail on photos taken in poor light"];d[label="Question: does brightness correction before\nclassification raise the accuracy on field photos?",fillcolor="#d4edda"]; a->b->c->d;
```

**Check with FINER**: Feasible, Interesting, Novel, Ethical, Relevant.

**Exam tip.** Show one topic becoming one question in steps, as above.

@unit STRUCTURING THE RESEARCH PAPER FOR PUBLICATION
@topic Structure of a paper (IMRaD)
Most papers follow **IMRaD**: Introduction, Methods, Results and Discussion.

| Part | Question it answers |
|---|---|
| Title, abstract, keywords | what is this about? |
| Introduction | why did we do it? |
| Literature review | what is known, what is missing? |
| Methods | how did we do it? |
| Results | what did we find? |
| Discussion | what does it mean? |
| Conclusion | so what, and what next? |

**It changes by field**: computer science papers often have "System design" and "Experiments"; theory papers have "Proofs" and no methods.

**Exam tip.** Draw the table with the question for each part.

@topic Title, abstract and keywords
**Title**: 10 to 15 words, with the method, the object and the result or purpose.

*Weak*: A study on cloud. *Good*: Reducing cold-start delay in serverless functions by predictive warming.

**Abstract**: 150 to 250 words, five parts. Example:

1. *Background*: Serverless functions start slowly after a pause.
2. *Gap*: Present methods keep containers warm all the time and waste memory.
3. *Method*: We predict the next call from the last 24 hours.
4. *Result*: The delay fell by 41% with 8% more memory.
5. *Meaning*: Small companies can use it without a new platform.

**Keywords**: 4 to 6 terms a reader would search, some not in the title.

**Exam tip.** Write one five-line abstract of your own project. It always scores.

@topic Writing the introduction
The introduction goes from wide to narrow. **CARS model**, three moves:

| Move | What to do | Useful phrase |
|---|---|---|
| 1. Territory | show the area is important | "In recent years, ... has become important" |
| 2. Niche | show the gap | "However, little attention has been paid to ..." |
| 3. Fill it | say what we do | "This paper proposes ..." |

End with the contributions in points and one line on how the paper is arranged.

**Exam tip.** Name the three moves with a phrase for each.

@topic Synthesizing the literature review
**Summary** tells one paper after another. **Synthesis** groups papers by idea and compares them.

*Summary (weak)*: Ravi (2021) used CNN. Meera (2022) used SVM.

*Synthesis (good)*: Deep models give higher accuracy (Ravi, 2021), but classical models need less data (Meera, 2022). Neither was tested on field photos.

**Matrix to prepare**: rows are papers, columns are method, data, result, limit. The empty or weak column shows the **gap**.

**Exam tip.** Give the weak and the good example side by side.

@topic Research questions, objectives and hypotheses
| | Form | Example |
|---|---|---|
| Question | asks | Does caching reduce the response time of the portal? |
| Objective | "to" + action | To measure the response time with and without caching |
| Hypothesis | a claim to test | H1: Caching reduces the mean response time |
| Null hypothesis | no effect | H0: Caching makes no difference |

**Verbs for objectives**: to measure, compare, design, evaluate. Not: to study, to know, to understand.

**They must match**: each question has its method, its result and its line in the conclusion.

**Exam tip.** Write all four for one topic.

@unit DEVELOPING THE CORE SECTIONS WITH PRECISION
@topic Methodology that can be repeated
Another person must be able to **repeat** the work from this section alone.

**Give**: the design, data and its source, sample size, tools with version, settings, steps in order, measures, statistical test.

*Weak*: We tested the system with some data.

*Good*: We sent 10,000 requests with JMeter 5.6 to a server with 4 cores and 8 GB of memory. Each test was run five times, and the mean is reported.

**Voice**: "The data were collected" or "We collected the data". Both are accepted, so follow the journal.

**Exam tip.** List what to include, then correct one weak sentence.

@topic Presenting data: tables and figures
| Use | When |
|---|---|
| Table | exact values matter |
| Line chart | change over time |
| Bar chart | comparing groups |
| Scatter plot | relation of two quantities |
| Flow chart | steps of a method |

**Rules**: number each one; title above a table, caption below a figure; give units; mention it in the text before it appears; do not repeat all its numbers in the text.

*Text*: "Figure 3 shows that the delay grows slowly up to 80% load and sharply after it."

**Exam tip.** Match five kinds of data with charts, then give four rules.

@topic Discussing results critically
**Results** say what was found. **Discussion** says what it means.

**Order**: main finding, why it happened, compare with other work, limits, use, next work.

*Example*: "Caching cut the response time by 38%. Most requests were for the same 20 pages, which explains the gain. Kumar (2020) found 25% on a site with changing pages. Our test used one server only, so the gain on a cluster may differ."

**Limitations** make a paper more trusted, not less. Say the limit and its effect.

**Exam tip.** Write a five-sentence discussion in this order.

@topic Engaging with the literature: argument
A good argument has a **claim**, **evidence**, a **reason** that links them, and an answer to a **counter-claim**.

| Relation to other work | Phrase |
|---|---|
| Agree | This is consistent with ... |
| Differ | In contrast to ..., we found ... |
| Extend | We extend the work of ... by ... |
| Doubt | One possible explanation is ... |

**Exam tip.** Take one claim and write all four parts.

@topic Hedging and cautious claims
**Hedging** is using careful words when the proof is not complete.

| Too strong | Hedged |
|---|---|
| This proves that | This suggests that |
| The method is the best | The method performed better in our tests |
| Users will like it | Users are likely to accept it |

**Tools**: may, might, could; appear, seem, suggest; probably, generally; in most cases.

**Do not hedge twice**: "may possibly suggest" says nothing. Do not hedge plain facts: "Table 1 shows".

**Exam tip.** Correct three strong sentences.

@unit ENHANCING ACADEMIC STYLE AND LINGUISTIC ACCURACY
@topic Academic vocabulary
| Common | Academic |
|---|---|
| show | demonstrate, indicate |
| use | employ, apply |
| get | obtain |
| big | considerable, substantial |
| about | approximately |
| look into | investigate |

Use the **terms of the field** in the same way all through: do not call it "node" in one place and "machine" in another.

**Simple is still best**: "use" is better than "utilise" when both mean the same.

**Exam tip.** Give ten pairs, and rewrite one paragraph.

@topic Sentence variety and grammar
**Mix** short and long sentences. One idea in a sentence, 15 to 25 words on average.

**Common mistakes of Indian students**

| Wrong | Right |
|---|---|
| The datas were collected | The data were collected |
| Each of the nodes have | Each of the nodes has |
| We have done the test in 2025 | We did the test in 2025 |
| Discuss about the results | Discuss the results |
| The accuracy is more better | The accuracy is better |
| Researches show | Research shows |

**Articles**: *a* at first mention, *the* when known. "We built a model. The model has three layers."

**Exam tip.** Learn these six corrections. They come every time.

@topic Cohesion and coherence
**Cohesion**: sentences are tied by words. **Coherence**: ideas come in a sensible order.

| To | Link word |
|---|---|
| add | moreover, in addition |
| contrast | however, whereas |
| cause | therefore, as a result |
| example | for instance |
| order | first, then, finally |

**Known to new**: begin a sentence with what the reader knows from the last one. "The router keeps a queue. *This queue* grows when ..."

**A paragraph**: topic sentence, support, example, closing link.

**Exam tip.** Define both, then mark the links in a short paragraph.

@topic Editing for clarity
Edit in **three rounds**: 1. structure, 2. paragraphs, 3. sentences and words.

| Wordy | Short |
|---|---|
| due to the fact that | because |
| in order to | to |
| a large number of | many |
| at this point of time | now |
| it is important to note that | (remove) |

**Tricks**: keep it for a day, then read again; read aloud; search for "very", "really", "basically".

**Exam tip.** Give the three rounds and shorten one long sentence.

@topic Proofreading and peer review before sending
**Proofreading** is the last check: spelling, numbers, units, figure numbers, references.

**Ask a friend** to read and answer four things: What is the main claim? Where did you stop understanding? Which claim has no proof? Which part can go?

**Checklist**: same term everywhere, each figure mentioned, each reference in the text is in the list and the other way round, abbreviations explained at first use, page limit.

**Tools**: the spelling checker, Grammarly. They miss wrong facts, so read yourself.

**Exam tip.** Difference between editing and proofreading, then the checklist.

@unit CITATION PRACTICES AND NAVIGATING THE PUBLICATION PROCESS
@topic Citation styles
| Style | In the text | Used in |
|---|---|---|
| IEEE | [3] | engineering, computer science |
| APA | (Kumar, 2024) | education, psychology |
| MLA | (Kumar 45) | languages |
| Vancouver | (3) or superscript 3 | medicine |

*IEEE example*: [1] A. Kumar and S. Devi, "Caching in college portals," *Int. J. Web Eng.*, vol. 12, no. 3, pp. 45-52, 2024.

**Tools**: Zotero, Mendeley, BibTeX. They change the style in one click.

**Exam tip.** Write the same reference in IEEE and APA.

@topic Paraphrasing, summarizing and quoting
| | What | Length |
|---|---|---|
| Quote | exact words in quotation marks | same |
| Paraphrase | same idea in our own words | about the same |
| Summary | only the main points | much shorter |

All three need a **citation**.

*Source*: "Adding hardware does not remove congestion."

*Bad paraphrase*: Adding of hardware will not remove congestion.

*Good*: Congestion remains even when a faster machine is installed [4].

**Method**: read, close it, write, compare, cite.

**Exam tip.** Show one bad and one good paraphrase.

@topic Supplementary sections
| Section | Content |
|---|---|
| Acknowledgements | funding, laboratory, people who helped but are not authors |
| Author contributions | who planned, coded, wrote |
| Conflict of interest | money or links that may affect the work |
| Data availability | where the data and code can be found |
| Appendix | long proofs, questionnaire, extra tables |

An **author** has really taken part in the work and accepts responsibility for it.

**Exam tip.** List five sections with one line each.

@topic Formatting for a journal or conference
1. Choose by **scope**: read three recent papers of the journal.
2. Check that it is genuine: indexed in Scopus or Web of Science, a clear review process. Be careful with **predatory journals** that promise quick acceptance for money.
3. Download the **template** (IEEE two columns, Springer LNCS).
4. Follow the limits: pages, abstract words, reference style, figure quality (300 dpi).
5. Write a short **cover letter**: title, what is new, why this journal, not sent elsewhere.

**Exam tip.** Steps in order, and three signs of a predatory journal.

@topic Peer review and resubmission
```dot
rankdir=LR; a[label="Submit"];b[label="Editor\nchecks scope"];c[label="2 or 3\nreviewers"];d[label="Decision",shape=diamond,fillcolor="#fff3cd"];e[label="Accept",fillcolor="#d4edda"];f[label="Revise"];g[label="Reject",fillcolor="#f8d7da"]; a->b->c->d;d->e;d->f;d->g;f->c[label="reply letter"];b->g[style=dashed];
```

**Kinds**: single blind (reviewer knows the author), double blind (nobody knows), open.

**Reply letter**: thank them, copy each comment, answer each one, and tell the page of the change.

*Example*: "Comment 2: The sample is small. Reply: We added 60 samples. Table 3 on page 6 shows the new result."

If we disagree: be polite and give proof. A rejected paper can be improved and sent to another journal.

**Exam tip.** Draw the flow and write one sample reply.
