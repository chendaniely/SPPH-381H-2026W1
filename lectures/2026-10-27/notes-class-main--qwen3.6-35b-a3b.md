# EDA, Cohort Definition, and Table 1 Auditing

Instructor: Daniel Chen

## Summary

This session introduced the structured workflow for exploratory data analysis (EDA) in health data science, framing it as evidence stewardship rather than casual exploration. The instructor demonstrated how to define an analysis cohort, systematically report missingness, and construct a Table 1-style demographic summary using the NHANES Health Equity dataset. A major focus was placed on guiding AI coding assistants through precise, verbose prompting, providing explicit context about the dataset, and specifying exact variable names and data frames to prevent silent errors.

The lecture emphasized that AI-generated code, while functional, requires rigorous human verification. The instructor walked through common pitfalls where models misapply denominators in percentages, drop missing values silently before they can be audited, or accidentally shift variables during copy-paste edits. Students learned to treat AI outputs as drafts that must be checked against the data, code, and stewardship context. The session concluded with a practical demonstration of the four AI audit categories—correctness, reproducibility, interpretation, and stewardship—and showed how to prompt an AI agent to act as a second reviewer for planted-error documents.

## Knowledge Points

### 1. EDA as Evidence Stewardship

- **Cohort**: The specific group of records included in the analysis after stated restrictions (e.g., `Age >= 20` and `Age <= 80`). A cohort definition must be written down *before* any statistics are computed.
  - Always document the rationale for inclusion/exclusion criteria. In health research, this tracks how many participants are filtered at each step, mirroring clinical trial flow diagrams.
- **Missingness**: The count or percentage of absent values for each variable. Reporting missingness must always precede summarization or row-dropping. If you filter to complete cases without first showing how many values are missing, your reader has no idea how representative your summaries are.
  - Watch for non-standard missing codes in raw health data (e.g., `99` or `"NA"` strings). R treats only red `NA` as structurally missing; other codes require explicit cleaning steps.

### 2. Table 1 & Descriptive Statistics

- **Table 1**: Health research shorthand for the first descriptive summary table in a paper. It reports N, mean (SD) or median (IQR), and other demographics stratified by a key variable (e.g., income group). It is descriptive, unweighted, and non-causal.
- **N (count)**: How many records exist in a group. Does *not* indicate whether the group is representative of a population.
- **Mean**: The arithmetic average. Assumes roughly symmetric, well-behaved data. Easily pulled by outliers.
- **Standard Deviation (SD)**: The spread of values around the mean. A large SD relative to the mean suggests high variability or potential outliers.
  - If data is skewed or contains extreme outliers (e.g., housing prices), prefer reporting the **median** and **interquartile range (IQR)** instead. The IQR captures the middle 50% of the data.
- **Descriptive, unweighted, non-causal**: Standard framing for classroom and preliminary health analyses. Without survey weights, numbers only describe the prepared dataset. Descriptive comparisons never prove that one variable causes another.

### 3. AI Prompting & Verification

- **Provide explicit context**: AI models scan your repository for clues, but they can hallucinate column names or misinterpret flipped interactions. Explicitly state what your dataset contains, which data frame to use, and exact filter boundaries (e.g., `age >= 20, age <= 80` vs `age > 20`).
- **Specify output structure**: Tell the model exactly what variables, row counts, and formatting you expect. Ask for a missingness table *and* a cohort summary separately to avoid conflating them.
- **Verify numerators and denominators**: When the AI calculates percentages or proportions, manually check the formula. A common failure is using the wrong data frame as the denominator after a filter has halved your row count.
- **Expect iterative refinement**: AI agents often default to square-bracket indexing or bypass `group_by()` when asked for grouped summaries. Prompt explicitly for tidyverse syntax if the output looks unfamiliar.

### 4. AI Auditing Framework

- **Correctness**: Does the code do what the prose claims? Check that labels match functions (e.g., column says "Mean" but code runs `median()`), and that `na.rm = TRUE` is used where appropriate.
- **Reproducibility**: Could another person rerun this in a fresh Codespace and get identical output? Ensure relative paths are used, all `library()` calls are explicit, and code runs top-to-bottom without relying on prior console state.
- **Interpretation**: Does the narrative overclaim? Descriptive tables cannot establish causality. Avoid phrases like "income determines BMI" or "proves that...".
- **Stewardship**: Does the work respect data provenance, privacy, and classroom boundaries? Never upload row-level health data to external AI models. Aggregate to group counts first. Clearly state the data source and classroom-use limits in a methods note.

## Code from class

### Load data and define cohort

Textbook: [Define the Analysis Cohort](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda03-worked-example.html#define-the-analysis-cohort)

```r
library(tidyverse)

candidate_paths <- c(
  "examples/nhanes-equity/data/nhanes_equity_v6.csv",
  "../../examples/nhanes-equity/data/nhanes_equity_v6.csv"
)
data_path <- candidate_paths[file.exists(candidate_paths)][1]
nhanes <- read_csv(data_path, show_col_types = FALSE)

# Restrict to adults age 20-80
analysis_df <- nhanes |>
  filter(Age >= 20, Age <= 80)

# Document how many rows are kept at each step
cohort_counts <- tibble(
  step = c("Prepared CSV rows", "After age 20-80 restriction"),
  n = c(nrow(nhanes), nrow(analysis_df))
)
kable(cohort_counts) # prints a mini flow diagram
```

The instructor demonstrated using `glimpse(nhanes)` immediately after loading to spot data types and missing-value codes. Red `NA` in RStudio indicates proper structural missingness, while string `"NA"` or other placeholders require cleaning.

### Report missingness before summarizing

Textbook: [Missingness Check](https://ehsanx.github.io/weeks/week07-eda-ai-audit/eda03-worked-example.html#missingness-check)

```r
key_vars <- c("BMI", "Age", "IncomeGroup", "Gender", "Race", "Cycle")

missingness <- tibble(variable = key_vars) |>
  mutate(
    missing_n = vapply(analysis_df[key_vars], function(x) sum(is.na(x)), numeric(1)),
    missing_percent = round(100 * missing_n / nrow(analysis_df), 1)
  )
kable(missingness)
```

Always use the cohort denominator (`nrow(analysis_df)`), not the raw dataset, when calculating percent missing. This ensures the percentages reflect the actual population you will analyze.

### Create a Table 1-style summary

Textbook: [Table 1-Style Summary](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda03-worked-example.html#table-1-style-summary)

```r
# Helper function to format mean (SD) as a single readable string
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

The instructor emphasized checking that `group_by()` actually appears in the output code, and verifying that `na.rm = TRUE` is passed to `mean()` and `sd()`. Omitting `na.rm = TRUE` will cause the entire statistic to return `NA` if even one value is missing in the group.

### What went wrong live

- **Dev container breaks from extension updates**: Last week's environment stopped working because a VS Code extension updated and changed API expectations. The fix was prompting an AI to hardpin exact extension versions in the dev container configuration so fresh sessions don't randomly break.
- **AI dropping missingness logic too early**: When asked to "remove missing values," the model sometimes inserted a blanket `filter(!is.na(all_of(vars)))` at the very top of the notebook. This hides missingness counts entirely and makes auditing impossible. The instructor corrected this by asking the model to calculate missingness first, then explicitly separate the complete-case filter.
- **AI changing data frames silently**: During copy-paste editing or follow-up prompts, the model occasionally switched the source data frame from `analysis_df` back to `nhanes` in summary calculations. The code ran without error, but the resulting means and Ns shifted dramatically because the unfiltered dataset was used. The instructor demonstrated verifying output against expectations and explicitly prompting for `analysis_df` in every block.
- **AI needing to dump output to "see" values**: When asked to interpret results or reorder categorical factors, the agent attempted to run its own code, print to the console, and read the output back. This revealed that LLMs don't natively track console state; they require explicit context or new chat windows to maintain accuracy across long sessions.

## Assignments

- [ ] Assignment 6: EDA and AI Audit files (eda-note.qmd, eda-note.html, table1.csv, audit-note.md, provenance-stewardship-note.md, ai-use-note.md), due Monday, 4 PM.
- [ ] Milestone 2: Preliminary Analysis, due Monday, 4 PM.

## Textbook

- [Week 7: EDA, Table 1 & AI Auditing](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/): Session overview, learning objectives, and dataset connection.
- [eda01 — EDA as Evidence Stewardship](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda01-overview-and-goals.html): Four required artifacts, "descriptive, unweighted, non-causal" framing, and AI prompting rules.
- [eda02 — Cohort and Missingness](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda02-cohort-and-missingness.html): Cohort definition workflow, missingness reporting before summarizing, and complete-case analysis caveats.
- [eda03 — Worked Example: EDA and Table 1](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda03-worked-example.html): End-to-end code for cohort filtering, missingness tables, and Table 1 generation.
- [eda04 — What Each Statistic Claims](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda04-descriptive-statistics-claims.html): N, mean, SD, median, and IQR limits; when to prefer which; common labeling mistakes.
- [eda05 — Four Audit Categories for AI-Drafted EDA](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda05-ai-audit-categories.html): Correctness, reproducibility, interpretation, and stewardship categories with beginner examples.
- [eda06 — In-Class Studio: Planted-Error Audit](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda06-studio-planted-errors.html): Activity steps for auditing a flawed starter and categorizing issues.
- [eda07 — Assignment 6 Walkthrough and Reference](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda07-assignment-a6-and-reference.html): Deliverable explanations, reproducibility checklist, and methods/stewardship templates.

---

- prompt: prompt-notes.md @ fae1d38
- prompt-hash: 6b9690e1e746
- model: qwen3.6-35b-a3b (requested: qwen3.6-35b-a3b)
- backend: local (llama-swap)
- inputs: transcript-plaud.md, materials.md
- generated: 2026-10-28
