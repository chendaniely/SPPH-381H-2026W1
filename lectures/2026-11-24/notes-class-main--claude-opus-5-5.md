# Writing the Reproducible Report: Slides vs. Report, Quarto Metadata, Citations and Cross-References

Date: 2026-11-24

Instructor: Daniel Chen

## Summary

This session came near the end of the course, with only this week's and possibly next week's lectures left. The focus moved from analysis to *communicating* an analysis. The instructor opened with a discussion of what AI compute costs. Running large open-weight models such as Qwen locally takes expensive hardware, and a class would need roughly one machine per student. So students should not expect UBC to provide free AI compute, and the course depends on GitHub Codespaces continuing to supply a model. This led into a prompting lesson. Smaller, weaker models can still do useful work, but only if you give them much more detailed instructions. The instructor showed this with his own lecture-notes prompt, which he refined over many rounds so that a smaller Qwen model would produce better question-and-answer study guides.

The centrepiece was a worked example of *thought process*: the instructor's cherry blossom analysis of City of Vancouver open data. It began with "where are the cherry blossoms?" It ended with tree density per street, top-30 street rankings, and routing a walk or run between them. The example showed how one simple question becomes iterative and grows more sophisticated. It also showed how every analysis has limitations, and how the same work can be told two ways: a short image-driven story for the public, and a long technical deck with code for colleagues. In the course framing, last week's Reveal.js slide deck is the high-level story. This week's written report is the "proof document" that backs it up with code, output and EDA (exploratory data analysis).

The technical part covered how to build that report in Quarto:

- metadata in the YAML header: subtitle, author, `date: today`, `bibliography: references.bib`;
- `execute: echo: true`, so every code chunk shows its code;
- turning off messages and warnings sparingly;
- `kable()` for presentable tables;
- BibTeX citations with `[@key]`;
- figure cross-references with labels.

The instructor also stressed two rules. Do not make causal or "significant" claims. Document how AI was used and how you checked its output.

On logistics, the planned group peer review was replaced. Each group now books a 30-minute one-on-one Zoom meeting with the instructor, and the peer-review assignment becomes a default five points. The second half of class was work time on the report assignment.

## Knowledge Points

### 1. The cost of AI compute and what it means for you

- **Open-weight model**: a model whose weights (the trained numbers that make up the model) are released, so you can run it on your own hardware. The instructor noted that many open-weight models, such as **Qwen**, come out of China. He runs Qwen 3.6 and Qwen 3.8 locally.
- **Hardware cost**: one machine able to run these models costs about $10,000 CAD. The largest Qwen models need several machines (roughly $50,000) just to *load* the model, before any training.
- **Why a class can't just "share" compute**: students tend to work in the hours just before a deadline. Capacity therefore has to cover everyone using it at once, which comes close to one machine per student. On top of that come maintenance, upgrades and power.
- **Takeaway**: don't expect UBC to give you free tokens or compute. If you do get access, it will probably be a smaller model on a computer science cluster. This course depends on GitHub Codespaces providing a model during the term.

### 2. Prompting weaker models, and prompting as the core skill

- **Smaller models need more guidance**: a strong model (like the one in Codespaces) can handle a vague request such as "do an EDA" reasonably well. A small local model often won't give you runnable code right away.
  - The fix is to be specific. For example: "use ggplot, make a scatter plot using `geom_point()` with these two variables, and colour it by this one."
- **Iterating on a prompt**: the instructor's lecture-notes prompt grew through many rounds. He added rules, exact output formats including indentation, and extra "scaffolding" sections, all because the output wasn't what he wanted.
  - He used the output of the biggest, most expensive models (Claude, OpenAI) as a "perfect answer". He then compared the smaller models against it and wrote whatever was missing into the prompt.
  - He gets Qwen 3.6 to run about four times faster than 3.8 on his machine. Making the faster, smaller model work well meant more prompt-writing effort, up to a limit.
- **Question-and-answer study guides**: you can ask a model to turn a transcript into tiered Q&A, which supports active study instead of passive reading.
  - The instructor used **Bloom's taxonomy** (a framework of thinking levels in education) to give the model verbs to frame questions around, at five levels.
  - Higher-level questions, such as differentiating between concepts, are harder to generate, so fewer of them appear.
  - Lesson: domain knowledge, here teaching pedagogy, is what lets you steer the model.
- **Check output in a fresh chat**: it's fine to open a *new* chat window and ask a model to evaluate earlier output. A new window means it isn't influenced by the old conversation. Also form your own expectation of what the result should look like.
- **"Code is cheap"**: getting code to run is no longer the hard part. What matters is your thought process, why things were done a certain way, and whether the results are what you actually want.
  - In technical interviews, expect to be allowed to use AI. Interviewers watch what you type into the chat, your follow-ups and your reasoning, not just whether the code works.

### 3. Thought process: the cherry blossom example

- **Starting question**: "Where are the cherry blossoms in Vancouver?" The data was the City of Vancouver open data portal's street-tree dataset, which records every planted tree's species and location.
  - A first pass is `filter()` on species. But "cherry blossom" isn't a species name, so the instructor chose about ten species (flowering cherries, Japanese cherries, and so on) as his best guess. He excluded plums.
  - Most students would stop at a dot map. Pushing further is what makes the analysis useful.
- **Refine the question to the person asking**: the real question was where to take his visiting mother to photograph a street lined with blossoms. That question is about **density**, not individual tree locations.
- **Neighbourhood density**: the city also provides **polygons** (shapes) for each neighbourhood. Density by neighbourhood pointed to Mount Pleasant.
  - Downtown didn't stand out even though David Lam Park, the festival site, is there. The trees are concentrated in one small part of a large area.
- **Street density**: street data came from **OpenStreetMap**. Trees aren't located exactly *on* streets, so each tree was snapped to its nearest street segment with a geospatial "nearest feature" function. This was the core data-cleaning step.
  - Streets were broken into segments at intersections. The analysis then computed trees per 100 m and kept the top 30 densest segments. David Lam Park ranked first.
- **Prove it to yourself**: the instructor had Claude build a small mock example. It drew a dashed grey line from each tree to the street it snapped to, so he could *see* that the function did what he thought.
  - **Running code is not proof of correctness.** Test your results, ideally in more than one way.
- **Extensions**: routing a walking, running or biking path through the top spots is the **travelling salesman problem**. You can only prompt for a technique like this if you already know it exists, so keep exposing yourself to other kinds of analysis.
- **Limitation discovered**: different trees bloom at different times. On the same day, Queen Elizabeth Park was in bloom while East Vancouver's trees were finished. The better question is "the 30 densest *blooming* streets". There is always a limitation. Decide what to report now and what to leave as a next step.
- **Two audiences, two products**:
  - A short image-driven blog post for tourists or the public.
  - A 99-slide, roughly two-hour technical Reveal.js talk showing the code and pipeline.

### 4. Slides vs. report in this course

- **Slide deck (last week)**: a high-level story for a general or non-technical audience. It is time-bound (about five minutes), shows the main figures and tables, and uses short, large text.
  - Captions on slides can be shorter. Move the full caption into **speaker notes** if that helps, but don't read it out robotically.
- **Written report (this week)**: the proof document. It holds the code, output and EDA that back up the slides, so you can answer detailed questions such as "where did that number come from?" or "who did you filter out?".
  - The instructor described the report as aimed at a *technical* audience.
  - Note: the textbook's [Report Goals](https://ehsanx.github.io/HDSx/weeks/week10-reporting-publishing/report01-overview-and-goals.html#who-is-the-report-for) and Assignment 9 pages say to write the main body in plain language for a non-technical decision-maker, with technical detail in an appendix. Check the assignment wording when you write.
- **Reuse your homework**: you should already have a plot with a caption and a descriptive table. The report combines them into one document that runs top to bottom.
- **Structure**: at least six sections, which can also give a minimum of six slides: question, data source, methods, results, limitations, and reproducibility/AI use. See [Report Structure](https://ehsanx.github.io/HDSx/weeks/week10-reporting-publishing/report02-report-structure.html#a-beginner-friendly-structure).
  - Descriptive statistics belong in the results. There is no strict structure as long as the story follows these parts.
  - A table-of-contents slide is optional. The instructor prefers a motivation slide and large section cards.
- **Avoid raw console output in presentations**: non-technical audiences tend to stop listening when something looks like code. Format data frames and model output, even regression output from a biostatistics course, with `kable()`.

### 5. Wording claims carefully

- **No causal claims**: you are describing relationships between variables. Don't say one causes the other.
- **Avoid "significant"**: in data work, "significant" has a technical meaning. AI models tend to write for general readers and may use such words loosely, which can get you into trouble.
  - Grading will look at whether your sentences could be misread as technical claims.
- **Cite claims that aren't your own result**: for example, if you say a correlation between two health measures is already known, find a reference that supports it. See [Citations and Grounding](https://ehsanx.github.io/HDSx/weeks/week10-reporting-publishing/report03-citations-and-grounding.html#why-this-matters).

### 6. Quarto report metadata (the YAML header)

- **YAML header**: the block between `---` lines at the top of a `.qmd` file. It controls the whole document.
- **`format`**: earlier homework rendered to both HTML and PDF. Last week used `revealjs`, which still produces an HTML file but as slides.
- **`subtitle`, `author`, `date: today`**: these appear at the top of the rendered report, or on the first slide of a Reveal.js deck. `date: today` fills in the date the document was rendered, which is a reproducible way to stamp it.
- **`bibliography: references.bib`**: if the report, slides and `.bib` file sit in the same folder, you only need the file name, with no `../` path.
  - The textbook's [Citation Workflow](https://ehsanx.github.io/HDSx/weeks/week10-reporting-publishing/report03-citations-and-grounding.html#citation-workflow) example uses `../../references.bib` because its file lives elsewhere.
- **`execute: echo: true`**: `execute` applies options to every code chunk. **Echo** means "say it back": show the code alongside its output. For the report, the default should be to display all code and output.
  - Example from class: a reader asking "what ages did you include?" can see the filter keeping ages 20 to 80 inclusive right there in the code.
  - You can override this per chunk (`echo: false`), but there's little reason to in this class.
- **`message: false` / `warning: false`**: chunk options that hide the red start-up text, such as what `library(tidyverse)` prints. Use them sparingly, though there are valid reasons to.

### 7. Citations with BibTeX

- **BibTeX / `.bib` file**: a plain-text file of reference entries. Each entry has a **key**, a name you choose, such as `cdc-nhanes`.
  - The key can be anything ("pizza"), but by convention it follows a pattern like first author's surname + year + topic word.
- **Getting entries**: Google Scholar has a "Cite" button with a BibTeX export you can paste into the file, and you can rename its key.
  - Reference managers such as **Zotero** can export `.bib` files and auto-generate keys.
  - In this class you edit `references.bib` by hand.
- **Watch the syntax**: curly braces `{}` and commas matter. Copy-paste errors are common. Asking your coding agent to fix syntax problems in the file is an easy win, and it can also suggest sensible key names.
- **Citing in text**: square brackets plus `@` plus the key, e.g. `[@cdc-nhanes]`. The key must match the `.bib` entry exactly.
- **Reference section**: in the HTML report it was added automatically at the bottom, after a horizontal line. In a slide deck, check the last slide. Last week the slides needed a `# References` heading so the references sit on their own slide and don't run off the page.

### 8. Figure cross-references

- **Label and caption in the chunk**: at the top of a code chunk you can give the figure a label and a caption. The caption then renders below the figure, and the label, caption and figure travel together.
  - This comes from the Quarto cross-references documentation, whose example saves a plot as `cars` and prints it.
- **Multiple chunks are good practice**: give a table its own chunk, and save a plot to a variable and print it. Smaller chunks are easier to rerun and debug than one giant chunk.
- **Referring in text**: use `@` plus the label, the same way as a citation. Quarto inserts the figure number, renumbers automatically if you move figures, and shows a hover preview in HTML.
- **Labels must be unique**: duplicate labels produce a rendering error about multiple labels with the same name.

### 9. Documenting AI use

- The course assumes AI writes most of your code. GitHub Copilot's auto mode may switch models, so you aren't required to name the exact model. Do name the tool (GitHub Copilot) and the mode.
- In comments, commit messages and the report, record:
  - what the AI did;
  - what the code was originally and how you changed it;
  - **how you checked that it was correct.**
- A good rule of thumb is some note of this in roughly every chunk. The goal is to confirm you understand what the code does.
- Use the time you save by not writing code to verify the code. This is increasingly what the coding cycle looks like.
- See the template's [AI-Use and Audit Note](https://ehsanx.github.io/HDSx/weeks/week10-reporting-publishing/report-template.html#ai-use-and-audit-note).

## Code from class

### Report YAML header

Textbook: [Standalone YAML](https://ehsanx.github.io/HDSx/weeks/week10-reporting-publishing/report-template.html#standalone-yaml)

```yaml
---
title: "NHANES Equity Summary"
format: html
bibliography: references.bib   # same folder as the report, so no ../ needed
---
```

The instructor discussed adding the following keys to the header. The subtitle and author values below are placeholders:

```yaml
subtitle: "What your analysis is about, in a few words"
author:
  - "Teammate 1"
  - "Teammate 2"
date: today          # fills in the render date
execute:
  echo: true         # show code with output in every chunk
```

### Hiding start-up messages in one chunk

```r
#| message: false
#| warning: false
library(tidyverse)   # hides the red start-up messages
library(knitr)       # provides kable()
```

### Loading the data and restricting ages

Textbook: [Data Source](https://ehsanx.github.io/HDSx/weeks/week10-reporting-publishing/report-template.html#data-source)

```r
candidate_paths <- c(
  "examples/nhanes-equity/data/nhanes_equity_v6.csv",
  "../../examples/nhanes-equity/data/nhanes_equity_v6.csv"
)

data_path <- candidate_paths[file.exists(candidate_paths)][1]  # first path that exists
if (is.na(data_path)) {
  stop("Could not find examples/nhanes-equity/data/nhanes_equity_v6.csv")
}

nhanes <- read_csv(data_path, show_col_types = FALSE)
```

Textbook: [Methods](https://ehsanx.github.io/HDSx/weeks/week10-reporting-publishing/report-template.html#methods)

```r
analysis_df <- nhanes |>
  filter(Age >= 20, Age <= 80)   # ages 20 to 80 inclusive
```

The instructor pointed to this age filter as the line that answers "what ages did you look at?" He referred to the template's figure as a histogram. The textbook's template draws a bar chart of mean BMI by income group, so the class template may differ from the book here.

### Formatting a table with `kable()`

Textbook: [Methods](https://ehsanx.github.io/HDSx/weeks/week10-reporting-publishing/report-template.html#methods)

```r
kable(missingness, caption = "Missingness check for key report variables.")
```

`kable()` turns a data frame into a formatted table instead of raw console output.

### Citing a source in text

Textbook: [Data Source](https://ehsanx.github.io/HDSx/weeks/week10-reporting-publishing/report-template.html#data-source)

```markdown
The source data are derived from CDC/NCHS NHANES public-use files [@cdc-nhanes].
```

### Speaker notes in a Reveal.js slide (from last week)

```markdown
::: {.notes}
Full figure caption or talking points go here; they show only in speaker view.
:::
```

## Questions

- **Q:** A student asked whether the peer-review discussion they had expected was still happening, given that Canvas had no peer-review discussion set up.
  **A:** No. The instructor hadn't set it up in Canvas and ran out of time. Instead of groups reviewing each other, he will act as every group's peer reviewer in a one-on-one meeting. If Canvas shows a discussion-board task for it, don't do it: there is no other team for you to review.
- **Q:** A student raised that the deadline for the peer-review milestone didn't leave a workable turnaround if their group was only meeting the instructor on Monday.
  **A:** The instructor dropped that assignment. Nothing needs to be submitted. The 30-minute meeting *is* the review, every group gets a default five points, and he will update the syllabus.
- **Q:** (Implied during logistics) How many group members need to attend the one-on-one?
  **A:** At least one person must attend. Two is ideal, so one can take notes for the others, and everyone is welcome. Coordinate as a team so the group doesn't book multiple slots. The meeting is on Zoom.

## Assignments

- [ ] Book a 30-minute one-on-one Zoom meeting with the instructor through the link in the course announcement. At least one group member books it, and ideally two attend.
  - At the start of the meeting, be ready to quickly explain your project's context and answer the orienting question the instructor showed in class.
  - This replaces the peer review, which is worth a default five points with no submission.
- [ ] Assignment 9 (Reproducible Report): copy the report template into your submission folder and work through each section. Include a code-generated table and figure, citations through `references.bib`, limitations, and AI-use documentation. No due date was stated in class.
- [ ] Prepare your final presentation and report. The course has no final exam, and grading happens after the last day of classes.

## Textbook

- [Report Structure: A Beginner-Friendly Structure](https://ehsanx.github.io/HDSx/weeks/week10-reporting-publishing/report02-report-structure.html#a-beginner-friendly-structure): the six-section outline for both the report and the slides.
- [Report Template: NHANES Equity Summary](https://ehsanx.github.io/HDSx/weeks/week10-reporting-publishing/report-template.html): the template walked through in class (YAML header, data loading, age filter, `kable()` tables, citation in the data source section).
- [Citations and Grounding: Citation Workflow](https://ehsanx.github.io/HDSx/weeks/week10-reporting-publishing/report03-citations-and-grounding.html#citation-workflow): the BibTeX `references.bib` workflow and `[@key]` citations.
- [Assignment 9: Reproducible Report](https://ehsanx.github.io/HDSx/assignments/assignment09-reporting/README.html): the homework begun in the second half of class, which starts by copying the template.

---

- prompt: prompt-notes.md @ fae1d38
- prompt-hash: 6b9690e1e746
- model: claude-opus-5-5 (requested: opus)
- backend: claude
- inputs: transcript-plaud.md, materials.md
- generated: 2026-11-26
