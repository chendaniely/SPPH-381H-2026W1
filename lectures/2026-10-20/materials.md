# Course textbook: Week 6, Data Visualization

Every chapter of Week 6 of the course textbook, *Health Data Science: AI and Knowledge Translation* (HDSx), in book order, followed by the Assignment 5 and Milestone 1 instructions it links to. Each heading links to that section of the published book: <https://ehsanx.github.io/HDSx/weeks/week06-visualization/>.

Taken from the book's source, github.com/ehsanx/HDSx at commit 4056e84. Comments and video embeds are left out.

## [Week 6: Data Visualization](https://ehsanx.github.io/HDSx/weeks/week06-visualization/)

### [Overview](https://ehsanx.github.io/HDSx/weeks/week06-visualization/#overview)

This week turns a descriptive summary into a visual claim. You will use `ggplot2` as the core tool, learn how to spot the most common ways a plot misleads a reader, practice prompting an AI co-pilot for plot code you can defend, and finish with a polished figure for Assignment 5.

The emphasis is not decoration. A useful plot makes the statistic, grouping, exclusions, and limitation visible enough that a reader can understand what the figure does and does not support.

> **Required / Draft / Optional This Week**
>
> - **Required (graded):** the seven [Assignment 5](https://ehsanx.github.io/HDSx/assignments/assignment05-visualization/README.html) files, explained one by one in [viz07](https://ehsanx.github.io/HDSx/weeks/week06-visualization/viz07-assignment-a5-and-reference.html), plus your part of the [M1 proposal](https://ehsanx.github.io/HDSx/milestones/m1-proposal/README.html) `initial-visual-plan.md`.
> - **Draft (studio work that feeds A5, not graded on its own):** the corrected plot, caption, and audit note from [viz06](https://ehsanx.github.io/HDSx/weeks/week06-visualization/viz06-studio-visual-audit.html).
> - **Optional (no penalty for skipping):** the alt-text practice in [viz07](https://ehsanx.github.io/HDSx/weeks/week06-visualization/viz07-assignment-a5-and-reference.html).
>
> Tags like `[required]` and `[optional]` are defined in [How To Read Submission Lists](https://ehsanx.github.io/HDSx/assignments/#how-to-read-submission-lists).

### [Objectives](https://ehsanx.github.io/HDSx/weeks/week06-visualization/#objectives)

By the end of the week you can:

- build a rerunnable `ggplot2` visualization from the NHANES Health Equity CSV snapshot;
- identify visual choices that can exaggerate, hide, or mislabel a descriptive result;
- revise title, scale, color, grouping, and caption choices to reduce misinterpretation;
- document whether a plot is weighted or unweighted, descriptive or causal, and complete-case or missingness-aware;
- use AI assistance as a draft partner while checking the code and claims yourself.

### [Connection](https://ehsanx.github.io/HDSx/weeks/week06-visualization/#connection)

Week 5 checked whether simple summaries agree across R and Python. Week 6 asks whether a visual summary is faithful to the evidence. Week 7 then documents the cohort, missingness, and Table 1 behind those same descriptive claims.

### [Case Study Data Analysis](https://ehsanx.github.io/HDSx/weeks/week06-visualization/#case-study-data-analysis)

The **NHANES Health Equity data spine** now supports code-reading, EDA, visualization, and reproducibility checks. Use the cached CSV/RDS for routine class work; a CDC retrieval script exists for advanced users.

- Cached RDS: [`examples/nhanes-equity/data/nhanes_equity_v6.rds`](https://github.com/ehsanx/HDSx/blob/main/examples/nhanes-equity/data/nhanes_equity_v6.rds)
- CSV snapshot: [`examples/nhanes-equity/data/nhanes_equity_v6.csv`](https://github.com/ehsanx/HDSx/blob/main/examples/nhanes-equity/data/nhanes_equity_v6.csv)
- Case-study README: [`examples/nhanes-equity/README.md`](https://github.com/ehsanx/HDSx/blob/main/examples/nhanes-equity/README.md)

The default classroom path is to use the cached data so the analysis work is reproducible without internet access.

**What to do here:** you may run the code below — it loads the cached CSV and prints two small summaries; reading it carefully is enough unless your week's page asks for more.

```r
library(tidyverse)

candidate_paths <- c(
  "examples/nhanes-equity/data/nhanes_equity_v6.csv",
  "../../examples/nhanes-equity/data/nhanes_equity_v6.csv"
)

nhanes_path <- candidate_paths[file.exists(candidate_paths)][1]
if (is.na(nhanes_path)) {
  stop("Could not find examples/nhanes-equity/data/nhanes_equity_v6.csv")
}

nhanes_analysis <- read_csv(nhanes_path, show_col_types = FALSE)

nhanes_analysis |>
  summarise(
    rows = n(),
    missing_bmi = sum(is.na(BMI)),
    missing_income = sum(is.na(IncomeGroup))
  )

nhanes_analysis |>
  filter(!is.na(BMI), !is.na(IncomeGroup), Age >= 20, Age <= 80) |>
  group_by(IncomeGroup) |>
  summarise(
    n = n(),
    mean_bmi = round(mean(BMI), 1),
    .groups = "drop"
  )
```

### [Reading order](https://ehsanx.github.io/HDSx/weeks/week06-visualization/#reading-order)

Work through the pages in order. Each page is short and self-contained.

1. [viz01 — Why Visualize, and What For](https://ehsanx.github.io/HDSx/weeks/week06-visualization/viz01-overview-and-goals.html)
2. [viz02 — Grammar of a ggplot, and Your First Plot](https://ehsanx.github.io/HDSx/weeks/week06-visualization/viz02-grammar-and-first-plot.html)
3. [viz03 — Worked Example: Descriptive BMI Visualization](https://ehsanx.github.io/HDSx/weeks/week06-visualization/viz03-worked-example.html)
4. [viz04 — How a Plot Can Mislead](https://ehsanx.github.io/HDSx/weeks/week06-visualization/viz04-misleading-design.html)
5. [viz05 — AI Prompts You Can Defend](https://ehsanx.github.io/HDSx/weeks/week06-visualization/viz05-ai-prompts-and-audit.html)
6. [viz06 — In-Class Studio: AI Visual Audit](https://ehsanx.github.io/HDSx/weeks/week06-visualization/viz06-studio-visual-audit.html)
7. [viz07 — Assignment 5 Walkthrough and Reference](https://ehsanx.github.io/HDSx/weeks/week06-visualization/viz07-assignment-a5-and-reference.html)

### [Class plan](https://ehsanx.github.io/HDSx/weeks/week06-visualization/#class-plan)

1. Read the worked example ([viz03](https://ehsanx.github.io/HDSx/weeks/week06-visualization/viz03-worked-example.html)) and name the statistic, grouping variable, exclusions, and limitation.
2. Inspect the flawed plot code referenced in the [studio](https://ehsanx.github.io/HDSx/weeks/week06-visualization/viz06-studio-visual-audit.html).
3. Identify at least three ways the plot could mislead a reader.
4. Revise the plot so the scale, geometry, title, labels, and caption match the evidence.
5. Pair-review the corrected caption and check that it does not imply causality or population inference.

### [Student output](https://ehsanx.github.io/HDSx/weeks/week06-visualization/#student-output)

By the end of class each student has a corrected plot, a caption, a short audit note, and an AI-use note if AI helped draft code or wording.

### [Links](https://ehsanx.github.io/HDSx/weeks/week06-visualization/#links)

- Assignment: [Assignment 5 — Visualization Audit](https://ehsanx.github.io/HDSx/assignments/assignment05-visualization/README.html)
- Milestone: [M1 — Project Proposal](https://ehsanx.github.io/HDSx/milestones/m1-proposal/README.html) (`initial-visual-plan.md` is the connection point)

### [Definition of done](https://ehsanx.github.io/HDSx/weeks/week06-visualization/#definition-of-done)

- The worked example renders from source using a relative path.
- The revised figure has clear labels, an honest scale, and a limitation-aware caption.
- The audit note identifies at least three issues across correctness, design, interpretation, or reproducibility.
- The M1 proposal uses the same standard of transparency for dataset choice, feasibility, and stewardship.

### [What students leave with](https://ehsanx.github.io/HDSx/weeks/week06-visualization/#what-students-leave-with)

One polished descriptive visualization and a reusable checklist for auditing AI-assisted plots before they appear in a report, dashboard, or slide.

## [Why Visualize, and What For](https://ehsanx.github.io/HDSx/weeks/week06-visualization/viz01-overview-and-goals.html)

### [Goal](https://ehsanx.github.io/HDSx/weeks/week06-visualization/viz01-overview-and-goals.html#goal)

Before you write any `ggplot()` code, get clear on what a plot is *for* in a health-data project. A figure is a **claim about evidence** — a reader looks at it, decides what it says, and walks away with a belief. Your job for the next two weeks is to make sure that belief matches what the data can actually support.

### [The four-step pipeline you will follow](https://ehsanx.github.io/HDSx/weeks/week06-visualization/viz01-overview-and-goals.html#the-four-step-pipeline-you-will-follow)

This week's pages all support the same short pipeline. Every visualization you make for the course should run through it:

1. **Load and inspect** the data so you know what is actually there.
2. **Plot** a clear descriptive summary — one figure, one comparison.
3. **Audit** the figure against the data and the question.
4. **Caption** the figure so a reader can interpret it without reading your code.

If any step is skipped, the figure is fragile. If all four are present, the figure can survive an AI review, a peer review, or a project grader.

### [What a "good" descriptive plot does](https://ehsanx.github.io/HDSx/weeks/week06-visualization/viz01-overview-and-goals.html#what-a-good-descriptive-plot-does)

A descriptive plot in this course does three things:

- It names the **statistic** (a count, mean, proportion, median).
- It names the **comparison** (across what groups, time, or condition).
- It names the **limitation** (what the figure does *not* support — e.g., not a causal claim, not a national estimate).

A "bad" plot quietly drops one of these and lets the reader fill in the gap. Your audit habit is what catches that.

### [Where AI fits](https://ehsanx.github.io/HDSx/weeks/week06-visualization/viz01-overview-and-goals.html#where-ai-fits)

You will use an AI co-pilot to draft `ggplot2` code. You will not let it choose your scale, your title, or your caption without review. The Week 3 rule still holds: every AI-drafted chunk gets a `# AI prompt: ... # Verified: ...` comment line, and you check the column names, the missingness handling, and the claim the figure makes.

### [What you produce this week](https://ehsanx.github.io/HDSx/weeks/week06-visualization/viz01-overview-and-goals.html#what-you-produce-this-week)

Two artifacts:

- One revised, captioned `ggplot2` figure based on the NHANES Health Equity CSV (the Assignment 5 deliverable).
- A short M1 visual plan paragraph naming the figure direction for your term project (one part of the Milestone 1 proposal due the same week).

> **Two file formats you will keep seeing: CSV and RDS**
>
> - **CSV (`.csv`)** is a plain-text table: rows and columns separated by commas. Any tool can open it — R, Python, Excel, even a text editor. The classroom dataset `nhanes_equity_v6.csv` is a CSV.
> - **RDS (`.rds`)** is R's own format for saving one R object exactly as it was. Only R reads it (with `readRDS()`). The same classroom dataset is also cached as `nhanes_equity_v6.rds` for R-only workflows.

> **Tip**
>
> The plot you make for A5 does not need to be the same as the figure you sketch for M1. A5 is practice on a known dataset; M1 is your team's plan for your own project. The audit standard is the same in both places.

### [Where this goes next](https://ehsanx.github.io/HDSx/weeks/week06-visualization/viz01-overview-and-goals.html#where-this-goes-next)

[viz02](https://ehsanx.github.io/HDSx/weeks/week06-visualization/viz02-grammar-and-first-plot.html) teaches the grammar of a ggplot from scratch, with one minimal guided figure on the NHANES CSV.

## [Grammar of a ggplot, and Your First Plot](https://ehsanx.github.io/HDSx/weeks/week06-visualization/viz02-grammar-and-first-plot.html)

### [Where this fits](https://ehsanx.github.io/HDSx/weeks/week06-visualization/viz02-grammar-and-first-plot.html#where-this-fits)

[viz01](https://ehsanx.github.io/HDSx/weeks/week06-visualization/viz01-overview-and-goals.html) framed visualization as a claim about evidence. This page teaches the five moving parts of any `ggplot2` figure and walks you through your first plot on the NHANES Health Equity CSV. Everything builds from these five parts.

### [The five moving parts](https://ehsanx.github.io/HDSx/weeks/week06-visualization/viz02-grammar-and-first-plot.html#the-five-moving-parts)

Every ggplot is built from the same five ingredients. You will see all five in the worked example on the next page, so the names matter.

| Part | What it answers | A beginner-friendly analogy |
|---|---|---|
| **Data** | What table are we plotting? | The contents of one box |
| **Mapping (`aes`)** | Which variable goes where (x, y, color, group)? | Telling R which column to draw on which axis |
| **Geometry (`geom_*`)** | What kind of mark (point, line, bar)? | The shape of the ink on the page |
| **Scale and coordinates** | How are values stretched along an axis? | The ruler under the ink |
| **Labels and theme** | What does the reader see in plain text? | The caption around the picture |

If a reader cannot answer "which statistic? across what groups? with what limitation?" from your figure, one of these five parts is doing too little.

### [Setup](https://ehsanx.github.io/HDSx/weeks/week06-visualization/viz02-grammar-and-first-plot.html#setup)

Open your Codespace and start a new code chunk in a `.qmd` file. Run:

```r
library(tidyverse)
```

> **Warning**
>
> `library(tidyverse)` is required every session. If you see "could not find function `ggplot`", run the `library()` line first.

### [Load the cached NHANES CSV](https://ehsanx.github.io/HDSx/weeks/week06-visualization/viz02-grammar-and-first-plot.html#load-the-cached-nhanes-csv)

This is the same file you will use for the worked example and your A5 deliverable. The candidate-path pattern below works whether your `.qmd` is at the repository root or under `weeks/week06-visualization/`.

```r
candidate_paths <- c(
  "examples/nhanes-equity/data/nhanes_equity_v6.csv",
  "../../examples/nhanes-equity/data/nhanes_equity_v6.csv"
)
data_path <- candidate_paths[file.exists(candidate_paths)][1]
nhanes <- read_csv(data_path, show_col_types = FALSE)

glimpse(nhanes)
```

`glimpse()` shows the column names and types. Read them carefully. Misspelling a column name (e.g., `bmi` when the data has `BMI`) is the #1 source of broken ggplots in this course.

### [Your first plot](https://ehsanx.github.io/HDSx/weeks/week06-visualization/viz02-grammar-and-first-plot.html#your-first-plot)

Here is the smallest meaningful ggplot you can build from this dataset: a scatter of one numeric variable against age, with no grouping and no transformation. Try it as is, then change `Weight` to `BMI` or `Height` and re-render.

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

Map the five parts onto this code so the grammar feels concrete:

- **Data:** `nhanes`
- **Mapping:** `aes(x = Age, y = Weight)`
- **Geometry:** `geom_point(alpha = 0.2)` (translucent points so overlap is visible)
- **Scale and coordinates:** the default linear axes (you have not changed them)
- **Labels and theme:** `labs(...) + theme_minimal()`

### [Three things to check on every plot](https://ehsanx.github.io/HDSx/weeks/week06-visualization/viz02-grammar-and-first-plot.html#three-things-to-check-on-every-plot)

After you run any ggplot, ask:

1. **Column names match the data.** Did `glimpse()` confirm `BMI` is uppercase, not `bmi`?
2. **Axes tell a clear story.** Are the units readable? Is the range honest?
3. **Title and subtitle match what is plotted.** Does the title overstate ("BMI rises with age across Canada")? If yes, soften it ("Weight by age in the prepared classroom dataset").

### [Where this goes next](https://ehsanx.github.io/HDSx/weeks/week06-visualization/viz02-grammar-and-first-plot.html#where-this-goes-next)

[viz03](https://ehsanx.github.io/HDSx/weeks/week06-visualization/viz03-worked-example.html) is the first end-to-end worked example: load the CSV, prepare a small descriptive summary, render a labeled figure, and write a caption.

## [Worked Example: Descriptive BMI Visualization](https://ehsanx.github.io/HDSx/weeks/week06-visualization/viz03-worked-example.html)

### [Where this fits](https://ehsanx.github.io/HDSx/weeks/week06-visualization/viz03-worked-example.html#where-this-fits)

You learned the grammar of a ggplot and made one minimal scatter on the [previous page](https://ehsanx.github.io/HDSx/weeks/week06-visualization/viz02-grammar-and-first-plot.html). This page is the first end-to-end visualization of the term: load the cached NHANES Health Equity CSV, prepare a small descriptive summary, render one labeled figure, and write a caption that does not overclaim. We will return to this same figure in [viz04](https://ehsanx.github.io/HDSx/weeks/week06-visualization/viz04-misleading-design.html) to see how easy it is to spoil with a few "improvements."

### [Goal](https://ehsanx.github.io/HDSx/weeks/week06-visualization/viz03-worked-example.html#goal)

This worked example uses the NHANES Health Equity CSV snapshot to build one descriptive visualization. The plot summarizes mean BMI by income group across NHANES cycle. It is **unweighted** and should be interpreted as a classroom visualization exercise, not a population estimate.

> **Definition: weighted vs unweighted**
>
> **Weighted** means the estimate accounts for survey design. **Unweighted** means it only summarizes the observed classroom/cache data. Use unweighted claims only as descriptive classroom practice.

```r
library(tidyverse)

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

### [Prepare a Descriptive Summary](https://ehsanx.github.io/HDSx/weeks/week06-visualization/viz03-worked-example.html#prepare-a-descriptive-summary)

Keep the summary intentionally simple. We are describing the prepared class dataset, not estimating a national trend.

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
  filter(n >= 30)

bmi_by_income_cycle
```

> **Definition: hidden small cell count**
>
> A hidden small cell count is a group with very few observations that may be hidden inside a chart or summary. Do not make strong claims from these groups. That is why the code above keeps only groups with `n >= 30`.

### [Plot](https://ehsanx.github.io/HDSx/weeks/week06-visualization/viz03-worked-example.html#plot)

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

### [Optional Plotly Check](https://ehsanx.github.io/HDSx/weeks/week06-visualization/viz03-worked-example.html#optional-plotly-check)

> **Demo only — not graded**
>
> This pathway is a **demonstration only**. It is not graded and not required. Using it for graded work requires **instructor approval first**. The supported, graded pathway in this course is the Quarto workflow.

`plotly` is an R package that turns a static ggplot into an interactive web graphic — you can hover over points to see values and zoom into regions.

The core assignment uses the static `ggplot2` figure above. If `plotly` is installed, you can preview the same plot interactively while checking labels and tooltips. This extension is optional because static Quarto output is the supported submission path.

```r
# plotly::ggplotly(bmi_plot)
```

### [Caption Template](https://ehsanx.github.io/HDSx/weeks/week06-visualization/viz03-worked-example.html#caption-template)

Use this structure when revising your own plot:

> This figure shows [measure] by [group] across [time/category] using the prepared NHANES Health Equity classroom dataset. The summary is descriptive and unweighted. Records with missing [variables] were excluded. The plot supports comparison of patterns, not causal claims or population-level estimates.

### [Mini Visual Audit Checklist](https://ehsanx.github.io/HDSx/weeks/week06-visualization/viz03-worked-example.html#mini-visual-audit-checklist)

- Does the title describe what is plotted without overstating the claim?
- Is it clear whether the statistic is weighted or unweighted?
- Are axes, groups, and units labeled plainly?
- Are missing values or exclusions disclosed?
- Is the scale chosen to support honest comparison rather than exaggeration?
- Does the caption state the limitation that this is descriptive, not causal?

### [Where this goes next](https://ehsanx.github.io/HDSx/weeks/week06-visualization/viz03-worked-example.html#where-this-goes-next)

Hold onto this figure. The [next page](https://ehsanx.github.io/HDSx/weeks/week06-visualization/viz04-misleading-design.html) walks through six common ways a plot like this can mislead a reader, and [viz06](https://ehsanx.github.io/HDSx/weeks/week06-visualization/viz06-studio-visual-audit.html) is the in-class studio where you apply the audit to a deliberately flawed version of it.

## [How a Plot Can Mislead](https://ehsanx.github.io/HDSx/weeks/week06-visualization/viz04-misleading-design.html)

### [Where this fits](https://ehsanx.github.io/HDSx/weeks/week06-visualization/viz04-misleading-design.html#where-this-fits)

You have a clean, captioned worked example ([viz03](https://ehsanx.github.io/HDSx/weeks/week06-visualization/viz03-worked-example.html)). This page is the audit lens: six common ways a figure that *looks fine* can quietly mislead a reader. Each one shows up in real research, and each one is something an AI co-pilot will produce if you do not push back.

### [Six failure modes](https://ehsanx.github.io/HDSx/weeks/week06-visualization/viz04-misleading-design.html#six-failure-modes)

For each failure mode, you will see the problem in one sentence and the fix in one sentence. Studio time in [viz06](https://ehsanx.github.io/HDSx/weeks/week06-visualization/viz06-studio-visual-audit.html) revisits these on a deliberately flawed plot.

#### [1. Truncated y-axis exaggeration](https://ehsanx.github.io/HDSx/weeks/week06-visualization/viz04-misleading-design.html#truncated-y-axis-exaggeration)

A small difference in means looks huge when the y-axis starts at 27 instead of 0.

- **Symptom:** `coord_cartesian(ylim = c(27.5, 31.5))` on a BMI mean plot, no narrative explanation.
- **Fix:** Start the axis at 0, or at a value justified in the caption. Use `expand_limits(y = 0)` when in doubt.

#### [2. Causal title on a descriptive plot](https://ehsanx.github.io/HDSx/weeks/week06-visualization/viz04-misleading-design.html#causal-title-on-a-descriptive-plot)

A title that says "X causes Y" is a causal claim. Descriptive summaries cannot support it.

- **Symptom:** "Income level causes BMI to rise across NHANES cycles."
- **Fix:** "Mean BMI by income group across NHANES cycles in the prepared classroom dataset."

> **Definition: causal overreach**
>
> A descriptive chart can show a pattern or association, but it does not prove that one factor caused another. Claiming cause from a descriptive plot is called causal overreach.

#### [3. Smoothing across categorical time](https://ehsanx.github.io/HDSx/weeks/week06-visualization/viz04-misleading-design.html#smoothing-across-categorical-time)

`geom_smooth(method = "lm")` draws a line that *implies* a continuous linear trend. NHANES cycles are categorical labels, not a continuous axis.

- **Symptom:** A linear regression line layered across cycle bins.
- **Fix:** Use `geom_line()` plus `geom_point()` to connect descriptive cycle summaries, with no regression overlay.

#### [4. Weighted-vs-unweighted ambiguity](https://ehsanx.github.io/HDSx/weeks/week06-visualization/viz04-misleading-design.html#weighted-vs-unweighted-ambiguity)

If the subtitle says "weighted" but the code does not use a survey weight variable, the reader has been misled.

- **Symptom:** Subtitle: "Weighted BMI trend." Code: `mean(BMI, na.rm = TRUE)` with no weight.
- **Fix:** State plainly that the summary is unweighted, or compute a weighted estimate using the documented weight variable.

#### [5. Silent missingness](https://ehsanx.github.io/HDSx/weeks/week06-visualization/viz04-misleading-design.html#silent-missingness)

Rows with missing BMI or income disappear without a caption.

- **Symptom:** `filter(!is.na(BMI), !is.na(IncomeGroup))` deep inside a pipe with no note in the caption.
- **Fix:** Disclose missing-value exclusions in the caption. Better: report missingness counts before the figure (you will do this on [eda03](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda03-worked-example.html) next week).

#### [6. Hidden small-cell counts](https://ehsanx.github.io/HDSx/weeks/week06-visualization/viz04-misleading-design.html#hidden-small-cell-counts)

A group with `n = 7` plots the same way as a group with `n = 700`, but the reader cannot tell them apart.

- **Symptom:** A small income group plotted as a line with no indication of sparse cells.
- **Fix:** Filter out groups below a minimum count, *or* label them visibly with `n` annotations, *or* report the counts beside the figure.

> **Definition: hidden small cell count**
>
> A hidden small cell count is a group with very few observations that may be hidden inside a chart or summary. Do not make strong claims from these groups.

### [Seeing it: a before/after pair](https://ehsanx.github.io/HDSx/weeks/week06-visualization/viz04-misleading-design.html#seeing-it-a-beforeafter-pair)

Reading about failure modes is one thing; seeing them side by side is another. The two figures below use the same summary as the worked example on [viz03](https://ehsanx.github.io/HDSx/weeks/week06-visualization/viz03-worked-example.html). The first plot combines failure modes #1 and #2. The second plot is the honest version. (This pair is *not* the studio plot — the flawed plot you will audit in [viz06](https://ehsanx.github.io/HDSx/weeks/week06-visualization/viz06-studio-visual-audit.html) has its own problems for you to find.)

```r
library(tidyverse)

candidate_paths <- c(
  "examples/nhanes-equity/data/nhanes_equity_v6.csv",
  "../../examples/nhanes-equity/data/nhanes_equity_v6.csv"
)
data_path <- candidate_paths[file.exists(candidate_paths)][1]
nhanes <- read_csv(data_path, show_col_types = FALSE)

bmi_by_income_cycle <- nhanes |>
  filter(!is.na(BMI), !is.na(IncomeGroup), !is.na(Cycle), Age >= 20, Age <= 80) |>
  group_by(Cycle, IncomeGroup) |>
  summarise(n = n(), mean_bmi = mean(BMI), .groups = "drop") |>
  filter(n >= 30)
```

**Before — truncated axis and causal title.** The y-axis starts near the data, so small gaps look dramatic, and the title makes a claim the descriptive summary cannot support:

```r
ggplot(
  bmi_by_income_cycle,
  aes(x = Cycle, y = mean_bmi, color = IncomeGroup, group = IncomeGroup)
) +
  geom_line(linewidth = 1.2) +
  geom_point(size = 2.5) +
  scale_color_brewer(palette = "Dark2") +
  coord_cartesian(ylim = c(27.5, 31.5)) +
  labs(
    title = "Income level causes BMI to rise across NHANES cycles",
    x = "NHANES cycle",
    y = "Mean BMI",
    color = "Income group"
  ) +
  theme_minimal(base_size = 12) +
  theme(axis.text.x = element_text(angle = 45, hjust = 1), legend.position = "bottom")
```

**After — honest scale and descriptive title.** Same data, same geometry. The axis starts at 0, the title describes instead of claiming cause, and the caption discloses the exclusions:

```r
ggplot(
  bmi_by_income_cycle,
  aes(x = Cycle, y = mean_bmi, color = IncomeGroup, group = IncomeGroup)
) +
  geom_line(linewidth = 1.2) +
  geom_point(size = 2.5) +
  scale_color_brewer(palette = "Dark2") +
  expand_limits(y = 0) +
  labs(
    title = "Mean BMI by income group across NHANES cycles",
    subtitle = "Adults age 20-80 in the prepared class dataset; unweighted descriptive summary",
    x = "NHANES cycle",
    y = "Mean BMI",
    color = "Income group",
    caption = "Records with missing BMI, income, or cycle excluded; groups under n = 30 removed.\nDescriptive only, not a causal or population estimate."
  ) +
  theme_minimal(base_size = 12) +
  theme(axis.text.x = element_text(angle = 45, hjust = 1), legend.position = "bottom")
```

Notice what the fix did *not* change: the data, the geometry, and the colors are identical. Honest visualization is mostly about scale, title, and disclosure.

### [Why six and not sixty](https://ehsanx.github.io/HDSx/weeks/week06-visualization/viz04-misleading-design.html#why-six-and-not-sixty)

You will see other failure modes in the wild — duplicated colors, default rainbow palettes, dual axes, missing legends. The six above account for most of the issues you will catch when auditing an AI-drafted plot for descriptive health data work in this course. Master these first.

### [A quick audit habit](https://ehsanx.github.io/HDSx/weeks/week06-visualization/viz04-misleading-design.html#a-quick-audit-habit)

When you finish a plot, ask three questions out loud:

1. Could a reader make a causal claim from this title or caption?
2. Could a small difference look bigger than it is because of the axis?
3. Is missingness, exclusion, or small-cell count visible to the reader?

If any answer is "yes" or "I don't know," revise the figure or the caption before moving on.

### [Where this goes next](https://ehsanx.github.io/HDSx/weeks/week06-visualization/viz04-misleading-design.html#where-this-goes-next)

[viz05](https://ehsanx.github.io/HDSx/weeks/week06-visualization/viz05-ai-prompts-and-audit.html) shows how to write AI prompts that produce plots you can defend, and how to audit what the AI gives you.

## [AI Prompts You Can Defend](https://ehsanx.github.io/HDSx/weeks/week06-visualization/viz05-ai-prompts-and-audit.html)

### [Where this fits](https://ehsanx.github.io/HDSx/weeks/week06-visualization/viz05-ai-prompts-and-audit.html#where-this-fits)

You can build a ggplot from scratch ([viz02](https://ehsanx.github.io/HDSx/weeks/week06-visualization/viz02-grammar-and-first-plot.html)) and you can spot six common failure modes ([viz04](https://ehsanx.github.io/HDSx/weeks/week06-visualization/viz04-misleading-design.html)). This page connects the two: how to ask an AI co-pilot for plot code without inheriting its bad defaults, and how to audit what it gives you.

### [Why this matters](https://ehsanx.github.io/HDSx/weeks/week06-visualization/viz05-ai-prompts-and-audit.html#why-this-matters)

If you paste "make me a nice plot of NHANES" into a chat window, the model will produce something — possibly with a flashy palette, a trend line, and a confident title. None of those choices were yours. None of them were audited. By the time the figure is in your report, you own them anyway.

The fix is to write prompts that **constrain the model** instead of decorate the request.

### [Three prompt templates that work](https://ehsanx.github.io/HDSx/weeks/week06-visualization/viz05-ai-prompts-and-audit.html#three-prompt-templates-that-work)

#### [Template 1 — Start from the data, not the picture](https://ehsanx.github.io/HDSx/weeks/week06-visualization/viz05-ai-prompts-and-audit.html#template-1-start-from-the-data-not-the-picture)

> I have a data frame called `bmi_by_income_cycle` with columns `Cycle`, `IncomeGroup`, `n`, and `mean_bmi`. Write a `ggplot2` figure that shows `mean_bmi` on the y-axis and `Cycle` on the x-axis, with one line per `IncomeGroup`. The summary is unweighted and descriptive. Do not add a trend line or smoothing.

What this prompt does well: it names the data, the variables, the geometry, and what *not* to add.

#### [Template 2 — Ask for an honest scale and labels](https://ehsanx.github.io/HDSx/weeks/week06-visualization/viz05-ai-prompts-and-audit.html#template-2-ask-for-an-honest-scale-and-labels)

> Add `labs(...)` to the figure above so the title describes the comparison without making a causal claim, the subtitle states that the summary is unweighted and uses adults age 20-80, and the caption discloses that records with missing BMI, income, or cycle were excluded.

What this prompt does well: it tells the model what each label should *do*, not just that there should be labels.

#### [Template 3 — Ask for a caption that names the limitation](https://ehsanx.github.io/HDSx/weeks/week06-visualization/viz05-ai-prompts-and-audit.html#template-3-ask-for-a-caption-that-names-the-limitation)

> Write a one-sentence caption for this figure that names the statistic (mean BMI), the comparison (across NHANES cycles, by income group), the data source (prepared NHANES Health Equity classroom CSV), the exclusions (missing values, ages outside 20-80), and one limitation (descriptive only, not a population estimate).

What this prompt does well: the model now has a checklist of what the caption must contain.

### [Auditing what the model gives you](https://ehsanx.github.io/HDSx/weeks/week06-visualization/viz05-ai-prompts-and-audit.html#auditing-what-the-model-gives-you)

After you paste in any AI-drafted plot code, walk through this checklist before you accept it:

1. **Column names match the data.** Run `glimpse(your_data)` and compare.
2. **Geometry is appropriate.** No smoothing across categorical cycles. No regression lines on a descriptive summary.
3. **Scale is honest.** Does the y-axis start at 0, or is there a stated reason it does not?
4. **Title and subtitle are descriptive.** No "X causes Y" wording.
5. **Caption discloses exclusions and limitation.** Missing values, cohort restrictions, weighted vs unweighted.
6. **`na.rm = TRUE` is present** wherever the summary uses a numeric column that may have `NA`.

If any item fails, edit the code or the labels before rendering.

### [The paper-trail rule (still in force)](https://ehsanx.github.io/HDSx/weeks/week06-visualization/viz05-ai-prompts-and-audit.html#the-paper-trail-rule-still-in-force)

From Week 3: every AI-drafted chunk in your `.qmd` gets a two-line comment.

```r
# AI prompt: "Plot mean_bmi by Cycle, one line per IncomeGroup, no smoothing"
# Verified: columns match glimpse(); no smoother; descriptive title; caption lists exclusions
bmi_plot <- ggplot(bmi_by_income_cycle, aes(...)) + ...
```

This is the same audit log you used in Week 3 for data wrangling. The course AI policy requires it for graded work.

### [A note on what NOT to ask the AI](https://ehsanx.github.io/HDSx/weeks/week06-visualization/viz05-ai-prompts-and-audit.html#a-note-on-what-not-to-ask-the-ai)

- Do not paste row-level NHANES data into an external chat window. Aggregate first.
- Do not ask the AI to "decide" whether income causes BMI. The figure is descriptive; causal language is your responsibility to remove.
- Do not accept a "looks fine to me" from the model as audit evidence. The audit is yours.

### [Where this goes next](https://ehsanx.github.io/HDSx/weeks/week06-visualization/viz05-ai-prompts-and-audit.html#where-this-goes-next)

[viz06](https://ehsanx.github.io/HDSx/weeks/week06-visualization/viz06-studio-visual-audit.html) is the in-class studio where you apply all of this to a deliberately flawed plot.

## [In-Class Studio: AI Visual Audit](https://ehsanx.github.io/HDSx/weeks/week06-visualization/viz06-studio-visual-audit.html)

### [Where this fits](https://ehsanx.github.io/HDSx/weeks/week06-visualization/viz06-studio-visual-audit.html#where-this-fits)

You have the worked example ([viz03](https://ehsanx.github.io/HDSx/weeks/week06-visualization/viz03-worked-example.html)), the audit categories ([viz04](https://ehsanx.github.io/HDSx/weeks/week06-visualization/viz04-misleading-design.html)), and the AI-prompt pattern ([viz05](https://ehsanx.github.io/HDSx/weeks/week06-visualization/viz05-ai-prompts-and-audit.html)). This page is the in-class studio where you put all three to work: read a deliberately flawed plot, identify at least three problems, revise the plot, and write a short audit note. The same workflow is what Assignment 5 expects, so think of this as the dress rehearsal.

### [Before you start](https://ehsanx.github.io/HDSx/weeks/week06-visualization/viz06-studio-visual-audit.html#before-you-start)

Take 2 minutes to check that your Codespace is ready:

1. `library(tidyverse)` runs without error.
2. The cached data file resolves from the repository root: `examples/nhanes-equity/data/nhanes_equity_v6.csv`.
3. The rendered [Week 6 worked example](https://ehsanx.github.io/HDSx/weeks/week06-visualization/viz03-worked-example.html) opens in the
   course book; you do not need its source file in your personal workspace.

If any of those three fail, raise it with your debugging partner before moving on.

### [Goal](https://ehsanx.github.io/HDSx/weeks/week06-visualization/viz06-studio-visual-audit.html#goal)

Evaluate one AI-generated visualization for correctness, clarity, bias, aggregation choices, and misleading design. Then revise it so the visual matches the evidence.

### [Inputs](https://ehsanx.github.io/HDSx/weeks/week06-visualization/viz06-studio-visual-audit.html#inputs)

- Worked example to compare against: [`weeks/week06-visualization/viz03-worked-example.qmd`](https://ehsanx.github.io/HDSx/weeks/week06-visualization/viz03-worked-example.html)
- Dataset: [`examples/nhanes-equity/data/nhanes_equity_v6.csv` (view on GitHub)](https://github.com/ehsanx/HDSx/blob/main/examples/nhanes-equity/data/nhanes_equity_v6.csv)

- Flawed plot code in your personal workspace (the artifact you will audit):
  `assignments/assignment05-visualization/flawed-plot-code.R`

### [Activity Steps](https://ehsanx.github.io/HDSx/weeks/week06-visualization/viz06-studio-visual-audit.html#activity-steps)

1. Review the worked example and note how it labels the data source, statistic, and limitation.
2. In your personal workspace, open
   `assignments/assignment05-visualization/flawed-plot-code.R` and read the
   comments and output labels before you run it.

3. Run the script from your personal workspace root with
   `source("assignments/assignment05-visualization/flawed-plot-code.R")`.
4. Look at the figure. It may appear in a plot viewer pane. If it does not, no problem: the script also saves `flawed-plot.png` in your current working folder (run `getwd()` if you are unsure where that is). Find the PNG in the Explorer, right-click it, and choose **Open Preview**.
5. List at least three issues that could mislead a reader. Tag each one with one of the audit categories below.
6. Revise the plot so the title, scale, grouping, and caption match the evidence. Keep the cohort restriction explicit.
7. Write a short note explaining what you changed and why.

### [Audit Categories](https://ehsanx.github.io/HDSx/weeks/week06-visualization/viz06-studio-visual-audit.html#audit-categories)

- **Correctness:** Does the plot show what the title and labels claim?
- **Design:** Do scale, color, ordering, and geometry support fair comparison?
- **Interpretation:** Does the caption avoid causal or population-level claims that the plot cannot support?
- **Bias and aggregation:** Could grouping, missingness, or small counts hide important variation?
- **Reproducibility:** Can another person rerun the code from the repository root using relative paths?

### [Required Outputs (studio draft)](https://ehsanx.github.io/HDSx/weeks/week06-visualization/viz06-studio-visual-audit.html#required-outputs-studio-draft)

These are the draft files you produce in class. The Assignment 5 deliverable list ([viz07](https://ehsanx.github.io/HDSx/weeks/week06-visualization/viz07-assignment-a5-and-reference.html)) is the same set, polished.

- `visual-audit-note.md` — at least three issues with category, why it matters, and the corrected approach.
- `visualization-audit.qmd` — a rerunnable Quarto file that creates the corrected plot and explains the revision.
- `corrected-plot.png` — the exported corrected plot.
- `caption.md` — a caption that states the statistic, data source, exclusions, and limitations.
- `ai-use-note.md` — if you used AI, explain what it helped with and how you checked the result.

> **What a strong audit-note entry looks like**
>
> Each entry in `visual-audit-note.md` should give this level of evidence. This example is generic — it is **not** one of the planted issues in this studio's plot:
>
> - **Issue:** the draft layered `geom_smooth(method = "lm")` across NHANES cycles.
> - **Category:** design.
> - **Why it matters:** cycles are categorical labels, so a regression line implies a continuous trend the data cannot support.
> - **Correction:** replaced the smoother with `geom_line() + geom_point()` connecting the cycle summaries.

### [Completion Check](https://ehsanx.github.io/HDSx/weeks/week06-visualization/viz06-studio-visual-audit.html#completion-check)

You are done with the studio when a peer can rerun your corrected plot, identify the main comparison without reading your code, and see at least one explicit limitation in the caption.

### [Where this goes next](https://ehsanx.github.io/HDSx/weeks/week06-visualization/viz06-studio-visual-audit.html#where-this-goes-next)

Polish the studio drafts into the Assignment 5 submission. [viz07](https://ehsanx.github.io/HDSx/weeks/week06-visualization/viz07-assignment-a5-and-reference.html) walks through the seven A5 files one by one and connects the work to the M1 visual plan due the same week.

## [Assignment 5 Walkthrough and Reference](https://ehsanx.github.io/HDSx/weeks/week06-visualization/viz07-assignment-a5-and-reference.html)

### [Where this fits](https://ehsanx.github.io/HDSx/weeks/week06-visualization/viz07-assignment-a5-and-reference.html#where-this-fits)

You have the worked example, the failure modes, the prompt templates, and the studio drafts. This page is the bridge from in-class work to the Assignment 5 submission. The deliverables listed here are the same set in the [A5 README](https://ehsanx.github.io/HDSx/assignments/assignment05-visualization/README.html) — this page explains what goes into each one and how to verify it.

### [Deadline and link to M1](https://ehsanx.github.io/HDSx/weeks/week06-visualization/viz07-assignment-a5-and-reference.html#deadline-and-link-to-m1)

Assignment 5 is due the Monday after Week 6 class, 4 PM. The Milestone 1 (Project Proposal) `initial-visual-plan.md` is due the same Monday. The two pieces of work share a standard of transparency, but they are *different* artifacts: A5 polishes a plot from the NHANES classroom CSV; M1 sketches one planned figure for your team's project. Do not conflate them.

#### [How the audit habit carries into your M1 proposal](https://ehsanx.github.io/HDSx/weeks/week06-visualization/viz07-assignment-a5-and-reference.html#how-the-audit-habit-carries-into-your-m1-proposal)

The five audit categories you practiced in [viz06](https://ehsanx.github.io/HDSx/weeks/week06-visualization/viz06-studio-visual-audit.html) map directly onto the evidence and claims in your M1 proposal:

- **Correctness:** the claims in your proposal must match what your chosen dataset can actually show.
- **Design:** the planned figure in `initial-visual-plan.md` should name the statistic and the comparison, not just promise "a chart."
- **Interpretation:** write proposal claims as descriptive ("we will describe...") rather than causal ("we will show X causes Y").
- **Bias and aggregation:** say which groups in your dataset may be small or missing, and how your team will disclose that.
- **Reproducibility:** commit to relative paths and rerunnable code from the first proposal draft.

Your `m1-link-note.md` (deliverable 6 below) is where you record this connection in your own words.

### [The seven A5 deliverables, explained](https://ehsanx.github.io/HDSx/weeks/week06-visualization/viz07-assignment-a5-and-reference.html#the-seven-a5-deliverables-explained)

Each file goes in `assignments/assignment05-visualization/submission/`.

#### [1. `visualization-audit.qmd`](https://ehsanx.github.io/HDSx/weeks/week06-visualization/viz07-assignment-a5-and-reference.html#visualization-audit.qmd)

A rerunnable Quarto file that loads the cached CSV with a relative path, prepares a descriptive summary, renders the final corrected plot, and includes one or two short paragraphs explaining what you revised and why.

- **Verify:** open it in a fresh Codespace, render top to bottom, no errors.

#### [2. `visualization-audit.html`](https://ehsanx.github.io/HDSx/weeks/week06-visualization/viz07-assignment-a5-and-reference.html#visualization-audit.html)

The rendered output of the `.qmd` above. Quarto writes this when you click Render.

- **Verify:** open the HTML in the Codespaces preview and confirm the figure, caption, and audit paragraph all appear.

#### [3. `corrected-plot.png`](https://ehsanx.github.io/HDSx/weeks/week06-visualization/viz07-assignment-a5-and-reference.html#corrected-plot.png)

The exported corrected plot as a static image, written from code rather than by screenshot.

To save your corrected ggplot, use:

```r
ggsave(
  "assignments/assignment05-visualization/submission/corrected-plot.png",
  plot = last_plot(),
  width = 7,
  height = 5
)
```

Confirm the file appears in the submission folder before committing.

Step by step:

1. Run the code that draws your corrected plot, so it is the most recent figure in your session.
2. Run the `ggsave()` call above. `plot = last_plot()` means "the most recent ggplot I drew." If you stored the plot in a variable, pass that instead: `plot = my_corrected_plot`.
3. The path starts from the repository root, so run it from there. If your R session is already inside the submission folder, shorten the path to `"corrected-plot.png"`.
4. Check the result in VS Code: find the PNG in the Explorer panel, right-click it, and choose **Open Preview** to confirm it opens and looks right.

- **Verify:** the PNG exists, opens, and matches what the rendered HTML shows.

#### [4. `visual-audit-note.md`](https://ehsanx.github.io/HDSx/weeks/week06-visualization/viz07-assignment-a5-and-reference.html#visual-audit-note.md)

A short note listing at least three issues you identified in the flawed plot from [viz06](https://ehsanx.github.io/HDSx/weeks/week06-visualization/viz06-studio-visual-audit.html). For each issue, write one sentence on what it was, one sentence on why it matters, and one sentence on how you corrected it.

- **Verify:** three issues, each tagged with a category from [viz04](https://ehsanx.github.io/HDSx/weeks/week06-visualization/viz04-misleading-design.html) (correctness, design, interpretation, bias/aggregation, or reproducibility).

#### [5. `caption.md`](https://ehsanx.github.io/HDSx/weeks/week06-visualization/viz07-assignment-a5-and-reference.html#caption.md)

The caption for your final figure. Use the template from [viz03](https://ehsanx.github.io/HDSx/weeks/week06-visualization/viz03-worked-example.html):

> This figure shows [measure] by [group] across [time/category] using the prepared NHANES Health Equity classroom dataset. The summary is descriptive and unweighted. Records with missing [variables] were excluded. The plot supports comparison of patterns, not causal claims or population-level estimates.

- **Verify:** the caption names the statistic, the data source, the exclusions, and one limitation.

#### [6. `m1-link-note.md` \[brief — 1-3 focused bullets or sentences are enough\]](https://ehsanx.github.io/HDSx/weeks/week06-visualization/viz07-assignment-a5-and-reference.html#m1-link-note.md-brief-1-3-focused-bullets-or-sentences-are-enough)

Two or three sentences connecting the visualization standard from this assignment to your M1 visual plan. What did this assignment change about the figure your team plans to make? Did it change your dataset choice, the exclusions you will document, or the caption your team will write?

- **Verify:** the note is specific to *your team's* project, not generic advice.

#### [7. `ai-use-note.md`](https://ehsanx.github.io/HDSx/weeks/week06-visualization/viz07-assignment-a5-and-reference.html#ai-use-note.md)

If you used AI to draft code or wording, name what it helped with and how you verified the result. If you did not use AI, write one sentence saying so.

Copy your inline `# AI prompt:` / `# Verified:` comment pairs into the note's audit trail. The template and a filled example are on the [assignments index](https://ehsanx.github.io/HDSx/assignments/#the-official-ai-documentation-rule).

- **Verify:** specific (which chunk? which prompt template?), not vague ("I used Copilot").

### [Reproducibility checklist for A5](https://ehsanx.github.io/HDSx/weeks/week06-visualization/viz07-assignment-a5-and-reference.html#reproducibility-checklist-for-a5)

Before you click submit:

- The `.qmd` renders in a fresh Codespace with no manual edits.
- The data path is relative (`examples/nhanes-equity/data/nhanes_equity_v6.csv`).
- The PNG is generated by code (or a documented render step), not by screenshot.
- The caption uses the descriptive template and does not imply causality or national prevalence.
- Use the course devcontainer packages. If an additional package was approved,
  record it in your dependency note and the workspace setup so a fresh
  Codespace can install it.
- All seven files are committed and pushed to your GitHub repo.

### [Accessibility (good practice, not a graded deliverable)](https://ehsanx.github.io/HDSx/weeks/week06-visualization/viz07-assignment-a5-and-reference.html#accessibility-good-practice-not-a-graded-deliverable)

A plain-language alt text sentence next to your figure helps screen-reader users, colour-blind reviewers, and busy policymakers. The A5 rubric does not score alt text — it is encouraged practice. If you want to try it, add `fig-alt:` as a chunk option:

```r
```

### [ggplot2 quick reference](https://ehsanx.github.io/HDSx/weeks/week06-visualization/viz07-assignment-a5-and-reference.html#ggplot2-quick-reference)

| Need | Code | Note |
|---|---|---|
| Load packages | `library(tidyverse)` | Every session |
| Set data + mapping | `ggplot(df, aes(x, y))` | The starting point |
| Points | `geom_point()` | Use `alpha` for overlap |
| Lines connecting summaries | `geom_line() + geom_point()` | Better than `geom_smooth()` for descriptive cycle data |
| Bars / columns | `geom_col()` | For pre-aggregated counts |
| Labels | `labs(title, subtitle, x, y, caption)` | Caption goes under the figure |
| Honest y-axis | `expand_limits(y = 0)` | Start at zero unless you justify otherwise |
| Theme | `theme_minimal()` | Clean default |
| Save figure | `ggsave("plot.png", plot, width = 6, height = 4)` | Code-generated, not screenshot; for A5 use the full submission-folder path (see deliverable 3) |

### [Visual audit checklist](https://ehsanx.github.io/HDSx/weeks/week06-visualization/viz07-assignment-a5-and-reference.html#visual-audit-checklist)

A short version of the five questions from [viz04](https://ehsanx.github.io/HDSx/weeks/week06-visualization/viz04-misleading-design.html):

- Title and caption do not imply causation.
- Y-axis starts at 0 or has a stated reason.
- Geometry suits descriptive data (no smoother across categorical x).
- Weighted vs unweighted is stated.
- Missingness and exclusions are disclosed.
- Small-cell counts are visible or filtered out.

### [Five quick knowledge checks](https://ehsanx.github.io/HDSx/weeks/week06-visualization/viz07-assignment-a5-and-reference.html#five-quick-knowledge-checks)

1. What are the five moving parts of a ggplot?
2. Name two failure modes from [viz04](https://ehsanx.github.io/HDSx/weeks/week06-visualization/viz04-misleading-design.html) and one fix for each.
3. Why is `geom_smooth(method = "lm")` rarely appropriate for NHANES cycle data?
4. What two lines of comment should appear above any AI-drafted chunk?
5. What is the difference in scope between Assignment 5 and the M1 `initial-visual-plan.md`?

### [Where this goes next](https://ehsanx.github.io/HDSx/weeks/week06-visualization/viz07-assignment-a5-and-reference.html#where-this-goes-next)

Next week ([Week 7](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/)) builds the EDA evidence behind the descriptive claims you have been plotting: cohort definition, missingness reporting, Table 1, and the AI audit categories.

## [Assignment 5: Visualization Audit](https://ehsanx.github.io/HDSx/assignments/assignment05-visualization/README.html)

### [Purpose](https://ehsanx.github.io/HDSx/assignments/assignment05-visualization/README.html#purpose)

This assignment turns a descriptive summary into an honest visual explanation. You will create a `ggplot2` visualization, audit a flawed plot, revise your own design, and write a caption that states the statistic, data source, exclusions, and limitations.

### [Learning Objectives](https://ehsanx.github.io/HDSx/assignments/assignment05-visualization/README.html#learning-objectives)

- Create a clear `ggplot2` visualization from the NHANES classroom dataset.
- Identify misleading scale, title, grouping, missingness, and caption choices.
- Revise a plot so the visual design matches the evidence.
- Explain the descriptive and unweighted limits of the figure.
- Connect visualization readiness to the M1 project proposal.

### [Inputs](https://ehsanx.github.io/HDSx/assignments/assignment05-visualization/README.html#inputs)

- Dataset: `examples/nhanes-equity/data/nhanes_equity_v6.csv`
- Worked example: `weeks/week06-visualization/viz03-worked-example.qmd`
- Studio activity: `weeks/week06-visualization/viz06-studio-visual-audit.qmd`
- Walkthrough and reference: `weeks/week06-visualization/viz07-assignment-a5-and-reference.qmd`

- Flawed plot starter in your personal workspace:
  `assignments/assignment05-visualization/flawed-plot-code.R`
- Visual-audit template in your personal workspace:
  `assignments/assignment05-visualization/visual-audit-note-template.md`
- M1 connection: `milestones/m1-proposal/README.md`

### [Tasks](https://ehsanx.github.io/HDSx/assignments/assignment05-visualization/README.html#tasks)

1. Create or use the folder `assignments/assignment05-visualization/submission/`.
2. Review the Week 6 worked example.
3. Choose one descriptive comparison from the NHANES CSV snapshot.
4. Draft an initial plot using R and `ggplot2`.
5. Audit the flawed plot starter and your own draft for scale choices, labels, missing context, aggregation, and overclaiming.
6. Revise your plot so it supports a descriptive interpretation.
7. Export the corrected plot as `corrected-plot.png`.
8. Write a caption that includes data source, statistic, exclusions, and limitation.
9. Add a `plotly` preview [optional — include only if relevant to your project]: only if it helps you inspect the figure; the required submission is still the static plot.
10. Write a short M1 link note naming how the visualization standard affects your project dataset, audience, or feasibility.

### [AI-Use Expectations](https://ehsanx.github.io/HDSx/assignments/assignment05-visualization/README.html#ai-use-expectations)

AI may help draft `ggplot2` code, suggest labels, or identify possible visual problems. You must verify the code against real column names, check that the scale does not exaggerate the result, and remove causal or population-level claims that the plot cannot support. Include `ai-use-note.md`.

### [Reproducibility Requirements](https://ehsanx.github.io/HDSx/assignments/assignment05-visualization/README.html#reproducibility-requirements)

- The Quarto file must render in GitHub Codespaces.
- The dataset path must be relative.
- The plot image must be exported by code or a documented render step.
- Captions must state that the analysis is descriptive and unweighted when using the classroom NHANES snapshot.

### [What To Submit](https://ehsanx.github.io/HDSx/assignments/assignment05-visualization/README.html#what-to-submit)

Place all submission files in:

```text
assignments/assignment05-visualization/submission/
```

Submit these files:

- `visualization-audit.qmd` [required]: rerunnable Quarto file that loads the CSV, creates the final plot, and explains the revision.
- `visualization-audit.html` [required]: rendered output.
- `corrected-plot.png` [required]: exported final plot.
- `visual-audit-note.md` [required]: at least three issues checked or corrected.
- `caption.md` [required] [brief — 1-3 focused bullets or sentences are enough]: final figure caption.
- `m1-link-note.md` [required] [brief — 1-3 focused bullets or sentences are enough]: two or three sentences connecting the visualization standard to M1.
- `ai-use-note.md` [required]: what AI helped with and how you checked it, or a sentence saying AI was not used.

### [Submission Route](https://ehsanx.github.io/HDSx/assignments/assignment05-visualization/README.html#submission-route)

Submit your GitHub repository link on Canvas after committing and syncing the required files.

### [Grading Checklist](https://ehsanx.github.io/HDSx/assignments/assignment05-visualization/README.html#grading-checklist)

Canvas applies a 7-point rubric. This assignment is part of the best-4-of-6 set for Assignments 4-9:

| Criterion | Points |
|---|---:|
| Plot is generated by rerunnable `ggplot2` code with relative paths | 1.5 |
| Visual audit identifies at least three meaningful issues | 1 |
| Corrected plot improves scale, labeling, grouping, or caption clarity | 1.5 |
| Caption states statistic, source, exclusions, and limitations | 1 |
| Interpretation stays descriptive and non-causal | 0.75 |
| AI-use note and M1 link note are specific | 0.75 |
| Required files are committed and synced | 0.5 |

### [Definition of Done](https://ehsanx.github.io/HDSx/assignments/assignment05-visualization/README.html#definition-of-done)

You are done when a peer can render `visualization-audit.qmd`, see the corrected plot, understand the main comparison from the caption, and identify how you checked the plot for misleading design.

## [M1: Project Proposal](https://ehsanx.github.io/HDSx/milestones/m1-proposal/README.html)

> **See a worked example**
>
> The [M1 submission in the NHANES worked example](https://ehsanx.github.io/HDSx/milestones/example-nhanes/m1.html) shows one illustrative version of this milestone. Use it for structure and depth — your project must be your own.

### [Purpose](https://ehsanx.github.io/HDSx/milestones/m1-proposal/README.html#purpose)

M1 turns a broad project idea into a scoped, feasible, and ethically grounded analytic plan. The proposal should make the audience, data source, question, reproducibility plan, and first visualization direction clear enough for feedback.

### [Due Timing](https://ehsanx.github.io/HDSx/milestones/m1-proposal/README.html#due-timing)

Submit by the Week 6 deadline posted in Canvas. This milestone prepares the group for Week 7 preliminary analysis and Week 8 dashboard prototyping.

### [Points and Score Ownership](https://ehsanx.github.io/HDSx/milestones/m1-proposal/README.html#points-and-score-ownership)

M1 is worth **5 course points** and receives one group score. The checklist
below guides the direct 0–5 score; no contribution multiplier or performance-band
conversion is used.

The five points are allocated across these broad criteria:

| Criterion | Points |
|---|---:|
| Proposal scope, audience, KT purpose, and questions | 1 |
| Data provenance, access, privacy, stewardship, and relevant equity risks | 1 |
| Initial visual direction and risk of misinterpretation | 1 |
| Feasibility and reproducibility plan | 1 |
| AI-use audit and complete, synced submission evidence | 1 |
| **Total** | **5** |

These are broad judgments, not collections of micro-deductions. A
substantively complete, internally consistent proposal can earn full credit
without research-grade polish.

### [Required Deliverables](https://ehsanx.github.io/HDSx/milestones/m1-proposal/README.html#required-deliverables)

Create or update:

```text
milestones/m1-proposal/submission/
```

Include these files. All five are required; tags follow [How To Read Submission Lists](https://ehsanx.github.io/HDSx/assignments/#how-to-read-submission-lists).

- `proposal.md` [required]
- `data-intake-card.md` [required]
- `initial-visual-plan.md` [required]
- `reproducibility-plan.md` [required]
- `ai-use-note.md` [required]

### [What To Submit](https://ehsanx.github.io/HDSx/milestones/m1-proposal/README.html#what-to-submit)

Submit your GitHub repository link on Canvas after committing and syncing the files above. In the Canvas comment box, include the latest commit hash and the folder path for the milestone.

### [Proposal Guidance](https://ehsanx.github.io/HDSx/milestones/m1-proposal/README.html#proposal-guidance)

Every field below is [required] unless it carries its own tag.

`proposal.md` should include:

- project title
- group members
- audience and KT purpose
- one primary question
- one secondary question
- expected data source
- planned analytic output
- known limitations

KT purpose means the practical communication goal of your project: who needs to understand the result, what decision or conversation it supports, and what caution they need.

The secondary question is not the primary question in different words. It should narrow or extend the primary one. For example, primary: "How does average systolic blood pressure differ across income groups in NHANES adults?" Secondary: "Does that difference look similar for men and women?"

`data-intake-card.md` should summarize:

- data source and steward
- access method
- file format
- unit of analysis
- key variables
- privacy and stewardship considerations
- Indigenous Data Sovereignty or CARE/OCAP awareness [when relevant — required if your data involve Indigenous Peoples, communities, or services]

CARE/OCAP are principles and frameworks for responsible governance of Indigenous data. If your dataset includes Indigenous identifiers, communities, territories, or services, link back to the [Week 1 guidance](https://ehsanx.github.io/HDSx/weeks/week01-health-data-ethics/) before proceeding.

`initial-visual-plan.md` should include:

- one planned figure
- what the figure should help the audience decide or understand
- one risk of misinterpretation

`reproducibility-plan.md` should include:

- expected repository folders
- data access plan
- package/dependency notes
- how another student could rerun the work

### [Reproducibility Expectations](https://ehsanx.github.io/HDSx/milestones/m1-proposal/README.html#reproducibility-expectations)

Use relative paths. Do not commit restricted, private, or identifiable data. If public data are too large for GitHub, commit a small sample or documented access script and explain how the full file is obtained.

### [AI-Use Expectations](https://ehsanx.github.io/HDSx/milestones/m1-proposal/README.html#ai-use-expectations)

AI may help brainstorm wording, search terms, or code structure. Students must verify data-source claims, privacy considerations, citations, and feasibility. Include an `ai-use-note.md` describing what AI helped with and what was checked manually.

### [Full-Credit Preparation Checklist](https://ehsanx.github.io/HDSx/milestones/m1-proposal/README.html#full-credit-preparation-checklist)

A substantively complete submission should show:

- the question is specific and feasible
- the audience and KT purpose are named
- data provenance and access are documented
- privacy, stewardship, and equity risks are acknowledged
- at least one visualization direction is described
- reproducibility plan is concrete
- AI use is disclosed and audited

### [Definition Of Done](https://ehsanx.github.io/HDSx/milestones/m1-proposal/README.html#definition-of-done)

M1 is done when another group can read the proposal and understand what you will analyze, why it matters, what data you will use, and how the work will be rerun.
