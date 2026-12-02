# Turning an analysis into a reproducible Quarto report: review questions, tier 5 — Evaluate

Date: 2026-11-24

Instructor: Daniel Chen

*Tier 5 of 5: Evaluate. Decide and justify your verdict before you read the answer; the criteria are the ones given in class.*

## 1. The cost of running AI models

*00:00:00–00:05:13*

- **Q:** A department plans to buy a few GPU machines for a 200-student course, reasoning that students' AI use will be spread across the week. Judge whether this plan will give students a fast experience.
    - **A:** No, it underestimates the load. Students tend to work in the hours just before a deadline, so the compute has to be sized for everyone using it at the same time. That means roughly one machine per student, at almost ten thousand Canadian dollars each. *(00:01:30)*

## 2. Working with smaller models: prompting matters more

*00:05:13–00:07:20*

- **Q:** You switch from the Codespaces model to a tiny model on your own laptop and keep using the same prompt: "do an EDA analysis." Assess whether you should expect runnable code back.
    - **A:** No. A frontier model can steer itself to a reasonable answer from a vague request, but a small local model often won't give runnable code right away. To get good results from a weaker model you have to talk to it more and be specific, for example: "use ggplot, make a scatter plot using `geom_point` with these two variables and colour it by this." *(00:06:39)*

## 3. Case study: the instructor's lecture-notes prompt

*00:07:20–00:17:02*

- **Q:** A model has produced an analysis, and you ask it in the same chat window whether its results are good, without first deciding what you expected. Critique this way of checking.
    - **A:** It falls short on two counts. Asking a model to judge its own output is fine, but do it in a new chat window so it doesn't read from the earlier conversation. You should also make your own guess about what you expect, or know what you want to see, before you read its verdict. *(00:10:35)*

- **Q:** A faster, smaller model writes your study guide but misses a couple of questions that the biggest model would have caught. Is that trade-off acceptable for a study guide?
    - **A:** It can be. The instructor's standard was whether the output covers enough to help you understand what's going on, and for a study guide a few missing questions are fine, especially with tiered questions. He judged this by comparing the smaller model against the biggest, most expensive model's output as the reference. *(00:15:37)*

## 4. Cherry blossoms: thought process over code ([Report Goals](https://ehsanx.github.io/HDSx/weeks/week10-reporting-publishing/report01-overview-and-goals.html))

*00:19:37–00:25:43*

- **Q:** In a technical interview where ChatGPT is allowed, a candidate pastes the task in, gets working code, and submits it with no follow-up. Assess whether working code shows the interviewer what they need to see.
    - **A:** No. Interviewers now assume you can get working code. They pay attention to what you write in the chat, your follow-up questions, and your thought process, because that is how they gain confidence that a future colleague knows what they're doing. *(00:24:32)*

- **Q:** Asked where to find cherry blossoms, you filter the City of Vancouver tree dataset to cherry trees, plot the dots, and call the analysis finished. Judge whether this meets the standard the class set.
    - **A:** It is "good enough" for an intro homework, where most students would stop, but it falls short of the course's standard. That standard is to take something simple and push it as far as you can, asking what the next follow-up question is. *(00:23:35)*

## 5. Iterating the cherry blossom question: density, streets, routes

*00:25:43–00:32:10*

- **Q:** The real question is which street to walk down for a photo of a road lined with cherry blossoms. Is a map of every individual cherry tree as dots an adequate answer?
    - **A:** No. The question is about density, not the exact location of each tree, and with a dot map you are only eyeballing which street looks good. The analysis needed density per neighbourhood, and then trees per hundred metres of street. *(00:26:57)*

- **Q:** A teammate ranks Vancouver neighbourhoods by the raw number of cherry trees and concludes that downtown is the place to go. Critique the choice of measure.
    - **A:** Raw counts mislead here. Downtown is a large area, so its total says little about how concentrated the trees are. A density measure showed why David Lam Park, a small concentrated spot, and Mount Pleasant stand out. *(00:27:59)*

## 6. The technical talk: verifying the code and naming limitations

*00:34:30–00:41:48*

- **Q:** An AI assistant gives you code that snaps each tree to its nearest street, and it runs without errors. Is that enough to present the street densities built on it?
    - **A:** No. Working code is not the problem; you have to convince yourself and your audience that it does what you think. The instructor had Claude mock up a small example with grey dashed lines showing where each tree was snapped, so he could see the function working. He also recommended testing results in more than one way. *(00:36:52)*

- **Q:** After a week of work, you find that some trees on your "30 densest streets" route had already finished blooming. Is it acceptable to present the analysis now?
    - **A:** Yes, as long as you state the limitation. A better analysis would use blooming streets at a given time, not just dense streets, but there is always a limitation somewhere. Part of the job is deciding how much you can report now and leaving the next step for a later iteration. *(00:41:07)*

## 7. Slides versus report: two audiences ([Report Goals](https://ehsanx.github.io/HDSx/weeks/week10-reporting-publishing/report01-overview-and-goals.html))

*00:42:01–00:44:37*

- **Q:** A group plans to present only its five-minute slide deck, with no written report behind it. During the Q&A, a colleague asks how they mapped trees to streets. Assess the plan.
    - **A:** The plan is weak. The report is the proof document, holding the code and EDA that back up the slides. Without it, the group's likely answer to a detailed question is "I don't know," which is not a good answer at the presentation stage. *(00:44:08)*

## 8. Report components: plots, captions, tables and speaker notes

*00:59:06–01:04:00*

- **Q:** You put your full, multi-sentence figure caption on a presentation slide. Judge this choice.
    - **A:** It's a poor fit. During a presentation the audience should look at the figure or table itself, and no one will read a block of text while you talk. Keep slide captions short and move the full caption into the slide's `::: {.notes}` speaker notes if it helps you, without reading it off robotically. *(01:01:24)*

## 9. Walking through the report template ([Report Template: NHANES Equity Summary](https://ehsanx.github.io/HDSx/weeks/week10-reporting-publishing/report-template.html))

*01:06:29–01:10:55*

- **Q:** For a formal presentation to non-technical stakeholders, a student shows raw R console output of a summary data frame instead of passing it through `kable()`. Is that acceptable?
    - **A:** No. Raw output may look fine to you and your teammates, but non-technical people who see something technical-looking often stop listening because it seems too hard to understand. Turning the output into a table with `kable()` goes a long way. *(01:08:43)*

- **Q:** An AI assistant drafts the sentence: "Lower income significantly increases BMI." Would you put it in your report?
    - **A:** No. Nothing in the report is causal, so don't say one variable causes another; you are only looking at relationships. "Significant" has a technical meaning, and AI models often word things for non-data readers in ways that can be misread as a technical claim. Grading checks for exactly that. *(01:10:29)*

## 10. YAML metadata: format, subtitle, authors, date ([Report Template: NHANES Equity Summary](https://ehsanx.github.io/HDSx/weeks/week10-reporting-publishing/report-template.html))

*01:10:57–01:13:26*

- **Q:** A group types a fixed date by hand into the report header rather than using `date: today`. Which is better here, and why?
    - **A:** `date: today` is better. It stamps the date the report was actually rendered, which the instructor called a reproducible way to date the report. A typed date stays the same however many times the report is re-rendered. *(01:13:11)*

## 11. Bibliography and folder layout ([Citations and Grounding](https://ehsanx.github.io/HDSx/weeks/week10-reporting-publishing/report03-citations-and-grounding.html))

*01:13:26–01:15:00*

- **Q:** A report states that there is already a known correlation between life expectancy and blood pressure, with no citation, and then moves on to its own analysis. Is that acceptable?
    - **A:** No. A claim that doesn't come from your own analysis needs a reference that makes it, because the reader will ask where you got that information. The reference belongs in `references.bib` and the report's reference section, alongside your data source. *(01:14:41)*

## 12. `execute: echo: true` and chunk options

*01:15:06–01:20:09*

- **Q:** To make the report look cleaner, a group sets `echo: false` for every chunk so only the figures and tables appear. Defend or critique this for the written report.
    - **A:** Critique it. The report is the proof document behind the slides. Showing the code with every output lets you answer questions like "where did that number come from?" or "who did you filter out?". For example, the visible `filter()` line shows the histogram covers ages 20 to 80 inclusive. The class set `execute: echo: true` and saw little reason to turn it off. *(01:16:04)*

- **Q:** A teammate sets `message: false` and `warning: false` on every chunk in the report so that no red text ever appears. Judge this.
    - **A:** Too broad. Hiding the start-up messages from `library(tidyverse)` is a valid use, because that red text isn't real output. The instructor's rule was to use these options sparingly, not as a blanket setting. *(01:19:41)*

## 13. Copy-paste pitfalls, `[@key]` and the references section ([Citations and Grounding](https://ehsanx.github.io/HDSx/weeks/week10-reporting-publishing/report03-citations-and-grounding.html))

*01:28:38–01:32:28*

- **Q:** Your Reveal.js slide deck renders without errors, so you submit it without scrolling to the last slide. Is that enough of a check on your references?
    - **A:** No. References are usually assumed to go last and may be added automatically, but possibly without the right header, or running off the slide. Scroll to the bottom of the document and to the last slide to make sure the references are on their own slide. *(01:31:36)*

- **Q:** You paste several BibTeX entries from Google Scholar into `references.bib` by hand and ask your coding agent to fix any syntax problems. Is that a sensible use of the agent, and does a successful fix finish the job?
    - **A:** Asking the agent is sensible; it is one of the easiest things it can do, since curly braces and commas are easy to break when copy-pasting. But "it works" is a separate question from "it works the way you want," so you still check that the result is what you intended. *(01:29:32)*

## 14. Cross-referencing figures

*01:32:35–01:36:38*

- **Q:** A group types "see Figure 2" by hand in the text instead of giving the figure a label and referring to it with `@`. Assess this choice.
    - **A:** Using a label is better. Quarto computes figure numbers on the fly in order of appearance, so moving figures around needs no manual renumbering, as it would in Word or Google Docs. Each label must be unique, or rendering fails with an error about multiple reference labels with the same name. *(01:35:00)*

- **Q:** A student puts all the report's code into one giant chunk to keep things simple. Judge this practice.
    - **A:** Poor practice. Multiple chunks are fine and recommended in computational documents: one giant chunk makes it hard to run pieces of it or inspect an intermediate result when something needs fixing. Separate chunks also keep each figure, its caption and its label together. *(01:34:04)*

## 15. Documenting your AI use ([Report Structure](https://ehsanx.github.io/HDSx/weeks/week10-reporting-publishing/report02-report-structure.html))

*01:36:58–01:41:18*

- **Q:** A group's AI-use note says only: "We used GitHub Copilot to write the code." Does this meet the course's standard?
    - **A:** No. You should say how you used AI and what you changed from the original code. Above all, document how you know the code or other AI output is actually correct. A good rule of thumb is a comment on almost every code chunk, because the time saved by generating code should go into confirming it is correct. *(01:40:28)*

---

- prompt: prompt-recall-5-evaluate.md @ a4a33f4
- prompt-hash: 2db01fac3469
- model: claude-opus-5-5 (requested: opus)
- backend: claude
- inputs: transcript-plaud.md, materials.md
- notes-input: notes-class-main--claude-opus-5-5.md @ 198986c3a90a
- generated: 2026-12-02
