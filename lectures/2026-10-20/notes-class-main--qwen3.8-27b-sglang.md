# Data Visualization with `ggplot2` on the NHANES Dataset (Week 6)

Instructor: Daniel Chen

## Summary

This session introduced data visualization in R with `ggplot2`, working through Assignment 5 on the NHANES Health Equity dataset. The class was deliberately run like a technical interview: students worked alongside an AI coding agent (Copilot / Claude Code), and the goal was not to write code from scratch but to read and check the agent's code, decide what to look at, ask the right follow-up questions about the data, and defend the figure. The instructor stressed that just because a plot renders does not mean it is correct.

The first half built up the grammar of a ggplot — `ggplot()`, `aes()`, `geom_point()`, `alpha`, `labs()`, and `theme()` — by plotting weight by age as a scatter. The instructor worked through overplotting and through ggplot's message that it had dropped 1,690 rows containing missing values (red text that is a warning, not an error). He then swapped `Weight` for `BMI` (a weight-and-height proxy), colored the points by gender, and split the plot by income group with facets, and used `count()` and `pivot_wider()` to test whether the low-income panel really contained more female records than it appeared to.

The second half was a visual audit of a mean-BMI-by-NHANES-cycle figure with two problems: a truncated y-axis that made a nearly flat trend look like a rise, and the 2019–2021 (COVID) cycles that were silently removed by a `filter(n >= 30)` small-cell threshold. This was tied to survey methodology — weighted versus unweighted analysis, the need for missingness to be random, and hidden small-cell counts — and to how AI tools can mislead (a model that reported a well-known "cars dataset" result even after the data's sign was flipped).

By the end, students could build a labeled, honest descriptive plot, recognize the common ways a plot misleads a reader, and prompt an AI agent for small, reviewable chunks of code while documenting their own prompts. Two deliverables were due the following Monday: the individual Assignment 5 (visualization audit) and the group Milestone 1 project proposal.

## Knowledge Points

### 1. `ggplot2` and the grammar of graphics

- **`ggplot()`**: a layering system. Calling `ggplot()` on its own produces a blank canvas; you then add the data and the layers one at a time.
- **`aes()`** ("aesthetic"): the mapping that points to the columns you want to plot, e.g. `aes(x = Age, y = Weight)`. The same idea as pointing to a column in `filter()` or `select()`. You can also map `color`, `size`, etc. to a column.
- **`geom_point()`**: draws one point per row, i.e. a scatter plot. It belongs to the `geom_*` family that decides what mark is drawn on the screen: `geom_line()`, `geom_smooth()` (a fitted/smoothed line), `geom_sf()` (maps), box plots, histograms, and so on.
  - **`alpha`**: transparency for the points. The first line of defense against overplotting — overlapping translucent points accumulate into darker patches, so you can see where more records sit.
- **`labs()`**: adds text — `title`, `subtitle`, `x`, `y`, and `color` (the legend label). Units matter; label weight in kg, age in years, etc.
- **`theme_minimal()` / `theme()`**: clean defaults plus fine-grained visual tweaks the instructor called out as good "AI jobs": rotating x-axis text (`axis.text.x = element_text(angle = 45, hjust = 1)`), moving the legend (`legend.position = "bottom"`), setting the base font size (`base_size`), removing gridlines.
- **Facets**: `facet_wrap()` splits the plot into panels for one categorical variable; `facet_grid()` does the same for two.
- **Overplotting**: when so many points overlap that you lose the sense of how many records are in an area. You cannot tell if a region has 15 or 1,500 points. Fix with `alpha`, by summarizing, or by choosing a different geometry. See [viz02](https://ehsanx.github.io/HDSx/weeks/week06-visualization/viz02-grammar-and-first-plot.html).

### 2. Data formats and loading the data

- **CSV (`.csv`)**: a plain-text table of rows and columns; opens in R, Excel, Google Sheets, or a text editor.
- **RDS (`.rds`)**: R's own format for saving one R object exactly as it was in memory; read back with `readRDS()`. Typically loads a little faster and is smaller, but you cannot open it in a spreadsheet. (Other tools like SAS and Stata have their own equivalent formats.)
- **`read_csv()`** with `show_col_types = FALSE`; use `file.exists()` over a list of candidate relative paths so the code works from the repo root or from a subfolder. See [viz02: Load the cached NHANES CSV](https://ehsanx.github.io/HDSx/weeks/week06-visualization/viz02-grammar-and-first-plot.html#load-the-cached-nhanes-csv).
- **`glimpse()`**: prints column names and types. Read it carefully — misspelling a column (e.g. `bmi` when the data has `BMI`) is the most common cause of a broken plot.

### 3. Missing values in plots

- ggplot will not draw a point where any mapped variable is `NA`; it drops those rows and tells you, e.g. "removed 1,690 rows containing missing values."
- **Red text is not an error**: the code still ran and a figure still appeared, but it was built on fewer rows than the full data. This is the kind of message an AI agent's output will include only if you read the console, not just the picture.
- **Adding a variable changes the missingness**: after mapping `Gender` to `color`, the dropped-row count jumped from 1,690 to about 9,000, because rows with a missing gender were now excluded too.
- `NA` is not the same as `0`. Drawing "missing" as zeros (dots along the bottom axis) would be deceptive.
- Follow-up question to ask yourself: *where* is the missingness, and is it random? Count it. (Earlier in the course, `summarise()` needed `na.rm = TRUE` to ignore `NA`.)

### 4. Choosing variables and the right figure

- **Continuous vs categorical**: two continuous variables (e.g. `Age` and `Weight`) start as a scatter; categorical variables need a different figure (bar, box plot). `Weight` here is in kilograms and continuous; `Age` is numeric but not a "stage" category.
- **`BMI` as a proxy**: BMI combines weight and height, so it standardizes weight across different statures — 100 kg means something different at 1.5 m than at 2.1 m. It is useful but imperfect (it fails for athletes). Switching the y-axis from `Weight` to `BMI` does not just change units; it changes the *shape* of the plot, because height is now accounted for.
- **Binning**: a continuous variable can be categorized into low / medium / high, the way `IncomeGroup` was likely built from a raw income number.
- **Standardize before comparing**: whenever you compare groups, try to standardize as many variables as you can; every transformation has pros and cons.

### 5. Survey weights and population claims

- **Weighted vs unweighted**: *weighted* means the estimate accounts for survey design — under-represented demographics are boosted so the sample matches the census. *Unweighted* means you are only summarizing the observed data. This whole class analysis was **unweighted** (no weight variable was used), so it must not be read as a national or population estimate.
- **Be explicit**: NHANES and most health survey data carry weight columns; you must state plainly whether a figure is weighted or unweighted, or the reader is misled. See [viz04: Weighted-vs-unweighted ambiguity](https://ehsanx.github.io/HDSx/weeks/week06-visualization/viz04-misleading-design.html#weighted-vs-unweighted-ambiguity).
- **Missingness must be random**: if you drop a group (e.g. the `NA` income group, or a tiny "super high income" group), check that what is missing is not systematic — you do not want a dataset with no low-income women and no way to know why. Do a missingness analysis and disclose exclusions in the caption.
- **Hidden small-cell counts**: a group with very few observations looks the same as a large one in a chart. A common cutoff is `n >= 30` (a simplified "is the count over 30?" rule of thumb from power analysis). Disclose, label, or filter these groups visibly. See [viz04: Hidden small-cell counts](https://ehsanx.github.io/HDSx/weeks/week06-visualization/viz04-misleading-design.html#hidden-small-cell-counts).

### 6. How a plot can mislead

- **Truncated y-axis**: starting the axis above zero (or setting a manual lower limit) makes a small difference look dramatic. Start at 0, or justify the limit in the caption; `expand_limits(y = 0)` is the safe default. (Truncating is occasionally legitimate — e.g. there is no such thing as a zero BMI — but only when it does not overstate a relationship.) See [viz04: Truncated y-axis exaggeration](https://ehsanx.github.io/HDSx/weeks/week06-visualization/viz04-misleading-design.html#truncated-y-axis-exaggeration).
- **Silent missingness / dropped years**: in the BMI-by-cycle figure, the `filter(n >= 30)` step removed the 2019–2021 (COVID) cycles, and the figure gave no hint of it. Detect it by checking the unique `Cycle` values (do the years cover the full range?); show the gap with a dotted line or a facet, and disclose it. See [viz04: Silent missingness](https://ehsanx.github.io/HDSx/weeks/week06-visualization/viz04-misleading-design.html#silent-missingness).
- **Causal overreach**: a descriptive plot cannot support "X causes Y" titles; keep titles and captions descriptive.
- **Log scale**: useful when values span many orders of magnitude (otherwise one giant bar overwhelms the rest), but it is a harder mental jump for general audiences — consider facets instead.
- **AI reading images**: the instructor referenced a talk (Scientific Python conference) where the well-known cars dataset was deliberately flipped so that horsepower and fuel efficiency moved in the *wrong* direction; the model still reported the expected inverse relationship because it recognized the dataset and pattern-matched from training data instead of reading the image. Lesson: you can have the AI draft code and nudge your reading, but the interpretation is yours to verify against the actual data.

### 7. Working with an AI coding agent

- **Interview-style workflow**: you have an agent (Copilot / Claude Code) and a problem; what is assessed is how you interact with it — what you look for, your follow-up questions, and whether you understand the data — not whether you can type the syntax.
- **Give the data, not the picture**: name the variables, the data types (continuous vs categorical), and the figure you want. Be as specific as you can; the more context, the better the first draft.
- **Ask for small chunks**: smaller chunks of code are easier to read and review. Claude Code / Copilot read your open files, but if you filter the data and then ask out of context, the agent may not know you did.
- **`count()`** is shorthand for `group_by() |> summarise(n = n())` — it counts records per combination of the named variables.
- **`pivot_wider()` / `pivot_longer()`** reshape a data frame between long and wide forms (like an Excel pivot table): the count table went from one row per (`IncomeGroup`, `Gender`) with an `n` column, to one row per `IncomeGroup` with a column per gender — the report-friendly shape.
- **You own the labels**: the title, subtitle, axis labels, legend, and caption are yours to write (or to prompt in detail); the AI does copy-editing. A figure should be self-documenting, and the simple conclusion can live in the figure itself.
- **Document your prompts**: for graded work, every AI-drafted chunk gets a `# AI prompt: ...` / `# Verified: ...` comment pair, and the homework asks you to record the prompts you actually used (summarizing multi-turn exchanges is fine). The instructor also noted that agents bill by the token; a subscription can be over-shot by heavy use.

## Code from class

### Loading the NHANES Health Equity data

Textbook: [Grammar of a ggplot, and Your First Plot: Load the cached NHANES CSV](https://ehsanx.github.io/HDSx/weeks/week06-visualization/viz02-grammar-and-first-plot.html#load-the-cached-nhanes-csv)

```r
library(tidyverse)

candidate_paths <- c(
  "examples/nhanes-equity/data/nhanes_equity_v6.csv",
  "../../examples/nhanes-equity/data/nhanes_equity_v6.csv"
)
data_path <- candidate_paths[file.exists(candidate_paths)][1]
nhanes <- read_csv(data_path, show_col_types = FALSE)

glimpse(nhanes)   # check column names and types before plotting
```

The class used the cached NHANES Health Equity CSV (a plain-text `.csv`; an R-only `.rds` version also exists). `glimpse()` prints the column names and types; misspelling a column (e.g. `BMI` vs `bmi`) is the most common cause of a broken plot.

### First scatter: weight by age

Textbook: [Grammar of a ggplot, and Your First Plot: Your first plot](https://ehsanx.github.io/HDSx/weeks/week06-visualization/viz02-grammar-and-first-plot.html#your-first-plot)

```r
ggplot(nhanes, aes(x = Age, y = Weight)) +
  geom_point(alpha = 0.2) +
  labs(
    title = "Weight by age, NHANES Health Equity classroom dataset",
    subtitle = "One point per record; unweighted, descriptive only",
    x = "Age (years)",
    y = "Weight (kg)"
  ) +
  theme_minimal()
```

The instructor built this up layer by layer live: `ggplot()` alone is a blank canvas; adding `nhanes` gives it data; `aes(x = Age, y = Weight)` maps the columns to the axes; `geom_point()` finally draws the points. `alpha = 0.2` makes the points translucent so overlapping points show as darker patches — the first tool for overplotting. Re-running produced the message "removed 1,690 rows containing missing values" (red text, not an error): any row with a missing `Age` or `Weight` is dropped before the points are drawn.

### Checking the age range (narrated in class)

```r
nhanes |>
  filter(Age >= 80) |>   # keep only records aged 80 and older
  count(Age)             # how many records at each of those ages
```

To sanity-check the scatter, the instructor filtered to `Age >= 80` and counted records per age. The result showed the dataset stops at 85 (matching the right edge of the scatter) and that roughly 2,000 records sat exactly at age 80 — a concrete example of overplotting. This was narrated rather than taken from the textbook.

### Counts by gender and income group (from the AI)

```r
# Claude's draft, from the prompt "give me counts of gender by income group"
nhanes |>
  count(Gender, IncomeGroup) |>    # one row per gender × income group, with n
  pivot_wider()                    # reshape so each gender becomes its own column
```

To test the impression that the low-income panel had more female points, the instructor asked the agent for counts by gender and income group. `count()` is shorthand for `group_by() |> summarise(n = n())`. The agent also added `pivot_wider()`, turning the long table (`IncomeGroup`, `Gender`, `n`) into a report-friendly wide table (one row per income group, a column per gender); the instructor did not read the exact `pivot_wider()` arguments, only its effect. The resulting counts (roughly a 2,000-record gap between the female and male counts in the low-income group) were the numeric evidence for what the overplotted scatter suggested.

### Mean BMI by NHANES cycle — the summary

Textbook: [Worked Example: Descriptive BMI Visualization: Prepare a Descriptive Summary](https://ehsanx.github.io/HDSx/weeks/week06-visualization/viz03-worked-example.html#prepare-a-descriptive-summary)

```r
bmi_by_income_cycle <- nhanes |>
  filter(
    !is.na(BMI),
    !is.na(IncomeGroup),
    !is.na(Cycle),
    Age >= 20,
    Age <= 80
  ) |>
  group_by(Cycle, IncomeGroup) |>
  summarise(
    n = n(),
    mean_bmi = mean(BMI),
    .groups = "drop"
  ) |>
  filter(n >= 30)   # keep only groups with at least 30 records
```

This is the descriptive summary behind the second figure. Note the final `filter(n >= 30)`: it silently drops the small cells — in this dataset it removed the 2019–2021 (COVID) cycles, because their per-group counts fell below 30.

### Mean BMI by NHANES cycle — the plot

Textbook: [Worked Example: Descriptive BMI Visualization: Plot](https://ehsanx.github.io/HDSx/weeks/week06-visualization/viz03-worked-example.html#plot)

```r
bmi_plot <- ggplot(
  bmi_by_income_cycle,
  aes(x = Cycle, y = mean_bmi, color = IncomeGroup, group = IncomeGroup)
) +
  geom_line(linewidth = 1.2) +
  geom_point(size = 2.5) +
  scale_color_brewer(palette = "Dark2") +
  labs(
    title = "Mean BMI by income group across NHANES cycle",
    subtitle = "Adults age 20-80 in the prepared class dataset; unweighted descriptive summary",
    x = "NHANES cycle",
    y = "Mean BMI",
    color = "Income group",
    caption = "Unweighted descriptive summary; not a population estimate."
  ) +
  theme_minimal(base_size = 12) +
  theme(
    axis.text.x = element_text(angle = 45, hjust = 1),
    legend.position = "bottom",
    plot.caption = element_text(margin = margin(t = 8))
  )

bmi_plot
```

The figure the class read had, on top of this, a manually set y-axis that did not start at zero, which made a nearly flat mean-BMI trend look like a rise. That truncation, plus the missing COVID cycles, are the two "misleading" issues the class worked through.

### What went wrong live

- **Quarto run-cell buttons missing**: the pasted assignment file had no run-cell buttons because it was being treated as a plain Markdown (`.md`) file rather than a Quarto (`.qmd`) file. Making it a proper Quarto file restored the syntax highlighting and the run-cell button.
- **Plots not rendering in the expected pane**: the instructor's plots would not open in the in-editor panel. He worked around it by copying the code into a new folder/file and running it there, so the class could keep going.
- **Missing-rows message on re-run**: the scatter reported "removed 1,690 rows containing missing values" — red text but not an error; the plot still drew, only on the complete cases. After adding `Gender` to the mapping, the dropped-row count jumped to about 9,000 because rows with a missing gender were now excluded too.
- **Truncated y-axis on the BMI-by-cycle figure**: the axis did not start at zero, so a roughly flat mean-BMI line looked like an increase. Fix: start at 0 (or justify the limit in the caption, e.g. with `expand_limits(y = 0)`).
- **Missing 2019–2021 cycles**: the summary's `filter(n >= 30)` dropped the COVID-year groups, and the figure gave no hint of it. Detected by checking the range of `Cycle` values; fixed by keeping those years (a dotted line or visible gap, or a facet) and disclosing the exclusion in the caption.

## Questions

- **Q:** How would you incorporate BMI into this age plot?
  **A:** Because BMI is a continuous variable like weight, you can map it to the y-axis in place of `Weight`. The instructor then probed *why* that is acceptable (BMI is continuous, so a scatter still fits) and *why* you might prefer it: BMI is a useful proxy that standardizes weight by height, so the same weight means different things at different statures. It is not perfect (it fails for athletes), and switching to BMI actually changes the shape of the plot, not just the units.
- **Q:** Do you know how BMI is calculated?
  **A:** No — the instructor explained that BMI combines weight and height, which is exactly why it is used to compare weight across people of different statures.
- **Q:** What would you do with categorical variables like income group?
  **A:** You can bin a continuous variable into low/medium/high categories (as `IncomeGroup` likely was), and for a categorical variable you can either color the points by it or split the plot into panels with facets — `facet_wrap()` for one categorical variable, `facet_grid()` for two.
- **Q:** How would you incorporate gender into this plot?
  **A:** Map the gender/sex column to `color` inside `aes()`; the AI would write that code, but the thinking — "color the points by a categorical variable" — is the step that matters. Note that the missing-row count changed once a new variable was added to the mapping.
- **Q:** How would you show or verify that the low-income panel really has more female points?
  **A:** Do a small sub-analysis — a frequency/count table or number (or a bar chart) of counts by gender and income group — and, if that is the reason the figure exists, put the finding in the subtitle or the figure itself.
- **Q:** What is wrong with the mean-BMI-by-cycle plot?
  **A:** Two things: the y-axis is truncated (does not start at zero), which exaggerates a nearly flat trend; and the 2019–2021 (COVID) cycles are missing because the summary filtered to groups with `n >= 30`. You can detect that by checking the unique `Cycle` values, and fix it by keeping those years (a dotted line or a visible gap) and disclosing the exclusion.

## Assignments

- [ ] **Assignment 5 — Visualization Audit (individual)**: due the Monday after Week 6 class, 4 PM. Submit seven files in `assignments/assignment05-visualization/submission/`: `visualization-audit.qmd`, `visualization-audit.html`, `corrected-plot.png`, `visual-audit-note.md` (at least three issues, each tagged with an audit category), `caption.md`, `m1-link-note.md`, and `ai-use-note.md`.
- [ ] **Milestone 1 — Project Proposal (group)**: due the same Monday. Submit the files in `milestones/m1-proposal/submission/`: `proposal.md`, `data-intake-card.md`, `initial-visual-plan.md`, `reproducibility-plan.md`, and `ai-use-note.md`.
- [ ] **Document your AI prompts** in the homework: record the prompt(s) used for each AI-drafted chunk (the `# AI prompt:` / `# Verified:` comment pairs), summarizing multi-turn exchanges rather than pasting the whole transcript.

## Textbook

- [Week 6: Data Visualization](https://ehsanx.github.io/HDSx/weeks/week06-visualization/): framing of the week and the required/draft deliverables for the session.
- [viz01 — Why Visualize, and What For](https://ehsanx.github.io/HDSx/weeks/week06-visualization/viz01-overview-and-goals.html): the CSV-vs-RDS note and the load-and-inspect → plot → audit → caption pipeline that structured the class.
- [viz02 — Grammar of a ggplot, and Your First Plot](https://ehsanx.github.io/HDSx/weeks/week06-visualization/viz02-grammar-and-first-plot.html): the five moving parts, loading the cached CSV, and the first `Weight`-by-`Age` scatter with `alpha`.
- [viz03 — Worked Example: Descriptive BMI Visualization](https://ehsanx.github.io/HDSx/weeks/week06-visualization/viz03-worked-example.html): the mean-BMI-by-cycle summary (including the `n >= 30` filter) and the labeled figure the class read and critiqued.
- [viz04 — How a Plot Can Mislead](https://ehsanx.github.io/HDSx/weeks/week06-visualization/viz04-misleading-design.html): the truncated-y-axis and silent-missingness / hidden-small-cell failures behind the two issues in the BMI figure.
- [viz05 — AI Prompts You Can Defend](https://ehsanx.github.io/HDSx/weeks/week06-visualization/viz05-ai-prompts-and-audit.html): prompting the agent with the data (not an image), keeping code chunks small, and the `# AI prompt` / `# Verified` paper-trail rule.
- [viz07 — Assignment 5 Walkthrough and Reference](https://ehsanx.github.io/HDSx/weeks/week06-visualization/viz07-assignment-a5-and-reference.html): the seven A5 deliverables, the Monday 4 PM deadline, and the link to the M1 visual plan.
- [Assignment 5: Visualization Audit](https://ehsanx.github.io/HDSx/assignments/assignment05-visualization/README.html): the task list and what to submit.
- [M1: Project Proposal](https://ehsanx.github.io/HDSx/milestones/m1-proposal/README.html): the group proposal deliverables due the same week.

---

- prompt: prompt-notes.md @ fae1d38
- prompt-hash: 6b9690e1e746
- model: qwen3.8-27b-sglang (requested: qwen3.8-27b-sglang)
- backend: local (SGLang)
- inputs: transcript-plaud.md, materials.md
- generated: 2026-10-28
