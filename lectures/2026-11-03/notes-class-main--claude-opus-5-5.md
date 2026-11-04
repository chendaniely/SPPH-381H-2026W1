# Refactoring a Quarto Report into a Dashboard Prototype

Instructor: Daniel Chen

## Summary

This session introduced dashboarding, the Week 8 topic. A **dashboard** is an interactive page where the audience changes a control, such as a dropdown, and the table and figure update. Daniel explained up front that students will **not** build a full dashboard this week. GitHub Codespaces has trouble with the network "ports" that a live Shiny app needs. Instead, the class worked on a *precursor* to a dashboard: a Quarto document whose code has been **refactored**, meaning restructured without changing what it does. The value you might want to change (here the income group) is pulled out into one variable near the top. Every later piece of code, including the figure title, reads from that variable. Once code is in this shape, it is easy to hand it to an LLM and ask for a Shiny app, or to swap the variable for a dropdown.

Most of the session walked through the `dashboard-starter.qmd` file, which summarises mean BMI by NHANES cycle for one income group among adults aged 20–80. Along the way Daniel stressed several habits:

- Know roughly what result to expect before you trust AI-written code, for example "about 11 rows, one per cycle".
- Document every missing value you drop.
- Check the figure for misleading design:
  - a y-axis that does not start at zero,
  - a y-axis that shifts when the income group changes,
  - a line that silently bridges the missing COVID-era cycle.

After the break he corrected something he had misread in the starter's validation code. An invalid income group does **not** stop with an error; it silently falls back to the first valid group. This led into when code should fail loudly (a report) versus fall back to a default (a web app).

He then demoed the Shiny version of the same dashboard and showed how much of its code matches the Quarto document. He also showed how to prompt an LLM for figure captions. Write your own description first, paste in tables you have already checked, state that the data are unweighted and descriptive, and then check every claim the AI makes against the table and figure. The broader message about grading: working code is now the minimum. You are assessed on whether you can explain your process, decisions, rationale and limitations, the way you would describe a project in a job interview.

## Knowledge Points

### 1. Course logistics and how work is graded

- **Past grades**: all past homework grades were released at the start of class.
  - An unexpected zero may mean the work was late and not yet graded. Tell the instructor and it will be regraded.
  - Some homework is not graded at all. Check which assignments actually count.
- **Best four of six**: of the six graded assignments, the best four count, so two can be dropped.
- **What is graded now**: producing an artifact is the bare minimum. An artifact here means a document, figure, table, dashboard or slide deck, and it is expected because you have Copilot or an LLM to help. The grade depends on whether you can explain:
  - the process you followed,
  - your decisions and why you made them,
  - what was tricky ("I first did it this way, it was wrong, so I guided it differently"),
  - the limitations.
- **Job-interview framing**: imagine someone asks "tell me about the last project you did." The detail you can give shows how well you understand the work, and that you actually did it.
- **Why grading feels harsher**: code that runs without red error text is now expected. The work is in checking whether the code is *correct*.

### 2. What a dashboard is and how the tools connect

- **Dashboard prototype (this week)**: a Quarto document where you change one value and re-render. It is not a live dashboard. See [dash01 — What a Dashboard Is, and Three Pathways](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/dash01-overview-and-pathways.html).
- **JavaScript**: the language web browsers run. Almost any interactivity on a web page, where something updates when you click something else, is done in JavaScript.
- **Shiny**: a package for R and Python that builds dashboards. It writes the JavaScript for you, so you can stay in R.
- **Observable JS (OJS)**: an option if you want interactivity inside a Quarto document without Shiny.
  - The code chunk engine is `{ojs}` instead of the usual `{r}`.
  - It means the interactive parts are written in JavaScript, not R.
  - If you ask an AI for a "Quarto dashboard that renders to HTML", it will probably suggest pure JavaScript. Quarto can handle this, and it is acceptable for this assignment, but it is optional.
- **Codespaces limitation**: Shiny apps need a running server and port forwarding, which does not work well in Codespaces. Daniel may try to rewrite the Codespace setup later. Running Shiny is **not** required.

### 3. Planning a dashboard: audience, question, one control

See [dash02 — the 1-1-1-1-1 rule](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/dash02-from-eda-to-prototype.html#the-1-1-1-1-1-rule).

- **Audience**: who are you presenting this to? Build it for at least one person, even if that person is you.
- **Question**: what are you actually trying to explore? You should be able to answer "why did you build this?"
- **One piece of interactivity**: start with a single control and add more later.
  - A good way to find it: notice where you keep copy-pasting code to look at different subsets of a variable. That variable is a good candidate for a dropdown, radio button or text input.
- **Output**: usually a `ggplot` figure, but a summary table (from `summarise()`: count, mean, min, max, SD) also works.
  - Today's example uses one control, the income group, which updates both a table and a figure.
- **Limitation**: every presentation has one, and you should be clear about what it is.
  - Example: the dashboard looks at only one variable.
  - In public health, income and age may interact as socioeconomic factors, so a next step could be adding age. There is always a next step, even for a flat report.

### 4. Know what to expect before you trust AI code

- **Sanity-check expectations**: suppose you ask an LLM for mean BMI broken down by income group. You should then expect:
  - to see a `group_by()` in the code,
  - about three rows of output.
- **Get to know the variable first**: count its unique values, or plot it with `geom_bar()`. You might find three groups plus missing values.
- **Don't be passive**: having expectations is how you catch an AI writing incorrect code.
- **Live example**: when asked how many unique values `Cycle` has, the AI (in Copilot's agent mode) did not use R at all.
  - It wrote its own shell command to read the CSV file and find the unique values.
  - Daniel then asked it to do the calculation in R. It used `distinct()` and gave the same answer, **11**.
  - So the summary table should have about 11 rows.
- **Ask the same question another way**: there are many ways to solve a coding problem. If two different methods give the same answer, you can be more confident it is correct.
- **Unfamiliar function?**: if the AI uses a function you have never seen, such as `distinct()`, look up what it does.

### 5. Filtering, missing values, and documenting what you dropped

- **Inclusive ranges**: the starter keeps ages 20 to 80 *including both ends*: `Age >= 20, Age <= 80`.
  - When prompting, ask for "greater than or equal to" explicitly, or check and edit the code the AI writes.
- **Two places to handle `NA`** (missing values): you can drop them in `filter()` with `!is.na(BMI)`, or use `na.rm = TRUE` inside the summary function.
  - Daniel sometimes does both "because I don't trust myself." That is fine, as long as you keep track of it.
- **Warning: dropped rows must be documented.** If you filter out missing values and save the result to a CSV or Excel file, tell the person you give it to. Otherwise they may think the data or table is complete.
- **Report how many are missing**: once you say "I dropped the missing values", someone will ask how many.
  - Have the count ready, for example in the figure caption, a backup slide, or prose.
  - Report it per variable (missing BMI, missing cycle) and how many have both missing.
- **Flow diagrams and inclusion/exclusion criteria**: clinical trials papers usually pair "Table One" (the demographics table) with a flow diagram. It shows how many people started, how many were excluded at each step and why. For example, 105,000 down to 10,000, with an explanation of where the other people went.
  - You can be excluded from a study for being too healthy or too sick.
- **Don't overclaim**: you can only make claims about the people you actually analysed.
  - Here, that means nothing about people under 20 or over 80, or people with missing values.
  - If an LLM writes your caption, check that it doesn't overclaim the group being measured.
- **Captions carry the limitations**: readers often go figure to figure, reading titles and captions first. In many journals, captions don't count toward the word limit, so spell the limitations out there.

### 6. `group_by()` + `summarise()` and dropping groups

- **`group_by(Cycle)` + `summarise()`**: one row per cycle.
  - `n = n()` counts the rows in each group.
  - `mean_bmi` is the average BMI.
- **`.groups = "drop"`**: after `group_by()`, a data frame stays "grouped". If you reuse it, later calculations may silently happen per cycle when you didn't want that, which has caught people out in the past.
  - `.groups = "drop"` (or the older habit of adding `ungroup()`) removes the grouping.
  - LLMs now tend to write this automatically.
- **Why not group by both variables?**: `group_by(Cycle, IncomeGroup)` gives 3 × 11 = 33 rows. That is too much for a page or dashboard. Filtering to one income group at a time is easier to read.

### 7. Refactoring: pull the "knobs" out into variables

See [dash03 — Control](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/dash03-starter-dashboard.html#control).

- **Placeholder variable**: instead of typing `"Low Income (<1.3)"` inside the filter, set `selected_income <- "Low Income (<1.3)"` once and filter with `IncomeGroup == selected_income`.
  - The values you want to tweak then sit in one place, separate from the complicated calculation code.
- **The same idea works for other settings**: for example, a variable `age_lower <- 20`.
  - Changing the lower age bound to 30 changed the first mean BMI from 28.8 to 29.3, because the underlying data were different.
  - Other "what if" questions: only 20-year-olds, or only people over 65 (retired).
  - Note: this was an illustration of refactoring. The textbook counts changing the age filter as an *analytic* change, which is [not allowed for Assignment 7](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/dash04-audience-and-ui-text.html#not-allowed-for-a7-analytic-only-changes).
- **Find-and-replace is a warning sign**: if you would need find-and-replace to switch from "Middle Income" to "Low Income" across your report, that text should be a variable. Change it once and everything else updates.
- **Re-run everything after a change**: save the file and re-run all the code (or re-render). Use whatever checklist you need to make sure every output is up to date.
- **Exact string matching**: the income values are not tidy labels:
  - `"Low Income (<1.3)"`
  - `"Middle Income"`
  - `"High Income (>3.5)"`

  Typing `"low"` with a lowercase L matches nothing and gives an **empty table**.
- **Dynamic titles**: the figure title uses `paste("Mean BMI for", selected_income)` so it always matches the data shown.
  - If a codebook stores income as `1`, `2`, `3`, recode it into text labels first. Otherwise the title would read "Mean BMI for 1".

### 8. Validation code: fail loudly or fall back?

- **Reading the starter's check**:
  - `available_income_groups` is built from `na.omit()` (drop `NA`), then `unique()` (distinct values), then `sort()`.
  - The sort is *alphabetical*, giving High, Low, Middle, not low → middle → high.
- **`%in%` and `!`**: `selected_income %in% available_income_groups` asks "is my value one of the valid ones?" (TRUE/FALSE). The `!` flips the answer, so the `if` block runs only when the value is **not** valid.
- **Correction from class**: Daniel first said this check throws an error. It doesn't.
  - When the value is invalid, it replaces it with `available_income_groups[1]`, which is "High Income (>3.5)" because of the alphabetical sort.
  - Nothing fails; you silently get a different group.
- **Changing the default**: `[3]` would pick "Middle Income", the third item.
- **Warning: silent defaults can mislead.** Your code runs through but shows a different group from the one you typed.
  - You will only catch it if your title is built from the variable and you actually *look* at the output.
  - Example: "I typed low — why does the title say Middle?"
- **Report vs web app**:
  - In a report where someone types the value, Daniel would want the code to **stop with an error**.
  - On a website, crashing on a typo is a terrible user experience, so a default value is better.
- **Generally**: if you are relying on yourself or a user to type an exact string, find a way to offer preset choices instead.
- **AI writes defensive code**: AI-generated code often has `if` checks like this, probably because it learned from R package code, which contains many tests.
  - If you don't understand why the code is there, paste it into Copilot and ask it to explain.

### 9. Spotting misleading figures

The class was asked: "Is there anything deceptive in the table or figure?"

- **Y-axis not starting at zero**: this exaggerates BMI changes.
  - The change is roughly one to two BMI points.
  - Measured from zero, BMI between 20 and 30 looks almost flat over the years.
- **Missing COVID-era cycle**: the points look evenly spaced, as if one step apart. In fact one segment spans about three years with no data.
  - This mainly affects the figure, less so the table.
  - **Fix**: insert empty rows for the missing cycle with `NA` values, so the plot shows a gap or dotted line and the table shows `NA`.
  - You can prompt the AI to do this.
  - Also ask *why* a cycle is absent: did your `NA` filtering drop it, or was it never in the dataset?
- **Y-axis range changes between groups**: switching income group rescales the axis. Every group looks like it trends upward by the same amount, and you lose the magnitude (2 points or 10?).
  - Fix the axis to a common range, for example starting at 20, so groups can be compared.

### 10. UI controls (Shiny inputs)

- **Checkbox group**: works well with about three options, and allows more than one selection. It is like the brand filter on a shopping site.
- **Select dropdown**: suits many options you don't want all shown on the page. It can be single or multiple selection.
  - The current code only handles one income group. Allowing several would need code changes and a multi-select input.
- **Selectize dropdown**: a dropdown with built-in search. It suits long lists, such as 50 US states plus territories, or the phone country-code picker where you could just type "Canada".
- **Why controls matter**: users pick a value rather than type it, so typos and capitalisation mistakes can't break the filter.
- **Shown label vs code value**: in `selectInput()`, what the user sees and the value your code receives can differ. For example, the label "Choice 1A" might send the value `1A` to your code.
- **Planning help**: give the LLM Shiny's documentation website, and use the site's examples to plan how your app looks and feels.

### 11. The Shiny demo app

See [dash05 — Part 3, the Shiny exemplar](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/dash05-testing-privacy-and-shiny-demo.html#part-3-the-shiny-exemplar-demonstration-only). It is a demonstration only; you do not run it for this assignment.

- **Layout**:
  - a **sidebar** layout, with a collapsible left panel holding the dropdown and the figures on the right,
  - **cards** to arrange content,
  - a text line describing the data: adults 20 to 80 in the prepared NHANES dataset.
- **Same code underneath**:
  - The data loading, the unique-income-groups line, the filter/summarise block and the plotting code are essentially the same as in the Quarto document.
  - Differences:
    - `input$selected_income` replaces the `selected_income` variable. The `$` shows it comes from the Shiny input.
    - The summary is called as `dashboard_summary()`, with round brackets.
  - Both the table output and the plot output use that one summary, and the title still comes from the user's selection.
- **Start-up default**: the dropdown has an initial value. With nothing selected, the filter variable would be `NA` and nothing would render.
  - You can choose the default deliberately, for example the group you plan to talk about.
- **Where to put text**: add space for findings, the data source and limitations, such as an "About" tab.
- **Learning strategy**: find the parts of unfamiliar code you already understand, then work outward to the new words.
- **Not every project needs to be a dashboard**: "a report for low income, and that's it" is a valid choice.

### 12. Prompting an LLM for captions and interpretation

- **Give context the model doesn't have**:
  - the audience,
  - age 20–80,
  - NHANES,
  - **unweighted**,
  - descriptive only (no claims about cause or even correlation),
  - known limitations such as the missing COVID-era cycle.

  Daniel sometimes uses speech-to-text dictation (available on a Mac) for long prompts.
- **Paste tables as plain text**: an LLM recognises a plain-text table without special formatting.
- **Paste tables you have already checked**: otherwise an agent may write and run its own code to get the numbers. You may not see that code, and it could produce wrong values (for example, the wrong "highest" cycle).
- **Images as input**: many models accept a pasted figure image, although not all can generate images.
- **Write your own version first**, then ask the AI to improve it.
  - Daniel's draft: "This is a descriptive, unweighted classroom summary. Missing BMI, income group, cycle, and out-of-cohort ages are excluded."
  - Your own writing also gives the model a sample of your voice.
- **Unedited AI output is obvious**: experienced readers in professional, open-source and open-science settings often won't read it.
  - Daniel keeps an "AI dump" section and a short human-written summary in his own work, and reads only the human part.
- **Evaluating three AI captions**:
  - "Broadly stable early, higher in later cycles" is technically true, but risks overclaiming a trend: it is about a one-point change on a truncated axis.
  - "Mean BMI ranged from 28 to 34 across cycles" is better: it states a range without implying a trend.
  - "2021–2023 had the highest mean" is true, but draws the eye to one cycle. Use it only if you have a reason to.
  - Small wording changes focus the reader's eye differently.
- **Tell the AI to verify**: for example, "Don't just tell me which cycle is highest — confirm it against the table and the plot."
  - At a July talk, researchers flipped the relationships in a very common car dataset (horsepower vs miles per gallon). The models still reported the usual negative relationship from their training data rather than what the plot showed.
- **A checklist to put in your prompt**:
  - Explicitly say the data are **unweighted**.
  - No causal or correlation claims, and no "significant".
  - Don't claim anything about the US population (and certainly not the Canadian population). This is a preprocessed classroom version of NHANES.
  - Keep wording simple, but don't oversimplify statistical interpretation.
- **Warning: survey weights.** National longitudinal surveys like NHANES come with survey weights. If a summary is unweighted, it must say so. Readers who assume it is weighted will misinterpret it, and an unweighted summary cannot describe the population.
- **Statistical wording**: stats courses insist on precise sentences because small wording changes alter what a model claims. If you say "correlated", report the correlation number.

## Code from class

### Loading the data

Textbook: [Setup](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/dash03-starter-dashboard.html#setup)

```r
library(tidyverse)
library(knitr)                       # for kable() tables

candidate_paths <- c(
  "examples/nhanes-equity/data/nhanes_equity_v6.csv",
  "../../examples/nhanes-equity/data/nhanes_equity_v6.csv"
)

data_path <- candidate_paths[file.exists(candidate_paths)][1]   # first path that exists
if (is.na(data_path)) {
  stop("Could not find examples/nhanes-equity/data/nhanes_equity_v6.csv")
}

nhanes <- read_csv(data_path, show_col_types = FALSE)            # ~105,000 rows
```

### Setting the control value

Textbook: [Control](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/dash03-starter-dashboard.html#control)

```r
available_income_groups <- sort(unique(na.omit(nhanes$IncomeGroup)))  # valid values, alphabetical
selected_income <- "Low Income (<1.3)"                                  # the one "knob" to change

if (!selected_income %in% available_income_groups) {   # if NOT a valid value...
  selected_income <- available_income_groups[1]        # ...silently fall back to the first one
}

selected_income
```

Daniel ran the first line piece by piece to show what each step does:

1. `nhanes$IncomeGroup` gives all ~105,000 values, including `NA`.
2. `na.omit()` gives fewer values, with no `NA`.
3. `unique()` gives the possible values.
4. `sort()` sorts them alphabetically, not low → middle → high.

He noted the simplest version of the refactor is just the `selected_income <- ...` line on its own.

He then switched the value to `"Middle Income"` and re-ran the table and figure. The plot changed and the title updated automatically.

He also showed a second knob, `age_lower <- 20`, used for the lower age bound in the filter. Changing it to `30` moved the first cycle's mean BMI from 28.8 to 29.3.

### Building the summary table

Textbook: [Summary](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/dash03-starter-dashboard.html#summary)

```r
dashboard_summary <- nhanes |>
  filter(
    Age >= 20,                       # inclusive at both ends
    Age <= 80,
    IncomeGroup == selected_income,  # placeholder instead of hard-coded text
    !is.na(BMI),                     # dropped missing values: document these!
    !is.na(Cycle)
  ) |>
  group_by(Cycle) |>
  summarise(
    n = n(),
    mean_bmi = round(mean(BMI), 1),
    .groups = "drop"                 # remove grouping so later code isn't accidentally grouped
  )

kable(dashboard_summary)
```

To check the row count, Daniel printed `dashboard_summary` itself rather than the formatted `kable()` table. It had 11 rows (one per cycle), as expected, with three columns: `Cycle`, `n` and `mean_bmi`.

### Plotting mean BMI by cycle

Textbook: [Visualization](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/dash03-starter-dashboard.html#visualization)

```r
ggplot(dashboard_summary, aes(x = Cycle, y = mean_bmi, group = 1)) +
  geom_line(linewidth = 0.8, color = "#2f6f73") +
  geom_point(size = 2.4, color = "#2f6f73") +
  labs(
    title = paste("Mean BMI for", selected_income),   # title follows the control value
    subtitle = "Adults age 20-80 in the prepared NHANES Health Equity classroom dataset",
    x = "NHANES cycle",
    y = "Mean BMI",
    caption = "Descriptive, unweighted classroom summary. Missing BMI, income group, cycle, and out-of-cohort ages are excluded."
  ) +
  theme_minimal(base_size = 12) +
  theme(axis.text.x = element_text(angle = 45, hjust = 1))
```

This is the figure the class critiqued:

- the y-axis does not start at zero,
- the axis range shifts between income groups,
- the line hides the gap where the COVID-era cycle is missing.

### Testing the fallback

```r
# after typing an invalid income group, the if-block picks:
available_income_groups[1]   # "High Income (>3.5)" (first alphabetically)
available_income_groups[3]   # "Middle Income" if you change the index to 3
```

### What went wrong live

- **The validation code was misread**: in the first half, Daniel said the starter's `if` check would stop with an error on an invalid income group. After the break he corrected this for the recording.
  - With an invalid value, the code silently sets `selected_income` to `available_income_groups[1]`, which is "High Income (>3.5)".
  - The whole report then renders without complaint.
  - The lesson: read the `!`, the `%in%` and the square brackets carefully. Check that the rendered title matches what you intended.
- **The AI skipped R**: asked how many unique cycles there are, the AI read the CSV with its own shell command instead of R.
  - Fixed by asking it to redo the calculation in R. `distinct()` confirmed 11.

## Questions

- **Q:** A student asked, about missing values: when we drop or filter them, should we document and keep track of where they were dropped?
  **A:** Yes.
  - In an academic presentation, put it in the figure caption, a comment or prose. You don't always have to show the full missingness table.
  - Keep a backup or appendix slide deck with the details, because "how many were missing?" will come up. Here, that means counts of missing BMI, missing cycle, and both.
  - Clinical papers do this with a flow diagram that shows how many people were excluded at each step and why.
- **Q:** A student said they hadn't been added to their project group's GitHub repository after sending their username.
  **A:** The instructor can't add members because it isn't his repository. Group members who already have access can add you.
- **Q:** The same student asked why Milestone 2 showed as missing.
  **A:** It had not been graded yet because it was only submitted last week.

## Assignments

- [ ] **Assignment 7: Dashboard KT Prototype**: due the Monday after the Week 8 class, 4 PM ([textbook](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/dash07-assignment-a7-and-reference.html#deadline-and-the-decision-rule)).
  - Copy `assignments/assignment07-dashboard/dashboard-starter.qmd` to `assignments/assignment07-dashboard/submission/dashboard.qmd`.
  - Work through the starter's refactored control.
  - Write your example audience, research question and result.
  - The textbook lists nine required files in the `submission/` folder:
    - `dashboard.qmd`
    - `dashboard-adaptation-note.md`
    - `before-after-text.md`
    - `testing-log.md`
    - `limitation-note.md`
    - `privacy-check.md`
    - `dashboard-preview.png`
    - `reproducibility-note.md`
    - `ai-use-note.md`
  - Submit the repository link on Canvas.
  - A full Shiny dashboard is **not** required.
  - The last part of class was set aside to work on this assignment and fix setup problems.
- [ ] **Late or unexpected zeros**: if you have a zero you don't expect, for example on a late submission, tell the instructor so it can be regraded.

## Textbook

- [dash02: The 1-1-1-1-1 rule](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/dash02-from-eda-to-prototype.html#the-1-1-1-1-1-rule): starting a dashboard from one audience, one question and one control.
- [dash03: Starter Dashboard](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/dash03-starter-dashboard.html): the file the class walked through.
  - [Setup](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/dash03-starter-dashboard.html#setup): loading the data.
  - [Control](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/dash03-starter-dashboard.html#control): `selected_income`, its validation, and the misread fallback.
  - [Summary](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/dash03-starter-dashboard.html#summary): filtering, `group_by()` / `summarise()`, `.groups = "drop"`.
  - [Visualization](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/dash03-starter-dashboard.html#visualization): the line plot critiqued for misleading design.
- [dash04: Not allowed for A7 (analytic-only changes)](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/dash04-audience-and-ui-text.html#not-allowed-for-a7-analytic-only-changes): why the age-filter demo is an illustration, not an A7 change.
- [dash05: Part 3, the Shiny exemplar](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/dash05-testing-privacy-and-shiny-demo.html#part-3-the-shiny-exemplar-demonstration-only): the Shiny version of the dashboard, demoed in class (demonstration only).
- [dash07: Deadline and the decision rule](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/dash07-assignment-a7-and-reference.html#deadline-and-the-decision-rule): A7 due date and required pathway.
- [Assignment 7: What To Submit](https://ehsanx.github.io/HDSx/assignments/assignment07-dashboard/README.html#what-to-submit): the nine required files.

---

- prompt: prompt-notes.md @ fae1d38
- prompt-hash: 6b9690e1e746
- model: claude-opus-5-5 (requested: opus)
- backend: claude
- inputs: transcript-plaud.md, materials.md
- generated: 2026-11-03
