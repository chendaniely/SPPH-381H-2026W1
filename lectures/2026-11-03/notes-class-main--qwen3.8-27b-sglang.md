# Dashboard prototypes, refactoring a control, and the Shiny demo

Instructor: Daniel Chen

## Summary

The session was about moving from static tables and figures toward a small dashboard-style Knowledge Translation product. The required course pathway is the Quarto starter dashboard in GitHub Codespaces, not a full Shiny application. Students work from the `dashboard-starter.qmd` file, copy it into the Assignment 7 submission folder as `dashboard.qmd`, and adapt it so one control value can be changed without doing find-and-replace across the whole report. The main refactoring idea was to pull the income-group value out of the filtering code and store it in a variable such as `selected_income`. That variable then drives the table, the figure, and the figure title, so changing one value updates the whole dashboard-style page.

The instructor spent a large part of the session on checking AI-assisted code instead of trusting it because it runs. Before asking an LLM for code, a student should already have a rough expectation for the answer: the classroom NHANES equity dataset has about 105,000 rows, the income variable has three valid non-missing labels, and the cycle variable has 11 unique values. The class also discussed missing values carefully: dropping missing `BMI` and `Cycle` values must be documented, and a presenter should be ready to say how many records were excluded. The dataset is unweighted, so students should avoid population, causal, or correlation claims unless they have the analytic basis to make them.

A second major theme was avoiding misleading visualization. The class discussed a line plot of mean BMI by NHANES cycle for one income group. The instructor flagged that a truncated `y`-axis can exaggerate small changes, that missing survey cycles can make the `x`-axis look deceptively evenly spaced, and that the `y`-axis range should be fixed if different income groups are being compared. The Shiny app was shown only as a demonstration of how a dropdown control can replace the manual `selected_income` variable. It is not required for Assignment 7, and Codespaces port issues make Shiny harder to run in the course environment.

The session ended by pointing students to the weekly homework: adapt the Quarto starter dashboard, identify an audience and question, refactor the control value, improve one audience-facing text element, test the dashboard by re-rendering with a different income group, and complete the Assignment 7 evidence files. The assignment is due Monday, 4 PM, the Monday after Week 8 class; the transcript does not give a calendar date.

## Knowledge Points

### 1. What a dashboard prototype means in this course

- **Dashboard**: an audience-facing artifact that lets a defined user explore one descriptive question using one or two controls. It is different from a static report, which tells a fixed story.
- **Quarto dashboard-style page**: a rerunnable `.qmd` file with an editable value, a table, a visualization, an interpretation, and a limitation. This is the required core pathway for Assignment 7.
- **Shiny app**: a live, server-backed R application with reactive UI controls such as dropdowns. In this course it is a demonstration only, not the required Assignment 7 pathway.
- **Codespaces**: GitHub’s cloud development environment used for the course. Shiny can be difficult there because of port forwarding, which is why the required work stays in Quarto.
- **JavaScript**: the browser language that handles interactivity on web pages. Shiny can generate the JavaScript needed for interactive controls so the analyst can stay mostly in R.
- **Observable JS / OJS**: an optional Quarto chunk engine that lets JavaScript do interactive components in a Quarto document. The instructor mentioned it as an optional route, not the required course pathway.
- **1-1-1-1-1 rule**: a scoping rule for the first dashboard prototype:
  - 1 audience
  - 1 question
  - 1 control
  - 1 visualization
  - 1 limitation
- **Refactoring**: changing the structure of code without changing its intended result, here specifically meaning pulling a frequently changed value out into its own variable so the rest of the code can use that one place.

### 2. Starting from the NHANES equity classroom dataset

- **`nhanes_equity_v6.csv`**: the cached classroom CSV used by the dashboard starter. The expected relative path is `examples/nhanes-equity/data/nhanes_equity_v6.csv`.
- **`read_csv()`**: reads a CSV file into an R data frame. The class used `read_csv(data_path, show_col_types = FALSE)` so the printed data frame does not include the type annotation row.
- **`file.exists()`**: checks whether a file path exists. The starter tries two possible paths and chooses the first one that exists.
- **`stop()`**: halts R code with an error message. The starter uses it if no valid data path is found.
- **Classroom dataset scope**: the instructor described the dataset as having about 105,000 rows. This is a prepared, unweighted classroom version of NHANES data, not a ready-made national survey estimate.
- **Survey weights**: NHANES is a complex survey with weights. This classroom analysis is unweighted, so students should not claim national prevalence or population-level effects without doing weighted survey analysis.

### 3. Filtering, missing values, and documenting exclusions

- **`filter()`**: keeps rows that meet one or more conditions.
- **Inclusive age range**: the class filter uses `Age >= 20` and `Age <= 80`, meaning both 20-year-olds and 80-year-olds are included.
- **`IncomeGroup == selected_income`**: filters to one selected income group. The selected value comes from a variable rather than being hard-coded in the filter.
- **`!is.na(BMI)` and `!is.na(Cycle)`**: keep only rows where `BMI` and `Cycle` are not missing. `NA` is R’s missing-value marker; `is.na()` tests for it; `!` means “not”.
- **Documenting missing-value removal**:
  - If you drop rows because a variable is missing, say so in the caption, help text, limitation note, or report prose.
  - Be ready to answer “how many people were missing?” because that is a likely audience question.
  - If you save a filtered dataset to CSV or Excel, the recipient may wrongly assume it is complete unless you tell them which rows were excluded.
  - In presentations, a backup or appendix can show the missingness or the flow of who was excluded.
- **Inclusion and exclusion criteria**: research studies commonly start with many participants and then exclude people by age, missing data, severity, or other criteria. Readers need to be able to see where people went.
- **Do not overclaim the population**: if you exclude ages outside 20–80 or drop missing `BMI`/`Cycle`, you cannot present the result as if it describes the full population.

### 4. Checking what to expect from the data

- **`unique()`**: returns the unique values in a vector or column.
- **`na.omit()`**: removes `NA` values from a vector. The class used `na.omit(nhanes$IncomeGroup)` before getting unique income labels.
- **`sort()`**: orders values. For income labels, alphabetical sorting does not necessarily match the natural “low, middle, high” order.
- **Expected table shape**:
  - The income variable has three valid non-missing labels.
  - The cycle variable has 11 unique values.
  - A `group_by(Cycle)` summary for one income group should therefore have about 11 rows.
- **Checking AI code**:
  - Ask what output shape you expect before running or accepting AI-generated code.
  - If an LLM answers with a non-R approach, ask it to recalculate in R using a different method and compare the answer.
  - Just because code runs does not mean the numbers, title, filters, or interpretation are correct.

### 5. Grouping, summarizing, and dropping groups

- **`group_by(Cycle)`**: splits the data frame into groups by `Cycle` so subsequent calculations are performed per cycle.
- **`summarise()`**: collapses each group into one row of summary values.
- **`n()`**: counts the number of rows in each group.
- **`mean(BMI)`**: calculates the mean BMI for each cycle within the selected income group.
- **`round(..., 1)`**: rounds the mean BMI to one decimal place.
- **`.groups = "drop"`**: tells `summarise()` to remove grouping after the summary is created. This is similar to `ungroup()` and prevents later code from accidentally staying grouped by `Cycle`.
- **`kable()`**: from the `knitr` package, prints a formatted table in Quarto output.
- **Why drop groups matters**: after `group_by()`, the data frame remains grouped. If later code does another calculation, it may apply that calculation within groups when the author expected it to apply to the whole data frame.

### 6. Using a control variable instead of hard-coded text

- **`selected_income`**: the editable control value for the dashboard prototype. It stores one valid income-group label, such as `"Low Income (<1.3)"`.
- **Why use a variable**:
  - It gives one clear place to change the income group.
  - The same value can be used in filtering, the table, and the plot title.
  - It avoids find-and-replace across multiple hard-coded strings.
  - It becomes the natural precursor to a real dropdown control.
- **Validation logic**:
  - `available_income_groups` stores the valid non-missing income labels.
  - `selected_income %in% available_income_groups` checks whether the chosen value is one of those labels.
  - `!` means “not”.
  - `available_income_groups[1]` takes the first element of the sorted valid-label vector.
- **Silent default risk**: if an invalid income value is typed, the starter code may not error. It may fall back to the first sorted valid value, which in this dataset is the “High Income” label. The result can still run, but the title or table may not match what the user intended.
- **Other values that could be refactored out**: age bounds such as `age_lower <- 20` are another example. Pulling frequently changed values into variables makes the code easier to test and easier to convert into UI controls.

### 7. Figure design and honest presentation

- **`ggplot()`**: creates a plot from a data frame.
- **`aes(x = Cycle, y = mean_bmi, group = 1)`**: maps `Cycle` to the x-axis, `mean_bmi` to the y-axis, and tells the line that all points belong to one group.
- **`geom_line()`** and **`geom_point()`**: draw the line and the points on the cycles.
- **`labs()`**: sets the title, subtitle, axis labels, and caption.
- **Dynamic title**: `paste("Mean BMI for", selected_income)` inserts the current income-group value into the title, so the title updates when the control value changes.
- **Codebook labels**: if a variable is stored as a code such as `1`, the title should not say “Mean BMI for 1”. Recode it to a human-readable label like “Low Income”.
- **Truncated y-axis warning**: if the BMI axis does not start at zero, small changes can look large. The instructor emphasized that a one- or two-point BMI change over years can look dramatic if the axis is zoomed.
- **Fixed y-axis range**: when comparing different income groups, the y-axis range should be fixed so the viewer can compare the size of changes. If the axis rescales with each income group, the figures can all look like similar upward trends even when the magnitudes are very different.
- **Missing cycles**: the classroom data are missing some cycles, including the pandemic-era years. A line plot can make those missing years look like ordinary one-year gaps.
- **Options for missing cycles**:
  - Insert empty rows for missing cycles with `NA` values.
  - Use a dotted or interrupted line to show that the data are missing.
  - Explain the gap in the caption or limitation.
- **Table vs figure**: a table may not hide the missing years as strongly as a line plot, but both should be checked for misleading presentation.

### 8. Working with AI to write captions and interpretations

- **Give the model validated output**: if the table has already been checked, paste the table into the prompt instead of letting the AI regenerate its own code and possibly make a different calculation.
- **State the analytic boundary explicitly**:
  - The dataset is unweighted.
  - The summary is descriptive.
  - Do not claim causation.
  - Do not claim national prevalence.
  - Do not imply correlation unless you are reporting a correlation statistic.
- **Prefer safe wording**:
  - “Mean BMI ranged from 28 to 34 across the listed cycles” is safer than “BMI increased substantially” when the y-axis is truncated and the cycles are uneven.
  - Reporting the minimum and maximum can avoid implying a steady trend.
- **Write your own version first**: draft a short description before asking the AI to improve it. This keeps the final wording under your control and reduces obvious AI-generated padding.
- **Ask the model to verify claims**: tell it to check whether a claimed year is actually the highest mean in the table or plot. Do not assume it is looking at the correct output.
- **AI can overclaim**: an LLM may say something is “higher in later cycles” because the later number is literally larger, even when the change is small, the y-axis is misleading, or the missing years make the trend hard to interpret.

### 9. Shiny demo and UI controls

- **Shiny**: an R package for building interactive web applications. It can write the JavaScript interactivity for you.
- **Sidebar layout**: a Shiny layout with controls on one side and outputs on the other. The demo showed a collapsed sidebar with a dropdown and the main dashboard content.
- **`selectInput()`**: creates a dropdown control in Shiny.
- **`input$selected_income`**: inside a Shiny app, this is how the code refers to the value currently selected in the dropdown.
- **Reactive summary**: the Shiny demo used a function such as `dashboard_summary()` to compute the filtered summary based on the selected income group. The core tidyverse logic is the same as the Quarto version; the wrapper syntax is Shiny-specific.
- **Default selection**: a Shiny dropdown should usually start with a valid value selected. If the selected value were `NA`, the filter could produce no rows and nothing would render.
- **Default value strategy**: the initial dropdown value can be neutral, or it can be set to an interesting or policy-relevant slice of the data.
- **Control choices**:
  - Checkbox group: good when there are about three options and the user may choose more than one.
  - Dropdown: good when there are many options and you do not want to display them all.
  - Selectize dropdown: a searchable dropdown, useful when the list is long, such as U.S. states.
- **Why use preset values**: users may mistype a value, use the wrong capitalization, or omit part of a label. Dropdowns reduce silent mismatches.
- **Shiny is not required for A7**: the course expects students to build the Assignment 7 deliverable from the Quarto starter dashboard, not from the Shiny app.

## Code from class

### Load the cached NHANES equity CSV

Textbook: [Setup](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/dash03-starter-dashboard.html#setup)

```r
library(tidyverse)   # data wrangling and ggplot2
library(knitr)       # kable()

candidate_paths <- c(
  "examples/nhanes-equity/data/nhanes_equity_v6.csv",
  "../../examples/nhanes-equity/data/nhanes_equity_v6.csv"
)

data_path <- candidate_paths[file.exists(candidate_paths)][1] # pick the first existing path
if (is.na(data_path)) {
  stop("Could not find examples/nhanes-equity/data/nhanes_equity_v6.csv")
}

nhanes <- read_csv(data_path, show_col_types = FALSE)
```

This block loads the classroom CSV and avoids printing the column-type banner by using `show_col_types = FALSE`.

### Define and validate the income-group control

Textbook: [Control](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/dash03-starter-dashboard.html#control)

```r
available_income_groups <- sort(unique(na.omit(nhanes$IncomeGroup))) # valid non-missing labels
selected_income <- "Low Income (<1.3)"                              # one editable control value

if (!selected_income %in% available_income_groups) {
  selected_income <- available_income_groups[1] # fallback to first sorted valid label
}

selected_income
```

The class discussed changing `selected_income` to another valid label, such as `"Middle Income"`. Because the labels are sorted alphabetically, the first valid label is the “High Income” label, so an invalid input can silently default to high income instead of producing an error.

### Build the filtered summary table by cycle

Textbook: [Summary](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/dash03-starter-dashboard.html#summary)

```r
dashboard_summary <- nhanes |>
  filter(
    Age >= 20,
    Age <= 80,
    IncomeGroup == selected_income,
    !is.na(BMI),
    !is.na(Cycle)
  ) |>
  group_by(Cycle) |>
  summarise(
    n = n(),
    mean_bmi = round(mean(BMI), 1),
    .groups = "drop"
  )

kable(dashboard_summary)
```

This table keeps adults age 20 to 80, filters to one income group, drops missing `BMI` and `Cycle`, then calculates one row per cycle with `n` and rounded mean BMI. With 11 cycles, the student should expect about 11 rows.

### Plot mean BMI by cycle for the selected income group

Textbook: [Visualization](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/dash03-starter-dashboard.html#visualization)

```r
ggplot(dashboard_summary, aes(x = Cycle, y = mean_bmi, group = 1)) +
  geom_line(linewidth = 0.8, color = "#2f6f73") +
  geom_point(size = 2.4, color = "#2f6f73") +
  labs(
    title = paste("Mean BMI for", selected_income),
    subtitle = "Adults age 20-80 in the prepared NHANES Health Equity classroom dataset",
    x = "NHANES cycle",
    y = "Mean BMI",
    caption = "Descriptive, unweighted classroom summary. Missing BMI, income group, cycle, and out-of-cohort ages are excluded."
  ) +
  theme_minimal(base_size = 12) +
  theme(axis.text.x = element_text(angle = 45, hjust = 1))
```

The title uses `selected_income`, so the figure title updates when the control value changes. The instructor also discussed making the y-axis honest: if it does not start at zero, it should at least have a fixed range when comparing income groups.

### What went wrong live

- **Invalid `selected_income` did not stop the code**: the instructor initially described the validation as something that could error. When an invalid income value was tested, the code instead fell back to the first valid sorted income label. The resolution was to read the line `selected_income <- available_income_groups[1]` and recognize that the starter silently defaults to the first valid value. For a static report, stopping with an error may be safer; for a web UI, a default may be better, but the user still needs to check the rendered title and table to notice that the intended value was not used.

## Questions

- **Q:** A student asked whether missing values that are dropped during filtering need to be documented and tracked.
  **A:** Yes. The student should record where missing values are dropped, ideally in the figure caption, help text, report prose, or a separate note. If presenting, the instructor expected the presenter to be ready to say how many records were missing, either in the main presentation or in a backup/appendix. The instructor also warned that handing someone a filtered CSV or Excel file without saying that missing `BMI` or `Cycle` rows were removed can make the recipient wrongly think the data are complete.

- **Q:** A student asked about group repository access and whether a milestone was missing or graded.
  **A:** The instructor explained that he could not directly control access to a repository that was not his, and that the other group members would need to add the student if they had access. He also checked the milestone status and said Milestone 2 had not been graded yet because it had just been submitted the previous week. If a student sees an unexpected zero, they should let the instructor know because it may be a late or ungraded item.

## Assignments

- [ ] Complete Assignment 7, the dashboard Knowledge Translation prototype: copy `assignments/assignment07-dashboard/dashboard-starter.qmd` to `assignments/assignment07-dashboard/submission/dashboard.qmd`, adapt one audience-facing text element, test the dashboard by re-rendering with a different valid `selected_income` value, and submit the required A7 files in `assignments/assignment07-dashboard/submission/`. Due Monday, 4 PM, the Monday after Week 8 class; no calendar date was stated in the session.

## Textbook

- [Week 8: Dashboard Prototypes for KT](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/): used for the week’s orientation, the required Quarto starter pathway, the draft studio files, and the demo-only Shiny status.
- [What a Dashboard Is, and Three Pathways](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/dash01-overview-and-pathways.html): used to distinguish a static report, a Quarto dashboard-style page, and a Shiny app, and to justify why the Quarto pathway is the required course default.
- [From One Finding to a Prototype: The 1-1-1-1-1 Rule](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/dash02-from-eda-to-prototype.html): used to frame the dashboard around one audience, one question, one control, one visualization, and one limitation.
- [Starter Dashboard](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/dash03-starter-dashboard.html): source of the data-loading, `selected_income` control, summary table, and visualization code discussed in class.
- [Testing, Privacy-Safe Publishing, and the Shiny Demo](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/dash05-testing-privacy-and-shiny-demo.html): used for the testing mindset, privacy-safe publishing rules, and the Shiny demonstration-only framing.
- [In-Class Studio: Dashboard Adaptation](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/dash06-studio-dashboard-adaptation.html): used for the in-class work of producing draft Assignment 7 files from the starter dashboard.
- [Assignment 7 Walkthrough and Reference](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/dash07-assignment-a7-and-reference.html): used to explain the Assignment 7 deliverables, the Monday 4 PM deadline, and the decision rule that the Quarto starter is the supported pathway.
- [Assignment 7: Dashboard KT Prototype](https://ehsanx.github.io/HDSx/assignments/assignment07-dashboard/README.html): used for the official task list and the required submission files.

---

- prompt: prompt-notes.md @ fae1d38
- prompt-hash: 6b9690e1e746
- model: qwen3.8-27b-sglang (requested: qwen3.8-27b-sglang)
- backend: local (SGLang)
- inputs: transcript-plaud.md, materials.md
- generated: 2026-11-03
