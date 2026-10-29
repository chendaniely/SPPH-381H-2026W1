# SPPH 381H Week 7: NHANES Table 1, Missingness, and Auditing AI-Drafted EDA

Instructor: Daniel Chen

## Summary

This session continued the Week 7 focus on building a transparent, auditable descriptive analysis from the NHANES Health Equity data spine. The class worked toward Assignment 6 and Milestone 2 by defining an analysis cohort, checking missingness before summarizing, and creating a Table 1-style summary by income group. The repeated emphasis was that code is not the main skill in this course: students must know what to ask for, how to inspect the generated code, and how to verify that the code actually matches the intended analysis. A filter that runs without error can still use the wrong dataset, the wrong denominator, the wrong variable, or the wrong label.

The instructor also covered the current Codespace setup, including why students should delete the old Codespace and start a new one, why the VS Code “Trust Folder” step matters, and why the course devcontainer now hardpins extension/package versions. An extension update had previously caused a new container to install newer versions that broke the environment. The instructor described using an LLM to identify and fix the devcontainer configuration, which was itself an example of the course’s broader workflow: define the problem, prompt the model, and then verify the result.

The main analytic workflow was: load the prepared NHANES CSV, inspect it with `glimpse()`, filter to adults age 20 through 80, document the cohort flow, count missing values for key variables, and then create a Table 1 with `N`, BMI mean (SD), and age mean (SD) by `IncomeGroup`. The class repeatedly warned against overclaiming: the results are descriptive, unweighted, and non-causal. Because the classroom dataset is not using survey weights, the numbers should not be treated as estimates of the U.S. population, and certainly not of the Canadian population. The session ended by using a new AI chat to audit a planted-error document against the four course audit categories: correctness, reproducibility, interpretation, and stewardship.

## Knowledge Points

### 1. Codespace, devcontainer, and rendering setup

- **GitHub Codespaces**: the cloud development environment used for the course. Because the instructor made repository/devcontainer changes, students were told to delete the old Codespace and create a fresh one.
- **Dev container**: the container definition that sets up the workspace and installs packages/extensions.
  - The instructor explained that an extension/package update broke things when new Codespaces started.
  - The fix was to “hardpin” the working versions so a new container would not automatically install newer versions.
- **Trust folder / workspace trust**: when VS Code opens a project, students should choose to trust the folder and continue.
  - If the folder is not trusted, VS Code can enter a restricted mode where extensions and normal editing behaviour may not work.
  - Symptoms can include missing colour coding or files not behaving normally even when the file type is correct.
- **Quarto render vs. preview**: the instructor recommended using “Quarto render”, not “Quarto preview”, for the full reproduction check.
  - Rendering runs the document’s code cells and produces an output file such as HTML or PDF.
  - PDF generation still uses a LaTeX/TeX backend; the instructor said to use the first PDF/TeX option when prompted.
- **PDF viewing extension**: a PDF viewer extension was installed so rendered PDFs can be viewed inside the Codespace workflow.
- **Practical rule**: before submitting or interpreting work, run the document from top to bottom and spot-check that the rendered numbers match the current code and data.

### 2. Prompting and reviewing AI-generated R code

- **LLM / agent**: the AI assistant, for example GitHub Copilot or Claude, that writes or edits code from natural-language prompts.
- **Context**: the information the model can use in the current conversation or workspace, such as open files, prior messages, and pasted results.
- **Turn**: one request/response cycle in the conversation. Each turn may require the model to re-read the conversation, which is why very long chats can drift or become inefficient.
- **Context window**: the amount of information the model can effectively use in its current working memory.
- **Prompting habits from class**:
  - Name the exact data frame, for example `analysis_df`, not just “the data”.
  - Name the exact variables, for example `Age`, `BMI`, `IncomeGroup`.
  - State the intended filter precisely, including whether bounds are inclusive: `Age >= 20` and `Age <= 80`.
  - State the expected output shape: number of rows, column names, grouping variable, and summary statistics.
  - Ask for the tidyverse style if that is what you want to review and maintain.
- **Code-review habits**:
  - Just because code runs does not mean it is correct.
  - Check which dataset is being used: `analysis_df` vs. the full `nhanes` dataset.
  - Check the denominator used for percentages.
  - Check that labels match the statistics actually computed.
  - Check whether the model dropped missing values silently.
  - Check where the code was inserted in the document.
  - Check whether a small hand edit flipped values but not labels.
- **Base R vs. tidyverse style**:
  - A model may produce correct code using base R subsetting with `[` and `$`.
  - That may be hard to read for students who only know tidyverse verbs such as `filter()` and `group_by()`.
  - It is acceptable to ask the model to rewrite it in a more maintainable tidyverse style.
- **New chat / cleared context**:
  - Long conversations can cause the model to confuse earlier instructions with the current one.
  - For a new task or a final audit, start a new chat, use `/clear`, or add a new conversation.
  - Give the new chat only the file or context it needs.
- **Interpreting results**:
  - If you already have the table values, paste the actual results into the prompt.
  - Do not ask a vague question such as “what do you see?” if you want a claim-based interpretation.
  - Be careful if the model writes its own code to inspect values: that code has not been reviewed unless you review it.
- **Privacy / stewardship**:
  - Models may request code that reads, dumps, or uploads row-level data.
  - In a hospital or company setting, external AI tools may be restricted; organizations may use local, closed, or specially contracted models.
  - In this course, using the class data with the provided tools is acceptable, but the habit is still: watch what data is being passed to the model.

### 3. Reading the NHANES data spine

- **NHANES**: a U.S. national health survey. The classroom version is a prepared, cached “Health Equity” data spine used for reproducible class work.
- `read_csv()`: reads the cached CSV file into an R data frame.
- `glimpse()`: prints a compact overview of the data frame, including columns, types, example values, and missing values.
  - The class saw roughly 105,000 rows and 18 columns.
- **`NA`**: R’s native missing-value marker.
  - In the RStudio view, true `NA` values may appear as a red `NA`.
  - A string `"NA"` or an empty string is not the same as `NA` and may need to be converted.
- **Sentinel missing codes**:
  - Health survey data may use coded values such as `99` to represent missing or not-applicable values.
  - The codebook may explain that, for example, `99` in a column means missing.
  - A dataset can “look” complete while still containing coded missingness.
- **Missingness and randomness**:
  - Missing values should be checked and reported before summarizing.
  - If missingness has a pattern, that is a warning sign that the missingness may be related to the variable of interest.
  - A pattern in missingness can make later summaries harder to interpret and may require a caveat or exclusion decision.
- **Filtering and missing `Age`**:
  - `filter(Age >= 20, Age <= 80)` keeps rows where the age comparison is true.
  - Rows where `Age` is `NA` do not satisfy the comparison and are dropped by the filter.
  - After this filter, missing `Age` should not be expected, but the other variables can still have missing values.
- **Missing counts by column are not the same as missing rows**:
  - A row can be missing in more than one variable.
  - The missing counts for `BMI` and `IncomeGroup` should not simply be added to estimate the number of rows with any missingness.

### 4. Cohort definition and documenting the flow

- **Cohort**: the group of records included in the analysis after stated restrictions.
- **Inclusion/exclusion criteria**: rules that determine who is included in or excluded from the analysis.
  - In health research, these must be documented because readers need to know who is in the analysis and why.
  - Clinical trial reporting often uses flow diagrams to show how many participants remain after each inclusion/exclusion step.
- **Cohort flow table**:
  - The class created a small table showing the number of rows before and after the age restriction.
  - This is described as a “flow diagram in text form.”
  - It answers: “How many records started, and how many remain after this restriction?”
- **Inclusive bounds matter**:
  - `Age >= 20` includes 20-year-olds.
  - `Age > 20` would exclude all 20-year-olds.
  - `Age <= 80` includes 80-year-olds.
  - Prompting the model with “greater than” instead of “greater than or equal to” can change the cohort.
- **Counting people**:
  - If each row represents one person, `nrow()` can be used.
  - If one person can appear in multiple rows, count unique IDs instead.

### 5. Missingness before summary

- **Missingness table**: a table showing how many values are missing for each key variable.
  - The class checked variables such as `BMI`, `Age`, `IncomeGroup`, `Gender`, `Race`, and `Cycle`.
  - The live example showed about 0 missing `Age`, around 2% missing `BMI`, and around 10% missing `IncomeGroup`.
- **Denominator matters**:
  - The percentage missing should use the cohort denominator, here `nrow(analysis_df)`, not the full original dataset.
  - Using the wrong denominator can make the missingness percentage too high or too low.
- **Report before complete-case summarizing**:
  - The textbook order is: report missingness first, then summarize, then interpret.
  - Dropping missing values without reporting how many were dropped can hide bias.
- **Complete-case analysis**:
  - Keeping only rows with complete values for the variables used.
  - Acceptable for a classroom Table 1 if the missingness counts are reported first and the assumption is acknowledged.
- **`na.rm = TRUE`**:
  - Used in summary functions such as `mean()` and `sd()` to ignore missing values.
  - It is useful, but it should not replace the missingness report.
  - The instructor noted a personal habit: if you do not expect missing values after a cleaning step, you may deliberately omit `na.rm = TRUE` so that unexpected missingness will cause a visible problem.
- **Do not drop all missing values at the top**:
  - If you remove all incomplete rows before documenting missingness, your missingness table will look artificially clean.
  - You need to know where missingness was dropped and which columns caused the drop.

### 6. Table 1 and descriptive statistics

- **Table 1**: health-research jargon for the first descriptive table in a paper or report.
  - It summarizes who is in the study and gives basic demographic or clinical statistics by group.
  - It is descriptive, not causal.
- **`kable()`**: a `knitr` function used to render a data frame as a cleaner table in Quarto/HTML output.
- **`mean_sd()` helper**:
  - The class used a helper function that returns a formatted string such as `47.4 (18.1)`.
  - It uses `sprintf("%.1f (%.1f)", ...)` to format one decimal place.
  - It calculates `mean(x, na.rm = TRUE)` and `sd(x, na.rm = TRUE)`.
  - The result is a character string, not two separate numeric columns.
- **Group summary**:
  - The Table 1 was stratified by `IncomeGroup`.
  - It reported `N`, BMI mean (SD), and age mean (SD).
  - The class used `group_by(IncomeGroup)` and `summarise()`.
- **`N` alone**:
  - `N` tells you how many records are in the group.
  - It does not tell you whether the group is representative of any larger population.
- **Mean and SD**:
  - The mean is the average value.
  - The standard deviation describes spread around the mean.
  - Mean and SD do not show skew.
  - To check skew, plot the distribution and look visually for a left or right tail.
- **Median and IQR**:
  - The median is the middle value.
  - The interquartile range, IQR, describes the spread of the middle 50% of the data.
  - Median (IQR) is often preferred when a variable is skewed or has strong outliers.
  - Reporting the median instead of the mean can signal to readers that outliers are important.
- **Group ordering**:
  - Income groups should be ordered in a meaningful order, such as low, middle, high.
  - Alphabetical order can be misleading for ordered categorical variables.
  - The class discussed using factor levels to enforce the desired order.
- **Small differences between groups**:
  - If group means are close, do not claim a meaningful difference.
  - A quick visual check is whether the mean plus or minus the standard deviation overlaps with another group.
  - This is a rough check, not a formal statistical test.
  - Very large sample sizes can make small differences easier to detect, but that does not automatically make them important.
- **Unweighted analysis**:
  - The class Table 1 was unweighted.
  - Without survey weights, the numbers describe the prepared classroom dataset, not the U.S. population.
  - NHANES is a U.S. survey, so the data should not be used to make claims about Canada.
- **Data vintage matters**:
  - The class discussed that the data may be from an older period.
  - Public-health conditions, dietary guidance, and population characteristics can change over time.
  - A descriptive result should be framed as describing the data from the time it was collected.

### 7. Interpretation and overclaiming

- **Descriptive**: the table reports what is in the data.
- **Unweighted**: no survey weights are being used.
- **Non-causal**: the table does not show that one variable causes another.
- **Correlation is not causation**:
  - A statistical association, even a significant one, does not establish cause.
  - Causal claims require appropriate design, such as a randomized experiment or a carefully justified causal study design.
- **Common overclaiming risks discussed**:
  - Saying the table shows the U.S. population when it is unweighted.
  - Saying the table shows Canada when NHANES is U.S. data.
  - Saying income “determines” BMI from a descriptive comparison.
  - Claiming a meaningful difference when group means and standard deviations overlap.
  - Dropping missing values without reporting how many were dropped.
  - Labeling a column as SD when the code actually computes variance or another statistic.
  - Claiming the work is “publication ready” when audit issues remain.
- **Using the AI to find overclaims**:
  - A useful prompt asks: “What can this table honestly claim? List three overclaiming risks it invites.”
  - Paste the actual table values into the prompt so the model is interpreting the numbers you have, not guessing or running unreviewed code.
  - The model should be asked to stay within descriptive claims.

### 8. Reproducibility and AI auditing

- **Reproducible analysis**:
  - Another person should be able to rerun the code in a fresh environment and get the same results.
  - Use relative data paths, not personal machine paths.
  - Commit and push the final code.
  - Render the Quarto document from a clean session.
  - Spot-check that the rendered numbers match the code and data.
- **Running top to bottom**:
  - The instructor described resetting R, running cells from top to bottom, and rendering the document.
  - Rendering runs the document as a clean reproduction, which can reveal unsaved edits or out-of-sync cells.
- **Four audit categories** used in the course:
  - **Correctness**: Does the code do what the prose says it does?
  - **Reproducibility**: Could another person rerun this in a fresh Codespace and get the same output?
  - **Interpretation**: Does the narrative overclaim what the descriptive table can support?
  - **Stewardship**: Does the work respect data provenance, privacy, and classroom-use boundaries?
- **AI as a reviewer**:
  - Start a new chat for the audit so the reviewer does not carry forward messy exploratory context.
  - Give it a specific checklist: correctness, reproducibility, interpretation, stewardship.
  - Ask for structured output, such as one section per audit category.
  - The AI can catch inconsistencies between comments, code, and claims, but the student remains responsible for the final submission.
- **Planted-error examples discussed**:
  - A label says SD but the code computes variance.
  - Missing values are dropped too early, making the missingness table misleading.
  - A comment says the code downloads fresh data, but the code reads a local CSV.
  - The interpretation says income determines BMI.
  - The document claims the results are complete and publication ready even though audit issues remain.

## Code from class

### Loading the NHANES Health Equity data spine

Textbook: [Goal](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda03-worked-example.html#goal)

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
glimpse(nhanes)
```

The `candidate_paths` pattern allows the code to work from slightly different folder locations. The class added `glimpse(nhanes)` as the quick inspection step after loading the data.

### Defining the adult cohort and counting the flow

Textbook: [Define the Analysis Cohort](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda03-worked-example.html#define-the-analysis-cohort)

```r
analysis_df <- nhanes |>
  filter(Age >= 20, Age <= 80)

cohort_counts <- tibble(
  step = c("Prepared CSV rows", "Rows after age 20-80 restriction"),
  n = c(nrow(nhanes), nrow(analysis_df))
)

kable(cohort_counts)
```

This creates the analysis cohort and documents how many records remain after the age restriction. The `cohort_counts` table is the “flow diagram in text form.”

### Counting missingness for key variables

Textbook: [Missingness Check](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda03-worked-example.html#missingness-check)

```r
key_vars <- c("BMI", "Age", "IncomeGroup", "Gender", "Race", "Cycle")

missingness <- tibble(variable = key_vars) |>
  mutate(
    missing_n = vapply(analysis_df[key_vars], function(x) sum(is.na(x)), numeric(1)),
    missing_percent = round(100 * missing_n / nrow(analysis_df), 1)
  )

kable(missingness)
```

The denominator is `nrow(analysis_df)`, so the percentages are relative to the filtered cohort, not the full original file.

### Creating the Table 1-style summary by income group

Textbook: [Table 1-Style Summary](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda03-worked-example.html#table-1-style-summary)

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

The `mean_sd()` helper formats the result as a single string, for example mean with one decimal place followed by standard deviation in parentheses. `na.rm = TRUE` is necessary because `mean()` and `sd()` otherwise return `NA` if the column contains missing values.

### What went wrong live

- **Grouping not written as `group_by()`**: the generated Table 1 code grouped by income group but did not use the expected `group_by()` verb in the form the instructor expected. It was fixed by asking the model to use `group_by(IncomeGroup)`, which resulted in the cleaner `group_by()` + `summarise()` pattern.
- **Model wrote code to inspect values instead of interpreting pasted results**: when asked to interpret results, the model proposed or ran R code to print values because it cannot read the console output without executing code. The safer workflow was to paste the actual table values into the prompt and review any generated code before running it.
- **Unexpected raw-data read**: during the audit discussion, the instructor pointed out that the model had run code to read the raw dataset. This was used as a warning: code execution prompts can expose row-level data, so students should watch what code the model wants to run and what data it is accessing.

## Questions

- **Q:** A student could not find where a piece of code had gone after the AI assistant was working in the document.
  **A:** The instructor explained that the model had run code around that point to read the raw dataset. He used this to emphasize a stewardship warning: models may generate code that reads or dumps data, so students should review code execution carefully and be careful about what row-level health data is exposed to external AI tools.

## Assignments

- [ ] Complete Assignment 6: EDA and AI Audit, including the cohort definition, missingness table, Table 1-style summary, methods note, audit note, provenance/stewardship note, and AI-use note. Due Monday, 4 PM.
- [ ] Complete Milestone 2: Preliminary Analysis, the group preliminary analysis connected to Assignment 6. Due Monday, 4 PM.
- [ ] Submit the GitHub repository link on Canvas after committing and syncing the required files.

## Textbook

- [Overview](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/#overview): framed the week’s required Assignment 6 work, Milestone 2, and the studio/planted-error task.
- [Case Study Data Analysis](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/#case-study-data-analysis): gave the NHANES Health Equity data spine and the cached CSV/RDS files used for the class analysis.
- [Cohort and Missingness](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda02-cohort-and-missingness.html): used for the idea that the cohort should be defined first and missingness reported before summarizing.
- [Worked Example: EDA and Table 1](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda03-worked-example.html): source of the class code for loading the data, defining `analysis_df`, building `cohort_counts`, building the missingness table, and creating the Table 1 summary.
- [What Each Statistic Claims (and Does Not)](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda04-descriptive-statistics-claims.html): supported the discussion of what `N`, mean, SD, median, and IQR can and cannot claim, including label/statistic mismatches.
- [Four Audit Categories for AI-Drafted EDA](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda05-ai-audit-categories.html): used for the final audit prompt and the four categories: correctness, reproducibility, interpretation, and stewardship.
- [In-Class Studio: Planted-Error Audit](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda06-studio-planted-errors.html): used for the planted-error starter file and the in-class task of running the document and auditing it with a structured prompt.
- [Assignment 6 Walkthrough and Reference](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda07-assignment-a6-and-reference.html): used for the Assignment 6 deliverables, reproducibility checklist, and the connection to Milestone 2.
- [Assignment 6: EDA and AI Audit](https://ehsanx.github.io/HDSx/assignments/assignment06-eda-ai-audit/README.html): used for the formal assignment tasks, submission route, and grading expectations.
- [M2: Preliminary Analysis](https://ehsanx.github.io/HDSx/milestones/m2-preliminary-analysis/README.html): used for the group Milestone 2 requirements and its link to the Week 7 analysis.

---

- prompt: prompt-notes.md @ fae1d38
- prompt-hash: 6b9690e1e746
- model: qwen3.8-27b-sglang (requested: qwen3.8-27b-sglang)
- backend: local (SGLang)
- inputs: transcript-plaud.md, materials.md
- generated: 2026-10-28
