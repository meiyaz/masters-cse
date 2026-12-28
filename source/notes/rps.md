@unit RESEARCH COMMUNICATION
@topic Why research presentation matters
A result that nobody understands has no use. A **presentation** takes the work to people in 10 to 20 minutes.

| Purpose | Example |
|---|---|
| Get feedback | project review |
| Get approval or money | proposal before a committee |
| Share results | conference |
| Get marks or a job | viva, technical interview |

**Paper and talk**: the paper gives all details, the talk gives the main idea and makes people want to read the paper.

**Exam tip.** Purpose table and the difference between paper and talk.

@topic Types of presentations
| Type | Time | Focus |
|---|---|---|
| Oral paper | 10 to 15 min | one main result |
| Poster | 1 to 2 min for each visitor | picture first, few words |
| Thesis defence (viva) | 20 to 40 min + questions | whole work, depth |
| Proposal | 10 to 20 min | problem, plan, cost |
| Lightning talk, 3-minute thesis | 3 to 5 min | one idea, one slide |
| Demo | 5 to 10 min | the working system |

**Exam tip.** Give time and focus for each type.

@topic Audience analysis
Ask before making the first slide:

1. **Who** are they? Experts, students, managers?
2. **What** do they know already?
3. **Why** do they come? To judge, to learn, to buy?
4. **What** should they remember or do after it?

| Audience | Tell more about | Less about |
|---|---|---|
| Experts | method, comparison | basics |
| Managers | benefit, cost, risk | formulas |
| Juniors | idea, example | proof |

**Exam tip.** Take one project and tell it for two audiences.

@unit PRESENTATION DESIGN
@topic Structure of a research talk
```dot
rankdir=LR; a[label="Introduction\nproblem, gap\n2 min"];b[label="Method\n3 min"];c[label="Results\n4 min",fillcolor="#fff3cd"];d[label="Discussion\n2 min"];e[label="Conclusion\n1 min",fillcolor="#d4edda"]; a->b->c->d->e;
```

**Plan for 12 minutes**: about one slide a minute, 12 slides.

| Slide | Content |
|---|---|
| 1 | title, name, college |
| 2 to 3 | problem with one example, what is missing |
| 4 | aim in one sentence |
| 5 to 7 | method as a picture |
| 8 to 10 | results, one chart each |
| 11 | meaning, limits |
| 12 | three points to remember, thanks |

**Exam tip.** Draw the flow with minutes.

@topic Storytelling in research
Facts are forgotten, stories stay. **And, But, Therefore**:

*Colleges keep attendance on paper **and** it takes 10 minutes a class. **But** face recognition fails in poor light. **Therefore** we correct the light first, and it now takes 20 seconds.*

**Parts of the story**: a person with a problem, what was tried, the turning point, the result.

**Keep one thread**: remove each slide that does not help the main message.

**Exam tip.** Write your project in one And-But-Therefore paragraph.

@topic Slide design
| Rule | Reason |
|---|---|
| One idea on a slide | the eye knows where to look |
| Title is a full message: "Caching cut the delay by 38%" | understood without the speaker |
| At most 6 lines, 24 point or bigger | readable from the last row |
| Picture or chart in place of text | understood faster |
| Dark text on a light background, 2 or 3 colours | contrast |
| Same place, font and colour everywhere | looks calm |

**Charts**: remove grid lines and 3D effects, write the value beside the bar, colour only the important bar.

**Exam tip.** Six rules with reasons, then correct one bad slide.

@unit DELIVERY SKILLS
@topic Verbal communication
**Say it simply**: short sentences, one term for one thing, explain each abbreviation once.

**Signpost words**: "First I show the problem", "Now the results", "To sum up".

**Do not read the slide.** The slide shows, the speaker explains.

**Opening ideas**: a question, a surprising number, a short story. **Closing**: three points and a clear end, "Thank you, I am happy to take questions".

**Exam tip.** Write an opening and a closing for your topic.

@topic Voice and body language
**Voice, 4 Ps**: *pace* (slow, about 120 to 140 words a minute), *pitch* (up and down, not flat), *power* (heard in the last row), *pause* (after an important point).

| Body | Do |
|---|---|
| Eyes | look at each part of the room, not at the screen |
| Hands | open, above the waist |
| Feet | stand firm, move with a purpose |
| Face | a light smile at the start |

**Exam tip.** 4 Ps with a line on each, then the table.

@topic Managing stage fear
**Fear is energy.** The aim is to use it, not to remove it.

| When | What |
|---|---|
| Days before | practise aloud 5 times, once before friends, once on video |
| One hour before | check the projector, open the file, drink water |
| Just before | breathe out slowly five times |
| At the start | know the first two lines by heart, look at a friendly face |
| If the mind goes blank | pause, look at the slide, say the last point again |

**Exam tip.** Give the steps by time.

@unit TOOLS
@topic PowerPoint, Beamer, Prezi and Canva
| Tool | Good for | Limit |
|---|---|---|
| PowerPoint | everybody has it, easy charts | can look crowded |
| LaTeX Beamer | formulas, code, references, same look | must be compiled, less free design |
| Prezi | zooming over one big picture | too much motion tires the eye |
| Canva | posters, ready designs | needs internet, few formulas |
| Google Slides | working together | simple effects only |

**Smallest Beamer file**

```latex
\documentclass{beamer}
\usetheme{Madrid}
\title{Caching in College Portals}
\author{Ravi}
\begin{document}
\frame{\titlepage}
\begin{frame}{Result}
  Caching cut the delay by \textbf{38\%}.
  \[ S = \frac{T_{old}}{T_{new}} = 1.6 \]
\end{frame}
\end{document}
```

*Check*: a cut of 38% leaves 0.62 of the time, and 1 / 0.62 = 1.6.

**Exam tip.** Comparison table, then the small Beamer file.

@topic Animation and video
**Use animation to explain**, not to decorate: show a packet moving, or build a diagram part by part.

**Rules**: only "appear" or "fade", one click for one idea, no sound effects.

**Video**: at most 60 seconds, no sound needed, stored in the file and not on the internet. **Record the demo**: if the live demo fails, play it.

**Exam tip.** When to use it, when not, and the safety copy.

@topic Online conferencing tools
**Zoom, Google Meet, Microsoft Teams, Webex.**

| Before | During | After |
|---|---|---|
| test sound and camera | look at the camera | send the slides |
| close other programs | share the window, not the screen | answer the chat |
| light in front of the face | ask a question every 5 minutes | note the feedback |
| second internet, PDF copy | watch the time | |

**Exam tip.** Table of before, during and after.

@unit ADVANCED PRACTICE
@topic Handling questions
**Steps**: listen to the end, say the question again, answer in 30 to 60 seconds, ask "Does this answer it?"

| Kind of question | Reply |
|---|---|
| I know it | short answer with proof |
| I do not know | "I have not tested that. I would do it by ..." |
| Outside the work | "It is beyond this study, but ..." |
| Hostile | thank him, stay with the facts, never argue |
| Too long | "May I answer the first part?" |

**Prepare**: write ten likely questions and keep extra slides after the last one.

**Exam tip.** Steps, then one model reply for "I do not know".

@topic Research ethics and citation in slides
- Give the source below each borrowed figure: "Source: Kumar et al., 2024".
- Ask for permission for photos of persons, and hide names of patients or students.
- Show the full axis of a chart, and tell the sample size.
- Say what AI tools did, if the college or conference asks for it.
- Tell the limits of the work.
- Name all who helped and who paid for it.

**Exam tip.** Six rules with one wrong example each.

@topic Peer review of presentations
**Sandwich is not enough: be exact.** Good feedback is about the work, not the person.

*Weak*: "Your slides are bad." *Good*: "On slide 6 the axis has no unit, so I could not compare the bars."

| Point | Marks |
|---|---|
| Content and correctness | 30 |
| Structure and time | 20 |
| Slides | 15 |
| Delivery | 20 |
| Answers to questions | 15 |

**Receiving feedback**: listen, write it down, thank, choose two things to change.

**Exam tip.** Give a marking sheet and one weak comment made good.

@topic Mock presentation
**Mock** = full practice in real conditions: same time, same slides, standing, with questions.

1. Practise alone with a timer.
2. Practise before two friends; each gets the marking sheet.
3. Record it and watch it once without sound (body) and once with closed eyes (voice).
4. Correct the three biggest faults.
5. Do it again.

**Checklist for the day**: file on a USB drive and in the mail, PDF copy, pointer, water, printed notes of one page.

**Exam tip.** Steps and checklist.
