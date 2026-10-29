# Course textbook: Week 7, EDA, Table 1 & AI Auditing

Every chapter of Week 7 of the course textbook, *Health Data Science: AI and Knowledge Translation* (HDSx), in book order, followed by the Assignment 6 and Milestone 2 instructions it links to. Each heading links to that section of the published book: <https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/>.

Taken from the book's source, github.com/ehsanx/HDSx at commit 4056e84. Comments and video embeds are left out.

## [Week 7: EDA, Table 1 & AI Auditing](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/)

### [Overview](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/#overview)

This week builds the audit trail behind a descriptive analysis. You will define an analysis cohort, check missingness, create a Table 1-style summary, and audit a planted-error starter that mimics common AI-assisted mistakes.

A Table 1 is a descriptive summary of the cohort before the main analysis. It usually shows who is included, key variables, missingness, and basic group summaries. It is not a causal result. Worked examples of every piece — cohort definition, exclusions, the missingness table, complete-case analysis, and a sample Table 1 — are in [eda02](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda02-cohort-and-missingness.html) and [eda03](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda03-worked-example.html).

EDA is treated as **evidence stewardship**: every exclusion, statistic, and interpretation should be visible enough for another person to rerun and challenge.

This week also revisits data provenance and Indigenous Data Sovereignty. The stewardship audit category ([eda05](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda05-ai-audit-categories.html)) asks the same questions you met with OCAP and CARE in [Week 1](https://ehsanx.github.io/HDSx/weeks/week01-health-data-ethics/#indigenous-data-sovereignty): who has rights over this data, and does our use respect them?

> **Required / Draft / Optional This Week**
>
> - **Required (graded):** the six [Assignment 6](https://ehsanx.github.io/HDSx/assignments/assignment06-eda-ai-audit/README.html) files, explained one by one in [eda07](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda07-assignment-a6-and-reference.html), and the group [M2 preliminary analysis](https://ehsanx.github.io/HDSx/milestones/m2-preliminary-analysis/README.html) due the same Monday.
> - **Draft (studio work that feeds A6, not graded on its own):** the EDA note, missingness table, Table 1, and planted-error audit from [eda06](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda06-studio-planted-errors.html).
> - **Optional:** nothing extra this week — every listed file is required.
>
> Tags like `[required]` and `[optional]` are defined in [How To Read Submission Lists](https://ehsanx.github.io/HDSx/assignments/#how-to-read-submission-lists).

### [Objectives](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/#objectives)

By the end of the week you can:

- define and document an analysis cohort before summarizing;
- report missingness for key variables rather than dropping rows silently;
- create a Table 1-style descriptive summary with N, mean, and SD;
- distinguish what descriptive statistics claim from what they cannot claim;
- audit code and prose for correctness, reproducibility, interpretation, and stewardship errors.

### [Connection](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/#connection)

Week 6 focused on whether visual design makes a descriptive claim honest and clear. Week 7 documents the cohort, missingness, and summary statistics behind those claims. Week 8 then turns one audited descriptive finding into a dashboard-style KT prototype.

### [Case Study Data Analysis](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/#case-study-data-analysis)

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

### [Reading order](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/#reading-order)

1. [eda01 — EDA as Evidence Stewardship](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda01-overview-and-goals.html)
2. [eda02 — Cohort and Missingness](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda02-cohort-and-missingness.html)
3. [eda03 — Worked Example: EDA and Table 1](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda03-worked-example.html)
4. [eda04 — What Each Statistic Claims](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda04-descriptive-statistics-claims.html)
5. [eda05 — Four Audit Categories for AI-Drafted EDA](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda05-ai-audit-categories.html)
6. [eda06 — In-Class Studio: Planted-Error Audit](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda06-studio-planted-errors.html)
7. [eda07 — Assignment 6 Walkthrough and Reference](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda07-assignment-a6-and-reference.html)

### [Class plan](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/#class-plan)

1. Work through the [worked example](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda03-worked-example.html) using the CSV snapshot.
2. Name the cohort definition before inspecting any group summaries.
3. Build a missingness table for the variables used in the summary.
4. Produce a Table 1-style summary with N, BMI mean (SD), and age mean (SD).
5. Audit the planted-error starter in the [studio](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda06-studio-planted-errors.html) and categorize at least five issues.
6. Revise the methods note so provenance, missingness, and non-causal framing are explicit.

### [Student output](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/#student-output)

By the end of class each student has a rerunnable EDA note, a Table 1-style summary, a planted-error audit, a provenance/stewardship note, and an AI-use note if AI helped draft code or prose.

### [Links](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/#links)

- Assignment: [Assignment 6 — EDA and AI Audit](https://ehsanx.github.io/HDSx/assignments/assignment06-eda-ai-audit/README.html)
- Milestone: [M2 — Preliminary Analysis](https://ehsanx.github.io/HDSx/milestones/m2-preliminary-analysis/README.html)

### [Definition of done](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/#definition-of-done)

- Cohort restrictions are stated before results are interpreted.
- Missingness is checked and reported before complete-case summaries are used.
- Table labels match the statistic actually computed.
- The audit identifies at least five planted issues across correctness, reproducibility, interpretation, and stewardship.
- M2 preliminary analysis renders from source and explains what the descriptive results do not prove.

### [What students leave with](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/#what-students-leave-with)

A reproducible EDA note and a habit of treating AI-generated summaries as drafts that must be checked against the data, code, and stewardship context.

## [EDA as Evidence Stewardship](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda01-overview-and-goals.html)

### [Goal](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda01-overview-and-goals.html#goal)

Last week you turned a descriptive summary into a clear figure. This week you build the evidence trail behind that summary. The phrase "exploratory data analysis" often sounds casual — *"just look at the data"*. In a health-data project it is not casual at all: every exclusion, every statistic, and every interpretation should be visible enough that another person can rerun your work and challenge it.

Think of EDA as the **paperwork** that defends a finding. If the paperwork is missing, the finding cannot survive an audit.

### [The four artifacts this week produces](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda01-overview-and-goals.html#the-four-artifacts-this-week-produces)

Every page this week supports one of these four:

1. A **cohort definition** that names exactly who is in the analysis sample.
2. A **missingness table** that says how much of each key variable is missing.
3. A **Table 1** that summarizes the cohort with N, mean (SD), and equivalents.
4. A **methods note** that states what the table can and cannot claim.

If any one of the four is absent, the work is not ready for Milestone 2 or Assignment 6.

> **Key Terms This Week**
>
> - **Cohort:** the group of records included in the analysis after stated restrictions — the one-sentence answer to "who is in this analysis?"
> - **Missingness:** how many values are absent for each variable you use. Report it before summarizing, never after.
> - **Complete-case analysis:** keeping only rows with no missing values for the variables used. Acceptable only when the missingness counts are reported first.
> - **Table 1:** the standard descriptive summary table of a cohort — N, mean (SD), and similar statistics by group — produced before any main analysis.
>
> Each term is unpacked on [eda02](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda02-cohort-and-missingness.html) and in the [worked example](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda03-worked-example.html).

### [Why this matters for AI work](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda01-overview-and-goals.html#why-this-matters-for-ai-work)

When you ask an AI co-pilot for "a Table 1," the model will produce one. It will not check whether the cohort makes sense, whether missingness was reported first, or whether the labels match the statistics. Those are your responsibilities. The four-artifact workflow is what makes that responsibility manageable: each artifact is a small piece you can audit on its own.

The four audit categories you will use this week — **correctness, reproducibility, interpretation, stewardship** — are introduced on [eda05](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda05-ai-audit-categories.html) and practiced in the [studio](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda06-studio-planted-errors.html).

### [What "descriptive, unweighted, non-causal" means](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda01-overview-and-goals.html#what-descriptive-unweighted-non-causal-means)

You will see this phrase repeatedly. Each word matters:

- **Descriptive:** the table reports what is in the data, not what the population looks like.
- **Unweighted:** we are not using NHANES survey weights, so the numbers describe the prepared classroom dataset, not US adults.
- **Non-causal:** the table cannot tell you that one variable *causes* another. Descriptive comparison is not causal inference.

Saying this in your methods note is how you defend the table from being misread.

### [Where AI fits](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda01-overview-and-goals.html#where-ai-fits)

Same rule as Week 3 and Week 6: every AI-drafted chunk in your `.qmd` gets a two-line `# AI prompt: ... # Verified: ...` comment. The verification step on Table 1 work specifically checks: cohort filter, missingness handling, label/statistic match, and interpretation.

### [What you produce this week](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda01-overview-and-goals.html#what-you-produce-this-week)

- A rerunnable `eda-note.qmd` with cohort definition, missingness table, and Table 1 (the Assignment 6 deliverable, also the M2 preliminary analysis).
- A short audit note identifying at least five issues in a planted-error starter.
- A revised provenance/stewardship statement suitable for reuse in M2.

### [Where this goes next](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda01-overview-and-goals.html#where-this-goes-next)

[eda02](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda02-cohort-and-missingness.html) walks through cohort definition and missingness reporting — the first two of the four artifacts.

## [Cohort and Missingness](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda02-cohort-and-missingness.html)

### [Where this fits](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda02-cohort-and-missingness.html#where-this-fits)

[eda01](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda01-overview-and-goals.html) named the four artifacts your EDA work produces. This page covers the first two: how to define and document an analysis cohort, and how to report missingness *before* you summarize anything. Both habits are the foundation of every Table 1 you will make for the rest of the term.

### [Why cohort definition comes first](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda02-cohort-and-missingness.html#why-cohort-definition-comes-first)

A dataset is not an analysis sample. The NHANES Health Equity CSV contains records of all ages, with some variables intentionally coded as `NA`. If you summarize without restricting, you are answering a question the data cannot answer cleanly.

A cohort definition is a one-sentence answer to *"who is in this analysis?"* — written down before you compute any statistics. Common examples:

- "Adults age 20-80 in the prepared classroom dataset."
- "Female respondents with non-missing BMI."
- "Records from NHANES cycles 2013-2014 and 2015-2016."

Each restriction has a reason. The reason goes in the methods note.

### [Documenting the cohort in code](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda02-cohort-and-missingness.html#documenting-the-cohort-in-code)

This pattern shows up in the [worked example](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda03-worked-example.html). You will reuse it for A6 and M2.

```r
library(tidyverse)
library(knitr)

candidate_paths <- c(
  "examples/nhanes-equity/data/nhanes_equity_v6.csv",
  "../../examples/nhanes-equity/data/nhanes_equity_v6.csv"
)
data_path <- candidate_paths[file.exists(candidate_paths)][1]
nhanes <- read_csv(data_path, show_col_types = FALSE)

analysis_df <- nhanes |>
  filter(Age >= 20, Age <= 80)

cohort_counts <- tibble(
  step = c("Prepared CSV rows", "After age 20-80 restriction"),
  n = c(nrow(nhanes), nrow(analysis_df))
)

kable(cohort_counts)
```

The `cohort_counts` table is your **flow diagram in text form**. It shows N before and after each restriction. If a peer asks "how many people are in your analysis?", this table is the answer.

### [Why missingness comes before the summary](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda02-cohort-and-missingness.html#why-missingness-comes-before-the-summary)

A complete-case summary silently drops rows. If you compute `mean(BMI, na.rm = TRUE)` without first showing how many BMI values were missing, your reader has no idea how representative the mean is.

The audit habit is: **report missingness first, then summarize, then interpret.** Never the other order.

### [Counting missingness](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda02-cohort-and-missingness.html#counting-missingness)

The cleanest beginner pattern:

```r
key_vars <- c("BMI", "Age", "IncomeGroup", "Gender", "Race", "Cycle")

missingness <- tibble(variable = key_vars) |>
  mutate(
    missing_n = vapply(analysis_df[key_vars], function(x) sum(is.na(x)), numeric(1)),
    missing_percent = round(100 * missing_n / nrow(analysis_df), 1)
  )

kable(missingness)
```

This produces a small table: one row per key variable, with the missing count and the percent missing. Three rules apply when you write or accept code like this:

1. **Pick `key_vars` deliberately.** Only include variables you will actually use in the Table 1 or downstream summary.
2. **Use the denominator from the cohort, not the raw dataset.** Missingness as a percent of *your cohort* tells the right story.
3. **Report it, even if it is small.** A row that says "BMI missing: 2 (0.1%)" is still informative.

### [What "complete-case" means and why it can bias the summary](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda02-cohort-and-missingness.html#what-complete-case-means-and-why-it-can-bias-the-summary)

After you see the missingness table, you have a choice. The simplest path is **complete-case analysis**: drop rows where any key variable is missing. This is what most beginner tutorials show.

That choice is reasonable for a classroom Table 1, but it is not automatically unbiased. If the rows you drop are systematically different from the rows you keep (for example, people with missing income may be different from people with reported income), your summary tilts in a direction you cannot see from the table alone.

The honest move is to:

1. Report missingness *first*.
2. Filter to complete cases *with the missingness disclosed*.
3. Add a sentence in the methods note acknowledging the complete-case assumption.

You will see this exact sequence in the [worked example](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda03-worked-example.html).

### [A short audit habit](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda02-cohort-and-missingness.html#a-short-audit-habit)

After you produce a cohort plus missingness table, ask three questions:

1. Could a reader tell who was excluded and why?
2. Is the percent missing reported for every variable in the downstream Table 1?
3. Did I describe the cohort *before* I described the summary?

If any answer is "no", revise before the table.

### [Where this goes next](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda02-cohort-and-missingness.html#where-this-goes-next)

[eda03](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda03-worked-example.html) is the first end-to-end worked example: cohort, missingness, Table 1, methods note — all four artifacts in one rerunnable Quarto document.

## [Worked Example: EDA and Table 1](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda03-worked-example.html)

### [Where this fits](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda03-worked-example.html#where-this-fits)

You met the four-artifact workflow on [eda01](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda01-overview-and-goals.html) and practiced cohort definition and missingness reporting on [eda02](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda02-cohort-and-missingness.html). This page is the first end-to-end EDA of the term: load the cached CSV, restrict to an adult cohort, report missingness, produce a Table 1, and write a short methods note that survives audit. The same workflow underwrites Assignment 6 and Milestone 2.

### [Goal](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda03-worked-example.html#goal)

This worked example creates a small Table 1-style descriptive summary from the NHANES Health Equity CSV snapshot. The goal is transparent EDA: define the cohort, check missingness, summarize key variables, and write a methods note that does not overclaim.

```r
library(tidyverse)
library(knitr)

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

### [Define the Analysis Cohort](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda03-worked-example.html#define-the-analysis-cohort)

Decision: restrict to adults age 20-80. This keeps the example focused on adult BMI summaries and avoids mixing children, adolescents, and the oldest age-coded records into one classroom table.

```r
analysis_df <- nhanes |>
  filter(Age >= 20, Age <= 80)

cohort_counts <- tibble(
  step = c("Prepared CSV rows", "Rows after age 20-80 restriction"),
  n = c(nrow(nhanes), nrow(analysis_df))
)

kable(cohort_counts)
```

### [Missingness Check](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda03-worked-example.html#missingness-check)

```r
key_vars <- c("BMI", "Age", "IncomeGroup", "Gender", "Race", "Cycle")

missingness <- tibble(variable = key_vars) |>
  mutate(
    missing_n = vapply(analysis_df[key_vars], function(x) sum(is.na(x)), numeric(1)),
    missing_percent = round(100 * missing_n / nrow(analysis_df), 1)
  )

kable(missingness)
```

### [Table 1-Style Summary](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda03-worked-example.html#table-1-style-summary)

This example stratifies by `IncomeGroup` and reports N plus mean (SD) for BMI and age. It is unweighted and descriptive.

```r
mean_sd <- function(x) {
  sprintf("%.1f (%.1f)", mean(x, na.rm = TRUE), sd(x, na.rm = TRUE))
}

table1 <- analysis_df |>
  filter(!is.na(IncomeGroup)) |>
  group_by(IncomeGroup) |>
  summarise(
    N = n(),
    `BMI, mean (SD)` = mean_sd(BMI),
    `Age, mean (SD)` = mean_sd(Age),
    .groups = "drop"
  )

kable(table1)
```

### [Methods Note Template](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda03-worked-example.html#methods-note-template)

> We used the prepared NHANES Health Equity classroom CSV snapshot. The analysis cohort included records with age 20-80. We summarized BMI and age by income group using unweighted descriptive statistics. Missing values were checked before summarizing. These summaries describe the prepared class dataset and should not be interpreted as causal effects or population estimates.

### [Stewardship Note Template](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda03-worked-example.html#stewardship-note-template)

> The dataset is a prepared classroom snapshot derived from public-use NHANES files. It should be used for descriptive learning activities, not for individual-level inference or small-cell claims. Reports should cite the source, describe exclusions, and avoid uploading row-level records to external AI tools.

### [Survey Design Note](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda03-worked-example.html#survey-design-note)

NHANES has a complex survey design. This classroom Table 1 is intentionally unweighted so that the workflow is easy to audit. A population-representative NHANES analysis would require the appropriate weights, strata, and primary sampling units.

### [Reproducibility Notes](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda03-worked-example.html#reproducibility-notes)

- The data path is relative to the repository.
- The cohort restriction is stated before the table.
- Missingness is reported before complete-case summaries.
- The table labels distinguish N, mean, and SD.
- The methods note states that the analysis is descriptive and non-causal.

### [Where this goes next](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda03-worked-example.html#where-this-goes-next)

[eda04](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda04-descriptive-statistics-claims.html) takes a step back to ask what each statistic in this table actually *claims*. [eda05](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda05-ai-audit-categories.html) introduces the four audit categories you will use to evaluate a deliberately flawed version of this analysis in the [eda06](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda06-studio-planted-errors.html) studio.

## [What Each Statistic Claims (and Does Not)](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda04-descriptive-statistics-claims.html)

### [Where this fits](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda04-descriptive-statistics-claims.html#where-this-fits)

You produced a Table 1 on the [previous page](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda03-worked-example.html). Before you write an interpretation of it, pause and ask: what does each cell in that table actually *claim*? This page is a short tour through the five most common descriptive statistics you will see — what each one says, what it leaves out, and the most common ways beginners (and AI tools) mislabel them.

### [The five common statistics](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda04-descriptive-statistics-claims.html#the-five-common-statistics)

| Statistic | What it answers | What it does not answer |
|---|---|---|
| **N (count)** | How many records are in this group? | Whether the group is representative of any population |
| **Mean** | What is the average value? | Whether the distribution is symmetric, skewed, or has outliers |
| **SD (standard deviation)** | How spread out are values around the mean? | Whether the spread is symmetric or driven by a tail |
| **Median** | What value falls in the middle? | How extreme the tails are |
| **IQR (interquartile range)** | What is the spread of the middle 50%? | The tails outside the middle 50% |

A Table 1 typically reports **N** plus either **mean (SD)** or **median (IQR)** depending on the variable.

### [When to prefer mean(SD) vs median(IQR)](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda04-descriptive-statistics-claims.html#when-to-prefer-meansd-vs-medianiqr)

Use **mean (SD)** when the variable is roughly symmetric and well-behaved. Age in the adult cohort is a reasonable example.

Use **median (IQR)** when the variable is skewed or has outliers. Healthcare costs, hospital length of stay, and household income are usual suspects. The mean of a skewed variable is pulled by the long tail; the median is not.

If you are unsure, plot a histogram. If you see a long tail on one side, prefer median (IQR).

> **Tip**
>
> For this course's NHANES classroom Table 1, BMI and age are commonly reported as mean (SD). That is a reasonable convention for adult anthropometric variables. State the choice and the reason in your methods note.

### [What "N" alone does not tell you](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda04-descriptive-statistics-claims.html#what-n-alone-does-not-tell-you)

A cell that says `N = 47` is informative only if the reader knows:

- which cohort the 47 came from (cohort definition, [eda02](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda02-cohort-and-missingness.html));
- how many of those 47 were excluded for missing values (missingness table, also [eda02](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda02-cohort-and-missingness.html));
- what the comparison group sizes are (the rest of the Table 1).

If any of those three is invisible, the `N` is not yet defensible.

### [Three common beginner mistakes](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda04-descriptive-statistics-claims.html#three-common-beginner-mistakes)

These are the mistakes that show up most often in AI-drafted Table 1 code. The [studio](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda06-studio-planted-errors.html) revisits them on a deliberately flawed starter.

#### [1. Label says "mean" but code computes `median()`](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda04-descriptive-statistics-claims.html#label-says-mean-but-code-computes-median)

```r
# WRONG: label and code disagree
summarise(`Mean BMI` = median(BMI, na.rm = TRUE))
```

Either change the label to `Median BMI` or change the function to `mean()`. Decide which one you want — do not let the AI choose silently.

#### [2. SD reported without `na.rm = TRUE`](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda04-descriptive-statistics-claims.html#sd-reported-without-na.rm-true)

```r
# WRONG: returns NA whenever any BMI value is missing
summarise(sd_bmi = sd(BMI))
```

If a single `NA` is present, `sd(BMI)` returns `NA`. Use `na.rm = TRUE` and report the missingness count separately (see [eda02](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda02-cohort-and-missingness.html)).

#### [3. Percent without a denominator](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda04-descriptive-statistics-claims.html#percent-without-a-denominator)

```r
# WRONG: a "60% with low income" cell with no N
summarise(percent_low_income = mean(IncomeGroup == "Low Income (<1.3)") * 100)
```

A percent is only meaningful if the reader can see the denominator. Always include the N in the same row or in an adjacent cell.

### [Small-cell suppression: when not to report a number](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda04-descriptive-statistics-claims.html#small-cell-suppression-when-not-to-report-a-number)

If a stratified cell has very few records (say, fewer than 10), publishing the exact statistic can be misleading or, in some health data settings, a privacy risk. The convention is to either:

- combine the small group with a neighbor and label it clearly, or
- replace the cell with a "<10" marker.

Your classroom Table 1 with `n >= 30` per group (as in the [worked example](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda03-worked-example.html)) is already cautious. The principle still applies: do not interpret cells where N is too small to support the claim.

### [The audit habit for descriptive statistics](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda04-descriptive-statistics-claims.html#the-audit-habit-for-descriptive-statistics)

After you build a Table 1, look at each column heading and each row:

1. Does the column heading describe the statistic *actually* computed (mean, median, count, percent)?
2. Is the denominator visible for every percent?
3. Are missing values either filtered out (with the count reported elsewhere) or handled with `na.rm = TRUE`?
4. Are small cells either combined, marked, or excluded?

If any answer is "no", revise the table or its labels before you write the methods note.

### [Where this goes next](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda04-descriptive-statistics-claims.html#where-this-goes-next)

[eda05](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda05-ai-audit-categories.html) introduces the four AI-audit categories that organize every check you have seen so far this week, ready for the [studio](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda06-studio-planted-errors.html) on the planted-error starter.

## [Four Audit Categories for AI-Drafted EDA](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda05-ai-audit-categories.html)

### [Where this fits](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda05-ai-audit-categories.html#where-this-fits)

You have a clean Table 1 ([eda03](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda03-worked-example.html)) and a clear-eyed view of what each statistic claims ([eda04](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda04-descriptive-statistics-claims.html)). This page introduces the four categories you will use to organize your audit of AI-drafted EDA work — both in this week's [studio](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda06-studio-planted-errors.html) and in every future descriptive analysis you submit.

### [The four categories](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda05-ai-audit-categories.html#the-four-categories)

| Category | The question it asks |
|---|---|
| **Correctness** | Does the code do what the prose says it does? |
| **Reproducibility** | Could another person rerun this in a fresh Codespace and get the same output? |
| **Interpretation** | Does the narrative overclaim what the descriptive table can support? |
| **Stewardship** | Does the work respect data provenance, privacy, and classroom-use boundaries? |

Each issue you find during an audit should be tagged with one of these four. A
complete A6 audit note covers **all four categories** at least once across its
five or more issues.

### [Beginner-level examples for each](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda05-ai-audit-categories.html#beginner-level-examples-for-each)

#### [Correctness](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda05-ai-audit-categories.html#correctness)

- **Before:** Column labeled "Mean BMI" but code uses `median()`.
- **After:** Either rename the column or change the function. Pick one and document it.

- **Before:** Cohort prose says "adults" but the filter uses `Age >= 0, Age <= 80`.
- **After:** Decide what "adults" means (typically `Age >= 20`) and make the filter match the prose.

#### [Reproducibility](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda05-ai-audit-categories.html#reproducibility)

- **Before:** A path like `"C:/Users/me/Downloads/nhanes.csv"` in the code chunk.
- **After:** A relative path like `"examples/nhanes-equity/data/nhanes_equity_v6.csv"`, with the candidate-path pattern used in the worked example so the chunk runs from either the repo root or the week folder.

- **Before:** Missing `library(...)` calls. The chunk works in your Codespace because you ran `library(tidyverse)` earlier, but a fresh render fails.
- **After:** Every chunk that uses a package names its `library(...)` calls explicitly.

#### [Interpretation](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda05-ai-audit-categories.html#interpretation)

- **Before:** "The table proves that income group causes differences in BMI."
- **After:** "Mean BMI differed across income groups in this prepared classroom dataset. This descriptive comparison cannot establish cause."

- **Before:** "Because missing values were removed, the table is unbiased and ready for publication."
- **After:** "Complete-case filtering removed `X` rows. If the missingness is related to BMI or income, the complete-case summary may be biased."

#### [Stewardship](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda05-ai-audit-categories.html#stewardship)

- **Before:** Submitted notebook pastes a row-level NHANES record into an external AI chat to "ask for a Table 1."
- **After:** Aggregate to group counts before any external AI is used. Never share row-level health data with external tools.

- **Before:** The methods note does not name the data source, the access method, or the classroom-use context.
- **After:** The methods note says: prepared NHANES Health Equity CSV snapshot, derived from public-use NHANES files, for classroom learning only.

> **Stewardship includes Indigenous Data Sovereignty**
>
> Provenance questions do not stop at "where did the file come from?" If a dataset includes Indigenous identifiers, communities, lands, or governance-relevant content, the stewardship audit must also ask who has rights over that data. Revisit the OCAP and CARE principles from [Week 1](https://ehsanx.github.io/HDSx/weeks/week01-health-data-ethics/#indigenous-data-sovereignty) and flag the relevance in your provenance/stewardship note. The classroom NHANES snapshot does not include Indigenous identifiers, but the audit habit is to check rather than assume.

### [What goes in an audit note](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda05-ai-audit-categories.html#what-goes-in-an-audit-note)

Each issue you flag should have three things:

1. **What** the problem is (one sentence).
2. **Why it matters** in terms of correctness, reproducibility, interpretation, or stewardship.
3. **How** you corrected it (one sentence, or a small code block).

This is the structure that A6 expects, and the studio is your rehearsal.

### [A worked audit note line](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda05-ai-audit-categories.html#a-worked-audit-note-line)

> **Issue 3.** The interpretation says "income group causes differences in BMI." This is an **interpretation** problem because a descriptive summary cannot support a causal claim. Corrected: "Mean BMI differed across income groups in the classroom dataset; the comparison is descriptive and does not establish cause."

### [Stewardship recap: what goes in the provenance statement](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda05-ai-audit-categories.html#stewardship-recap-what-goes-in-the-provenance-statement)

The provenance/stewardship statement you produce for A6 (and reuse in M2) should name:

- the data source (prepared NHANES Health Equity classroom CSV);
- the source of the source (derived from public-use NHANES files at the CDC);
- the access method (cached in the repo, no internet access required for class work);
- the classroom-use boundary (descriptive learning only, not population inference);
- one privacy or stewardship caution (e.g., no row-level data uploaded to external AI tools).

Five sentences, written carefully once, reused everywhere.

### [The audit habit](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda05-ai-audit-categories.html#the-audit-habit)

Every time you accept AI-drafted EDA code or prose, run through the four categories:

1. Does the code match the prose? (correctness)
2. Will it rerun in a fresh Codespace? (reproducibility)
3. Does any sentence overclaim? (interpretation)
4. Is the data and AI use respectful of the source and privacy? (stewardship)

### [Where this goes next](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda05-ai-audit-categories.html#where-this-goes-next)

[eda06](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda06-studio-planted-errors.html) is the in-class studio where you apply these four categories to a deliberately flawed Table 1 starter.

## [In-Class Studio: Planted-Error Audit](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda06-studio-planted-errors.html)

### [Where this fits](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda06-studio-planted-errors.html#where-this-fits)

You have produced a clean Table 1 ([eda03](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda03-worked-example.html)), thought about what each statistic claims ([eda04](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda04-descriptive-statistics-claims.html)), and learned the four audit categories ([eda05](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda05-ai-audit-categories.html)). This page is the in-class studio where you apply the audit to a starter file seeded with realistic AI-style mistakes. The studio drafts feed straight into Assignment 6.

### [Before you start](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda06-studio-planted-errors.html#before-you-start)

Take 2 minutes to check that your Codespace is ready:

1. `library(tidyverse); library(knitr)` runs without error.
2. The cached data file resolves: `examples/nhanes-equity/data/nhanes_equity_v6.csv`.
3. Open the rendered [Week 7 worked example](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda03-worked-example.html) as your
   clean reference. You do not need to copy or render its source in the personal
   workspace. Render only the supplied personal-workspace planted-error starter
   and your submitted correction.

If any step fails, ask your debugging partner before running the planted-error starter.

### [Goal](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda06-studio-planted-errors.html#goal)

Audit the planted-error starter, categorize at least five issues, and produce a corrected EDA note that another student could rerun.

### [Inputs](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda06-studio-planted-errors.html#inputs)

- Worked example to compare against: `weeks/week07-eda-ai-audit/eda03-worked-example.qmd`
- Dataset: `examples/nhanes-equity/data/nhanes_equity_v6.csv`

- Planted-error starter in your personal workspace (the artifact you will
  audit): `assignments/assignment06-eda-ai-audit/planted-error-starter.qmd`

### [Activity Steps](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda06-studio-planted-errors.html#activity-steps)

1. Review the worked example and identify the cohort definition, missingness check, and Table 1 labels.
2. In your personal workspace, open
   `assignments/assignment06-eda-ai-audit/planted-error-starter.qmd` and inspect
   both code and prose before running it.
3. Run or read the starter and annotate at least five issues.
4. Categorize each issue as **correctness**, **reproducibility**, **interpretation**, or **stewardship** (see [eda05](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda05-ai-audit-categories.html) if you need a refresher).
5. Produce a corrected EDA note and Table 1.

### [Required Outputs (studio draft)](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda06-studio-planted-errors.html#required-outputs-studio-draft)

These are the draft files you produce in class. The Assignment 6 deliverable list ([eda07](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda07-assignment-a6-and-reference.html)) is the same set, polished.

- `eda-note.qmd` — a rerunnable Quarto note with cohort definition, missingness table, and Table 1.
- `eda-note.html` — rendered output from the Quarto note.
- `table1.csv` — exported Table 1 or equivalent descriptive summary.
- `audit-note.md` — at least five detected issues with category, why it matters, and corrected approach.
- `provenance-stewardship-note.md` — a short note naming the data source, classroom-use context, and one privacy or stewardship caution.
- `ai-use-note.md` — if you used AI, explain what it helped with and how you verified the result.

### [Minimum Table 1 Requirements](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda06-studio-planted-errors.html#minimum-table-1-requirements)

- Cohort: age 20-80.
- Stratifier: `IncomeGroup`.
- Variables: N, BMI mean (SD), and age mean (SD).
- Methods note: state that the table is descriptive, unweighted, and non-causal.

### [Completion Check](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda06-studio-planted-errors.html#completion-check)

You are done with the studio when another student can rerun your `eda-note.qmd`, see exactly who is included, understand how missingness was handled, and identify why the planted-error starter was misleading.

### [Where this goes next](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda06-studio-planted-errors.html#where-this-goes-next)

Polish the studio drafts into the Assignment 6 submission and the Milestone 2 deliverables. [eda07](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda07-assignment-a6-and-reference.html) walks through the A6 files one by one and shows which files double as M2 evidence.

## [Assignment 6 Walkthrough and Reference](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda07-assignment-a6-and-reference.html)

### [Where this fits](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda07-assignment-a6-and-reference.html#where-this-fits)

You have produced the four artifacts in class. This page is the bridge from studio drafts to the Assignment 6 submission and the Milestone 2 preliminary analysis. The deliverables here mirror the [A6 README](https://ehsanx.github.io/HDSx/assignments/assignment06-eda-ai-audit/README.html) exactly — this page explains what goes into each file and how to verify it.

### [Deadline and link to M2](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda07-assignment-a6-and-reference.html#deadline-and-link-to-m2)

Assignment 6 is due the Monday after Week 7 class, 4 PM. Milestone 2 (Preliminary Analysis) is due the same Monday. The good news: most of the A6 files double as M2 deliverables, so you are doing the work once.

| A6 deliverable | Doubles as M2 deliverable? |
|---|---|
| `eda-note.qmd` | Yes — corresponds to `preliminary-analysis.qmd` |
| `eda-note.html` | Yes — corresponds to `preliminary-analysis.html` |
| `table1.csv` | Yes — same file |
| missingness table in `eda-note.qmd` | Export it as `missingness-summary.csv` for M2; it is not an extra A6 deliverable |
| `audit-note.md` | A6 only |
| `provenance-stewardship-note.md` | Yes — feeds the M2 `methods-note.md` |
| `ai-use-note.md` | Yes — same filename in the M2 `submission/` folder |

A6 is your individual assignment submission. M2 is your group milestone
submission. If you reuse a `.qmd` file, copy it into the correct submission
folder/repository and use the required filename for each submission. M2 may
build on one member's A6; put one attribution sentence in the existing M2
`methods-note.md`.

#### [How to move your A6 file into the group repository](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda07-assignment-a6-and-reference.html#how-to-move-your-a6-file-into-the-group-repository)

A6 lives in your individual repository; M2 lives in your group repository. Reusing a file means copying it between the two. The safe beginner path:

1. In your individual repository's Codespace, open your finished `eda-note.qmd`. Select all (Ctrl+A / Cmd+A) and copy.
2. Open a Codespace on the **group** repository.
3. Create the file with the M2 name and location — `milestones/m2-preliminary-analysis/submission/preliminary-analysis.qmd` — paste the contents, and save.
4. Render the file in the group Codespace. If the data path does not resolve, copy the CSV into the group repository with the same relative folder structure, or update the relative path.
5. Export the A6 missingness result by code as
   `milestones/m2-preliminary-analysis/submission/missingness-summary.csv`.
   This export is required for M2 only.
6. Repeat for the other reused files, using the M2 filenames from the table above.
7. Add one attribution sentence to M2 `methods-note.md`, for example: "The
   preliminary analysis builds on Jordan's A6 `eda-note.qmd`."
8. Commit and Sync Changes in the group repository.

Do not email files to yourself or drag them between browser windows — copying through the editor and committing in the group repository keeps every step visible in the project history.

### [The six A6 deliverables, explained](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda07-assignment-a6-and-reference.html#the-six-a6-deliverables-explained)

Each file goes in `assignments/assignment06-eda-ai-audit/submission/`.

#### [1. `eda-note.qmd`](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda07-assignment-a6-and-reference.html#eda-note.qmd)

A rerunnable Quarto file that loads the CSV with a relative path, defines the analysis cohort, reports missingness, produces the Table 1, and includes a short methods note. Pattern after the [worked example](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda03-worked-example.html).

- **Verify:** open it in a fresh Codespace, render top to bottom, no errors.

#### [2. `eda-note.html`](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda07-assignment-a6-and-reference.html#eda-note.html)

The rendered output of the `.qmd` above.

- **Verify:** open the HTML in the Codespaces preview and confirm the cohort flow, missingness table, and Table 1 all appear.

#### [3. `table1.csv`](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda07-assignment-a6-and-reference.html#table1.csv)

The Table 1 exported as a CSV. Use `write_csv(table1, "table1.csv")` from inside the `.qmd` so it is generated by code, not by copy-paste.

- **Verify:** the CSV opens, has the same row counts as the rendered table, and contains N, BMI mean (SD), and age mean (SD) by `IncomeGroup`.

#### [4. `audit-note.md`](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda07-assignment-a6-and-reference.html#audit-note.md)

A short note listing at least five issues you identified in the planted-error starter ([studio page](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda06-studio-planted-errors.html)). Use the structure from [eda05](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda05-ai-audit-categories.html):

```
Issue 1. [What it is]. This is a [category] problem because [why it matters]. Corrected: [how].
```

- **Verify:** five issues, each tagged with one of the four categories (correctness, reproducibility, interpretation, stewardship), and each with a corrected approach.

#### [5. `provenance-stewardship-note.md`](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda07-assignment-a6-and-reference.html#provenance-stewardship-note.md)

A short note suitable for reuse in M2. Use the five-sentence template from [eda05](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda05-ai-audit-categories.html): data source, source of source, access method, classroom-use boundary, one privacy caution.

- **Verify:** five named items, each in a complete sentence.

#### [6. `ai-use-note.md`](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda07-assignment-a6-and-reference.html#ai-use-note.md)

If you used AI to draft code or prose, name what it helped with and how you verified the result. If you did not use AI, write one sentence saying so.

Wondering how this note relates to the inline `# AI prompt:` / `# Verified:` comments from [eda01](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda01-overview-and-goals.html)? Both are expected, but only one is graded: `ai-use-note.md` is the graded artifact, and the inline comments are the required working practice that feeds it — copy your comment pairs into the note's audit trail. The template and a filled example are on the [assignments index](https://ehsanx.github.io/HDSx/assignments/#the-official-ai-documentation-rule).

- **Verify:** specific to chunks or prompts, not generic.

### [Reproducibility checklist for A6](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda07-assignment-a6-and-reference.html#reproducibility-checklist-for-a6)

Before you click submit:

- The `.qmd` renders in a fresh Codespace with no manual edits.
- The data path is relative.
- `table1.csv` is written by code (`write_csv(...)`).
- Missingness is reported *before* the Table 1, not after.
- The methods note avoids causal language and names the data as descriptive and unweighted.
- Use the course devcontainer packages. If an additional package was approved,
  record it in your dependency note and the workspace setup so a fresh
  Codespace can install it.
- All six files are committed and pushed.

### [A methods-note template you can reuse](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda07-assignment-a6-and-reference.html#a-methods-note-template-you-can-reuse)

> We analyzed the prepared NHANES Health Equity classroom CSV snapshot. The cohort included records with age 20-80. We summarized N, BMI mean (SD), and age mean (SD) by `IncomeGroup` using unweighted descriptive statistics. Records with missing BMI, age, or income were excluded after the missingness counts were reported. The summary describes the prepared classroom dataset only and should not be interpreted as causal effects or population estimates.

That is five sentences. Use it as a starting point, edit to match your team's choices.

### [A provenance/stewardship sentence you can reuse](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda07-assignment-a6-and-reference.html#a-provenancestewardship-sentence-you-can-reuse)

> The dataset is a prepared classroom snapshot derived from public-use NHANES files at the CDC, cached in the course repository for offline classroom use. It supports descriptive learning activities only — not individual-level inference, small-cell claims, or upload of row-level records to external AI tools.

### [Five quick knowledge checks](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda07-assignment-a6-and-reference.html#five-quick-knowledge-checks)

1. What is a cohort, in one sentence?
2. Why report missingness *before* dropping rows?
3. When is median (IQR) more honest than mean (SD)?
4. Name the four AI-audit categories.
5. Which A6 file feeds the M2 `methods-note.md`?

### [EDA quick reference](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda07-assignment-a6-and-reference.html#eda-quick-reference)

| Task | Code | Note |
|---|---|---|
| Load CSV | `read_csv("examples/nhanes-equity/data/nhanes_equity_v6.csv")` | Relative path |
| Cohort filter | `filter(Age >= 20, Age <= 80)` | Document the reason |
| Cohort counts | `tibble(step, n)` table | Flow diagram in text |
| Missingness | `vapply(df[vars], function(x) sum(is.na(x)), numeric(1))` | Use the cohort denominator |
| Mean (SD) | `sprintf("%.1f (%.1f)", mean(x, na.rm=TRUE), sd(x, na.rm=TRUE))` | One readable string |
| Group summary | `group_by(IncomeGroup) %>% summarise(...)` | One row per group |
| Export | `write_csv(table1, "table1.csv")` | Generated by code |

### [Where this goes next](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda07-assignment-a6-and-reference.html#where-this-goes-next)

Next week ([Week 8](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/)) turns the audited Table 1 from this assignment into a small dashboard-style KT product. The cleaner your A6/M2 work is, the easier the dashboard will be.

## [Assignment 6: EDA and AI Audit](https://ehsanx.github.io/HDSx/assignments/assignment06-eda-ai-audit/README.html)

### [Purpose](https://ehsanx.github.io/HDSx/assignments/assignment06-eda-ai-audit/README.html#purpose)

This assignment builds a transparent preliminary analysis. You will define a cohort, check missingness, create a Table 1-style descriptive summary, audit planted errors, and revise a provenance/stewardship note for reuse in M2.

### [Learning Objectives](https://ehsanx.github.io/HDSx/assignments/assignment06-eda-ai-audit/README.html#learning-objectives)

- Define an analysis cohort before summarizing results.
- Report missingness for key variables.
- Create a Table 1-style summary with N, mean, and SD.
- Detect planted correctness, reproducibility, interpretation, and stewardship errors.
- Write descriptive methods text that avoids causal overclaiming.

### [Inputs](https://ehsanx.github.io/HDSx/assignments/assignment06-eda-ai-audit/README.html#inputs)

- Dataset: `examples/nhanes-equity/data/nhanes_equity_v6.csv`
- Worked example: `weeks/week07-eda-ai-audit/eda03-worked-example.qmd`
- Studio activity: `weeks/week07-eda-ai-audit/eda06-studio-planted-errors.qmd`
- Walkthrough and reference: `weeks/week07-eda-ai-audit/eda07-assignment-a6-and-reference.qmd`

- Planted-error starter in your personal workspace:
  `assignments/assignment06-eda-ai-audit/planted-error-starter.qmd`
- Audit template in your personal workspace:
  `assignments/assignment06-eda-ai-audit/audit-note-template.md`
- M2 connection: `milestones/m2-preliminary-analysis/README.md`

### [Tasks](https://ehsanx.github.io/HDSx/assignments/assignment06-eda-ai-audit/README.html#tasks)

1. Create or use the folder `assignments/assignment06-eda-ai-audit/submission/`.
2. Load the NHANES CSV snapshot with a relative path.
3. Define and document an analysis cohort using age 20-80.
4. Create a missingness table for key variables.
5. Produce a Table 1-style summary by `IncomeGroup`.
6. Include N, BMI mean (SD), and age mean (SD).
7. Write a short methods note stating that the analysis is descriptive, unweighted, and non-causal.
8. Audit the planted-error starter and list at least five issues.
9. Categorize each issue as correctness, reproducibility, interpretation, or stewardship.
10. Revise the provenance/stewardship statement so it names the data source, classroom-use context, and one privacy or stewardship caution.

### [AI-Use Expectations](https://ehsanx.github.io/HDSx/assignments/assignment06-eda-ai-audit/README.html#ai-use-expectations)

AI may help draft code, explain an error, or improve the organization of the audit note. You must verify cohort filters, missingness handling, labels, summary statistics, and interpretation against the code and output. Include `ai-use-note.md`.

`ai-use-note.md` is the graded AI artifact; the inline `# AI prompt:` / `# Verified:` comments in your code are the required working practice that feeds it — copy your comment pairs into the note. The template and a filled example are on the [assignments index](https://ehsanx.github.io/HDSx/assignments/#the-official-ai-documentation-rule).

### [Reproducibility Requirements](https://ehsanx.github.io/HDSx/assignments/assignment06-eda-ai-audit/README.html#reproducibility-requirements)

- The EDA note must render in GitHub Codespaces.
- Paths must be relative.
- `table1.csv` must be generated by code.
- Missingness handling must be stated before interpreting summaries.
- The methods note must avoid causal and population-level claims unsupported by the unweighted classroom example.

### [What To Submit](https://ehsanx.github.io/HDSx/assignments/assignment06-eda-ai-audit/README.html#what-to-submit)

Place all submission files in:

```text
assignments/assignment06-eda-ai-audit/submission/
```

Submit these files:

- `eda-note.qmd`: rerunnable Quarto file with cohort definition, missingness table, Table 1, and methods note.
- `eda-note.html`: rendered output.
- `table1.csv`: exported Table 1 or equivalent descriptive summary.
- `audit-note.md`: at least five planted issues with category, why it matters, and corrected approach.
- `provenance-stewardship-note.md`: short revised note suitable for reuse in M2.
- `ai-use-note.md`: what AI helped with and how you checked it, or a sentence saying AI was not used.

### [Submission Route](https://ehsanx.github.io/HDSx/assignments/assignment06-eda-ai-audit/README.html#submission-route)

Submit your GitHub repository link on Canvas after committing and syncing the required files.

### [Grading Checklist](https://ehsanx.github.io/HDSx/assignments/assignment06-eda-ai-audit/README.html#grading-checklist)

Canvas applies a 7-point rubric. This assignment is part of the best-4-of-6 set for Assignments 4-9:

| Criterion | Points |
|---|---:|
| Cohort uses the required age 20-80 filter and exclusions are documented before results | 1 |
| Missingness table is complete for key variables | 1 |
| Table 1 includes N, BMI mean (SD), and age mean (SD) by group | 1.5 |
| Methods note is descriptive, unweighted, and non-causal | 1 |
| Audit note identifies at least five planted issues across the four categories: correctness, reproducibility, interpretation, and stewardship | 1.25 |
| Provenance/stewardship and AI-use notes are specific | 0.75 |
| Required files render, export, commit, and sync | 0.5 |

The provenance/stewardship note and the AI-use note share one rubric row, but they are two separate required files with different jobs: the stewardship note is about the data and its responsible use, while the AI-use note is about how you used and verified AI. Write each one fully — a strong AI-use note does not cover for a missing stewardship note, or the reverse.

### [Definition of Done](https://ehsanx.github.io/HDSx/assignments/assignment06-eda-ai-audit/README.html#definition-of-done)

You are done when `eda-note.qmd` renders, `table1.csv` is regenerated by code, and the audit note explains at least five planted errors and corrected approaches.

## [M2: Preliminary Analysis](https://ehsanx.github.io/HDSx/milestones/m2-preliminary-analysis/README.html)

> **See a worked example**
>
> The [M2 submission in the NHANES worked example](https://ehsanx.github.io/HDSx/milestones/example-nhanes/m2.html) shows one illustrative version of this milestone. Use it for structure and depth — your project must be your own.

### [Purpose](https://ehsanx.github.io/HDSx/milestones/m2-preliminary-analysis/README.html#purpose)

M2 checks that the project can move from proposal to evidence. The milestone should show a documented cohort or analytic sample, a missingness check, a descriptive summary, and a careful interpretation that avoids overclaiming.

### [Due Timing](https://ehsanx.github.io/HDSx/milestones/m2-preliminary-analysis/README.html#due-timing)

Submit by the Week 7 deadline posted in Canvas. This milestone prepares the group for Week 8 dashboard prototyping and Week 9 communication work.

### [Points and Score Ownership](https://ehsanx.github.io/HDSx/milestones/m2-preliminary-analysis/README.html#points-and-score-ownership)

M2 is worth **5 course points** and receives one group score. The checklist
below guides the direct 0–5 score; no contribution multiplier or performance-band
conversion is used.

The five points are allocated across these broad criteria:

| Criterion | Points |
|---|---:|
| Cohort definition and inclusion/exclusion decisions | 1 |
| Missingness check and Table 1-style descriptive evidence | 1 |
| Reproducible source, render, and code-generated outputs | 1 |
| Methods note, interpretation, and claim boundary | 1 |
| AI-use audit and complete, synced submission evidence | 1 |
| **Total** | **5** |

These are broad judgments, not collections of micro-deductions. A clear,
rerunnable descriptive analysis can earn full credit without advanced methods
or research-grade polish.

### [Required Deliverables](https://ehsanx.github.io/HDSx/milestones/m2-preliminary-analysis/README.html#required-deliverables)

Create or update:

```text
milestones/m2-preliminary-analysis/submission/
```

Include these files. All six are required — none are optional — but three (`table1.csv`, `missingness-summary.csv`, `methods-note.md`) are small outputs or short notes produced alongside the analysis, not separate projects. Tags follow [How To Read Submission Lists](https://ehsanx.github.io/HDSx/assignments/#how-to-read-submission-lists).

- `preliminary-analysis.qmd` [required]
- `preliminary-analysis.html` [required]
- `table1.csv` [required]
- `missingness-summary.csv` [required]
- `methods-note.md` [required]
- `ai-use-note.md` [required]

Committing `preliminary-analysis.html` here is deliberate: every rendered file
explicitly required by an assessment is committed with its source.

### [What To Submit](https://ehsanx.github.io/HDSx/milestones/m2-preliminary-analysis/README.html#what-to-submit)

Submit your GitHub repository link on Canvas after committing and syncing the files above. In the Canvas comment box, include the latest commit hash and the folder path for the milestone.

### [Analysis Requirements](https://ehsanx.github.io/HDSx/milestones/m2-preliminary-analysis/README.html#analysis-requirements)

Your preliminary analysis should include:

- a clear analytic sample or cohort definition
- a short explanation of inclusion and exclusion decisions
- a missingness check for key variables
- a Table 1-style descriptive summary
- at least one figure or table generated by code
- a methods note that states what the summary can and cannot claim

"Table 1-style" is health-research shorthand for the first table of a paper: one row per characteristic of your analytic sample (for example age, sex, income group), with counts, percentages, and means or medians. Follow the [Week 7 worked example](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda03-worked-example.html) for the expected format.

Your group may build on one member's Assignment 6 work. If you do, add one
attribution sentence to `methods-note.md`, for example: "The preliminary
analysis builds on Jordan's A6 `eda-note.qmd`." Export the missingness table by
code as `missingness-summary.csv`; this is an M2-only export and is not an
additional A6 submission file.

### [Reproducibility Expectations](https://ehsanx.github.io/HDSx/milestones/m2-preliminary-analysis/README.html#reproducibility-expectations)

The `.qmd` file must render in GitHub Codespaces or a documented local environment. Use relative paths, document packages, and avoid manual edits to generated tables or figures.

### [AI-Use Expectations](https://ehsanx.github.io/HDSx/milestones/m2-preliminary-analysis/README.html#ai-use-expectations)

AI may help draft code, suggest summaries, or review language.

In your `ai-use-note.md`, name at least three checks you performed, such as checking row counts, variable definitions, missingness, grouping labels, and whether AI changed the meaning of the result. The [Week 3 AI audit checklist](https://ehsanx.github.io/HDSx/weeks/week03-r-with-ai/r07-ai-audit-checklist.html) and the [Week 7 audit categories](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda05-ai-audit-categories.html) list more checks to choose from.

### [Full-Credit Preparation Checklist](https://ehsanx.github.io/HDSx/milestones/m2-preliminary-analysis/README.html#full-credit-preparation-checklist)

A substantively complete submission should show:

- cohort definition is explicit
- missingness is reported
- Table 1-style output includes counts and descriptive statistics
- code-generated output is reproducible
- interpretation is descriptive and non-causal unless justified
- AI-generated help is disclosed and audited
- files are committed, synced, and submitted through Canvas

### [Definition Of Done](https://ehsanx.github.io/HDSx/milestones/m2-preliminary-analysis/README.html#definition-of-done)

M2 is done when a peer can rerun the analysis, see the same descriptive outputs, and understand the limits of the claims being made.
