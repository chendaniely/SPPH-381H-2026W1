# Defining a Cohort, Checking Missingness and Building a Table 1 with an AI Agent

Instructor: Daniel Chen

## Summary

This Week 7 session built the evidence behind a descriptive health analysis using the NHANES Health Equity classroom dataset. Working in GitHub Codespaces with the Copilot agent, the instructor wrote detailed natural-language prompts instead of code. The steps were:

- restrict the data to an adult cohort aged 20 to 80;
- count the rows before and after that restriction;
- tabulate missing values for key variables;
- produce a "Table 1": a demographic summary of N, mean (SD) of BMI and mean (SD) of age by income group.

At each step he read the generated code against what he had asked for. He checked whether the filter used `>=` or `>`, which data frame the denominator came from, and whether `group_by()` appeared where he expected a grouping.

A recurring theme was that code which runs is not necessarily correct. He showed several silent failures, none of which produced an error:

- a table computed on the full dataset instead of the cohort;
- labels that no longer match the numbers after values are swapped;
- missing values dropped at the top of a script;
- an AI that "interprets" results without ever seeing them.

Two warnings were repeated throughout. First, this analysis is **unweighted**: it ignores the NHANES survey weights, so the numbers describe the prepared classroom dataset and not the US population, let alone Canada. Second, nothing in a descriptive table, or in any statistical model on its own, shows that one thing **causes** another.

The session ended with a reproducibility check (rendering from a clean slate) and an AI-assisted audit. The instructor opened a fresh chat and asked the AI to review a deliberately flawed document under four headings: correctness, reproducibility, interpretation and stewardship. Students were asked to repeat this on the planted-error starter file in their own Codespace. This work feeds Assignment 6 and Milestone 2, which are the first graded pieces of the course.

## Knowledge Points

### 1. Codespace setup changes this week

- **Start a fresh Codespace**: the course environment changed, so delete your old Codespace and start a new one.
- **Trust Folder and Continue**: when the new Codespace loads, click this button. If you click Cancel or the X, VS Code opens in "restricted mode" and things such as syntax colouring stop working.
  - To fix it afterwards, go to *Manage* and trust the workspace. The textbook has screenshots.
- **Why things broke last week**: an extension update broke the environment. Each new container installed the newest versions automatically.
  - The fix was to pin the versions in the dev container configuration (the file that describes how the Codespace is built).
  - The instructor did this by describing the problem to Claude rather than reading the dev container documentation himself. He used it as an example of the course's approach: know *what* needs doing, and let the AI work out *how*.
- **Rendering**: use `quarto render`, not `quarto preview`.
  - You still get asked whether you want HTML or PDF. For PDF, choose the first option, Typst. It supports extras such as emojis. LaTeX still works.
  - Rendered PDFs and HTML files now open properly inside the Codespace, through a PDF-viewer extension, and figures should display.
- **Why we use Codespaces at all**: mainly so you get a built-in AI chat without paying for a subscription to an AI provider.

### 2. Looking at the data on first load

- **`glimpse()`**: a tidyverse function that gives a quick overview of a data frame. The NHANES data had about 105,000 rows and 18 columns. For each column it shows the type, the first few values and any missing values.
- **`library(tidyverse)` start-up text**: loading the tidyverse prints a list of which packages were loaded. This is normal and not an error.
- **Real missing values vs. look-alikes**: R shows a true missing value as a red `NA`.
  - If you see the plain text `"NA"`, or an empty string, R does **not** treat it as missing.
  - You then need to fix how the data is read in, or add a cleaning step that converts these to `NA`.
  - Otherwise counts can split into two "NA" groups in your tables and figures.
- **⚠️ Coded missing values**: in a lot of health survey data, missing is recorded as a number such as `99`.
  - A dataset that "has no missing values" may simply have missingness hard-coded as a number.
  - Check the codebook (the document describing each variable and its codes) from the original source.
  - An AI told to "deal with missingness" will not necessarily catch this.
- **Variables used today**: income group (`IncomeGroup`), `BMI` and `Age`. Education and marital status also have missing values.

### 3. Prompting an agent well

- **Write a lot of words, not just "analyse this"**: a vague prompt gives vague results. The instructor now dictates most of his prompts with a microphone shortcut.
- **What a good prompt contains**:
  - **The data frame to use, by name.** If you don't name it, the agent may use the full NHANES data instead of your cohort.
  - **What the dataset is.** Naming it as NHANES lets the model draw on what it knows about common variables and cohorts. Be skeptical of this knowledge, though. In a talk the instructor mentioned, a well-known dataset had a relationship deliberately reversed (horsepower vs. miles per gallon), and the model still reported the original, unaltered relationship.
  - **Exact filter conditions**, e.g. `Age >= 20` and `Age <= 80`.
  - **Exact output names**, e.g. save the result as `analysis_df` and the count table as `cohort_counts` with two rows. Otherwise the agent may overwrite your original data or invent column names. Specific names make the work reproducible.
  - **The goal in the field's own terms**, e.g. "write a Table 1-style summary". If you forget the jargon, "a demographic summary" works too.
  - **Context reminders**, e.g. "unweighted". These remind *you* as much as the model.
  - **Style constraints**, e.g. "use tidyverse". Without this you may get base-R code full of `[ ]` and `$`. That code may be correct, but you will find it harder to read and maintain.
- **Think like an instructor writing a homework spec**: say what you want and how the result will be judged.
- **Predict the code before you read it**: if you asked for a breakdown by a variable, expect to see `group_by()` and `summarise()`. If you don't see them, find out why.
- **Watch where the agent edits**: it can change several places in your document at once. One example is adding a "drop all missing rows" step at the very top, which silently turns your missingness table into all zeros.
- **Ask for small chunks**: long generated blocks are hard to review. Prompt in small steps, run each one, understand it, then continue.
- **Planning documents are context**: the course's planning documents give the model background on your project.
  - If your plan changes, ask the model to update those documents and review its changes.
  - Out-of-date documents feed the model out-of-date context.

### 4. Defining and documenting a cohort

Textbook: [Cohort and Missingness](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda02-cohort-and-missingness.html)

- **Cohort**: the group of records included in the analysis after stated restrictions. Here, the cohort is adults aged 20 to 80.
- **⚠️ `>` vs `>=`**: "age greater than 20" excludes every 20-year-old. If you dictate prompts, check that the code says `>=` and `<=` where you mean inclusive.
- **`filter()` drops rows where the condition is `NA`**: rows with missing `Age` disappear.
  - This does **not** remove missing values in other columns. Missing values remained in BMI and income after the filter.
  - The instructor spot-checked the `Age` column himself rather than taking the agent's word for it.
- **Cohort counts table**: about 105,000 rows before the filter and about 57,000 after.
  - This is a flow diagram in text form.
  - In health research, especially clinical trials with inclusion/exclusion criteria, report how many people you started with, how many left at each step and why, and how many remain.
  - A step that removes, say, 60% of people is itself worth investigating.
- **Counting people**: this assumes one row per person. Otherwise count unique IDs.
- **Verify, don't assume**: be skeptical of the AI *and* of your own thinking. Write checks into your code or prompt. For example, after the age filter there should be no 19-year-olds and no `NA` ages.

### 5. Missingness

Textbook: [Counting missingness](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda02-cohort-and-missingness.html#counting-missingness)

- **Missingness table**: one row per key variable, giving the count and percent missing.
  - Here BMI was about 2% missing and income group about 10%. Age showed 0 after the filter.
- **Counting with TRUE/FALSE**: `is.na()` returns `TRUE`/`FALSE` for each value. `sum()` treats `TRUE` as 1 and `FALSE` as 0, so summing gives the number missing.
- **⚠️ Check the numerator and denominator of every percentage**: the denominator should be `nrow(analysis_df)`, the cohort.
  - If it were `nrow(nhanes)`, every percentage would come out about half as large, because the age filter removed about half the rows.
  - This one-word slip is easy to miss inside a large generated block. Weaker or local models are more likely to make it.
- **Per-column counts don't show overlap**: someone missing both BMI and income is counted in both rows. The table does not show how many rows are missing *either* value.
- **Why missingness matters**: much of statistics relies on data being collected randomly.
  - If missingness has a pattern (certain groups are more often missing), conclusions about that variable carry a caveat.
  - You might decide not to use that variable.
- **Order of work**: the textbook says to check missingness before anything else, and that is a good rule of thumb. The instructor's own habit is to get to a first figure or model quickly, then go back and check each step. The order you *present* work in can differ from the order you explored it.
- **Don't drop all `NA`s at the top**: you lose the ability to say where missingness was and which rows were dropped, and at what step.
  - Some missingness is expected. For example, a pregnancy column will be missing for many rows. If pregnancy is recorded for men, check whether that is a coding problem.

### 6. Table 1 and the `mean_sd()` helper

Textbook: [Table 1-Style Summary](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda03-worked-example.html#table-1-style-summary)

- **Table 1**: health-research jargon for the demographic breakdown of who is in your study, usually the first table in a paper. It shows N and summary statistics by the group your research question is about (here `IncomeGroup`).
- **`mean_sd()`**: a small helper function. It returns a text string such as `29.4 (18.1)`, with the mean followed by the SD in parentheses.
  - It uses `sprintf("%.1f (%.1f)", ...)`, where `%.1f` means "a number with one decimal place".
  - The result is **text, not a number**.
  - You can also compute the mean and SD as separate numeric columns first (useful for plotting with error bars), then build the formatted table separately.
- **`na.rm = TRUE`**: tells `mean()`/`sd()` to ignore missing values. Without it, a single `NA` makes the result `NA`.
- **⚠️ Leave `na.rm = TRUE` out where you expect no missing values**: if missing values appear, the result becomes `NA`, which works as an alarm that something upstream changed. Code that *fails visibly* when your assumptions break protects you from yourself as well as from the AI.
- **Write down what you expect before running**: the assignment asks for a comment on the *expected result*. Example:
  - "three rows: low, middle, high"
  - "no missing values, because of `na.rm = TRUE`"
  - "a fourth row would mean missing income is being kept"
- **Ordering categories**: income groups printed in alphabetical order (high, low, middle), which makes no sense.
  - The fix is to make `IncomeGroup` a **factor**, R's type for categorical variables, with its levels set to low → middle → high inside `mutate()`.
  - `mutate()` creates or modifies a column. Look for the word `factor` as your visual cue that the fix is right.
- **`kable()`** (from the knitr package): turns a data frame into a nicely formatted table in rendered HTML/PDF.
  - Prettier options include the Great Tables package and the **tableone** package, which produces standard health-paper Table 1s but expects your data in a particular format.
  - A good prompt is to paste in the package's documentation URL and ask for a Table 1 from your results. The instructor suggested exploring these for the final report.

### 7. What each statistic does and does not tell you

Textbook: [What Each Statistic Claims (and Does Not)](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda04-descriptive-statistics-claims.html)

- **N**: how many people in the dataset are in that group (e.g. about 16,500 in the high-income group). It says nothing about whether the group is representative of a population.
- **Mean**: the centre of the values. In this class, the low-income group had the highest mean BMI (29.4) and a mean age of 47.4.
- **Standard deviation (SD)**: how spread out values are around the mean, roughly "plus or minus".
  - The low-income group's age SD was 18.1, wider than the high-income group's.
  - The instructor's analogy: ages in an undergraduate class have a mean around 20 with a narrow spread. A master's class has a higher mean and a wider spread, because some students have been out of school for years.
- **Skew**: mean and SD cannot show whether a distribution is lopsided. Plot the distribution (last week's material) to check. Skew can rule out some statistical methods later.
- **Median**: the middle value when the data is sorted. Report it when there are big outliers, as with Vancouver house prices.
  - Seeing a median reported hints to readers that there are outliers.
  - Very different mean and median also signal outliers.
  - A box plot in ggplot can help identify outliers.
- **IQR (interquartile range)**: the range of the middle 50% of the data.
- **Continuous variables in a Table 1**: report mean and SD as standard. Have the other numbers ready anyway, because someone will ask for them.
- **Quick eyeball check for "small differences"**: add and subtract the SD around each group's mean. If the ranges heavily overlap, don't claim a meaningful difference. This is a rough check, not a statistical test.
  - Very large samples can detect tiny differences, which may not matter in practice.

### 8. What you cannot claim

- **⚠️ Unweighted**: analysing survey data without its survey weights gives wrong answers about the population.
  - These numbers describe the prepared classroom dataset only.
  - Claims about the population need the survey design: weights, how the data was collected, and missingness patterns.
- **⚠️ Not Canada**: NHANES is a US survey. Even a properly weighted result would not describe Canadians.
- **⚠️ Not causal**: correlation, a significant regression coefficient or a figure cannot show causation on its own. Causation depends on experimental design.
  - "Cause" in an AI's interpretation is a big red flag. The instructor said that if he sees it, he does not believe anything else in the write-up.
- **Time**: the data is from roughly the 2010s, so 10 to 15 years old. Things have changed since then; for example, US dietary guidance has been redefined in recent years.
- **"Most of our data comes from the middle-income group"** describes your sample, not America.
- **Asking the AI to interpret results**:
  - **Paste the actual table values into your prompt.** If you don't, the agent will either give generic statements with placeholders like "X%", or write and run its *own* code, which you have not reviewed.
  - Ask a structured question. The example was: "What can this table honestly claim? List three overclaiming risks." Avoid "tell me what you see".
  - Asking an AI "what are common mistakes people make interpreting this?" is good practice before you present.

### 9. Silent mistakes that don't throw errors

- **Wrong data frame**: the instructor changed the Table 1 code to use the full `nhanes` data instead of `analysis_df`. It ran without any error, but low-income mean BMI dropped from about 29 to about 25, because children were now included.
  - Check that the right data frame is used from the very start of the pipeline.
  - This happens when long chats drift and the model gets confused about which variable you mean.
- **Flipped labels**: swapping values by hand without swapping their labels produces a table that runs but is wrong.
- **Copy-paste of rows**: copying a row such as age or BMI can leave its label pointing at the wrong variable or function. Check that each label matches the function that computes it.
- **Work backwards to verify a number**: ask in turn whether it is labelled correctly, whether it uses the right function on the right variable, whether it is grouped by the right variable, and whether it uses the right data frame.
- **Asking the AI to check its own work** is like letting the examinee mark their own exam. It is sometimes fine, but **you** are responsible for the output.

### 10. Reproducibility

Textbook: [Reproducibility Notes](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda03-worked-example.html#reproducibility-notes)

- **Run top to bottom**: exploration leaves code scattered across the chat, the document, and unsaved or undone edits.
  - The markers re-run your code from your pushed Git repository, so it must run cleanly from top to bottom.
  - To test this, restart R by closing ("trash can") the R terminal, then use **Run Above** on the last cell, or render the document.
- **Rendering starts from a clean slate**: `quarto render` runs every cell in order and produces, for example, `today.html`.
  - Spot-check that the rendered numbers match what you saw interactively. A mismatch means something is out of sync.
- **Write words with every table and figure**: say what you expect and what to look at. Don't overclaim. You can point the reader to small groups (and, for example, explain why an extreme small group was removed).

### 11. Data stewardship and AI agents

Textbook: [Stewardship](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda05-ai-audit-categories.html#stewardship)

- **⚠️ Agents read your data**: during class, the agent asked permission to run code that read the raw dataset and printed values so it could read them.
  - That "Allow?" prompt is essentially the only safeguard against your data being sent to the model provider.
- **Workplaces**: hospitals often forbid using OpenAI or Anthropic models directly. Organisations instead arrange private or locally hosted models with agreements not to train on their data. Security teams set these up because they assume staff will just click "allow".
  - How far to trust a provider is your call. The instructor said that if you care, you probably shouldn't trust them.
- **Personal data**: in this class, clicking allow on the NHANES data is fine. With your own data (even your own grades, which might include your student ID), think about what is being sent.

### 12. Chat context and AI review

Textbook: [Four Audit Categories for AI-Drafted EDA](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda05-ai-audit-categories.html)

- **Turn**: one back-and-forth exchange with a model. On every turn the model rereads the whole conversation from the top; it doesn't "remember".
  - Long conversations on unrelated topics cause drift. Telling it to "disregard the above" still relies on it following that instruction.
  - With pay-per-token pricing, long chats cost money, because every turn rereads everything.
- **Context window**: how much information the model can hold in its working memory at once.
- **Start a new chat for a new task**: type `/clear` or click **+**. Point the new chat at only the file you want it to look at. Do your final review in a fresh chat, so it isn't influenced by side conversations or by code the agent ran on its own.
- **Structured audit prompt**: ask for separate sections on the four categories:
  - **correctness**: does the code do what the prose says?
  - **reproducibility**: would it rerun in a fresh Codespace?
  - **interpretation**: does the text overclaim?
  - **stewardship**: are provenance, privacy and data-use boundaries respected?
  - A structured request gives structured output, with each finding tagged by category and easier to read. A generic "what do you think of this analysis?" did an okay job but missed one problem: the "statistically significant" claim.
- **What the AI review caught in the deliberately flawed demo document**:
  - the prose claimed ages 20 to 80, but the final code didn't match;
  - a column was labelled SD but computed with `var()`, the variance;
  - all missing values were dropped at the very beginning (`na.omit`), so any missingness table would show zeros;
  - a comment said the code downloads a fresh copy of the data, but it actually reads a local CSV. This may be acceptable, but comments act as breadcrumbs, so they must match the code;
  - "differences in BMI are statistically significant, which shows income determines BMI": a causal claim, with no significance test actually done;
  - "results are complete and publication ready";
  - it also suggested using survey weights. The classroom dataset has no weight column.

## Code from class

### Loading the data and defining the cohort

Textbook: [Define the Analysis Cohort](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda03-worked-example.html#define-the-analysis-cohort)

```r
library(tidyverse)
library(knitr)                      # for kable()

# Several possible locations; keep the first one that exists on this machine
candidate_paths <- c(
  "examples/nhanes-equity/data/nhanes_equity_v6.csv",
  "../../examples/nhanes-equity/data/nhanes_equity_v6.csv"
)

data_path <- candidate_paths[file.exists(candidate_paths)][1]
if (is.na(data_path)) {
  stop("Could not find examples/nhanes-equity/data/nhanes_equity_v6.csv")
}

nhanes <- read_csv(data_path, show_col_types = FALSE)

glimpse(nhanes)                     # ~105,000 rows, 18 columns; check types and NAs

analysis_df <- nhanes |>
  filter(Age >= 20, Age <= 80)      # inclusive; rows with missing Age are dropped

cohort_counts <- tibble(
  step = c("Prepared CSV rows", "Rows after age 20-80 restriction"),
  n = c(nrow(nhanes), nrow(analysis_df))
)

kable(cohort_counts)
```

This is the textbook's version of the code. In class, the instructor typed `glimpse()` himself. The cohort code was written by the Copilot agent from a prompt that named `analysis_df`, `cohort_counts`, the two rows and the age bounds. He checked that its filter used `>=` and `<=`. The candidate-paths lines exist so the same file works on differently set-up machines. He said you can ask the AI to remove them in your own Codespace.

### Missingness table

Textbook: [Counting missingness](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda02-cohort-and-missingness.html#counting-missingness)

```r
key_vars <- c("BMI", "Age", "IncomeGroup", "Gender", "Race", "Cycle")

missingness <- tibble(variable = key_vars) |>
  mutate(
    missing_n = vapply(analysis_df[key_vars], function(x) sum(is.na(x)), numeric(1)),
    missing_percent = round(100 * missing_n / nrow(analysis_df), 1)   # cohort denominator!
  )

kable(missingness)
```

The agent's version in class was different. It first selected the columns named in the prompt, then summarised *across* every column with `sum(is.na(...))`, then reshaped the result into a table. The idea is the same as the textbook's `vapply()` version. Whichever version you use, check that the denominator is `nrow(analysis_df)`.

### Table 1 by income group

Textbook: [Table 1-Style Summary](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda03-worked-example.html#table-1-style-summary)

```r
mean_sd <- function(x) {
  sprintf("%.1f (%.1f)", mean(x, na.rm = TRUE), sd(x, na.rm = TRUE))  # "mean (SD)", 1 decimal
}

table1 <- analysis_df |>
  filter(!is.na(IncomeGroup)) |>    # so there is no 4th "NA" income row
  group_by(IncomeGroup) |>
  summarise(
    N = n(),
    `BMI, mean (SD)` = mean_sd(BMI),
    `Age, mean (SD)` = mean_sd(Age),
    .groups = "drop"
  )

kable(table1)
```

The agent's first draft used `summarise(..., .by = IncomeGroup)` instead of `group_by()`. That works, but the instructor had expected `group_by()`, so he prompted "use `group_by()` for income". The agent moved `.by` into a `group_by()` + `summarise()` pipeline.

He then asked for income groups to be sorted by their meaning rather than alphabetically. The agent added a `mutate()` that turns `IncomeGroup` into a `factor` with levels low → middle → high. The exact level labels were not shown clearly.

To demonstrate a silent error, he swapped `analysis_df` for `nhanes` in this code. The code still ran, but low-income mean BMI fell from about 29 to about 25.

### Rendering the document

The class rendered its working file with `quarto render`, which runs every cell from a clean slate and writes the HTML. The final demo ran a version of all the code above (taken from the textbook) cell by cell with **Run Above**/**Run Cell**, then displayed the tables through `kable()`.

## Assignments

- [ ] **In class / before next class**: if you're in group 2 or 5, tell the instructor, because groups are being reshuffled.
- [ ] **In class / before next class**: delete your Codespace (if you haven't in the last week), start a new one and click **Trust Folder and Continue**.
- [ ] **In class / before next class**: check that rendering works and that clicking an HTML file opens it.
- [ ] **In class / before next class**: open `assignments/assignment06-eda-ai-audit/planted-error-starter.qmd` in your personal workspace and run all the cells.
- [ ] **In class / before next class**: in a **new chat**, prompt the AI to review the starter under correctness, reproducibility, interpretation and stewardship, and read what comes back.
- [ ] **Assignment 6 — EDA and AI Audit** (graded), due Monday at 4 PM, the Monday after this class.
  - Work from a copy in the submission folder, `assignments/assignment06-eda-ai-audit/submission/`.
  - Submit your repository URL on Canvas.
  - Income group is a required grouping variable.
  - Include comments stating what you *expect* each result to look like.
- [ ] **Milestone 2 — Preliminary Analysis** (group), due the same Monday.
  - Filter your own project data and make the tables you proposed in Milestone 1.

Earlier ungraded assignments are being updated to show as 1 point so they don't look like zeros. Assignment 6 is the first of the graded assignments.

## Textbook

- [Week 7: Overview](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/#overview): this week's plan: cohort, missingness, Table 1 and the planted-error audit.
- [Cohort and Missingness](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda02-cohort-and-missingness.html): the age 20–80 cohort, the cohort-count table, and missingness reported before summarising, using the cohort as the denominator.
- [Worked Example: EDA and Table 1](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda03-worked-example.html): source of the code the class ran in the final all-cells demo, including `mean_sd()` and `kable()`.
- [What Each Statistic Claims (and Does Not)](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda04-descriptive-statistics-claims.html): N, mean, SD, median and IQR, and checking that labels match statistics.
- [Four Audit Categories for AI-Drafted EDA](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda05-ai-audit-categories.html): the four headings used in the AI review prompt.
- [In-Class Studio: Planted-Error Audit](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda06-studio-planted-errors.html): the planted-error starter students were asked to run and audit at the end of class.
- [Assignment 6 Walkthrough and Reference](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda07-assignment-a6-and-reference.html): deadline (Monday, 4 PM) and how A6 files double as M2 deliverables.
- [Assignment 6: EDA and AI Audit](https://ehsanx.github.io/HDSx/assignments/assignment06-eda-ai-audit/README.html): the assignment the class worked from.
- [M2: Preliminary Analysis](https://ehsanx.github.io/HDSx/milestones/m2-preliminary-analysis/README.html): the group milestone due the same Monday.

---

- prompt: prompt-notes.md @ fae1d38
- prompt-hash: 6b9690e1e746
- model: claude-opus-5-5 (requested: opus)
- backend: claude
- inputs: transcript-plaud.md, materials.md
- generated: 2026-10-28
