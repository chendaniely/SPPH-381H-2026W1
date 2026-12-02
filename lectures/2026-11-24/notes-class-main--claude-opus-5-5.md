# Turning an analysis into a reproducible Quarto report

Date: 2026-11-24

Instructor: Daniel Chen

## Summary

The session opened with a long discussion of what AI actually costs to run. Running a large open-weight model such as Qwen locally takes expensive GPU hardware. A university would need roughly one machine per student, because everyone works right before the deadline. That is why the course depends on GitHub Codespaces for access to frontier models, and why students should not expect UBC to provide free compute. Smaller models can still be useful, but they need far more guidance in the prompt. The instructor showed this with his own prompt for turning lecture transcripts into tiered question-and-answer study guides, built using Bloom's taxonomy and refined over many iterations. His central point was that writing code is now cheap. What matters is analysing the output, knowing what you want, and steering the model towards it.

He then used his Vancouver cherry blossom project to model an iterative thought process. It began with "filter the city's tree dataset for cherry blossoms". It then moved through tree density by neighbourhood, snapping trees to their nearest street, ranking the 30 densest streets, and routing a walk or run between them. It ended with a limitation he found in person: blooming times differ, so some of the trees on his route were already finished. He showed the same project two ways. A short image-driven blog post suits a general audience, and a 99-slide Reveal.js technical talk shows the code. This framed the course's two final deliverables: the slide deck from last week, for a non-technical audience, and this week's written report, the "proof document" that backs it up.

After logistics (the M3 peer review was replaced by a 30-minute one-on-one with the instructor), the second half covered the mechanics of the Week 10 report template:

- the six-section structure;
- `kable()` for presentable tables;
- avoiding causal and "significant" language;
- YAML metadata such as `subtitle`, `author` and `date: today`;
- `bibliography: references.bib` with everything in one folder;
- `execute: echo: true` so every result shows its code;
- BibTeX keys from Google Scholar or Zotero, cited with `[@key]`;
- Quarto cross-references for figures;
- documenting AI use and how its output was checked.

Students then began Assignment 9 by copying the template and working through each section.

## Key takeaways

- Writing code is no longer the hard part; your thought process, your follow-up questions, and how you verify the output are what you are judged on.
- Smaller or local AI models can still do the work, but only if you give them much more specific instructions, which means you must know what output you want.
- The slide deck is the short, non-technical story; the report is the technical proof document with all the code, tables and checks behind every claim.
- Set `execute: echo: true` in the report's YAML so every output appears with the code that produced it.
- Cite sources with `[@key]` matching an entry in `references.bib`, and refer to figures by their unique label so Quarto numbers them automatically.
- Never overclaim: describe relationships rather than causes, and avoid technical words like "significant" unless you mean them statistically.
- Document how you used AI and how you checked that its code or text was correct.

## Knowledge Points

### 1. The cost of running AI models

*00:00:00–00:05:13*

- **Open-weight models**: models whose weights can be downloaded and run on your own hardware, such as Qwen (versions 3.6 and 3.8 appear in the instructor's notes). The instructor noted that many open-weight models come from China, while North American labs mostly keep theirs closed.
- **Hardware cost**: the instructor bought a machine of almost CA$10,000 to run models locally. The biggest Qwen models need several such machines, about $50,000, just to hold one model, and that is for using the model, not training it.
- **Peak demand problem**: students work in the hours before a deadline, so a shared server must handle everyone at once. That means roughly one machine per student for 200 students, plus power, maintenance and upgrades as hardware goes obsolete.
- **Where UBC compute comes from**: some departments, such as computer science clusters or the DSI 100 course server, offer models. These are likely to be smaller models shared among many users.
- **Why Codespaces matters**: this course relies on GitHub Codespaces giving students access to frontier models. Nothing stops Microsoft from withdrawing that if it becomes too expensive.

> [!WARNING]
>
> Don't expect UBC to give you free AI compute or tokens; the course depends on Codespaces continuing to provide model access.

### 2. Working with smaller models: prompting matters more

*00:05:13–00:07:20*

- **Smaller models think less well**: they can often still do the work, but you must put much more effort into guiding them.
- **Frontier models can guide themselves**: with the model available in Codespaces, a vague request like "do an EDA" (exploratory data analysis, a first look at the data) usually produces something reasonable.
- **Be specific**: with a weaker model, say exactly what you want. For example: "use ggplot, make a scatter plot with `geom_point()` using these two variables, and colour it by this one."
- **Local models**: a tiny model running on your own computer may not give runnable code on the first try.

> [!WARNING]
>
> If you run a small model locally, be prepared for it not to give you runnable code immediately; you will have to talk to it much more.

### 3. Case study: the instructor's lecture-notes prompt

*00:07:20–00:17:02*

- **The project**: the instructor records lectures, then processes the transcripts through an LLM (large language model) to generate notes. This is the same activity as talking to the model in Codespaces.
- **Question-and-answer format**: instead of only a summary, he asks the model to turn the lecture into questions and answers. Answering questions is active studying, unlike passively reading notes.
- **Tiered questions (Bloom's taxonomy)**: questions are split into five levels, from basic recall to higher-order tasks such as "differentiate between". The prompt lists the verbs to frame each level around. That idea came from his own knowledge of teaching, not from the model.
  - The highest level has few questions because dense, high-level questions are harder to generate.
- **Iterating on the prompt**: Claude wrote the first draft. Each rule added later, including the exact output format and indentation, came from output that wasn't what he wanted. The "before you answer" checklist exists because the smaller Qwen 3.6 kept missing things.
- **Benchmarking a cheaper model**: he treats the biggest, most expensive model's output as the reference answer. He then keeps adding prompt scaffolding until the faster model gets close. Qwen 3.6 runs about four times faster than 3.8 on his machine, but he thinks he is near the limit of what 3.6 can do.
- **Reviewing output in a fresh chat**: it is fine to open a new chat window and ask the model to critique its own results, so it isn't influenced by the earlier conversation. You should still form your own expectation first.
- **The course's core loop**: analyse the output, know what you want, and guide the model. He didn't write any of the prompt by hand, but he knows what is going on in it.

### 4. Where the course is heading

*00:17:11–00:19:30*

- **End of term**: only about two more lectures remain, this week and possibly next. The rest of the syllabus is preparation for the final project submission.
- **Late work**: individual assignments and milestone projects that are late are fine. Let the instructor know and he will ask the TA to regrade.
- **The pieces you have**: last week covered Quarto Reveal.js presentations, and this week covers the written report and how it differs from the slides.
- **Posted notes**: lecture notes have been posted to the class repository, with one week still to be added. A Q&A version and the prompts will be posted too.

### 5. Cherry blossoms: thought process over code ([Report Goals](https://ehsanx.github.io/HDSx/weeks/week10-reporting-publishing/report01-overview-and-goals.html))

*00:19:37–00:25:43*

- **Presenting findings responsibly**: when presenting health data, decide which findings the audience should take away, and be upfront about limitations at every step.
- **Open data portal**: the City of Vancouver (which does not include UBC) publishes a public dataset of every tree it has planted, with species and location. It is like the public datasets students have used.
- **First pass**: with tidyverse's `filter()`, keep only cherry blossom trees and map them. But "cherry blossom" is not a species name. He had to guess which of about ten species count, such as flowering cherries and Japanese cherries, while excluding plums.
- **Where most people stop**: in an intro course, nearly every student would stop at this "good enough" map. The lesson is to push a simple question further.
- **Interviews today**: technical interviews may let you use ChatGPT. Interviewers assume working code is easy. They watch what you type into the chat, how you follow up, and how you think. In a hospital without ChatGPT, asking questions or using Stack Overflow is still fine.

### 6. Iterating the cherry blossom question: density, streets, routes

*00:25:43–00:32:10*

- **One question for one person**: the real question was where to take his mother, who was visiting during blossom season, for photos of a street lined with cherry trees.
- **Density, not locations**: a map of individual dots doesn't answer "which street?". Neighbourhood polygons (geospatial shapes) from the city let him compare density by neighbourhood. Mount Pleasant ranked highest by density, while David Lam Park, home of the cherry blossom festival, is a small concentrated spot inside large downtown.
- **Streets from OpenStreetMap**: he joined the tree points to OpenStreetMap street segments, which were already broken up at intersections. He then calculated trees per 100 metres and kept the top 30 densest streets. David Lam Park came out first, which made sense.
- **Keep iterating**: with the top points in hand, he routed walking, running (about 34 km) and biking paths between them.
- **Audience-specific output**: for a tourist, the final walking map from the West End to Granville Island is what matters, not the analysis underneath.

### 7. Follow-up questions and telling a story with images

*00:32:17–00:34:30*

- **Main course takeaway**: after any analysis, ask what the next follow-up question is and what you could look into more deeply.
- **Burrito example**: someone logged every burrito they ate for five years (tortilla size, corn vs. flour, ingredients, cost). They used serious statistics, such as a PCA projection, to ask what makes a good or cost-effective burrito.
- **Images as a story**: the blog post's five images could become a 5–10 minute talk. The story runs from all trees, to density, to neighbourhoods, to streets, to a route.
- **Captions**: he admitted his own captions were weak, and students will be asked to do better.

### 8. The technical talk: verifying the code and naming limitations

*00:34:30–00:41:48*

- **Same tools as the class**: the technical version is a 99-slide, almost two-hour Reveal.js talk, built with the same Quarto stack as the course. It shows the pipeline, data files and code.
- **The core data-cleaning step**: trees aren't planted on the street line, so each tree had to be assigned to its nearest street. Geospatial functions for this already exist, a "snap to nearest" or nearest-feature function. The key step was learning that such a function existed.
- **Prove it to yourself**: he asked Claude to mock up a small example, with dotted grey lines showing where each tree was snapped. That let him see the function did what he thought. Working code is not the same as correct code.
- **Test in multiple ways**: because code is cheap, check results regularly and try another approach to confirm you get the same answer.
- **Knowing techniques lets you prompt for them**: routing through all the points is the travelling salesman problem. If you've never heard of a technique, you can't ask the model for it.
- **A real limitation**: running his route, he found trees in Queen Elizabeth Park in bloom but trees in East Van already finished. A better analysis would use only the streets blooming at a given time. After a week of work he stopped and reported the limitation.

> [!WARNING]
>
> Just because the code runs doesn't mean it does what you think. Build a small example or visual check to convince yourself and your audience that it is correct.

### 9. Slides versus report: two audiences ([Report Goals](https://ehsanx.github.io/HDSx/weeks/week10-reporting-publishing/report01-overview-and-goals.html))

*00:42:01–00:44:37*

- **Slide deck (last week)**: high-level and time-bound (five minutes) for a general audience. You talk through the images and tables from your analysis.
- **Written report (this week)**: includes all the proof, code and EDA that back up the slides.
- **Why you need the proof document**: in Q&A, a colleague working on similar data may ask detailed questions, such as how you mapped a tree to a street. "I don't know" is not a good answer.
- **Why Quarto**: it makes it easy to show code and its output while telling a story at the same time.
- **Class time**: much of today was set aside for working on this portion and pulling the pieces together.

### 10. One-on-one meetings replace the M3 peer review

*00:44:44–00:52:31*

- **What changed**: a Canvas peer-review discussion was never set up, so the instructor will act as every group's peer. Everyone gets the peer-review points, a default of five.
- **How to book**: the announcement sent the day before has a link for a 30-minute one-on-one. At least one group member books a time, and the instructor sends a Zoom link.
- **Who attends**: at least one person per group. Two is a good number so one can take notes for the other, and everyone is ideal.
- **Come prepared**: at the start of the call, be able to answer the orienting question in the course materials and catch him up on your context quickly. If you can't answer it yet, work on that. Technical problems can be fixed in the meeting too.
- **No final exam**: the course ends on the last day of classes, and grading is done afterwards with the TA. If you have kept up with the assignments, all the pieces already exist.

### 11. Report components: plots, captions, tables and speaker notes

*00:59:06–01:04:00*

- **What you already have**: from past assignments you should have a plot with a well-written caption and a descriptive summary table.
- **`kable()`**: a function from the `knitr` package that prints a data frame as a nicely formatted table instead of raw R output.
- **Shorter captions on slides**: the audience should look at the figure, not read text. Keep slide captions short and move the full caption elsewhere.
- **Speaker notes in Reveal.js**: a `::: {.notes}` block (three colons, curly brace, `.notes`, then closing `:::`) adds notes for each slide. They appear in presenter view, so a full caption can live there. Don't read it robotically.
- **Slides vs. report prose**: slides use bullet points and short sentences that fit on screen. The report has full prose.

### 12. Six-section structure ([Report Structure](https://ehsanx.github.io/HDSx/weeks/week10-reporting-publishing/report02-report-structure.html))

*01:04:00–01:05:37*

- **Minimum six sections, and about six slides**: question, data source, methods, results, limitations, and the reproducibility and AI-use note. The structure works for both the report and the presentation.
- **Be clear about**: your question, where the data came from, what you did, and what the results are. Descriptive statistics belong in the results.
- **Flexible ordering**: there is no strict structure, as long as you tell a story that covers these parts.
- **Table-of-contents slide**: optional. The instructor prefers to start with a motivation slide and use large section cards. A table of contents you delete later is fine if it helps you start.

### 13. Walking through the report template ([Report Template: NHANES Equity Summary](https://ehsanx.github.io/HDSx/weeks/week10-reporting-publishing/report-template.html))

*01:06:29–01:10:55*

- **Purpose**: combine the code scattered across your homework into one report with fluid prose that runs from top to bottom.
- **Code chunks**: you should be able to read them. Extra data checks are optional, but reading in the data must work.
- **Raw output vs. `kable()`**: even master's students dump raw code output into presentations. Non-technical audiences often stop listening when something looks technical. Turning raw R output, including regression output from a biostatistics course, into a table goes a long way.
- **Nothing is causal**: you are describing relationships between variables, so state findings carefully.
- **Watch the word "significant"**: AI tools write for non-data readers and may use everyday words with technical meanings. Grading checks whether what you say could be misread as a technical claim.

> [!WARNING]
>
> Don't overclaim. Nothing in your report is causal, so don't say one variable causes another. Avoid words like "significant" that have a technical statistical meaning. AI-drafted sentences often slip these in.

### 14. YAML metadata: format, subtitle, authors, date ([Report Template: NHANES Equity Summary](https://ehsanx.github.io/HDSx/weeks/week10-reporting-publishing/report-template.html))

*01:10:57–01:13:26*

- **YAML header**: the block between `---` lines at the top of a `.qmd` file. It controls how the document renders.
- **`format`**: homework so far rendered to both HTML and PDF. Last week added `revealjs`, which is still an HTML file but displays as slides.
- **Metadata fields**: `subtitle` (your analysis in a few words) and `author` (all teammates) appear in the report header. In Reveal.js they fill the title slide.
- **`date: today`**: stamps the date the report was rendered, a reproducible way to date it.

### 15. Bibliography and folder layout ([Citations and Grounding](https://ehsanx.github.io/HDSx/weeks/week10-reporting-publishing/report03-citations-and-grounding.html))

*01:13:26–01:15:00*

- **Keep it in one folder**: at this level, keep the report, slides and `references.bib` in the same folder.
- **Relative path**: because `references.bib` sits next to the report, write `bibliography: references.bib` with no `../` "sequence of dots". The textbook's general example uses `../../references.bib` for a file two levels up.
- **What to cite**: at least your data source. Any claim from outside your analysis, such as an existing correlation between life expectancy and blood pressure, needs its own reference.
- **Rendered output**: the references section is generated at the end of the document.

### 16. `execute: echo: true` and chunk options

*01:15:06–01:20:09*

- **Show code with output**: the report is the proof document. If someone asks where a number came from or who was filtered out, you can point to the code and its result.
- **`execute`**: a YAML key that sets options for every code chunk. `echo: true` means "give me back the code I typed", like an echo in a room, so the code is shown above its output.
- **Example**: someone asks which ages the histogram covered. The visible filter line answers it: people aged 20 to 80 inclusive.
- **Per-chunk overrides**: any chunk can set `echo: false`, but there is little reason to in this class.
- **`message` and `warning` set to false**: the template's setup chunk uses these to hide the red start-up text from `library(tidyverse)`. That text is messages, not output.
- **Report vs. slides**: the report is for a technical audience and the slides are not, so code display is for the report only.

> [!WARNING]
>
> Turning off messages and warnings hides information. Use it sparingly, for cases like package start-up text, and not to hide problems.

### 17. Citation keys, Google Scholar and reference managers ([Citations and Grounding](https://ehsanx.github.io/HDSx/weeks/week10-reporting-publishing/report03-citations-and-grounding.html))

*01:20:14–01:22:20*

- **Citation key**: the name given to an entry in the `.bib` file, here `cdc-nhanes`. It can be anything, even "pizza". Usually it combines author, year and a keyword.
- **Citing in text**: the data source section refers to the entry by its key, and the full reference appears in the references section.
- **Google Scholar**: the Cite button has a BibTeX export that gives the exact text to paste into `references.bib`. You can rename its key.
- **Reference managers**: in practice you'd use one, such as Zotero (the instructor showed his dissertation library). It exports `.bib` files. In this class you edit `references.bib` by hand.

### 18. Copy-paste pitfalls, `[@key]` and the references section ([Citations and Grounding](https://ehsanx.github.io/HDSx/weeks/week10-reporting-publishing/report03-citations-and-grounding.html))

*01:28:38–01:32:28*

- **Fragile syntax**: when pasting BibTeX entries, the curly braces and commas matter.
- **Let the agent fix syntax**: ask your coding agent to check `references.bib` for syntax problems. It can also make reasonable, consistent citation keys, such as Zotero-style first author, year and keyword.
- **Citing**: use square brackets and the `@` sign, as in `[@cdc-nhanes]`. The key must match the `.bib` entry exactly.
- **Check where references land**: in the HTML report, a horizontal rule and a references heading were added automatically. In slides, last week required a special references heading. Scroll to the end of the report and the last slide to make sure references don't run off a slide.

> [!WARNING]
>
> When copying BibTeX, a missing curly brace or comma will break your citations. Check the syntax, or ask your coding agent to.

### 19. Cross-referencing figures

*01:32:35–01:36:38*

- **Source**: the Quarto documentation has a page on cross-references.
- **Label and caption in the chunk**: options at the top of a code chunk give the figure a label and a caption. The caption then appears beneath the figure.
- **Many small chunks are good practice**: for example, one chunk for the table and its output, or saving a plot to a variable (the docs example uses `cars`) and printing it. Small chunks are easier to rerun and inspect, and keep figure, caption and label together.
- **Referring to a figure**: in text, use `@` plus the label, the same way you cite a reference. Quarto inserts the figure number.
- **Automatic renumbering**: numbers follow the order figures appear, so moving figures needs no manual renumbering, unlike Word or Google Docs. In HTML, hovering over a reference shows a preview.

> [!WARNING]
>
> Every figure label must be unique. A duplicate label makes rendering fail with an error about multiple reference labels with the same name.

### 20. Documenting your AI use ([Report Structure](https://ehsanx.github.io/HDSx/weeks/week10-reporting-publishing/report02-report-structure.html#reproducibility-and-ai-use))

*01:36:58–01:41:18*

- **Which tool**: most likely GitHub Copilot in ask or agent mode, the default. Its auto mode switches models, such as Haiku or a GPT model, so naming the exact model isn't required.
- **What to record**: in the final report, commit messages or code comments, say how you used AI, what you changed, and how you proved it worked. A good rule of thumb is a note for almost every code chunk.
- **Show the before and after**: a reviewer needs the original AI code and how you modified it. The template's tidyverse loading was once separate `library()` calls for packages like dplyr and readr. An AI pass plus manual cleanup consolidated them.
- **Check correctness**: make sure the code is readable and the logic is sound, and document how you checked the output.
- **Why it matters**: senior colleagues used to review a junior's code. Now that code is easy to generate, the time saved should go into confirming it is correct.

### 21. Starting the assignment

*01:41:21–01:41:56*

- **Lecture ends about halfway through class**: the rest of the time is for working on the assignment.
- **First step**: copy almost all of the template into your submission, then go through it section by section.
- **Make sure the pieces are in place**: a figure, a table, citations and limitations.
- **Help available**: ask about the technical bits covered today (YAML, citations, cross-references, echo) during work time or in the one-on-one.

## Not reached in class

- [Private Preview](https://ehsanx.github.io/HDSx/weeks/week10-reporting-publishing/report04-private-preview.html)

## Code from class

### Report YAML header

Textbook: [Standalone YAML](https://ehsanx.github.io/HDSx/weeks/week10-reporting-publishing/report-template.html#standalone-yaml)

```yaml
---
title: "NHANES Equity Summary"
format: html
bibliography: references.bib   # same folder as the report, so no ../ needed
execute:
  echo: true                   # show every chunk's code with its output
---
```

The textbook's template header has the first three fields. The class added `execute: echo: true`. The instructor also described adding a `subtitle`, an `author` for each teammate, and `date: today`. Slide decks use `format: revealjs`.

### Loading the data

Textbook: [Data Source](https://ehsanx.github.io/HDSx/weeks/week10-reporting-publishing/report-template.html#data-source)

```r
library(tidyverse)
library(knitr)        # for kable()

candidate_paths <- c(
  "examples/nhanes-equity/data/nhanes_equity_v6.csv",
  "../../examples/nhanes-equity/data/nhanes_equity_v6.csv"
)

data_path <- candidate_paths[file.exists(candidate_paths)][1]   # first path that exists
if (is.na(data_path)) {
  stop("Could not find examples/nhanes-equity/data/nhanes_equity_v6.csv")
}

nhanes <- read_csv(data_path, show_col_types = FALSE)
```

In the template, this chunk has messages and warnings turned off, which hides the start-up text from `library(tidyverse)`.

### Restricting ages and showing a table with `kable()`

Textbook: [Methods](https://ehsanx.github.io/HDSx/weeks/week10-reporting-publishing/report-template.html#methods)

```r
analysis_df <- nhanes |>
  filter(Age >= 20, Age <= 80)     # adults 20 to 80 inclusive

missingness <- analysis_df |>
  summarise(
    rows = n(),
    missing_bmi = sum(is.na(BMI)),
    missing_income = sum(is.na(IncomeGroup)),
    missing_age = sum(is.na(Age))
  )

kable(missingness, caption = "Missingness check for key report variables.")  # pretty table, not raw output
```

The instructor pointed to the `filter()` line as how a reader can answer "what ages did you look at?". He also pointed to `kable()` as the way to avoid showing raw R output.

### Citing a source in text

Textbook: [Citation Workflow](https://ehsanx.github.io/HDSx/weeks/week10-reporting-publishing/report03-citations-and-grounding.html#citation-workflow)

```markdown
The NHANES classroom example is derived from CDC/NCHS NHANES public-use data [@cdc-nhanes].
```

### Speaker notes on a Reveal.js slide

```markdown
::: {.notes}
Full figure caption or talking points go here; they show only in speaker view.
:::
```

## Questions

- **Q:** (question inaudible) A student asked about the peer-review part of the milestone, and whether it was supposed to happen on a Canvas discussion board.
  **A:** The peer-review discussion was never set up in Canvas. Students should not post on a discussion board, because there is no other team to review. Instead, booking the 30-minute one-on-one counts as the peer review, with the instructor as the peer.
- **Q:** A student said a meeting with the instructor on Monday would not leave enough turnaround time to submit the peer-review assignment afterwards.
  **A:** That assignment is being dropped, and nothing needs to be submitted. The 30-minute meeting replaces it, and everyone gets the default five points. The syllabus will be updated.

## Assignments

- [ ] Book a 30-minute one-on-one Zoom meeting for your group using the link in the instructor's announcement. At least one member should attend, ideally two. Come able to answer the orienting question and summarise your project's context. This replaces the [M3 - Project Update](https://ehsanx.github.io/HDSx/milestones/m3-project-update/README.html) peer review; no separate submission is needed.
- [ ] [Assignment 9: Reproducible Report](https://ehsanx.github.io/HDSx/assignments/assignment09-reporting/README.html): copy the report template into your submission and work through each section. Include a code-generated table and figure, citations through `references.bib`, limitations, and a note on how you used and checked AI.

## Textbook

- [Week 10: Writing & Publishing Reports](https://ehsanx.github.io/HDSx/weeks/week10-reporting-publishing/): this week's overview, moving from last week's slides to a reproducible report.
- [Report Goals](https://ehsanx.github.io/HDSx/weeks/week10-reporting-publishing/report01-overview-and-goals.html): why the report differs from slides; it is the audit trail behind the presentation.
- [Report Structure](https://ehsanx.github.io/HDSx/weeks/week10-reporting-publishing/report02-report-structure.html): the six sections the report and slides should cover, including the AI-use note.
- [Report Template: NHANES Equity Summary](https://ehsanx.github.io/HDSx/weeks/week10-reporting-publishing/report-template.html): the template walked through in class (YAML, data loading, age filter, `kable()` tables).
- [Citations and Grounding](https://ehsanx.github.io/HDSx/weeks/week10-reporting-publishing/report03-citations-and-grounding.html): the `bibliography:` field, `references.bib`, and `[@cdc-nhanes]` citations.
- [Assignment 9 and M3](https://ehsanx.github.io/HDSx/weeks/week10-reporting-publishing/report05-assignment-a9-and-m3.html): how the report work connects to Assignment 9 and the M3 milestone.
- [Assignment 9: Reproducible Report](https://ehsanx.github.io/HDSx/assignments/assignment09-reporting/README.html): the assignment students began at the end of class.

---

- prompt: prompt-notes.md @ 47ff9ea
- prompt-hash: d3f96f95a529
- model: claude-opus-5-5 (requested: opus)
- backend: claude
- inputs: transcript-plaud.md, materials.md
- generated: 2026-12-02
