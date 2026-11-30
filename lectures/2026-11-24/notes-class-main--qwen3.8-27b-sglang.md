# Week 10: Writing a Quarto Report – Template Walkthrough and Reporting Best Practices

Date: 2026-11-24

Instructor: Daniel Chen

## Summary

This session opened with a discussion of why the course relies on GitHub Codespaces for AI access: the instructor explained that frontier models like Qwen 3.8 require expensive GPU hardware (roughly $10,000 CAD per machine), so a 200-student class cannot realistically get dedicated compute from the university. The class therefore uses the models available in Codespaces, and the skill emphasis shifts from writing code to *guiding* a model's output – iterating on prompts, checking results, and knowing what you want to see. A fast but weaker model (Qwen 3.6, roughly 4× faster than 3.8 on his machine) needs more scaffolding in the prompt; a stronger model can get away with fewer instructions.

The instructor then walked through a full example from a blog post he wrote – locating cherry blossoms in the City of Vancouver – to illustrate an iterative thought process: starting with a simple `filter()` on a tree dataset, then moving from individual tree locations to neighbourhood-level density, then mapping trees to street segments via a "snap to nearest" geospatial function, computing trees-per-100-metres per street, ranking the top 30 densest streets, and finally routing a walking path using the travelling-salesman problem. The key lesson: "your thought process matters more than the actual code that you write." He contrasted the 5-minute public talk (a few images, no code) with a 99-slide technical talk (all code, all proof), and said the course is training students to produce both: a short slide deck for a non-technical audience and a written Quarto report that contains every code chunk, table, figure, and citation so a technical reviewer can trace any number back to its source.

The second half of the session was a hands-on walkthrough of the Week 10 report template. The instructor covered the YAML header fields (`title`, `subtitle`, `author`, `date`, `format`, `bibliography`, `execute: echo: true`, `message: false`, `warning: false`), the use of `kable()` to produce formatted tables instead of raw data-frame output, BibTeX citations via `references.bib`, figure cross-referencing with Quarto labels, and the expectation that every code chunk be documented with a comment explaining what AI assistance was used and how the output was verified. He also announced that the planned peer-review discussion board is cancelled; instead, each group books a 30-minute one-on-one meeting with him (at least one, ideally two, students attending), which counts as the peer-review component worth 5 points. No submission is required for the meeting itself.

## Knowledge Points

### 1. AI models, compute, and the "code is cheap" principle

- **Qwen models**: Open-weight large language models originating primarily in China. The instructor runs Qwen 3.6 and 3.8 locally. Qwen 3.6 runs roughly **4× faster** than 3.8 on his single-GPU machine but produces weaker output, so he compensates with longer, more scaffolded prompts.
- **Open-weight model**: A model whose weights are publicly available and can be deployed locally, as opposed to a closed API-only model. Qwen is an example.
- **GPU / compute cost**: A single machine capable of running a large model costs on the order of **$10,000 CAD**. Some of the largest Qwen models need multiple machines just to hold the model in memory. This is why UBC does not provide per-student AI compute for this course.
- **GitHub Codespaces**: The cloud development environment the course uses to give students access to frontier AI models (via Copilot). The instructor noted he is "glad that CodeSpaces is working for the four months that this class is running" and acknowledged that Microsoft could discontinue the arrangement at any time.
- **"Code is cheap"**: The instructor's framing for the whole course. Writing working code is no longer the hard part; the hard parts are *thinking through the problem*, *guiding the AI's output*, and *verifying that the result is correct*. In a job interview, the interviewer is watching what you type into the chat and how you follow up, not whether the code runs.
- **Prompt scaffolding for weaker models**: When using a smaller/faster model, you must give it more explicit rules – e.g., "use `ggplot()`, make a scatter plot with `geom_point()`, colour by this variable" – rather than a vague "do an EDA analysis." The instructor iteratively refines prompts by comparing each model's output against a reference answer (the best model's output) and adding missing rules.
- **Bloom's taxonomy**: A framework classifying cognitive levels from basic knowledge to higher-order thinking. The instructor uses it to structure the Q&A questions he generates from lecture transcripts, so the study material covers multiple difficulty levels rather than only recall questions.
- **New-chat for self-review**: The instructor recommends opening a *new* chat window and pasting in the results to ask "what do you think?" so the model does not read its own previous context and can evaluate the output more independently.

### 2. Cherry-blossom analysis: an iterative thought-process example

The instructor walked through a blog post (published March, made local news) as a concrete example of how a simple question can expand through successive refinements. No code was shown live; the examples below are described in the transcript.

- **Starting question**: "Where can I find cherry blossoms in Vancouver?" (His mother was visiting; he needed one good spot.)
- **City of Vancouver open data portal**: A public dataset listing every tree planted in the city, with species and location. UBC is not part of the City of Vancouver, so the dataset covers the municipal area.
- **Species names**: Cherry-blossom trees are not literally called "cherry blossom" in the data. They appear under names like *Japanese flowering cherry*, *Japanese cherry*, *flowering cherry*, etc. The instructor had to guess which ten species to include, excluding plum-blossom trees.
- **`filter()`**: The tidyverse function used to subset the tree data to the candidate cherry-blossom species.
- **From points to density**: A scatter plot of individual tree locations does not answer "which street should I walk on?" The question shifts to *density* of cherry blossoms per area.
- **Neighbourhood polygons**: The City of Vancouver publishes polygon boundaries for every neighbourhood. Aggregating tree counts to neighbourhood level revealed that **Mount Pleasant** had a high count, but so did downtown – yet downtown is a large area, so the *density* is lower. **David Lam Park** (where the Cherry Blossom Festival is held) is the single most densely packed spot.
- **OpenStreetMap (OSM)**: A crowd-sourced map data source providing street geometry (line features). The instructor used OSM street data to get the actual street segments.
- **"Snap to nearest" / "nearest feature"**: A geospatial function that takes a point (a tree) and assigns it to the closest line feature (a street segment). Trees are not plotted on top of the street centreline, so this step associates each tree with a street. The instructor asked an AI assistant to write a small mock-up with a dotted line showing the snapping so he could visually verify it was working.
- **Trees per 100 metres per street segment**: After snapping, each street segment (between two intersections) gets a density score. Sorting descending gives the **top 30 densest streets** – the "street flanked by cherry blossoms" he was looking for.
- **Travelling-salesman problem (TSP)**: A routing problem – given a set of points, find the shortest path that visits all of them. Used to generate a walking/running/biking path that covers the top cherry-blossom streets. The instructor mentioned a ~34 km route.
- **Limitation – blooming times**: He tested the route in person and found that some "cherry blossoms" (e.g., in East Vancouver) were not actually blooming on the same day as others. The fix would be to filter by *currently blooming* trees rather than all cherry-blossom trees, but he stopped there: "there's always a limitation somewhere."
- **Two audiences, two products**:
  - **Public/tourist talk**: 5–10 minutes, a handful of images (the map, the walking route, the top streets). No code. "If my audience was the mass public… this is the thing that actually matters."
  - **Technical talk**: 99 slides, roughly two hours, all code, all geospatial logic, the snap-to-nearest proof, the TSP routing. Uses the same Reveal.js / Quarto stack the students are learning.

### 3. Report vs. slide deck: two audiences, two documents

- **Slide deck (Reveal.js)**: Aimed at a **non-technical** audience. Time-boxed to about **5 minutes**. Captions are short; the audience looks at the figure, not the text. Full caption text can be moved into **speaker notes** so the presenter has it but the audience does not.
  - Speaker notes in a Quarto Reveal.js document use the div:
    ```text
    ::: {.notes}
    Your notes here – visible only in the presenter's speaker view.
    :::
    ```
  - Slide text should use short, larger sentences that fit on screen; avoid walls of text.
- **Written report (Quarto HTML/PDF)**: Aimed at a **technical** audience (a colleague, a reviewer, a future-you). Contains every code chunk, every table, every figure, the full captions, the citation list, and a limitations section. The report is the "proof document" that backs up the slide deck: if someone asks "where did that number come from?" or "who did you filter out?", the report has the code and output to answer.
- **Minimum six sections** (also the minimum six slides in the deck):
  1. Question
  2. Data source
  3. Methods
  4. Results (includes descriptive statistics)
  5. Limitations
  6. Reproducibility and AI-use note
- **Table of contents slide**: Optional. The instructor does not use one; he starts with a "motivation" slide. If a student finds a TOC helpful as a scaffold, they can include it and delete it later.
- **Do not dump raw code output** in a presentation. Even among technical peers, unformatted data-frame output or raw R console output makes non-technical audience members stop listening. Use `kable()` or another formatting function to present tables cleanly.

### 4. Quarto report template: YAML metadata and chunk behaviour

The Week 10 template (`report-template.qmd`) is the starting point for Assignment 9. The instructor walked through its YAML header and the key chunk options.

- **YAML header fields**:
  - `title`: the main title.
  - `subtitle`: a one-line description of the analysis.
  - `author`: one or more names (all group members).
  - `date: today`: renders the current date automatically, giving a reproducible timestamp.
  - `format`: `html` for the report; `revealjs` for the slide deck. Earlier assignments used both HTML and PDF.
  - `bibliography: references.bib`: tells Quarto where to find the BibTeX file. If the `.bib` file is in the **same folder** as the `.qmd`, no path prefix is needed.
  - `execute: echo: true` (nested under `execute`): causes every code chunk to display its source code in the rendered report, alongside the output. This is the default expectation for the report.
  - `message: false` and `warning: false`: suppress the "red text" (package-loading messages and warnings) that appears when you run `library(tidyverse)` or similar. The instructor said to use these sparingly – they are appropriate for `library()` calls that produce no useful output, but do not hide warnings that matter.
- **Per-chunk overrides**: You can turn off `echo` for an individual chunk with `echo: false` in that chunk's options, if the code is not needed for the narrative.
- **Multiple code chunks are fine and preferred**: The instructor emphasised that you do not need one giant chunk. It is good practice to have separate chunks for data loading, a table, a figure, etc. This makes debugging and reading easier.
- **`kable()`**: A function (from the `knitr` package) that renders a data frame as a formatted table in the output document. The instructor contrasted it with the raw data-frame printout: "It goes a really long way with people." Use it for every table in the report.
- **Rendering**: Use **Quarto: Render Document** from the Command Palette (`Ctrl+Shift+P` / `Cmd+Shift+P`), or run `quarto render <file>` in the terminal. **Always name the file** – a bare `quarto render` rebuilds the entire project.

### 5. BibTeX citations and the reference workflow

- **`references.bib`**: A plain-text file containing citation entries. In this course, students edit it by hand. In practice, a reference manager like **Zotero** can export BibTeX entries.
- **Adding a citation in the `.qmd`**: Use the syntax `[@citation-key]`, e.g. `[@cdc-nhanes]`. The key must match the key in the `.bib` file exactly.
- **Getting the BibTeX text**: On Google Scholar, click the **"Export to BibTeX"** button under the paper's citation. On Zotero, right-click a reference and export to BibTeX. Paste the entry into `references.bib`. Be careful with curly braces and commas when copy-pasting; if the syntax breaks, the instructor suggested asking your AI assistant to "fix syntax problems" in the file.
- **Auto-generated reference section**: When you render the report, Quarto appends a "References" section at the bottom listing all cited works. In a slide deck, the references may appear on the last slide or as a separate section – the instructor noted that in the slide deck a special `# References` heading may be needed, whereas in the HTML report the section is added automatically with a horizontal rule.
- **Citation key naming**: Typically follows a pattern like first-author-last-name + year + keyword (e.g., `cdc-nhanes`). The key can be anything as long as it is consistent between the `.bib` file and the `@` references in the text.

### 6. Figure cross-referencing in Quarto

- **Figure label**: Set in the code chunk metadata that produces the figure. The label travels with the figure, its caption, and its number.
- **Referencing a figure in text**: Write `(@fig-label)` in the prose. Quarto replaces it with the correct figure number (e.g., "Figure 1") and the number is **recalculated automatically** if you move or add figures. You never manually renumber.
- **Duplicate labels**: If two chunks use the same label, Quarto throws a render error: *"multiple reference labels with the same name."* Each figure must have a unique label.
- **HTML hover tooltip**: In the rendered HTML, hovering over a figure cross-reference shows a small tooltip with the label, making it easy to verify the link.
- **Caption placement**: The figure caption goes in the code chunk metadata (or immediately after the plot). In slides, keep the caption very short; in the report, write the full descriptive caption.

### 7. AI-use documentation and grounding

- **Document AI assistance in every code chunk**: As a rule of thumb, include a comment near the code saying what the AI did (e.g., "AI drafted this `ggplot()` call; I changed the fill colour and verified the x-axis labels against the data dictionary"). The course assumes most code is AI-generated, so the comment is about *what you modified and how you verified it*, not about whether you typed the code.
- **Copilot in ask mode**: The default AI tool in the course. The specific model behind Copilot auto-mode (haiku, GPT, etc.) is not stable or easily documented, so the course does not require naming the exact model – just name the tool (GitHub Copilot) and describe your interaction.
- **Verification loop**: The recurring pattern is: AI writes code → you read it → you check the output against the data / expected values → you revise. "Just because the code is working" does not mean it is correct. The instructor demonstrated this with the snap-to-nearest example: he asked the AI to produce a small mock-up with a visual (dotted line) so he could *see* the snapping was correct.
- **Grounding audit**: For Assignment 9, trace at least **three claims** in the report to their evidence (code output, table, figure, citation, or stated limitation). A claim that cannot be traced must be added-evidence, softened, or removed.
  - **What counts as evidence**: a code-generated table or figure, a data-source citation, a methods paragraph, a limitation statement, a reproducibility log.
  - **What does not count**: an AI-generated sentence you have not verified, a visual impression with no source, a claim copied from a website without citation, a dashboard interaction that cannot be reproduced.
- **Avoid causal language**: The analysis in this course is descriptive. Do not say one variable "causes" another. Use "is associated with," "differs by," "varies across."
- **Avoid the word "significant"**: In statistics, "significant" has a precise technical meaning (p-value threshold). In everyday language it means "important." The instructor flagged this as the **biggest common word problem** when writing data reports: a reader may interpret "a significant difference" as a statistical-test result when you only mean a noticeable pattern. Choose words carefully.

### 8. One-on-one meetings replacing peer review

- The planned **peer-review discussion board on Canvas is cancelled**. The instructor had not set up the discussion buttons in time and decided to replace the whole exercise.
- Each group must **book a 30-minute one-on-one meeting** with the instructor via a link in the Canvas announcement. At least **one** student must attend; **two** is recommended so one can take notes.
- The meeting counts as the peer-review component: **default 5 points**, no submission required.
- During the meeting, the group should be able to quickly orient the instructor to their project, answer the question "what are you working on and what do you need?", and walk through the main pieces of their report/slides. Technical issues can be debugged in the meeting.
- The instructor will be grading with the TA offline after the last class; there is **no final exam**.

## Code from class

### Report template: YAML header and chunk options

Textbook: [Report Template: NHANES Equity Summary](https://ehsanx.github.io/HDSx/weeks/week10-reporting-publishing/report-template.html)

```yaml
---
title: "NHANES Equity Summary"
subtitle: "Mean BMI by income group, adults 20-80"
author: "Your Name, Teammate Name"
date: today
format: html
bibliography: references.bib
execute:
  echo: true
message: false
warning: false
---
```

The instructor walked through each field. `execute: echo: true` ensures every code chunk's source appears in the rendered report. `message: false` and `warning: false` suppress the package-loading "red text" from `library()` calls. All files (`report.qmd`, `references.bib`, data) should be in the **same folder** so no relative path prefix is needed for the bibliography.

### Loading the data (template code)

Textbook: [Report Template: NHANES Equity Summary](https://ehsanx.github.io/HDSx/weeks/week10-reporting-publishing/report-template.html)

```r
library(tidyverse)   # core data-manipulation packages
library(knitr)       # provides kable() for formatted tables

# Try two candidate paths in case the report is rendered from a different working directory
candidate_paths <- c(
  "examples/nhanes-equity/data/nhanes_equity_v6.csv",
  "../../examples/nhanes-equity/data/nhanes_equity_v6.csv"
)

data_path <- candidate_paths[file.exists(candidate_paths)][1]
if (is.na(data_path)) {
  stop("Could not find examples/nhanes-equity/data/nhanes_equity_v6.csv")
}

nhanes <- read_csv(data_path, show_col_types = FALSE)
```

`file.exists()` checks whether each candidate path points to a real file; the first one that does is used. `show_col_types = FALSE` suppresses the column-type banner that `read_csv()` prints by default (one of the "red text" messages that `message: false` also handles).

### Generating a table with `kable()` (missingness check)

Textbook: [Report Template: NHANES Equity Summary](https://ehsanx.github.io/HDSx/weeks/week10-reporting-publishing/report-template.html)

```r
analysis_df <- nhanes |>
  filter(Age >= 20, Age <= 80)   # adults 20-80 inclusive

missingness <- analysis_df |>
  summarise(
    rows = n(),
    missing_bmi = sum(is.na(BMI)),
    missing_income = sum(is.na(IncomeGroup)),
    missing_age = sum(is.na(Age))
  )

kable(missingness, caption = "Missingness check for key report variables.")
# kable() renders a clean formatted table instead of a raw data-frame printout
```

The instructor emphasised that `kable()` is what makes a table presentable in a report. He flagged that even master's students sometimes dump raw code output into presentations; using `kable()` or a similar formatter "goes a really long way" with non-technical readers.

### Generating the results table and figure

Textbook: [Report Template: NHANES Equity Summary](https://ehsanx.github.io/HDSx/weeks/week10-reporting-publishing/report-template.html)

```r
income_summary <- analysis_df |>
  filter(!is.na(BMI), !is.na(IncomeGroup)) |>   # exclude rows with missing key values
  group_by(IncomeGroup) |>
  summarise(
    n = n(),
    mean_bmi = mean(BMI),
    sd_bmi = sd(BMI),
    .groups = "drop"
  ) |>
  mutate(
    `BMI, mean (SD)` = sprintf("%.1f (%.1f)", mean_bmi, sd_bmi)
  ) |>
  select(IncomeGroup, n, `BMI, mean (SD)`)

kable(income_summary, caption = "Descriptive BMI summary by income group.")
```

`sprintf("%.1f (%.1f)", mean_bmi, sd_bmi)` formats the mean and standard deviation to one decimal place in the standard "mean (SD)" presentation style.

```r
plot_df <- analysis_df |>
  filter(!is.na(BMI), !is.na(IncomeGroup)) |>
  group_by(IncomeGroup) |>
  summarise(n = n(), mean_bmi = mean(BMI), .groups = "drop")

ggplot(plot_df, aes(x = IncomeGroup, y = mean_bmi)) +
  geom_col(fill = "#2C7FB8") +
  geom_text(aes(label = paste0("n=", n)), vjust = -0.4, size = 3.5) +
  labs(
    title = "Mean BMI by income group",
    subtitle = "Adults age 20-80; unweighted descriptive summary",
    x = "Income group",
    y = "Mean BMI"
  ) +
  expand_limits(y = 0) +   # ensure the y-axis starts at 0
  theme_minimal(base_size = 12)
```

The instructor noted that the report should include the full figure with caption, whereas the slide deck would show the same plot with a much shorter caption and move the detailed text to speaker notes.

### Citation and figure cross-reference syntax

Textbook: [Citations and Grounding](https://ehsanx.github.io/HDSx/weeks/week10-reporting-publishing/report03-citations-and-grounding.html)

```markdown
The source data are derived from CDC/NCHS NHANES public-use files [@cdc-nhanes].

As shown in Figure @fig-income-bmi, mean BMI varies across income groups.
```

`[@cdc-nhanes]` pulls the reference from `references.bib` and adds it to the auto-generated References section. `(@fig-income-bmi)` inserts the auto-numbered figure label; Quarto recalculates the number if figures are reordered. A duplicate label causes a render error: *"multiple reference labels with the same name."*

## Questions

- **Q:** A student asked whether the peer-review turnaround period was feasible, given the short time between the meeting and the final submission.
  **A:** The instructor said to "throw away" the original peer-review assignment. There is no submission for the peer-review step. The 30-minute one-on-one meeting *is* the peer review: the group walks him through the project, he acts as the peer, and it earns a default 5 points. He will update the syllabus. The Canvas discussion board that was originally set up for peer review should be ignored – "don't do it," because there is no other team to review and no content to post.

## Assignments

- [ ] **Book a 30-minute one-on-one meeting** with the instructor via the Canvas announcement link. At least one group member must attend; two is recommended. This replaces the cancelled peer-review discussion board. No written submission is required for the meeting itself. (Default 5 points.)
- [ ] **Assignment 9 – Reproducible Report**: Copy the Week 10 `report-template.qmd` and `references.bib` into `assignments/assignment09-reporting/submission/`, rename the report copy `report.qmd`, and work through each of the six sections (question, data source, methods, results, limitations, reproducibility/AI-use). The session ended with the instructor about to set up the in-class exercise. No specific due date was stated in this session; see the Canvas assignment page for the deadline.
- [ ] **M3 Project Update**: The one-on-one meeting also serves as the M3 check-in. The A9 report draft supports the M3 submission; see the [Assignment 9 and M3 page](https://ehsanx.github.io/HDSx/weeks/week10-reporting-publishing/report05-assignment-a9-and-m3.html) for the file mapping.

## Textbook

- [Week 10: Writing & Publishing Reports](https://ehsanx.github.io/HDSx/weeks/week10-reporting-publishing/): Context page for the week; the instructor referenced it when framing the session as the "report document" week, following Week 9's slide-deck week.
- [Report Structure](https://ehsanx.github.io/HDSx/weeks/week10-reporting-publishing/report02-report-structure.html): The six-section structure (question, data source, methods, results, limitations, reproducibility/AI-use) that the instructor used as the skeleton for both the report and the minimum slide deck.
- [Report Template: NHANES Equity Summary](https://ehsanx.github.io/HDSx/weeks/week10-reporting-publishing/report-template.html): The template code the class copied and walked through – YAML header, data loading with `read_csv()` and `file.exists()`, `kable()` tables, `ggplot()` figure, limitations, and AI-use note.
- [Citations and Grounding](https://ehsanx.github.io/HDSx/weeks/week10-reporting-publishing/report03-citations-and-grounding.html): The BibTeX citation workflow (`references.bib`, `[@key]` syntax), the grounding-audit table, and the list of what counts as evidence vs. what does not.
- [Assignment 9 and M3](https://ehsanx.github.io/HDSx/weeks/week10-reporting-publishing/report05-assignment-a9-and-m3.html): Submission file list, the "edit these, not those" rule (edit `report.qmd`, not `report.html`), and the M3 file mapping.
- [Assignment 9: Reproducible Report](https://ehsanx.github.io/HDSx/assignments/assignment09-reporting/README.html): The full assignment instructions, including the AI-use expectations, reproducibility requirements (relative paths, renders in Codespaces), and the 7-point grading rubric.

---

- prompt: prompt-notes.md @ fae1d38
- prompt-hash: 6b9690e1e746
- model: qwen3.8-27b-sglang (requested: qwen3.8-27b-sglang)
- backend: local (SGLang)
- inputs: transcript-plaud.md, materials.md
- generated: 2026-11-26
