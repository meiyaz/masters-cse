@unit RESEARCH PROBLEM AND SCOPE FOR SOLUTION
@topic Research and the meaning and sources of a research problem
**Research** is a careful, planned search for new knowledge or for the answer to a question. It must be **systematic** (step by step), **logical**, based on **facts**, and **repeatable** by others.

**Types of research.**

| Pair | Meaning |
|---|---|
| Basic and applied | to know more; to solve a practical problem |
| Descriptive and analytical | what is there; why it is so |
| Quantitative and qualitative | numbers; words, opinions |
| Conceptual and empirical | ideas; observation and experiment |

**Research problem.** A clear statement of a gap in knowledge, or of a difficulty, that needs study. It is not a topic. *Topic*: "Traffic in networks." *Problem*: "TCP throughput falls sharply on 5G links during handover. Can a new congestion window rule reduce this loss?"

**Parts of a problem.** Someone who has the difficulty, an aim, at least two possible ways, doubt about which is better, and a setting where it occurs.

**Steps of research.**

```dot
rankdir=LR; a[label="Problem"];b[label="Literature\nstudy"];c[label="Hypothesis"];d[label="Design"];e[label="Collect\ndata"];f[label="Analyse"];g[label="Interpret,\nreport",fillcolor="#d4edda"]; a->b->c->d->e->f->g;g->a[style=dashed,label="new question"];
```

**Sources of a research problem.**

1. **Literature**: "future work" and limits written at the end of papers.
2. **Own experience** at work or in the laboratory.
3. **Industry and society**: real difficulties, such as power cuts or water loss.
4. **Discussion** with guides, experts, in conferences.
5. **Theory** that has not been tested in a new field.
6. **New technology**: what can now be done?
7. **Funding agencies**: topics given by DST, SERB (ANRF), AICTE.
8. **Results that disagree** in earlier studies.

**Exam tip.** Define research, turn a topic into a problem with an example, and give six sources.

@topic Criteria and characteristics of a good problem; errors in selection
**Characteristics of a good research problem.**

| Quality | Question to ask |
|---|---|
| Clear | can it be said in one or two sentences? |
| New | has it been answered already? |
| Important | who will gain from the answer? |
| Can be done | time, money, skill, equipment, data? |
| Can be tested | can facts show yes or no? |
| Ethical | does it harm anyone? |
| Interesting | will you stay with it for a year or more? |

A short way to remember: **FINER** = feasible, interesting, novel, ethical, relevant.

**Criteria for choosing.** *Personal*: interest, knowledge, skill. *Outside*: guide, laboratory, data, cost, time, use to society.

**Worked choice.** Give marks from 1 to 5.

| Criterion | A: new processor chip | B: faster search for Tamil text |
|---|---|---|
| New | 5 | 4 |
| Data and equipment | 1 | 5 |
| Time (1 year) | 1 | 4 |
| Use | 4 | 4 |
| Total | 11 | **17** |

B is the better choice, although A is newer.

**Errors in selecting a problem.**

1. **Too wide**: "Security in cloud computing."
2. **Too narrow** or trivial: the answer is known or useful to nobody.
3. Chosen in a hurry, without reading.
4. Chosen because it is in fashion.
5. No data or equipment for it.
6. Cannot be tested: "Which language is the most beautiful?"
7. Already solved.
8. The answer is decided before the study (**bias**).
9. Unclear words: "better", "efficient", with no measure.

**How to narrow a wide topic.**

```dot
rankdir=TB; a[label="Security in cloud"];b[label="Attacks on cloud login"];c[label="Finding stolen-password logins"];d[label="Can typing pattern find a stolen password\nwithin the first 10 seconds?",fillcolor="#d4edda"]; a->b->c->d;
```

**Exam tip.** Give FINER with a question for each, list the errors with examples, and narrow one topic in steps.

@topic Scope and objectives of a research problem
**Objective**: what the study will achieve. **Scope**: how far it goes, and what is left out.

**Kinds of objective.**

- *General*: one main aim.
- *Specific*: 3 to 5 smaller, measurable steps.

**Write them with action verbs**: to measure, to compare, to design, to test, to develop. Not "to study" or "to understand", since nobody can say when that is finished. They should be **SMART**: specific, measurable, achievable, relevant, time-bound.

**Example.** *Title*: "Reducing energy use of soil sensors in small farms".

- *General objective*: to reduce the energy used by battery soil sensors without losing accuracy.
- *Specific objectives*:
  1. To measure the energy used now by sensing, processing and sending.
  2. To design a rule that sends data only when it changes by more than 2%.
  3. To compare battery life and error with fixed sending every 10 minutes.
  4. To test it for 60 days in two farms.

**Scope of this study.**

| In the scope | Out of the scope |
|---|---|
| soil moisture and temperature | crop disease |
| LoRa radio | cellular networks |
| two farms in Salem district | all soils of India |
| 60 days | effect over years |

**Why scope matters.** Keeps the work within time and money, tells the reader where the results are valid, and protects you from questions about things you never promised.

**Limitations and delimitations.** *Delimitation*: border **you** choose (only LoRa). *Limitation*: weakness you **cannot** avoid (rain was unusual that year).

**From objective to hypothesis.** Hypothesis: a statement that can be tested.

- **H0 (null)**: change-based sending makes no difference to battery life.
- **H1 (alternative)**: it makes battery life longer.

**Exam tip.** Separate objective and scope, write one general and four specific objectives with verbs, and a scope table.

@topic Approaches of investigation, data collection, analysis, interpretation, instrumentation
**Approaches to find a solution.**

| Approach | How | Example |
|---|---|---|
| Experimental | change one thing, keep the others fixed, measure | two algorithms on the same data |
| Survey | ask many people | 200 users about an app |
| Case study | look deeply at one case | one hospital's network |
| Simulation | a model in the computer | NS-3, MATLAB |
| Theoretical | proof, mathematics | complexity of an algorithm |
| Historical | old records | growth of a city |

**Data collection.**

- **Primary data**: collected by you. Observation, experiment, interview, questionnaire, sensors. New and exact, but slow and costly.
- **Secondary data**: collected by others. Reports, journals, public data sets. Quick and cheap, but may be old or not fit.

**Sampling.** You cannot ask everybody, so take a part.

| Method | How |
|---|---|
| Simple random | everyone has the same chance |
| Systematic | every 10th person |
| Stratified | divide into groups, then random in each |
| Cluster | choose some whole groups |
| Convenience | whoever is near; may be biased |

*Sample size* for a share: n = z² p (1 - p) / e². With 95% confidence (z = 1.96), p = 0.5 and error e = 5%: 3.8416 × 0.25 / 0.0025 = **385** people.

**Analysis.** Clean, arrange, compute (mean, variance), test the hypothesis, draw graphs.

**Interpretation.** What do the results **mean**? Compare with earlier studies, explain the reason, state the limits. *Care*: two things that rise together need not cause each other. Ice cream sales and drowning both rise in summer, because of the heat.

**Necessary instrumentation.** Any tool for measuring: sensors, meters, software, questionnaires. A good one is

- **Accurate**: near the true value.
- **Precise (reliable)**: gives the same value again.
- **Valid**: measures what it should.
- **Sensitive**: notices small changes.
- **Calibrated**: checked against a standard.

*Example*: a scale that always shows 2 kg too much is precise but not accurate.

```dot
rankdir=LR; a[label="Approach"];b[label="Sample and\ninstrument"];c[label="Collect"];d[label="Analyse"];e[label="Interpret"];f[label="Answer",fillcolor="#d4edda"]; a->b->c->d->e->f;
```

**Exam tip.** Give the approaches in a table, primary and secondary data, the sample size calculation, and the qualities of an instrument.
@unit RESEARCH PROPOSAL
@topic Effective literature studies: approaches and analysis
A **literature study (review)** is reading, comparing and judging what others have already done on the problem.

**Why.** To know what is known, find the **gap**, avoid repeating work, learn methods, and support your own arguments.

**Sources.**

| Kind | Examples |
|---|---|
| Primary | journal papers, conference papers, theses, patents |
| Secondary | review papers, books |
| Tertiary | encyclopaedias, indexes |

*Where to search*: IEEE Xplore, ACM Digital Library, ScienceDirect, SpringerLink, Scopus, Web of Science, Google Scholar, Shodhganga (Indian theses).

**Steps.**

```dot
rankdir=LR; a[label="Key words"];b[label="Search\n240 papers"];c[label="Read titles\nand abstracts\n60 left"];d[label="Read fully\n25 left"];e[label="Compare\nin a table"];f[label="Gap",fillcolor="#fff3cd"]; a->b->c->d->e->f;
```

**Search tips.** Use AND, OR, NOT and quotes: ("soil sensor" OR "soil moisture") AND LoRa AND energy. **Backward search**: the references of a good paper. **Forward search**: papers that cite it.

**How to read a paper (three passes).** (1) Title, abstract, headings, conclusion: 5 to 10 minutes. (2) Figures, tables and main points, leaving proofs: 1 hour. (3) Every detail, as if you had to do the work again: 4 to 5 hours.

**Approaches to arranging the review.**

- *Chronological*: by year.
- *Thematic*: by topic; the most common.
- *Methodological*: by method used.
- **Systematic review**: fixed rules for search and choice, so that others can repeat it. **Meta-analysis** joins the numbers of many studies.

**Analysis: comparison table.**

| Paper | Method | Data | Result | Weak point |
|---|---|---|---|---|
| A (2023) | fixed sending | 1 farm | 6 months battery | no rain season |
| B (2024) | sleep mode | simulation | 9 months | not tested in a field |
| C (2025) | machine learning | 3 farms | 8 months, small error | needs a strong processor |

*Gap*: no simple method, tested in the field through a rain season.

**A good review judges, it does not only list.** Not "A did this. B did that", but "Both A and B save energy, yet neither was tested in rain".

**Exam tip.** Give the steps with numbers, the three-pass reading, a comparison table, and end with the gap.

@topic Plagiarism and research ethics
**Plagiarism** is using another person's words, ideas, pictures or program as your own without giving credit. It is dishonest, even when it is not intended.

**Types.**

| Type | Example |
|---|---|
| Copy and paste | sentences taken with no quotation marks or reference |
| Mosaic | a few words changed, same structure |
| Self-plagiarism | your own published text used again as new |
| Idea | the idea is taken, the source is not named |
| Source code | a program copied |
| Wrong citation | a reference that does not say what you claim |

**How to avoid it.** Take notes in your own words; use quotation marks for exact words; cite every source; paraphrase fully; check with software (Turnitin, DrillBit, iThenticate) before giving in.

*Common knowledge* ("water boils at 100 °C at sea level") needs no reference.

**UGC Regulations 2018: levels of similarity.**

| Level | Similarity | For a thesis |
|---|---|---|
| 0 | up to 10% | no penalty |
| 1 | above 10% to 40% | submit a corrected script within 6 months |
| 2 | above 40% to 60% | not allowed to submit for one year |
| 3 | above 60% | registration is cancelled |

**Research ethics**: rules of right conduct.

1. **Honesty**: no **fabrication** (inventing data), no **falsification** (changing data), no plagiarism. Together called **FFP**.
2. **Objectivity**: report results that go against you too.
3. **Informed consent**: people taking part must know the aim and agree freely.
4. **Privacy**: hide names and keep data safe.
5. **No harm** to people, animals or nature. An ethics committee must approve such studies.
6. **Authorship**: only those who really contributed; no **gift** and no **ghost** authors.
7. **Conflict of interest**: say who paid for the work.
8. **No double submission** of one paper to two journals.
9. **Use of AI tools**: say so if the journal asks. The author stays responsible for every statement.

**Results of wrong conduct.** Paper withdrawn (**retraction**), degree cancelled, loss of job and good name.

**Exam tip.** Define plagiarism with four types, give the UGC levels in a table, and eight points of ethics.

@topic Effective technical writing: how to write a report and a paper
**Good technical writing is** clear, short, exact and well ordered. The reader should not need to read a sentence twice.

**Rules of style.**

| Instead of | Write |
|---|---|
| due to the fact that | because |
| a large number of | many |
| the system was found to be very good | the system reduced delay by 23% |
| It can be seen from Figure 2 that delay rises | Delay rises with load (Figure 2) |

- One idea in one paragraph, and the first sentence tells it.
- Past tense for what you did; present tense for facts and for figures.
- Give the full form of a short name at its first use.
- Number and name every figure and table, and speak about each in the text.
- Use the same word for the same thing.

**Parts of a research paper (IMRaD).**

| Part | Answers | Length |
|---|---|---|
| Title | what is it about? | up to 15 words |
| Abstract | the whole paper in short: problem, method, result, meaning | 150 to 250 words |
| Key words | how will others find it? | 4 to 6 |
| **I**ntroduction | why? what is the gap? what is new? | 10 to 15% |
| **M**ethods | how, so that others can repeat it | 25% |
| **R**esults | what was found? figures, tables | 25% |
| **D**iscussion | what does it mean? limits? | 20% |
| Conclusion | main result and future work | 5% |
| References | sources | |

**Order of writing** (not the order of reading): figures and tables, methods, results, discussion, introduction, conclusion, abstract, title.

**Introduction as a funnel.** Wide subject → what is known → gap → what this paper does → how the paper is arranged.

**Reference styles.** *IEEE*: numbers [1]. *APA*: (Kumar, 2024). *Tools*: Mendeley, Zotero, BibTeX.

```text
[1] R. Kumar and S. Priya, "Energy saving in soil sensors," IEEE Sensors J.,
    vol. 24, no. 3, pp. 210-218, 2024.
```

**Report and paper compared.** A report is for a guide or a company: long, with all details and appendices. A paper is for the world: short, only what is new, and checked by other experts (**peer review**).

**Submitting a paper.** Choose the journal by its scope, follow its format, write a covering letter, answer the reviewers point by point. Beware of **predatory journals** that take money and do no review.

**Exam tip.** Give the IMRaD table, four style changes, the funnel, and one reference in IEEE form.

@topic Developing a research proposal and its format
A **research proposal** is a plan that says **what** you will study, **why**, **how**, and what it needs in time and money. It is written before the work, to get approval or funds.

**Format.**

| No. | Part | What to write |
|---|---|---|
| 1 | Title | short, exact |
| 2 | Abstract | half a page |
| 3 | Introduction | background and problem |
| 4 | Literature review | what is known, the gap |
| 5 | Objectives and hypothesis | 3 to 5 |
| 6 | Methodology | design, data, tools, analysis |
| 7 | Expected results and use | who will gain |
| 8 | Work plan | steps with dates |
| 9 | Budget | equipment, travel, staff |
| 10 | Ethics and risks | consent, safety, second plan |
| 11 | References | |
| 12 | Bio-data of the investigator | skills, earlier work |

**Work plan as a Gantt chart (12 months).**

```plot
T=['Literature','Design','Build','Field test','Analysis','Thesis'];S=[0,2,4,6,9,10];L=[3,2,3,3,2,2]
ax.barh(range(6),L,left=S,color=['#9ec5e8','#7fb2de','#5d9bd3','#3f83c4','#2b6cb0','#1d4f86'],height=.55)
ax.set_yticks(range(6));ax.set_yticklabels(T);ax.invert_yaxis();ax.set_xticks(range(0,13,2));ax.set_xlabel('Month')
```

**Budget example.**

| Item | Rs. |
|---|---|
| Sensors and boards (20 × 1500) | 30 000 |
| Radio gateway | 15 000 |
| Travel to the farms (12 × 1000) | 12 000 |
| Printing, publication | 8 000 |
| Unexpected (10%) | 6 500 |
| **Total** | **71 500** |

**What makes a proposal strong.** A real gap, objectives that can be measured, a method that fits them, a time plan that is possible, and proof that you can do it (a small first test).

**Why proposals are refused.** Aim not clear, too much for the time, old literature, method not explained, budget with no reasons, not in the area of the funding body.

**Funding bodies in India.** ANRF (which took over SERB), DST, DBT, CSIR, AICTE, DRDO, MeitY, ICMR, TNSCST in Tamil Nadu.

**Exam tip.** Write the format as a numbered list with one line each, and add a Gantt chart and a budget.

@topic Presentation and assessment by a review committee
After writing, the researcher **presents** the proposal to a **review committee** (guide, subject experts, sometimes an outside member). They judge if it should go on, and suggest changes.

**The presentation (about 15 minutes, 10 to 12 slides).**

| Slides | Content | Minutes |
|---|---|---|
| 1 | title, name, guide | 0.5 |
| 2 to 3 | problem and why it matters | 3 |
| 4 to 5 | literature and gap | 3 |
| 6 | objectives | 1.5 |
| 7 to 9 | method, with a diagram | 4 |
| 10 | work plan and budget | 1.5 |
| 11 | expected results | 1 |
| 12 | references, thanks | 0.5 |

**Good slides.** One idea on a slide, about 6 lines, letters of 24 points or more, more pictures than text, slide numbers.

**Speaking.** Practise aloud with a clock. Face the people, not the screen. Do not read the slides. Speak slowly at the start.

**Answering questions.** Listen to the end, repeat the question in short, answer directly. If you do not know: "I have not studied that yet. I will check it and tell you." Never argue. Write down every suggestion.

**What the committee judges.**

| Point | Marks (example) |
|---|---|
| Importance and newness of the problem | 20 |
| Knowledge of the literature | 15 |
| Clear objectives | 15 |
| Method | 25 |
| Possible in the time and money | 15 |
| Presentation and answers | 10 |

**Possible decisions.** Accepted; accepted with small changes; change and present again; refused.

```dot
rankdir=LR; a[label="Written proposal"];b[label="Presentation"];c[label="Committee",shape=diamond,fillcolor="#fff3cd"];d[label="Approved:\nstart work",fillcolor="#d4edda"];e[label="Correct and\npresent again"];f[label="Refused:\nnew problem",fillcolor="#f8d7da"]; a->b->c;c->d;c->e->b;c->f;
```

**After approval.** Reviews every six months: what was planned, what was done, what comes next.

**Exam tip.** Give the slide plan with times, the points of assessment in a table, and how to answer questions.
@unit DATA ANALYSIS AND REPORT WRITING
@topic Processing of data: editing, coding, classification, tabulation, validation
Raw data cannot be used as it is. **Data processing** makes it clean and ordered, ready for analysis.

```dot
rankdir=LR; a[label="Raw data"];b[label="Editing\nfind errors"];c[label="Coding\ngive numbers"];d[label="Classification\nmake groups"];e[label="Tabulation\nrows, columns"];f[label="Validation\nis it right?"];g[label="Analysis",fillcolor="#d4edda"]; a->b->c->d->e->f->g;
```

**1. Editing.** Look for missing, wrong and unclear answers.

- *Field editing*: the same day, by the person who collected it.
- *Central editing*: later in the office, all by one method.
- *Rules*: do not guess; strike out so that the old entry can still be read; put your initials and the date.
- *Example*: age 210 must be 21. If you are not sure, write "no answer".

**2. Coding.** Give numbers to answers, so that a computer can count.

| Question | Code |
|---|---|
| Department | 1 = CSE, 2 = ECE, 3 = EEE, 9 = no answer |
| Satisfied? | 1 = no, 2 = partly, 3 = yes |

Codes must cover **every** possible answer (exhaustive), and each answer must fit **only one** code (mutually exclusive). They are listed in a **code book**.

**3. Classification.** Put like things together.

- *By quality (attribute)*: men and women, city and village.
- *By number (class intervals)*: 0 to 10, 10 to 20. The upper limit belongs to the next class.
- *Number of classes* (Sturges): k = 1 + 3.322 log₁₀ n. For n = 50: 1 + 3.322 × 1.699 = 6.6, so **7 classes**.

**4. Tabulation.** Arrange in rows and columns. Marks of 20 students: 12, 25, 37, 41, 8, 33, 28, 45, 19, 22, 36, 31, 27, 48, 15, 39, 24, 30, 43, 26.

| Marks | Tally | Number | Share |
|---|---|---|---|
| 0 to 10 | I | 1 | 5% |
| 10 to 20 | III | 3 | 15% |
| 20 to 30 | IIII I | 6 | 30% |
| 30 to 40 | IIII I | 6 | 30% |
| 40 to 50 | IIII | 4 | 20% |
| **Total** | | **20** | **100%** |

*A good table* has a number, a title, headings with units, totals, and the source.

**5. Validation.** Is the data right and enough? *Range check* (mark from 0 to 50), *consistency check* (age 12 and "married" do not fit), *repeat check* (same person twice), *compare with another source*, and re-measure 5 to 10% of the sample.

**Exam tip.** Draw the five steps, explain each in two lines with an example, and make one frequency table.

@topic Analysis and interpretation of data
**Analysis** finds patterns in the numbers. **Interpretation** says what they mean.

**1. Descriptive statistics: describe the sample.**

| Measure | Meaning |
|---|---|
| Mean, median, mode | the centre |
| Range, variance, standard deviation | the spread |
| Correlation r (-1 to +1) | how two things move together |
| Regression y = a + bx | find y from x |

*Example*: 4, 6, 8, 10, 12. Mean = 8. Squared differences: 16, 4, 0, 4, 16, sum 40. Sample variance = 40 / 4 = 10, standard deviation = 3.16.

**2. Inferential statistics: from the sample to all.**

**Steps of a hypothesis test.** (1) State H0 and H1. (2) Choose the level of significance, usually 5%. (3) Choose the test. (4) Compute the value. (5) Compare with the table value or see the p-value. (6) If p < 0.05, reject H0.

| Test | Use |
|---|---|
| z-test | one or two means, large sample (n > 30) |
| t-test | one or two means, small sample |
| Chi-square | counts in groups: do they depend on each other? |
| F-test, ANOVA | three or more means |

**Worked t-test.** A phone maker says the battery lasts 10 hours. Nine phones give a mean of 9.4 hours with s = 0.6. Is the claim too high?

- H0: μ = 10. H1: μ < 10.
- t = (9.4 - 10) / (0.6 / √9) = -0.6 / 0.2 = **-3.0**
- Table value for 8 degrees of freedom, 5%, one side: -1.86.
- -3.0 is beyond -1.86, so **reject H0**: the battery lasts less than claimed.

**Two kinds of error.** *Type I*: reject a true H0 (chance = α). *Type II*: accept a false H0 (chance = β).

```plot
x=np.linspace(-4,4,300);y=np.exp(-x*x/2)/np.sqrt(2*np.pi)
ax.plot(x,y,color='#2b6cb0');ax.fill_between(x[x<-1.86],y[x<-1.86],color='#f3a6a0');ax.axvline(-3,color='#c0392b',ls='--');ax.text(-3.08,.33,'t = -3.0',ha='right',color='#c0392b',fontsize=9.5);ax.annotate('reject\nH0 (5%)',xy=(-2.15,.02),xytext=(-2.9,.17),fontsize=9.5,arrowprops=dict(arrowstyle='->'));ax.set_xlim(-4.6,4.2);ax.set_yticks([]);ax.set_xlabel('t')
```

**3. Interpretation.**

- Compare with the hypothesis and with earlier studies.
- Give the reason, not only the number.
- *Significant* in statistics does not always mean *important*: a gain of 0.1 second may be significant with 10 000 users, and still useless.
- Say where it holds and where not.

**Precautions.** Enough data; right test; no conclusion wider than the sample; correlation is not cause; report results that go against you too.

**Exam tip.** Give the measures, the steps of a test, and work the t-test completely, with its meaning in words.

@topic Importance of report writing and types of research reports
A **research report** is the written record of the whole study: what was asked, how it was done, what was found, and what it means.

**Importance.**

1. Research not reported is lost: nobody can use it.
2. Others can **repeat** and check it.
3. It helps managers and governments to **decide**.
4. It is a base for new research.
5. It protects ownership: who did it first.
6. It is needed for the degree, for funds, for promotion.
7. Writing makes your own thinking clear.

**Types of report.**

| Type | For whom | Style |
|---|---|---|
| Technical report | experts | full method, data, statistics |
| Popular report | public, managers | simple words, pictures, few numbers |
| Thesis, dissertation | university | complete, with a fixed format |
| Journal paper | researchers | short, only new results |
| Conference paper | researchers | shorter, quick |
| Interim (progress) report | guide, sponsor | work so far, next steps |
| Summary (executive) report | busy managers | 1 to 2 pages |
| Oral report | committee | slides |

**Technical and popular compared.**

| Point | Technical | Popular |
|---|---|---|
| Aim | proof, details | message |
| Language | exact terms | everyday words |
| Tables | many | a few charts |
| Length | long | short |
| Main place given to | method | results and advice |

**Same result, two styles.**

*Technical*: "Change-triggered transmission increased mean node lifetime from 182 to 274 days (t = 6.4, p < 0.01, n = 20)."

*Popular*: "The new sensors run half as long again on the same battery: nine months in place of six."

**Steps in writing a report.** Analyse the subject → make an outline → write the first draft → improve and shorten → prepare references → final copy → check.

**Exam tip.** Give seven points of importance, the types in a table, and one result written in both styles.

@topic Report structure and guidelines for effective documentation
**Structure of a report or thesis.**

```stack
# Three parts of a report
PRELIMINARY: title page, certificate, declaration, acknowledgement, abstract, contents, lists of tables, figures and abbreviations
MAIN TEXT: 1 Introduction, 2 Literature review, 3 Methodology, 4 Results, 5 Discussion, 6 Conclusion and future work
END: references, appendices (questionnaire, program, raw data), publications, index
```

**What goes in each chapter.**

| Chapter | Content |
|---|---|
| Introduction | background, problem, objectives, scope, plan of the report |
| Literature review | earlier work by theme, gap |
| Methodology | design, sample, tools, method of analysis |
| Results | tables, graphs, facts only |
| Discussion | meaning, comparison, limits |
| Conclusion | answer to each objective, advice, future work |

*Preliminary pages* have small roman numbers (i, ii, iii), the main text 1, 2, 3.

**Guidelines for effective documentation.**

1. **Plan first**: an outline with headings numbered 1, 1.1, 1.1.1.
2. **Know the reader** and choose the words for him.
3. **Same style everywhere**: font (Times New Roman 12), spacing 1.5, margins, headings. Use styles in Word or LaTeX.
4. **Figures and tables**: number by chapter (Figure 3.2), a caption that explains itself, units on the axes, mentioned in the text **before** they appear.
5. **Equations** numbered at the right: (3.1).
6. **Units** in SI: 25 °C, 10 ms, with a space.
7. **References**: every one in the list is cited in the text, and every citation is in the list.
8. **Versions**: thesis_v3, with date, and backups in two places.
9. **Appendix** for long material that would stop the reader.
10. **Check**: spelling, then numbers against the data, then plagiarism, then let another person read it.

**Which chart?**

| To show | Use |
|---|---|
| Change with time | line |
| Comparison of groups | bar |
| Parts of a whole | pie (up to 5 parts) |
| Relation of two things | scatter |
| Distribution | histogram, box plot |

**Good habits.** Write from the first week, keep a laboratory notebook with dates, note each source when you read it.

**Exam tip.** Draw the three parts, say what each chapter holds, and give eight guidelines.
@unit INTELLECTUAL PROPERTY RIGHTS
@topic Meaning, concept, nature and characteristics of intellectual property
**Intellectual property (IP)** is something made by the **mind**: an invention, a book, a song, a design, a brand name. **Intellectual property rights (IPR)** are the legal rights given to the maker, so that others may not use it without permission for a certain time.

*WIPO's words in short*: IP means creations of the mind, such as inventions, literary and artistic works, designs, symbols, names and images used in trade.

**Compared with other property.**

| Point | Land, car | IP |
|---|---|---|
| Can be touched | yes | no |
| Used by many together | no | yes |
| Can be copied easily | no | yes |
| Life of the right | no limit | limited (trade mark can be renewed) |
| Area | where it is | country by country |

**Nature and characteristics.**

1. **Intangible**: the idea in the book, not the paper.
2. **Exclusive right**: the owner can stop others. It is a **negative right**: a patent does not give permission to make something, it stops others.
3. **Can be transferred**: sold, licensed, given, or left to children.
4. **Limited in time**: then it belongs to everyone (**public domain**).
5. **Territorial**: an Indian patent has no force in Japan.
6. **Needs disclosure**: the inventor tells how it works, and in return gets the right.
7. **Balance**: reward for the maker, use for society.

```dot
rankdir=LR; a[label="Inventor\ntells the secret"];b[label="Government\ngives a right\nfor some years",fillcolor="#fff3cd"];c[label="Public\nlearns, and later\nuses it freely",fillcolor="#d4edda"]; a->b[label="application"];b->a[label="exclusive right"];b->c[label="publication"];
```

**One product, many rights: a phone.** Patent: the way the camera works. Design: its shape. Trade mark: the brand name. Copyright: the software and ring tones. Layout design: the chip. Trade secret: how the glass is made.

**Exam tip.** Define IP and IPR, give the characteristics with one line each, and use the phone example.

@topic Origin and development of intellectual property
**World.**

| Year | Event |
|---|---|
| 1474 | Venice: first patent law |
| 1624 | England: Statute of Monopolies |
| 1710 | England: Statute of Anne, first copyright law |
| 1883 | **Paris Convention**: patents, trade marks, designs |
| 1886 | **Berne Convention**: books, music, art |
| 1891 | Madrid system: one application for trade marks in many countries |
| 1967 | **WIPO** set up; office in Geneva |
| 1970 | **Patent Cooperation Treaty (PCT)** |
| 1995 | **TRIPS** agreement of the WTO |

**What the main treaties give.**

- **Paris**: *national treatment* (foreigners are treated like citizens) and *right of priority* (12 months for patents: a later application in another member country counts from the first date).
- **Berne**: copyright comes by itself, with no registration.
- **PCT**: one international application, and then 30 or 31 months to decide in which countries to go on. It does not give a world patent; there is no such thing.
- **TRIPS**: lowest standards that every WTO member must follow, such as a patent term of 20 years.

**India.**

| Year | Event |
|---|---|
| 1856 | first law on inventions |
| 1911 | Indian Patents and Designs Act |
| 1957 | Copyright Act |
| **1970** | **Patents Act**: only process patents for medicines, which helped cheap drugs |
| 1999 | Trade Marks Act; Geographical Indications Act |
| 2000 | Designs Act; Semiconductor Layout-Design Act |
| 2001 | Plant Varieties and Farmers' Rights Act |
| **2005** | Patents amended for TRIPS: **product** patents for medicines too |
| 2016 | National IPR Policy: "Creative India, Innovative India" |
| 2024 | Patents (Amendment) Rules: shorter times, fewer forms |

```dot
rankdir=LR; a[label="Local laws\n1474 to 1880"];b[label="Conventions\nParis, Berne"];c[label="WIPO, PCT"];d[label="TRIPS\n1995",fillcolor="#fff3cd"];e[label="India: product\npatents 2005",fillcolor="#d4edda"]; a->b->c->d->e;
```

**Exam tip.** Give both tables with about five dates each, and two lines on Paris, Berne, PCT and TRIPS.

@topic Kinds of intellectual property
| Kind | Protects | Example | Term in India |
|---|---|---|---|
| **Patent** | new invention, product or process | a new battery | 20 years from filing |
| **Copyright** | books, music, films, software | a novel, an app's code | life of the author + 60 years |
| **Trade mark** | sign that shows the maker | name, logo, sound | 10 years, renewed any number of times |
| **Industrial design** | how a product looks | shape of a bottle | 10 years + 5 |
| **Geographical indication** | goods known for their place | Salem fabric, Darjeeling tea | 10 years, renewable |
| **Layout design** | the plan of a chip | a processor | 10 years |
| **Plant variety** | new kinds of plants | a rice variety | 15 years; trees and vines 18 |
| **Trade secret** | secret business information | recipe of a drink | as long as it is secret |

**Patent.** Three conditions: **new**, **inventive step** (not obvious to an expert), **industrial use**.

**Copyright.** Protects the **expression**, not the idea. Two people may write different books on the same idea. It exists from the moment of creation; registration is only good proof. For films and sound recordings: 60 years from publication. *Fair dealing*: small parts for study, criticism and news are allowed.

**Trade mark.** Must be different from others in the same trade. ™ means claimed, ® means registered. Using ® without registration is an offence.

**Design.** Only what the eye sees. Working parts are not covered (that is a patent).

**Geographical indication (GI).** Belongs to the producers of the place together, not to one person.

**Trade secret.** India has no separate law. It is protected by contracts (**non-disclosure agreements, NDA**) and by courts. *Patent or secret?* A patent ends after 20 years but is strong. A secret may last for ever, but if someone finds it alone, the right is lost.

```dot
rankdir=TB; q[label="What have you made?",fillcolor="#fff3cd"];a[label="Works in a new way"];b[label="Looks new"];c[label="Is a name or logo"];d[label="Is written, sung, coded"];a1[label="Patent"];b1[label="Design"];c1[label="Trade mark"];d1[label="Copyright"]; q->a->a1;q->b->b1;q->c->c1;q->d->d1;
```

**Exam tip.** Give the table of kinds with example and term. It is asked very often.

@topic Intellectual property system in India
**Who looks after it.**

```dot
rankdir=TB; a[label="Ministry of Commerce and Industry"];b[label="DPIIT"];c[label="CGPDTM\nController General of Patents,\nDesigns and Trade Marks",fillcolor="#fff3cd"];d[label="Patent Office\nKolkata (head), Delhi,\nMumbai, Chennai"];e[label="Designs\nKolkata"];f[label="Trade Marks Registry\nMumbai + 4"];g[label="GI Registry\nChennai"];h[label="Copyright Office\nDelhi"]; a->b->c;c->d;c->e;c->f;c->g;b->h;
```

- *Layout designs*: Ministry of Electronics and IT.
- *Plant varieties*: Ministry of Agriculture (PPV&FR Authority).

**The laws.**

| Subject | Act |
|---|---|
| Patents | Patents Act 1970, Patents Rules 2003 (amended 2024) |
| Copyright | Copyright Act 1957 |
| Trade marks | Trade Marks Act 1999 |
| Designs | Designs Act 2000 |
| GI | Geographical Indications of Goods Act 1999 |
| Chips | Semiconductor Integrated Circuits Layout-Design Act 2000 |
| Plants | Protection of Plant Varieties and Farmers' Rights Act 2001 |

**Courts.** The Intellectual Property Appellate Board (IPAB) was closed in 2021. Appeals now go to the **High Courts**; Delhi, Calcutta, Madras and others have special IP divisions.

**National IPR Policy 2016: seven aims.** (1) Awareness, (2) creation of IP, (3) law, (4) administration, (5) **commercialisation**, (6) enforcement, (7) teaching and research. Motto: *Creative India, Innovative India*.

**Help for students and start-ups.**

- Fee cut of 80% for start-ups, small firms and **educational institutions** in patent filing.
- **SIPP** scheme: the government pays the agent for start-ups.
- **IPR cells** in colleges, and the training programme NIPAM.
- **Expedited examination** for start-ups, women applicants and some others.

**If a right is broken (infringement).** *Civil*: stop order (**injunction**), money for the loss, giving up the copies. *Criminal*, for copyright and trade marks: prison and fine. *Customs* can stop copied goods at the border.

**Exam tip.** Draw the structure of offices, list the Acts with years, and the seven aims of the policy.

@topic Invention and creativity; importance and protection of IPR
**Creativity, invention, innovation.**

| Word | Meaning | Example |
|---|---|---|
| Creativity | having new ideas | "a pen that never needs ink" |
| Invention | making the idea work for the first time | a working model |
| Innovation | bringing it to people with success | sold in a million shops |
| Discovery | finding what was already in nature; **cannot be patented** | gravity, a new planet |

```dot
rankdir=LR; a[label="Creativity\nidea"];b[label="Invention\nworks once"];c[label="Protection\nIPR",fillcolor="#fff3cd"];d[label="Innovation\nin the market",fillcolor="#d4edda"]; a->b->c->d;d->a[label="money for\nnew research"];
```

**Ways to have ideas.** Brainstorming, mind maps, asking "why" five times, **SCAMPER** (substitute, combine, adapt, modify, put to other use, eliminate, reverse), and TRIZ (patterns taken from thousands of patents).

**Importance of protecting IP.**

*For the inventor*: income, recognition, time to win back the cost.
*For the company*: stands out from rivals, raises its value, can be used to get loans and partners.
*For the country*: jobs, foreign investment, exports, new technology.
*For society*: new products, and knowledge that is published.
*For the consumer*: true quality, protection from false goods and medicines.

**If there were no protection.** A company spends Rs. 100 crore on a drug and another copies it for Rs. 1 crore. Soon nobody would do research.

**The other side.** High prices of medicines, large firms stopping small ones, knowledge kept from poor countries. So the law puts limits: fixed term, **compulsory licence**, fair dealing.

*Compulsory licence*: the government may let another company make a patented product if it is not available or is too costly. India gave the first in **2012** to Natco for Bayer's cancer drug Nexavar: the price fell from about Rs. 2.8 lakh to Rs. 8800 a month.

**How to protect: a checklist.**

1. Keep a dated notebook of the work.
2. Tell **nobody** before filing. If you must, sign an NDA.
3. Search for earlier work.
4. Choose the right kind of protection.
5. File early: the **first to file** gets the patent.
6. Then publish the paper.
7. Renew in time, and watch for copying.

*Important for students*: if you publish a paper or show the project before filing, the invention is no longer new, and the patent may be refused.

**Exam tip.** Separate the four words with examples, give the importance to five groups, and the checklist.
@unit INTELLECTUAL PATENT RIGHTS AND DEVELOPMENTS
@topic Scope of patent rights
A **patent** is a right given by the government to an inventor for a limited time, in return for telling the public how the invention works.

**What can be patented?** Three tests, and it must not be in the list of section 3.

| Test | Question |
|---|---|
| Novelty | is it new in the whole world? |
| Inventive step | would an expert find it obvious? |
| Industrial application | can it be made or used in industry? |

**What cannot be patented in India (sections 3 and 4).** Something against nature's laws (perpetual motion), against public order, a discovery or a scientific theory, a new form of a known substance **without better effect** (section 3(d)), a mere mixture, methods of farming, treatment of people and animals, plants and animals, mathematical or business methods, **a computer program as such**, books and art, traditional knowledge, and inventions on atomic energy.

*Case*: **Novartis (Glivec), Supreme Court, 2013.** The new crystal form of the cancer drug did not show better curing effect, so the patent was refused under section 3(d).

**Rights of the owner (section 48).**

- *Product patent*: stop others from making, using, offering, selling, importing it.
- *Process patent*: stop others from using the process, and from selling what comes directly from it.
- Sell or license the patent; go to court.

**Limits.**

- **Term**: 20 years from the date of filing.
- **Place**: India only.
- Use for **research and teaching** is allowed.
- **Bolar exception**: makers of generic drugs may do tests before the patent ends.
- Compulsory licence; use by the government.
- The yearly fee must be paid, or the patent lapses.

**Claims decide the scope.** The last part of a patent has numbered **claims**. Only what is in them is protected.

```text
1. A soil sensor comprising a probe, a processor and a radio, wherein the
   processor sends a value only when it differs from the last one by more than 2%.
2. The sensor of claim 1, wherein the radio is a LoRa radio.
```

Claim 1 is **independent** (wide), claim 2 is **dependent** (narrower). If someone uses Wi-Fi, claim 1 still catches him.

**Parts of a patent document.** Title, field, background, summary, drawings, detailed description, claims, abstract.

**Exam tip.** Three tests, the list of what is not patentable, rights and limits, then a small claim with its meaning.

@topic Licensing and transfer of technology
**Technology transfer** is moving knowledge, skill and rights from the one who has it (university, laboratory, company) to one who will use it.

**Ways.**

| Way | Meaning |
|---|---|
| Assignment | the ownership is **sold** |
| Licence | permission to **use**; the owner keeps the ownership |
| Joint venture | both build a company together |
| Start-up (spin-off) | the inventors begin their own company |
| Know-how agreement | teaching skills that are not in the patent |
| Franchise | name + method of business |

**Kinds of licence.**

| Kind | Who may use it |
|---|---|
| Exclusive | only the licensee, not even the owner |
| Sole | the licensee and the owner |
| Non-exclusive | many |
| Sub-licence | the licensee may give it on |
| Cross-licence | two companies use each other's patents |
| Compulsory | given by the government without the owner's consent |

**What a licence agreement contains.** Parties, what is licensed, kind, area, time, payment, quality, secrecy, improvements, ending, disputes. It must be **in writing**, and be registered with the Patent Office.

**Payment.** *Lump sum*: once. *Royalty*: a share of sales, often 2 to 10%. *Mixed*.

*Example*: Rs. 5 lakh at the start and 4% royalty. Sales in the first year are Rs. 2 crore: royalty = Rs. 8 lakh, total = **Rs. 13 lakh**.

**Steps in a university.**

```dot
rankdir=LR; a[label="Invention\nreported"];b[label="IPR cell\nchecks it"];c[label="Patent filed"];d[label="Company\nfound"];e[label="Licence\nsigned"];f[label="Product,\nroyalty shared",fillcolor="#d4edda"]; a->b->c->d->e->f;
```

In India, NRDC (National Research Development Corporation) and technology transfer offices help.

**Technology readiness level (TRL)** tells how ready it is: TRL 1 to 3 idea and first proof, 4 to 6 model tested, 7 to 9 working in real use. Companies usually want TRL 6 or more.

**Difficulties.** Trust, price, secret knowledge that is hard to write down, different aims of university and company, limits in law.

**Exam tip.** Separate assignment and licence, give the kinds of licence, and work the royalty example.

@topic Patent information and databases; geographical indications
**1. Patent information.** Patents are published 18 months after filing. More than 100 million documents can be read free of charge. Much of what is in patents is never published anywhere else.

**Use of it.** Is my idea new? Who are the rivals? Can I make this product without breaking a right (**freedom to operate**)? What is free, because the patent has ended?

**Free databases.**

| Database | Covers |
|---|---|
| InPASS (ipindia.gov.in) | Indian patents |
| Google Patents | many countries, easy |
| Espacenet | European Patent Office, over 100 countries |
| PATENTSCOPE | WIPO, PCT applications |
| USPTO Patent Public Search | USA |
| J-PlatPat | Japan |

*Paid*: Derwent, Orbit, PatSnap.

**How to search.**

1. Divide the idea into parts: soil sensor, change-based sending, low energy.
2. List other words: moisture, humidity; transmit, report.
3. Search by key words.
4. In good results, look at the **IPC / CPC class**, such as G01N 33/24 (testing of soil), and search by it.
5. Read the claims, then follow the citations.
6. Note number, date, owner and how yours differs.

**IPC (International Patent Classification)**: section A to H, class, subclass, group. G = physics, G06 = computing, G06F = electric digital data processing.

**2. Geographical indication (GI).** A sign on goods that come from a certain place and have a quality or name because of that place.

*Act*: 1999, in force from 2003. *Registry*: Chennai. *Term*: 10 years, renewable. *First Indian GI*: **Darjeeling tea** (2004-05). India now has more than 600.

| GI | Place |
|---|---|
| Darjeeling tea | West Bengal |
| Kancheepuram silk | Tamil Nadu |
| Salem fabric, Salem silk (Venpattu), Salem sago | Tamil Nadu |
| Madurai malli, Erode manjal | Tamil Nadu |
| Mysore silk | Karnataka |
| Alphonso mango | Maharashtra |

**Who applies?** A group of producers, not one person. **Authorised users** may then use the tag.

**GI and trade mark.**

| Point | GI | Trade mark |
|---|---|---|
| Shows | place | company |
| Owner | group of producers | one person or company |
| Can be sold or licensed | no | yes |

**Benefits.** Better price for farmers and weavers, protection from false goods, tourism, keeping old skills alive.

**Exam tip.** Give five databases and the search steps, then GI with examples and the comparison with a trade mark.

@topic Administration of the patent system: from filing to grant
**Who can apply?** The inventor, or a person to whom he gave the right, alone or together with others.

**Steps in India.**

```dot
rankdir=TB; a[label="Provisional application\n(optional: gets an early date)"];b[label="Complete specification\nwithin 12 months"];c[label="Published after 18 months\n(earlier on request)"];d[label="Request for examination\nwithin 31 months of the priority date",fillcolor="#fff3cd"];e[label="First examination report (FER)"];f[label="Reply within 6 months\n(+3 months on request)"];g[label="Hearing, if needed"];h[label="GRANT\n20 years from filing",fillcolor="#d4edda"]; a->b->c->d->e->f->g->h;
```

| Form | Use |
|---|---|
| 1 | application |
| 2 | provisional or complete specification |
| 3 | details of applications in other countries |
| 5 | who the inventors are |
| 9 | early publication |
| 18 / 18A | request for examination / quick examination |
| 27 | is the patent being used in India? |
| 31 | grace period |

**Provisional and complete.** *Provisional*: describes the idea, no claims needed; gives 12 months to finish. *Complete*: full description with claims.

**Opposition.** *Pre-grant*: anyone, after publication and before grant. *Post-grant*: an interested person, within 1 year of publication of the grant.

**After the grant.** Renewal fee from the 3rd year on. **Form 27** (working statement) once in every **three** financial years.

**Changes by the Patents (Amendment) Rules, 2024.**

| Matter | Before | Now |
|---|---|---|
| Request for examination | 48 months | **31 months** (for filings from 15 March 2024) |
| Form 27 | every year | once in 3 financial years |
| Applicant's reply to a pre-grant opposition | 3 months | 2 months |
| Grace period of 12 months (section 31) | no form | Form 31 |
| Certificate of inventorship | no | yes, on request |

**Patents in other countries.**

- *Paris route*: file in each country within 12 months.
- *PCT route*: one international application within 12 months, search report, then enter each country by 30 or 31 months (India: 31).

**Trends in administration.** Online filing, faster examination, more examiners, video hearings, AI tools for searching earlier work.

**Exam tip.** Draw the flow with the times, separate provisional from complete, and give the changes of 2024 in a table.

@topic New developments in IPR: biological systems and computer software
**1. IPR of biological systems.**

*What can be patented in India?*

| Subject | Patent? |
|---|---|
| Microorganism found in nature | no, a discovery |
| Microorganism **changed by man** | yes |
| Plants, animals, seeds, parts of them | no (section 3(j)); new plant varieties have their own Act |
| Gene as found in the body | no |
| Changed gene sequence with a use | may be, if new and useful |
| Methods of treating people | no |
| Biological process, essentially natural (breeding) | no |

**Cases.**

- **Diamond v. Chakrabarty (USA, 1980)**: a bacterium changed to eat oil. "Anything under the sun made by man" can be patented. The start of biotechnology patents.
- **Dimminaco (Calcutta High Court, 2002)**: a process for a vaccine with a living end product was allowed.
- **Myriad (USA, 2013)**: natural genes cannot be patented, but man-made cDNA can.

*Deposit*: a living microorganism cannot be described fully in words, so a sample is kept in a recognised collection (**Budapest Treaty**). In India: MTCC, Chandigarh, and others.

*Plant Varieties Act 2001.* A variety must be **new, distinct, uniform, stable**. **Farmers' rights**: a farmer may save, use, sow, exchange and sell his seed, but not as branded seed.

*Biological Diversity Act 2002*: permission is needed to use Indian biological material for a patent, and benefits must be shared.

**2. IPR of computer software.**

| Way | Protects | Remark |
|---|---|---|
| Copyright | the code as written | automatic; life + 60 years; does not stop another person from writing his own code for the same idea |
| Patent | a technical method | in India not for a program "**per se**" (as such) |
| Trade secret | source code, algorithm | must be kept secret |
| Trade mark, design | name, icons, look | |

**Section 3(k)**: "a mathematical or business method or a computer programme per se or algorithms" is not an invention. But a program that gives a **technical effect** may be: less memory use, faster network, control of a machine. *Case*: **Ferid Allani (Delhi High Court, 2019)**: look at the technical effect; do not refuse only because there is a computer.

**Software licences.**

| Licence | Main idea |
|---|---|
| Proprietary | pay, use, do not see the code |
| GPL | free, and anything built on it must also be open (**copyleft**) |
| MIT, BSD, Apache | free, also in closed products |
| Creative Commons | for text, pictures, music |

**3. Artificial intelligence.** *Can AI be an inventor?* In the **DABUS** cases, the UK, USA, Europe and Australia said that the inventor must be a human being. *Who owns what AI writes, and may AI learn from copyrighted works?* These questions are still being decided in courts and new laws.

**Exam tip.** Give what is patentable for living things with Chakrabarty, then section 3(k) with "technical effect" and the licences.

@topic Traditional knowledge, case studies, IPR and IITs, NITs, IIITs
**1. Traditional knowledge (TK)** is knowledge that a community has handed down for generations: ayurveda, yoga, farming, weaving, food.

**Difficulty.** Ordinary IPR does not fit: it is old (not new), belongs to many, and is often not written down. Outsiders may patent it: **biopiracy**.

**Three famous cases.**

| Case | What happened |
|---|---|
| **Turmeric** (USA, 1995-97) | patent for healing wounds with turmeric. CSIR showed old Sanskrit and Urdu texts and a 1953 paper. **Cancelled.** |
| **Neem** (Europe, 1994-2005) | patent for neem oil against fungus. Opposed by an Indian group; old use was proved. **Cancelled.** |
| **Basmati** (USA, 1997-2001) | RiceTec claimed basmati rice lines. India objected. Most claims were **withdrawn or refused**. |

**What India did.**

- **TKDL (Traditional Knowledge Digital Library)**, 2001, by CSIR and the Ayush ministry: hundreds of thousands of formulas from ayurveda, unani, siddha and yoga in five languages, open to patent examiners. More than 200 wrong applications have been stopped.
- *Patents Act, section 3(p)*: traditional knowledge cannot be patented.
- *Biological Diversity Act 2002*: consent and sharing of benefits. *Example*: the **Kani tribe** of Kerala shared in the income from the medicine *Jeevani*.
- *WIPO treaty, May 2024*, on genetic resources and traditional knowledge: patent applicants must tell where the material came from. It comes into force after 15 countries ratify it.

**2. How to write an IPR case study.** Facts → question → decision → reason → lesson.

*Bayer v. Natco (2012-14)*. **Facts**: cancer drug at Rs. 2.8 lakh a month. **Question**: may another company make it? **Decision**: first compulsory licence of India, 6% royalty (later 7%). **Reason**: not enough supply, price too high, not made in India. **Lesson**: public health can limit a patent.

**3. IPR and IITs, NITs, IIITs.**

*Why institutes need it.* They do research with public money. IPR helps it to reach people, brings income, and counts in NIRF ranking and in promotion.

**Usual policy.**

| Matter | Rule |
|---|---|
| Work done with institute funds and equipment | institute owns it; inventors are named |
| Work with a company's money | by the agreement, often joint |
| Student's own work without institute help | student owns it |
| Thesis | copyright with the student; institute may use it |
| Income | shared, for example 60 to 70% to the inventors |
| Cost of filing | paid by the institute |

**Path in an institute.** Invention disclosure form → IPR cell and committee → search → filing → licence or start-up → sharing.

*Example*: the electric scooter company Ather Energy grew from the **IIT Madras** incubator. The IITs are among the largest patent filers in India. Any recognised college can use the 80% lower fee for educational institutions.

```dot
rankdir=LR; a[label="Student or teacher\ninvents"];b[label="IPR cell",fillcolor="#fff3cd"];c[label="Patent"];d[label="Company\nor start-up"];e[label="Income shared",fillcolor="#d4edda"]; a->b->c->d->e->a;
```

**Exam tip.** Explain TK with turmeric, neem and basmati, then TKDL, and give an institute's IPR policy in a table.
