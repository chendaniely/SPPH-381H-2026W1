# Dashboard Prototypes and Code Refactoring

Instructor: Daniel Chen

## Summary

This session bridged the gap between static exploratory data analysis (EDA) and interactive Knowledge Translation (KT) products. The instructor introduced the 1-1-1-1-1 rule, a scoping framework that forces students to commit to a single audience, research question, interactive control, visualization, and limitation. This prevents scope creep and ensures the final artifact is actually usable by a non-technical audience.

A major focus was refactoring static Quarto analysis code to prepare it for interactivity. By extracting hard-coded filter values into editable variables (like `selected_income`), students can easily toggle between views and lay the groundwork for actual dashboard dropdowns. The session also heavily emphasized data stewardship: rigorously reporting how missing values and cohort filters drop records, fixing deceptive y-axis scales, and explicitly documenting limitations. Finally, the instructor demonstrated how to guide AI assistants to write accurate, non-causal figure captions by providing them with explicit context and raw table outputs, rather than letting the model hallucinate trends from truncated plots.

## Knowledge Points

### 1. Dashboard Design and Scope Management

- **Dashboard vs. Report**: A report tells a fixed, linear story to a known audience. A dashboard lets a defined audience explore that data using one or two controls (e.g., a dropdown or slider). It is not a data warehouse meant for unrestricted querying.
- **The 1-1-1-1-1 Rule**: A strict scoping framework to prevent beginners from building overly complex, breakable artifacts. You must commit to exactly: **1 audience** (a specific role), **1 question** (phrased how that audience would ask it), **1 control** (one tunable input), **1 visualization** (one chart that updates), and **1 limitation** (what the artifact cannot do).
- **Quarto vs. Shiny**: Quarto `.qmd` files with editable variables are the required, default pathway for this course. Shiny is an R package that runs a live server for real-time interactivity (`selectInput` for dropdowns), but it is strictly demonstration-only for this course due to environment limitations.

### 2. Refactoring Code for Interactivity

- **Refactoring**: The process of restructuring existing code to make it easier to modify, understand, or extend without changing its external behavior. In dashboarding, refactoring means moving hard-coded filter values out of the middle of long analysis pipelines.
- **Control Variables**: Extracting tunable parameters (e.g., `selected_income <- "Low Income (<1.3)"`) to the top of a script. This creates a "single source of truth." Changing this one variable automatically cascades updates to downstream tables, titles, and plots, mimicking how a user-facing dropdown would behave.
- **Defensive Validation Checks**: AI often writes code that checks if a user's input exists before proceeding (e.g., `if (!selected_income %in% available_income_groups)`). This prevents the code from silently failing or producing empty tables when a misspelled string is entered.

### 3. Handling Missing Data and Reporting

- **Dropping Missing Values**: You can exclude missing records early using `filter(!is.na(BMI))` or handle them during calculations using `na.rm = TRUE`. You must document which approach you used.
- **Reporting Exclusions**: When filtering by age or dropping missing values, you inevitably remove data. You must report how many records were excluded. In professional or academic settings, this belongs in a figure caption or an appendix flow diagram (similar to clinical trial CONSORT charts).
- **Missing Time Gaps**: Dropping missing years (e.g., pandemic years) makes line plots deceptive by visually compressing time gaps. A better practice is to insert empty rows with `NA` values so the plot visually acknowledges the missing data span.

### 4. Visualization Best Practices

- **Fixed Y-Axes**: When creating dashboards that toggle between categories, the y-axis must start at zero or be locked to a fixed range. If the axis scale dynamically resizes with each filter, it exaggerates minor changes and misleads the audience about the actual magnitude of change.
- **Dynamic Titles**: Titles should dynamically pull from the control variable (e.g., `labs(title = paste("Mean BMI for", selected_income))`). This ensures the title accurately reflects the currently filtered view without requiring manual find-and-replace editing.

### 5. Prompting AI for Interpretations

- **Providing Explicit Context to LLMs**: Large language models will hallucinate trends if not grounded in the actual data scale or context. To get accurate captions, paste your own draft description, the raw table output, and explicit constraints (e.g., "unweighted," "descriptive only," "y-axis is truncated") into the prompt.
- **Avoiding Causal Overreach**: AI models often default to statistically loaded language. You must explicitly prompt the AI to avoid causal claims and to report only the descriptive statistics and ranges actually present in the output.

## Code from class

### Setting up data paths and loading the dataset

Textbook: [Starter Dashboard](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/dash03-starter-dashboard.html#setup)

```r
library(tidyverse)
library(knitr)

# Try common relative paths to find the cached NHANES classroom dataset
candidate_paths <- c(
  "examples/nhanes-equity/data/nhanes_equity_v6.csv",
  "../../examples/nhanes-equity/data/nhanes_equity_v6.csv"
)

data_path <- candidate_paths[file.exists(candidate_paths)][1]
if (is.na(data_path)) {
  stop("Could not find examples/nhanes-equity/data/nhanes_equity_v6.csv")
}

# Load the data without printing column type messages
nhanes <- read_csv(data_path, show_col_types = FALSE)
```

### Defining the control variable with a fallback check

Textbook: [Starter Dashboard](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/dash03-starter-dashboard.html#control)

```r
# Pull valid, non-missing income groups and sort them alphabetically
available_income_groups <- sort(unique(na.omit(nhanes$IncomeGroup)))

# Set the initial filter value (this is the variable you edit to change the view)
selected_income <- "Low Income (<1.3)"

# Defensive check: if the typed value isn't in the list, default to the first valid option
if (!selected_income %in% available_income_groups) {
  selected_income <- available_income_groups[1]
}
```

### Summarizing and visualizing with dynamic controls

Textbook: [Starter Dashboard](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/dash03-starter-dashboard.html#summary) & [Visualization](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/dash03-starter-dashboard.html#visualization)

```r
# Filter by age and the dynamic income control, drop missing BMI/Cycle, then group by Cycle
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
    .groups = "drop" # Automatically ungroups after summarizing
  )

kable(dashboard_summary)

# Plot pulls the dynamic variable directly into the title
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

### What went wrong live

- **Silent defaulting instead of erroring**: The instructor initially assumed that typing a misspelled income group (e.g., `"low"` instead of `"Low Income (<1.3)"`) would trigger an error and stop the code. However, the validation check used a logical negation (`!selected_income %in% ...`) that flipped the condition. If the input was invalid, the code simply defaulted to the first item in `available_income_groups` (`available_income_groups[1]`). This meant misspelled strings silently returned the wrong data without alerting the user.
- **LLM hallucinating trends on truncated axes**: When prompting the AI to generate a figure caption, the model claimed that "values are broadly stable early on and higher in later cycles." Because the y-axis in the plot was truncated (not starting at zero), the visual exaggeration misled the AI into describing a large trend where only a minor fluctuation (~1 BMI point) existed. The instructor had to intervene to force the AI to acknowledge the actual scale and descriptive nature of the data.

## Questions

- **Q:** When filtering and dropping missing values early in the code, do we need to explicitly document this, and where should it go?
  **A:** Yes, you must track and report exactly where missing values are being dropped. In academic or professional presentations, this belongs in the figure/table caption or in an appendix backup slide deck (similar to a clinical trial flow diagram). If you drop records based on age or missingness, you should be prepared to report exactly how many people were excluded and why.

- **Q:** Is there a specific deadline for the weekly homework?
  **A:** Assignment 7 is due on Monday at 4 PM. It requires adapting the provided Quarto starter dashboard.

## Assignments

- [ ] Assignment 7: Dashboard KT Prototype, due Monday, 4 PM.

## Textbook

- [Week 8: Dashboard Prototypes for KT](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/): Overview of the week's objectives, pathways, and case study.
- [What a Dashboard Is, and Three Pathways](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/dash01-overview-and-pathways.html): Defines dashboards vs. reports, introduces the Quarto vs. Shiny pathways, and establishes the decision rule for final projects.
- [From One Finding to a Prototype: The 1-1-1-1-1 Rule](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/dash02-from-eda-to-prototype.html): Scoping framework to prevent feature creep by committing to one audience, question, control, visualization, and limitation.
- [Starter Dashboard](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/dash03-starter-dashboard.html): The required core `.qmd` artifact that implements the 1-1-1-1-1 rule with editable controls, tables, and plots.
- [Audience-Facing Text: What You Can and Cannot Change for A7](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/dash04-audience-and-ui-text.html): Draws the line between allowed UI/text changes (captions, labels, help text) and prohibited analytic changes (filters, weights, statistics).
- [Testing, Privacy-Safe Publishing, and the Shiny Demo](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/dash05-testing-privacy-and-shiny-demo.html): Six-step testing routine, privacy rules (no row-level data, no causal claims), and the demo-only Shiny app walkthrough.
- [In-Class Studio: Dashboard Adaptation](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/dash06-studio-dashboard-adaptation.html): Structured 60-minute studio session to draft all Assignment 7 deliverables.
- [Assignment 7 Walkthrough and Reference](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/dash07-assignment-a7-and-reference.html): Detailed breakdown of the nine required A7 files, reproducibility checklists, and pathway decision templates.

---

- prompt: prompt-notes.md @ fae1d38
- prompt-hash: 6b9690e1e746
- model: qwen3.6-35b-a3b (requested: qwen3.6-35b-a3b)
- backend: local (llama-swap)
- inputs: transcript-plaud.md, materials.md
- generated: 2026-11-04
