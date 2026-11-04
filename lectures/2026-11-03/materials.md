# Course textbook: Week 8, Dashboard Prototypes for KT

Every chapter of Week 8 of the course textbook, *Health Data Science: AI and Knowledge Translation* (HDSx), in book order, followed by the Assignment 7 instructions it links to. Each heading links to that section of the published book: <https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/>.

Taken from the book's source, github.com/ehsanx/HDSx at commit 4056e84. Comments and video embeds are left out.

## [Week 8: Dashboard Prototypes for KT](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/)

### [Overview](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/#overview)

This is the first app-forward week. You will move from audited EDA outputs (Week 7) to a small dashboard-style Knowledge Translation product that helps a defined audience explore one descriptive question.

The **required core** pathway is the [Quarto starter dashboard](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/dash03-starter-dashboard.html): it renders reliably in every Codespace, makes the analysis visible, and is the file you will adapt for Assignment 7. The Shiny exemplar discussed on [dash05](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/dash05-testing-privacy-and-shiny-demo.html) is a **demonstration only** — your instructor will run it in class; you are not required to install Shiny, run the app, or produce A7 deliverables from it.

> **Required / Draft / Optional This Week**
>
> - **Required (graded):** the nine [Assignment 7](https://ehsanx.github.io/HDSx/assignments/assignment07-dashboard/README.html) files, explained one by one in [dash07](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/dash07-assignment-a7-and-reference.html).
> - **Draft (studio work that feeds A7, not graded on its own):** the render note, audience sentence, before/after text, testing log, and limitation statement from [dash06](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/dash06-studio-dashboard-adaptation.html).
> - **Demo-only (not graded, do not build on it):** the Shiny exemplar on [dash05](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/dash05-testing-privacy-and-shiny-demo.html) — watch it; do not submit A7 work from it.
>
> Tags like `[required]` and `[demo-only]` are defined in [How To Read Submission Lists](https://ehsanx.github.io/HDSx/assignments/#how-to-read-submission-lists).

### [Objectives](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/#objectives)

By the end of the week you can:

- explain the difference between a static report, a Quarto dashboard-style product, and a Shiny app;
- render the Quarto starter dashboard locally and adapt one audience-facing element;
- apply the 1-1-1-1-1 rule to translate one Week 7 finding into a dashboard prototype;
- distinguish text/UI changes (allowed for A7) from analytic changes (not allowed for A7);
- test a dashboard locally and record what was checked;
- apply privacy-safe publishing guidance before sharing any health-data product.

### [Connection](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/#connection)

Week 7 established an auditable descriptive foundation. Week 8 asks how a non-technical audience will encounter that evidence in a dashboard. Week 9 turns one dashboard finding into a concise scientific communication product.

### [Dashboard Case Study: NHANES Equity](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/#dashboard-case-study-nhanes-equity)

The **NHANES Health Equity Dashboard** is now the foreground case study. Use it as a small knowledge-translation product built on the cached NHANES equity dataset.

- App code: `examples/nhanes-equity/app/app.R`
- Cached data: `examples/nhanes-equity/data/nhanes_equity_v6.rds` and `examples/nhanes-equity/data/nhanes_equity_v6.csv`
- Optional rebuild script: `examples/nhanes-equity/scripts/build_nhanes_equity.R`

Run the dashboard from the repository root:

```r
shiny::runApp("examples/nhanes-equity/app")
```

The app is offline-first: it loads the local RDS cache when available. Rebuilding from CDC uses `nhanesA`, requires internet access, and is optional unless assigned.

Companion materials:

- Week 10 report template: `weeks/week10-reporting-publishing/report-template.qmd`
- Week 11 static dashboard demo: `weeks/week11-portfolio-surgery/static-dashboard-ojs.qmd`

### [Reading order](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/#reading-order)

1. [dash01 — What a Dashboard Is, and Three Pathways](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/dash01-overview-and-pathways.html)
2. [dash02 — From One Finding to a Prototype: The 1-1-1-1-1 Rule](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/dash02-from-eda-to-prototype.html)
3. [dash03 — Starter Dashboard (required core artifact)](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/dash03-starter-dashboard.html)
4. [dash04 — Audience-Facing Text: What You Can and Cannot Change for A7](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/dash04-audience-and-ui-text.html)
5. [dash05 — Testing, Privacy-Safe Publishing, and the Shiny Demo](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/dash05-testing-privacy-and-shiny-demo.html)
6. [dash06 — In-Class Studio: Dashboard Adaptation](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/dash06-studio-dashboard-adaptation.html)
7. [dash07 — Assignment 7 Walkthrough and Reference](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/dash07-assignment-a7-and-reference.html)

### [Class plan](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/#class-plan)

1. Render the [Quarto starter dashboard](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/dash03-starter-dashboard.html) from the repository root.
2. Choose a stakeholder audience and write one question that audience could answer from the dashboard.
3. Identify one control, title, caption, help text, or interpretation note to revise.
4. Improve that audience-facing text without changing analytic logic.
5. Re-render the dashboard with a different `selected_income` value and record the test result.
6. Watch the optional Shiny exemplar demonstration ([dash05](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/dash05-testing-privacy-and-shiny-demo.html)) — for awareness only, not for A7.

### [Student output](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/#student-output)

By the end of class each student has a local render note, an audience sentence, a before/after text change, a testing log entry, and a limitation statement — the studio drafts of every Assignment 7 file.

### [Links](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/#links)

- Assignment: [Assignment 7 — Dashboard KT Prototype](https://ehsanx.github.io/HDSx/assignments/assignment07-dashboard/README.html)

### [Definition of done](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/#definition-of-done)

- The Quarto starter dashboard renders locally from the cached NHANES data.
- The audience-facing change improves clarity without changing the analysis.
- The testing log records how the dashboard was checked in Codespaces.
- The privacy-safe publishing note avoids row-level data sharing, small-cell claims, and causal overreach.
- No A7 submission uses the Shiny app as its primary deliverable.

### [What students leave with](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/#what-students-leave-with)

A tested dashboard adaptation note and a decision rule for the term project: use the simplest pathway that serves the audience, with the Quarto pathway as the supported default and any other pathway requiring instructor approval.

## [What a Dashboard Is, and Three Pathways](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/dash01-overview-and-pathways.html)

### [Goal](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/dash01-overview-and-pathways.html#goal)

Last week you produced an audited Table 1. This week turns one descriptive finding from that table into a small **audience-facing artifact** — a dashboard-style KT product. Before you build, get clear on what a dashboard is, what it is not, and which pathway you will use in this course.

### [A dashboard is not a report](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/dash01-overview-and-pathways.html#a-dashboard-is-not-a-report)

A short way to remember the difference:

- A **report** tells a fixed story to a known audience. It loads, renders, and stays the same.
- A **dashboard** lets a defined audience answer one question with one or two controls. The audience moves through the artifact and pulls out the slice that matters to them.
- A **data warehouse** is neither. It stores everything for someone else to query.

You are building the middle one. The audience is real (an analyst, a project team, a briefing group). The control is small (one dropdown, one filter, or one editable value). The interpretation and the limitation stay attached to whatever the audience sees.

A dashboard is **not** a free pass to be sloppy. It can mislead just as easily as a single figure can. Everything you learned in Weeks 6 and 7 about scale, captioning, missingness, and stewardship still applies.

### [Three pathways, three roles in this course](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/dash01-overview-and-pathways.html#three-pathways-three-roles-in-this-course)

| Pathway | What it is | When it makes sense | Role in this course |
|---|---|---|---|
| **Quarto dashboard-style page** | A rerunnable `.qmd` with one or two editable values, a visualization, a table, an interpretation, and a limitation | Default; works in every Codespace; no server | **Required core** for A7 |
| **Shiny app exemplar** | A live R server with reactive UI controls | When real-time interactivity matters and you can host or run a server | **Demonstration only** — your instructor will run this in class |
| **Static HTML/JS dashboard** | AI-generated self-contained files | When a public-facing portfolio piece must run without a server | **Optional demo** in Week 11 |

The **required** A7 deliverable is built on the Quarto pathway. Shiny and static HTML/JS are shown so you know they exist; they are not required of any student.

### [Decision rule for your term project](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/dash01-overview-and-pathways.html#decision-rule-for-your-term-project)

When you choose a dashboard pathway for your team's final portfolio, use the simplest pathway that serves your audience:

- If a `.qmd` page with one editable value answers the audience question, that is the right choice.
- If real-time interactivity is essential and your team can run/host a server, the Shiny pathway is open — **with instructor approval**, since it is not a default course pathway.
- If a static, public-facing artifact is required, the Week 11 static HTML/JS demo path is the option to explore.

There is no rubric bonus for using a more complex pathway. The grading rubric measures audience fit, audit quality, and reproducibility — not technical flash.

### [What "dashboard-style" means for Quarto](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/dash01-overview-and-pathways.html#what-dashboard-style-means-for-quarto)

You will see this phrase throughout Week 8. It means a Quarto page that:

- loads the cached classroom dataset with a relative path,
- declares one **control value** as an editable R variable near the top of the file,
- shows one **table** and one **visualization** that update when the control changes,
- ends with one **interpretation** sentence and one **limitation** sentence.

That is what the [starter dashboard](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/dash03-starter-dashboard.html) does, and that is what your A7 adaptation will continue.

### [What "demonstration only" means for Shiny](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/dash01-overview-and-pathways.html#what-demonstration-only-means-for-shiny)

You will see the Shiny exemplar run live in class. You will be invited to open the URL the instructor shares and click around. You will **not** be required to:

- install or load Shiny in your own Codespace,
- run `shiny::runApp(...)` yourself,
- modify the Shiny app code,
- produce any A7 deliverable from the Shiny app.

If you find Shiny interesting and want to explore it for your term project, talk with your instructor before committing — Shiny is not a default approved A7 pathway and not a default approved final-portfolio pathway.

### [Where this goes next](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/dash01-overview-and-pathways.html#where-this-goes-next)

[dash02](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/dash02-from-eda-to-prototype.html) shows the "1-1-1-1-1 rule" that lets you translate one Week 7 finding into a dashboard sketch.

## [From One Finding to a Prototype: The 1-1-1-1-1 Rule](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/dash02-from-eda-to-prototype.html)

### [Where this fits](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/dash02-from-eda-to-prototype.html#where-this-fits)

You know what a dashboard is and which pathway is required ([dash01](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/dash01-overview-and-pathways.html)). This page is the translation step: how do you take one Week 7 finding and turn it into a small dashboard prototype? The answer is a rule with five ones.

### [The 1-1-1-1-1 rule](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/dash02-from-eda-to-prototype.html#the-1-1-1-1-1-rule)

For your first dashboard prototype, commit to exactly:

- **1 audience** — name a real person or role (e.g., "a public-health analyst preparing a briefing").
- **1 question** — phrased the way the audience would ask it.
- **1 control** — one thing the audience can change (one dropdown, one filter, one editable value).
- **1 visualization** — one chart that updates when the control changes.
- **1 limitation** — one sentence about what the artifact does *not* support.

Beginners try to build a dashboard with three controls, four charts, and a tab system. That dashboard is harder to make, harder to test, and easier to break. The 1-1-1-1-1 rule keeps you honest.

### [A worked example using your Week 7 Table 1](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/dash02-from-eda-to-prototype.html#a-worked-example-using-your-week-7-table-1)

Recall the Table 1 from [eda03](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda03-worked-example.html): mean BMI by income group across NHANES cycles. Here is the 1-1-1-1-1 translation:

| Field | Filled in |
|---|---|
| Audience | A public-health analyst preparing a short briefing on descriptive BMI patterns |
| Question | "Among adults age 20-80, how does mean BMI vary across NHANES cycles for one income group?" |
| Control | A single `selected_income` value the analyst can change |
| Visualization | A line plot of mean BMI by cycle for the selected income group |
| Limitation | The summary is descriptive and unweighted; it does not support causal or population claims |

That is exactly what the [starter dashboard](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/dash03-starter-dashboard.html) implements.

### [How to choose each field for your own project](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/dash02-from-eda-to-prototype.html#how-to-choose-each-field-for-your-own-project)

#### [Audience](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/dash02-from-eda-to-prototype.html#audience)

Be specific. "The public" is too broad. "A first-year MPH student doing a course assignment" is specific. "A regional health officer planning a fall briefing" is specific. The more specific the audience, the easier every later choice becomes.

#### [Question](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/dash02-from-eda-to-prototype.html#question)

Phrase it the way your audience would phrase it. Not "an exploration of the multivariate structure of NHANES BMI distributions" but "How does average BMI compare across income groups in this dataset?". Plain language sharpens the rest of the design.

#### [Control](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/dash02-from-eda-to-prototype.html#control)

One control. If you find yourself wanting two, pick the one your audience would change first. The second can wait for a later version.

Reasonable Quarto controls for this course:

- An editable R variable near the top of the `.qmd` (the starter pattern — change the value, re-render).
- A Quarto parameter declared in the YAML header (`params:` block), updated at render time.
- A `selectInput`-style control inside a Shiny app — but only if you have approval for the Shiny pathway.

#### [Visualization](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/dash02-from-eda-to-prototype.html#visualization)

One figure. Apply everything from Week 6: honest scale, descriptive title, weighted/unweighted disclosure, missing-value note, caption template. The dashboard does not relax those standards — if anything, it raises them, because an audience-facing artifact reaches more readers.

#### [Limitation](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/dash02-from-eda-to-prototype.html#limitation)

One sentence. Use the templates from [eda05](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda05-ai-audit-categories.html) on what descriptive comparison cannot establish. Place the sentence where the audience will actually see it — at the bottom of the figure caption, or under the table, or beside the control.

### [What to write down before you build](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/dash02-from-eda-to-prototype.html#what-to-write-down-before-you-build)

Before you touch any code, write three lines in a note:

1. My audience is: ______
2. My audience would ask: ______
3. The control I will offer is: ______

If you cannot finish those three lines, the dashboard is not ready to build yet. Go back to Week 7 and pick a finding you can actually frame.

### [A note on scope creep](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/dash02-from-eda-to-prototype.html#a-note-on-scope-creep)

Once you build your first prototype, you will be tempted to add a second control, a second figure, an "advanced settings" panel, or interactive tooltips. Resist. Every addition multiplies the surface area for misleading the audience. The A7 rubric does not reward extra controls; it rewards a clearly framed audience-facing artifact.

### [Where this goes next](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/dash02-from-eda-to-prototype.html#where-this-goes-next)

[dash03](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/dash03-starter-dashboard.html) is the working Quarto starter dashboard that implements the 1-1-1-1-1 worked example. You will adapt this file for A7.

## [Starter Dashboard](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/dash03-starter-dashboard.html)

### [Where this fits](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/dash03-starter-dashboard.html#where-this-fits)

You named the three pathways on [dash01](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/dash01-overview-and-pathways.html) and applied the 1-1-1-1-1 rule on [dash02](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/dash02-from-eda-to-prototype.html). This page is the **required core artifact** for Week 8: the Quarto-rendered dashboard-style page you will adapt for Assignment 7. The Shiny exemplar discussed on [dash05](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/dash05-testing-privacy-and-shiny-demo.html) is a demonstration only — your A7 deliverable is built from the file on this page, not from the Shiny app.

### [Goal](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/dash03-starter-dashboard.html#goal)

This starter shows how to turn the Week 7 descriptive summary into a dashboard-style KT product. It uses one editable control value, one visualization, one table, one interpretation, and one caution — the 1-1-1-1-1 rule made concrete.

### [Audience Question](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/dash03-starter-dashboard.html#audience-question)

Audience: a public-health analyst preparing a short briefing on descriptive BMI patterns in the classroom NHANES equity dataset.

Question: among adults age 20-80, how does mean BMI vary across NHANES cycles for one selected income group?

### [Setup](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/dash03-starter-dashboard.html#setup)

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

### [Control](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/dash03-starter-dashboard.html#control)

In a Shiny app, this would become a dropdown. In this static starter, change the value of `selected_income` and render again.

```r
available_income_groups <- sort(unique(na.omit(nhanes$IncomeGroup)))
selected_income <- "Low Income (<1.3)"

if (!selected_income %in% available_income_groups) {
  selected_income <- available_income_groups[1]
}

selected_income
```

For example, change the line to `selected_income <- "Middle Income"` — the other valid value in the classroom dataset is `"High Income (>3.5)"`. Copy the value exactly, including the quotes and any parentheses.

### [Summary](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/dash03-starter-dashboard.html#summary)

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

### [Visualization](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/dash03-starter-dashboard.html#visualization)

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

### [Interpretation](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/dash03-starter-dashboard.html#interpretation)

For the selected income group, the table and figure describe the mean BMI pattern across available NHANES cycles in the prepared classroom dataset. The dashboard should help the audience ask better questions about pattern, timing, and context rather than treat the line as a causal explanation.

### [Limitation](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/dash03-starter-dashboard.html#limitation)

This starter is unweighted and descriptive. It does not account for NHANES survey design, does not estimate national prevalence, and should not be used to make causal claims about income and BMI.

### [Testing](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/dash03-starter-dashboard.html#testing)

Before submitting a dashboard-style product:

1. Render this page from the repository root.
2. Change `selected_income` to another value from `available_income_groups`.
3. Render again and check that the table, title, and plot all update.
4. Verify that the caption still names the dataset, exclusions, and limitation.
5. Record any warning or error in your testing log.

> **How to render: the course default**
>
> 1. Save the `.qmd` file you want to render, then open the **Command Palette** (**View → Command Palette**, or press **Ctrl+Shift+P** on Windows/Linux / **Cmd+Shift+P** on Mac) and run **Quarto: Render Document**. When a menu asks which format, choose **Render HTML** (or **Render PDF (Typst)** for a PDF).
> 2. **Always-works fallback (terminal):** type the render command with the file's path as shown in the Explorer, for example:
>
>    ```bash
>    quarto render practice_report.qmd
>    ```
>
>    Always name the file — a bare `quarto render` rebuilds the *whole* project and takes much longer.
> 3. The **Preview** button at the top-right of the editor renders too, in the format the file asks for, without the menu.
>
> **Where did the output go?** Watch the render log for the `Output created:` line — it names the exact file created. By default the file appears next to your `.qmd`; in projects that set an output directory (like this book's `docs/` folder), it appears there instead.
>
> **To look at it,** click the file in the Explorer: an `.html` or `.pdf` opens in a tab inside VS Code. After you render again, close that tab and click the file again. To open it in your own browser instead (for example, slides to present full screen, or a page to print), right-click it and choose **Download**.

HTML is the expected output for this dashboard — you do not need a PDF. If the render log warns about a missing TeX installation or a PDF problem, you can ignore it as long as the `.html` file was created.
[dash05](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/dash05-testing-privacy-and-shiny-demo.html) walks through the full six-step test routine for this same page.

### [Privacy-Safe Publishing](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/dash03-starter-dashboard.html#privacy-safe-publishing)

- Use aggregate summaries, not row-level records.
- Avoid small-cell interpretations when `n` is low.
- State that outputs are descriptive and unweighted.
- Keep cached classroom data separate from any raw NHANES retrieval workflow.
- Do not upload row-level data to external AI tools.

### [Where this goes next](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/dash03-starter-dashboard.html#where-this-goes-next)

[dash04](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/dash04-audience-and-ui-text.html) shows what counts as an audience-facing text change (allowed) versus an analytic change (not allowed for A7). [dash05](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/dash05-testing-privacy-and-shiny-demo.html) walks through how to test this page in Codespaces and shows the optional Shiny exemplar that your instructor will demo in class.

## [Audience-Facing Text: What You Can and Cannot Change for A7](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/dash04-audience-and-ui-text.html)

### [Where this fits](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/dash04-audience-and-ui-text.html#where-this-fits)

[dash03](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/dash03-starter-dashboard.html) is the file you will adapt for Assignment 7. This page draws the line between **audience-facing text changes** (allowed for A7) and **analytic changes** (not allowed for A7). Knowing where that line is keeps the assignment focused and keeps your audit trail clean.

### [The rule, in one sentence](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/dash04-audience-and-ui-text.html#the-rule-in-one-sentence)

For Assignment 7, you may change anything the audience reads. You may not change anything the analysis computes.

### [Allowed changes (text-only)](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/dash04-audience-and-ui-text.html#allowed-changes-text-only)

These are the kinds of changes the A7 rubric rewards. They sharpen the audience experience without touching the analysis.

- **Rename a label.** "Cycle" becomes "Survey wave (NHANES cycle)" so a non-expert audience knows what to read.
- **Expand a caption.** A two-word caption becomes a one-sentence caption that names the statistic, source, exclusions, and limitation.
- **Add a help text line.** Beside the control, a sentence that says "This dashboard summarizes adults age 20-80 from the prepared classroom dataset."
- **Add a limitation sentence.** Beside the figure, one sentence on what the artifact does not support.
- **Improve a README sentence.** A README that says "Dashboard for NHANES" becomes "Descriptive dashboard of unweighted mean BMI by income group across NHANES cycles, for classroom use."
- **Adjust a title for the audience.** A neutral title becomes one that names the audience-facing question.

### [Not allowed for A7 (analytic-only changes)](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/dash04-audience-and-ui-text.html#not-allowed-for-a7-analytic-only-changes)

These changes touch the analysis. They are not part of A7. If you find a real analytic issue while testing, raise it with your instructor — do not silently change it.

- **Changing the cohort filter.** Switching from `Age >= 20` to `Age >= 18` is an analytic decision.
- **Adding or removing a survey weight.** Switching from unweighted to weighted is an analytic decision.
- **Adding a regression line.** Smoothing across cycles is an analytic decision (and usually inappropriate — see [viz04](https://ehsanx.github.io/HDSx/weeks/week06-visualization/viz04-misleading-design.html)).
- **Replacing `mean()` with `median()`.** Changing the central tendency statistic is an analytic decision.
- **Changing the grouping variable.** Switching from `IncomeGroup` to `Education` is an analytic decision.

If you are unsure whether a change is text or analytic, ask: "would a reader looking at the rendered HTML notice this change if I didn't tell them?" If yes, it is probably text. If the *numbers* change, it is analytic.

### [Before / after examples](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/dash04-audience-and-ui-text.html#before-after-examples)

#### [Before / after: a label](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/dash04-audience-and-ui-text.html#before-after-a-label)

**Before:** `selectInput("strat_var1", "Primary Grouping (Rows):", ...)`

**After:** `selectInput("strat_var1", "Compare across (rows of the chart):", ...)`

The label is friendlier to a non-technical audience. The variable, choices, and computation are unchanged.

#### [Before / after: a caption](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/dash04-audience-and-ui-text.html#before-after-a-caption)

**Before:** `caption = "BMI by income"`

**After:** `caption = "Mean BMI by income group across five NHANES cycles. Adults age 20-80 in the prepared classroom dataset. Unweighted descriptive summary; records with missing BMI, income, or cycle are excluded."`

The caption now names the statistic, source, cohort, exclusions, and disclosure. The figure itself is unchanged.

#### [Before / after: a help text line](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/dash04-audience-and-ui-text.html#before-after-a-help-text-line)

**Before:** (no help text near the control)

**After:** Right under the control: `> This dashboard uses adults age 20-80. To see a different income group, change the value and re-render.`

The audience now understands what the artifact covers and how to use it.

#### [Before / after: a README sentence](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/dash04-audience-and-ui-text.html#before-after-a-readme-sentence)

**Before:** `# Dashboard`

**After:** `# NHANES Health Equity Classroom Dashboard

Descriptive, unweighted mean BMI by income group across NHANES cycles. For classroom learning; not for population inference.`

The README now names the audience and the boundary.

### [What to record in your A7 `before-after-text.md`](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/dash04-audience-and-ui-text.html#what-to-record-in-your-a7-before-after-text.md)

A7 asks you to submit one before-after text change.

Create `before-after-text.md` in the A7 submission folder. In the Explorer panel of your Codespace, expand `assignments/assignment07-dashboard/`, right-click the `submission` folder, choose **New File**, and name it `before-after-text.md`. Plain Markdown is fine — a short heading for each part below is enough.

For that file, paste:

- the **original text** verbatim,
- the **revised text** verbatim,
- one sentence on **why** the change helps the audience,
- one sentence confirming **no analytic logic was changed**.

That last sentence is what keeps the audit trail clean.

### [Where this goes next](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/dash04-audience-and-ui-text.html#where-this-goes-next)

[dash05](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/dash05-testing-privacy-and-shiny-demo.html) covers how to test the starter dashboard locally, how to keep your publishing privacy-safe, and (briefly) the Shiny exemplar your instructor will demo in class.

## [Testing, Privacy-Safe Publishing, and the Shiny Demo](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/dash05-testing-privacy-and-shiny-demo.html)

### [Where this fits](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/dash05-testing-privacy-and-shiny-demo.html#where-this-fits)

You have the starter dashboard ([dash03](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/dash03-starter-dashboard.html)) and you know what kind of changes are allowed ([dash04](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/dash04-audience-and-ui-text.html)). This page covers three things you do *before* you submit:

1. Test the starter dashboard in your Codespace.
2. Apply the privacy-safe publishing checklist.
3. Watch (but do not run) the optional Shiny exemplar your instructor will demo in class.

### [Part 1 — Testing the starter dashboard](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/dash05-testing-privacy-and-shiny-demo.html#part-1-testing-the-starter-dashboard)

The A7 deliverable list asks for a `testing-log.md`. Use the routine below for the entry.

#### [A six-step test routine](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/dash05-testing-privacy-and-shiny-demo.html#a-six-step-test-routine)

1. **Render from the personal-workspace root.** Copy the workspace starter to
   `assignments/assignment07-dashboard/submission/dashboard.qmd`, open that
   submitted copy, and render it from the Command Palette (**Quarto: Render
   Document**). Confirm there are no errors.
2. **Change the control.** Edit `selected_income` to a different value from `available_income_groups`. Save the file.
3. **Render again.** Confirm the title, table, and plot all updated.
4. **Verify the caption.** The caption should still name the dataset, exclusions, and limitation.
5. **Open the HTML preview.** Find the rendered `.html` file in the Explorer (the render log's `Output created:` line names it) and click it: it opens in a tab inside VS Code. After each render, close that tab and click the file again. To check it in your own browser too, right-click the file and choose **Download**. Confirm the rendered page looks correct, not just the code in the editor.
6. **Record the test.** In `testing-log.md`, note the date, the command or render path used, the values you tried, and the result.

> **How to render: the course default**
>
> 1. Save the `.qmd` file you want to render, then open the **Command Palette** (**View → Command Palette**, or press **Ctrl+Shift+P** on Windows/Linux / **Cmd+Shift+P** on Mac) and run **Quarto: Render Document**. When a menu asks which format, choose **Render HTML** (or **Render PDF (Typst)** for a PDF).
> 2. **Always-works fallback (terminal):** type the render command with the file's path as shown in the Explorer, for example:
>
>    ```bash
>    quarto render practice_report.qmd
>    ```
>
>    Always name the file — a bare `quarto render` rebuilds the *whole* project and takes much longer.
> 3. The **Preview** button at the top-right of the editor renders too, in the format the file asks for, without the menu.
>
> **Where did the output go?** Watch the render log for the `Output created:` line — it names the exact file created. By default the file appears next to your `.qmd`; in projects that set an output directory (like this book's `docs/` folder), it appears there instead.
>
> **To look at it,** click the file in the Explorer: an `.html` or `.pdf` opens in a tab inside VS Code. After you render again, close that tab and click the file again. To open it in your own browser instead (for example, slides to present full screen, or a page to print), right-click it and choose **Download**.

HTML is the expected output for the dashboard — a PDF is not needed. Ignore TeX- or PDF-related warnings as long as the `.html` file was created; do not try to install TeX.

#### [Common failure modes and quick fixes](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/dash05-testing-privacy-and-shiny-demo.html#common-failure-modes-and-quick-fixes)

| Failure | What you see | Quick fix |
|---|---|---|
| Wrong working directory | "Could not find examples/nhanes-equity/data/nhanes_equity_v6.csv" | Open the Quarto file via the Explorer and confirm Codespaces is rooted at the repo root |
| Missing package | "there is no package called 'ggplot2'" | Run `library(ggplot2)` once; if it still fails, raise with your TA — do not install at random |
| Stale `_freeze` cache | Output reflects the old control value | Delete the relevant `_freeze/` subfolder and re-render; or change the chunk slightly |
| Preview pane blank | Render succeeds but preview is empty | Click the preview pane refresh icon, or open the HTML file from `docs/` (if configured) |

> **Package check before you finish**
>
> The starter uses only packages in the course devcontainer. If an additional
> package is approved, record it in the workspace setup and your dependency note,
> then repeat the test in a fresh Codespace.

### [Part 2 — Privacy-safe publishing](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/dash05-testing-privacy-and-shiny-demo.html#part-2-privacy-safe-publishing)

Five rules apply every time you share a dashboard rendering, a screenshot, or a Quarto preview.

1. **No row-level data.** Your figures and tables show aggregate summaries. Never paste a row-level NHANES record into a screenshot, a chat with an external AI, or a public README.
2. **No small-cell interpretations.** If a group has very few records, do not interpret the cell. Combine, mark, or exclude the group (see [eda04](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda04-descriptive-statistics-claims.html)).
3. **State descriptive limits.** Every interpretation should say the artifact is descriptive and unweighted. No causal language. No "national prevalence" language.
4. **Keep cached data separate from raw retrieval.** The course uses a cached CSV intentionally. If you write code that retrieves raw NHANES from the CDC, document that as separate work — do not put a live API call in your dashboard.
5. **Do not upload row-level data to external AI tools.** Aggregate first. The AI conversation can see counts and means; it should not see individual records.

#### [Three of those terms, with examples](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/dash05-testing-privacy-and-shiny-demo.html#three-of-those-terms-with-examples)

- **Row-level data** is one person's record. "Participant 93704: age 47, BMI 31.2, Low Income" is row-level. "n = 214, mean BMI 29.1" is an aggregate summary and is safe to show.
- **A small cell** is a group with very few people behind it — for example, a table cell where `n = 3`. With numbers that small, a person could be identifiable and the estimate is unstable, so combine, mark, or exclude the group instead of interpreting it.
- **Causal overreach** is wording that claims the data shows cause. "Low income causes higher BMI" is overreach. "Mean BMI was higher in the low-income group in this classroom dataset" stays descriptive and is fine.

#### [What to write in `privacy-check.md`](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/dash05-testing-privacy-and-shiny-demo.html#what-to-write-in-privacy-check.md)

A6 and A7 both expect a short privacy check. For A7, write three sentences:

- One naming the data source and the classroom-use boundary (reuse from [eda05](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda05-ai-audit-categories.html)).
- One confirming the dashboard renders aggregate summaries only.
- One confirming you did not share row-level records with any external AI tool.

### [Part 3 — The Shiny exemplar (demonstration only)](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/dash05-testing-privacy-and-shiny-demo.html#part-3-the-shiny-exemplar-demonstration-only)

> **Demo only — not graded**
>
> This pathway is a **demonstration only**. It is not graded and not required. Using it for graded work requires **instructor approval first**. The supported, graded pathway in this course is the Quarto workflow.

Your instructor will demo a Shiny app version of the NHANES dashboard in class. **You are not required to run this app, install Shiny, or produce anything from it.** Your A7 deliverable is built from the Quarto starter dashboard, not from this app.

What the demo will show you:

- How a Shiny app turns the same kind of analysis into a live, server-backed dashboard with reactive controls.
- The trade-offs: more interactivity, but it requires a server (or a Codespaces port forward), more packages, and more failure modes.
- Where the app code lives (`examples/nhanes-equity/app/app.R`) if you want to read it.

If, after watching the demo, you decide you want to use Shiny for your term-project final dashboard, that pathway is **not approved by default**. Talk with your instructor before committing. The Quarto pathway is the supported default for every student.

> **Warning**
>
> Do **not** put `shiny::runApp(...)` in your A7 submission as your "dashboard." A7 expects an adaptation of the Quarto starter. The Shiny app is shown to you; it is not what you build on.

### [Where this goes next](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/dash05-testing-privacy-and-shiny-demo.html#where-this-goes-next)

[dash06](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/dash06-studio-dashboard-adaptation.html) is the in-class studio where you produce draft versions of every A7 deliverable from the Quarto starter.

## [In-Class Studio: Dashboard Adaptation](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/dash06-studio-dashboard-adaptation.html)

### [Where this fits](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/dash06-studio-dashboard-adaptation.html#where-this-fits)

You have everything you need: the worked Quarto starter ([dash03](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/dash03-starter-dashboard.html)), the rule for allowed changes ([dash04](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/dash04-audience-and-ui-text.html)), and the testing and privacy routines ([dash05](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/dash05-testing-privacy-and-shiny-demo.html)). This page is the in-class studio — about 60 minutes of structured work that produces draft versions of every Assignment 7 deliverable.

### [Before you start](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/dash06-studio-dashboard-adaptation.html#before-you-start)

Take 2 minutes to confirm your Codespace is ready:

1. The cached CSV resolves: `examples/nhanes-equity/data/nhanes_equity_v6.csv`.
2. You copied the personal-workspace starter to
   `assignments/assignment07-dashboard/submission/dashboard.qmd`, and that copy
   renders cleanly with the default `selected_income`.
3. You have decided which `IncomeGroup` to set `selected_income` to for your adaptation (it does not have to be the default).

### [Goal](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/dash06-studio-dashboard-adaptation.html#goal)

Produce draft versions of every A7 file from the Quarto starter. Tomorrow's polish will make them assignment-ready; today's work makes sure the bones are there.

### [The 60-minute studio sequence](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/dash06-studio-dashboard-adaptation.html#the-60-minute-studio-sequence)

You will move through six short steps. Each step produces one or two artifacts.

#### [Step 1 — Audience and question (10 min)](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/dash06-studio-dashboard-adaptation.html#step-1-audience-and-question-10-min)

Write two short paragraphs in `dashboard-adaptation-note.md`:

- **Audience.** One specific role and what they need to decide.
- **Question.** Phrased the way the audience would phrase it.

Use the templates from [dash02](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/dash02-from-eda-to-prototype.html). Be specific.

#### [Step 2 — Identify your control and visualization (5 min)](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/dash06-studio-dashboard-adaptation.html#step-2-identify-your-control-and-visualization-5-min)

In the same note, add:

- **Control.** One control and the values it can take.
- **Visualization.** One chart and what it shows when the control changes.

For most students, this is the existing `selected_income` control and the line chart of mean BMI by cycle from the starter. That is fine.

#### [Step 3 — Pick one audience-facing change (10 min)](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/dash06-studio-dashboard-adaptation.html#step-3-pick-one-audience-facing-change-10-min)

Read your starter file with the eyes of your stated audience. Find one element that could be clearer — a label, a caption, a help text line, a README sentence, or a limitation. Pick the one that would help the audience most.

Create `before-after-text.md` in the A7 submission folder: in the Explorer panel, expand `assignments/assignment07-dashboard/`, right-click the `submission` folder, and choose **New File**. Include the original wording, your revised wording, and one sentence explaining why the revision is clearer for the audience. In full, the file needs:

- The original text.
- The revised text.
- One sentence on why the change helps.
- One sentence confirming no analytic logic changed (see [dash04](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/dash04-audience-and-ui-text.html)).

#### [Step 4 — Apply the change and test (15 min)](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/dash06-studio-dashboard-adaptation.html#step-4-apply-the-change-and-test-15-min)

Edit `assignments/assignment07-dashboard/submission/dashboard.qmd` with the
revised text. Then run the six-step test routine from
[dash05](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/dash05-testing-privacy-and-shiny-demo.html):

1. Render.
2. Change the control to a different value.
3. Render again.
4. Verify the caption.
5. Open the HTML preview.
6. Record the test in `testing-log.md`.

#### [Step 5 — Write the limitation and privacy check (10 min)](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/dash06-studio-dashboard-adaptation.html#step-5-write-the-limitation-and-privacy-check-10-min)

In `limitation-note.md`, write **one sentence** stating what the dashboard does *not* support. Use the pattern from [eda05](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda05-ai-audit-categories.html) on descriptive-vs-causal.

In `privacy-check.md`, write the **three sentences** from [dash05](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/dash05-testing-privacy-and-shiny-demo.html):

- One naming the data source and classroom-use boundary.
- One confirming aggregate-only outputs.
- One confirming no row-level data was shared with external AI.

`testing-log.md`, `limitation-note.md`, and `privacy-check.md` are brief evidence files. One to three focused sentences or bullets are enough unless the assignment asks for more.

#### [Step 6 — Reproducibility and AI use (10 min)](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/dash06-studio-dashboard-adaptation.html#step-6-reproducibility-and-ai-use-10-min)

In `reproducibility-note.md`, write one paragraph naming:

- The command or render path you used.
- The relative path to the dataset.
- A sentence on whether the dashboard renders in a fresh Codespace.

In `ai-use-note.md`, name what AI helped with (if anything) and how you verified the result.

### [At the end of the studio](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/dash06-studio-dashboard-adaptation.html#at-the-end-of-the-studio)

You should leave class with draft versions of all the files A7 expects. Polish at home and submit by the Monday 4 PM deadline.

### [Required studio outputs (drafts)](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/dash06-studio-dashboard-adaptation.html#required-studio-outputs-drafts)

- `dashboard-adaptation-note.md`
- `dashboard.qmd`
- `before-after-text.md`
- `testing-log.md`
- `limitation-note.md`
- `privacy-check.md`
- `reproducibility-note.md`
- `ai-use-note.md`
- One screenshot of the rendered "after" state (this becomes `dashboard-preview.png` after a final render)

### [Completion check](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/dash06-studio-dashboard-adaptation.html#completion-check)

You are done with the studio when a peer can read your `dashboard-adaptation-note.md` and identify your audience, your question, your control, your visualization, your text change, and your test result — without rerunning the dashboard first.

### [Where this goes next](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/dash06-studio-dashboard-adaptation.html#where-this-goes-next)

[dash07](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/dash07-assignment-a7-and-reference.html) walks through how each studio file becomes the corresponding A7 deliverable and what verification each file needs before submission.

## [Assignment 7 Walkthrough and Reference](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/dash07-assignment-a7-and-reference.html)

### [Where this fits](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/dash07-assignment-a7-and-reference.html#where-this-fits)

You have studio drafts from [dash06](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/dash06-studio-dashboard-adaptation.html). This page is the bridge from studio work to a submitted Assignment 7. The deliverables here mirror the [A7 README](https://ehsanx.github.io/HDSx/assignments/assignment07-dashboard/README.html) exactly — this page explains what goes into each file, how to verify it, and how the work connects to your term-project final dashboard.

### [Deadline and the decision rule](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/dash07-assignment-a7-and-reference.html#deadline-and-the-decision-rule)

Assignment 7 is due the Monday after Week 8 class, 4 PM. The required pathway is the **Quarto starter dashboard** ([dash03](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/dash03-starter-dashboard.html)).

**Decision rule pinned at the top:** adapt the Quarto starter. The Shiny app is a demonstration only and is **not** an approved A7 submission pathway. If you are interested in using Shiny for your final-portfolio dashboard, talk with the instructor — Shiny is not a default-approved pathway and requires instructor approval.

### [The nine A7 deliverables, explained](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/dash07-assignment-a7-and-reference.html#the-nine-a7-deliverables-explained)

Each file goes in `assignments/assignment07-dashboard/submission/`.

`testing-log.md`, `limitation-note.md`, and `privacy-check.md` are brief evidence files. One to three focused sentences or bullets are enough unless the assignment asks for more.

All nine files are [required]. The [A7 README](https://ehsanx.github.io/HDSx/assignments/assignment07-dashboard/README.html) marks the brief ones with [brief — 1-3 focused bullets or sentences are enough]; the full tag vocabulary is in [How To Read Submission Lists](https://ehsanx.github.io/HDSx/assignments/#how-to-read-submission-lists).

#### [1. `dashboard.qmd`](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/dash07-assignment-a7-and-reference.html#dashboard.qmd)

The adapted copy of the personal-workspace Quarto starter. Make the allowed
audience-facing text change here and retain the source with the evidence files.

- **Verify:** render this exact submitted file in a fresh Codespace.

#### [2. `dashboard-adaptation-note.md`](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/dash07-assignment-a7-and-reference.html#dashboard-adaptation-note.md)

Audience, question, control, visualization, the element you changed, and the KT rationale. Pattern after the studio Step 1 and Step 2 outputs.

- **Verify:** a peer can read this and identify your audience and question without seeing your code.

#### [3. `before-after-text.md`](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/dash07-assignment-a7-and-reference.html#before-after-text.md)

The original text, the revised text, why the change helps the audience, and a confirmation that no analytic logic changed. Pattern after the studio Step 3 output.

- **Verify:** the change is genuinely audience-facing text. If you cannot say "no analytic logic changed", the change does not belong in A7 (see [dash04](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/dash04-audience-and-ui-text.html)).

#### [4. `testing-log.md`](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/dash07-assignment-a7-and-reference.html#testing-log.md)

Date tested, the command or render path you used, the values you tried, and the result. Pattern after the studio Step 4 output.

- **Verify:** another student could reproduce your test by following your log.

#### [5. `limitation-note.md`](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/dash07-assignment-a7-and-reference.html#limitation-note.md)

One sentence on what the dashboard does not support. Use the descriptive-vs-causal patterns from [eda05](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda05-ai-audit-categories.html).

- **Verify:** the sentence belongs *in or beside* the dashboard, not just in a separate file.

#### [6. `privacy-check.md`](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/dash07-assignment-a7-and-reference.html#privacy-check.md)

Three sentences from [dash05](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/dash05-testing-privacy-and-shiny-demo.html): data source and classroom-use boundary, aggregate-only confirmation, no row-level data shared with AI.

- **Verify:** three sentences, each specific.

#### [7. `dashboard-preview.png`](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/dash07-assignment-a7-and-reference.html#dashboard-preview.png)

A screenshot or exported preview of the affected dashboard area (after the text change).

- **Verify:** the preview clearly shows the revised audience-facing element. No row-level table previews.

#### [8. `reproducibility-note.md`](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/dash07-assignment-a7-and-reference.html#reproducibility-note.md)

One paragraph naming the render command, the relative path, and whether the dashboard renders in a fresh Codespace.

- **Verify:** the path is relative, and the note matches what `testing-log.md` says.

#### [9. `ai-use-note.md`](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/dash07-assignment-a7-and-reference.html#ai-use-note.md)

What AI helped with (or a sentence saying you did not use it) and how you verified the result.

- **Verify:** specific (which prompt? which file?), not vague.

### [Reproducibility checklist for A7](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/dash07-assignment-a7-and-reference.html#reproducibility-checklist-for-a7)

Before you click submit:

- The adapted Quarto file renders in a fresh Codespace.
- The data path is relative (`examples/nhanes-equity/data/nhanes_equity_v6.csv`).
- The preview screenshot shows the revised text change clearly.
- The dashboard contains a visible limitation sentence (not just in a separate file).
- No row-level data appears in any screenshot or shared output.
- All nine files are committed and pushed.

### [A pathway decision template you can reuse](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/dash07-assignment-a7-and-reference.html#a-pathway-decision-template-you-can-reuse)

When the term-project conversation comes up later in the term, your team will face the same pathway choice for the final portfolio. Use this short template to document the decision:

> Our audience is ______. We need ______ kind of interactivity. The simplest pathway that serves this need is **[Quarto dashboard-style page / Shiny app / static HTML/JS]**. [If Shiny or static HTML/JS:] We have instructor approval recorded on ______.

Default to Quarto. Justify deviations.

### [Privacy-safe publishing checklist](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/dash07-assignment-a7-and-reference.html#privacy-safe-publishing-checklist)

Reused from [dash05](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/dash05-testing-privacy-and-shiny-demo.html) for your reference:

- No row-level data in screenshots, AI chats, or public README.
- No small-cell interpretations.
- Descriptive limits stated; no causal language; no national-prevalence language.
- Cached classroom data kept separate from any raw retrieval workflow.
- Row-level data never uploaded to external AI tools.

### [Paths you will use repeatedly](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/dash07-assignment-a7-and-reference.html#paths-you-will-use-repeatedly)

| What | Where |
|---|---|
| Cached dataset (CSV) | `examples/nhanes-equity/data/nhanes_equity_v6.csv` |
| Cached dataset (RDS) | `examples/nhanes-equity/data/nhanes_equity_v6.rds` |
| Student starter dashboard | `assignments/assignment07-dashboard/dashboard-starter.qmd` |
| Adapted submitted source | `assignments/assignment07-dashboard/submission/dashboard.qmd` |
| Shiny exemplar (instructor demo only) | `examples/nhanes-equity/app/app.R` |
| Adaptation template | `assignments/assignment07-dashboard/dashboard-adaptation-template.md` |
| Submission folder | `assignments/assignment07-dashboard/submission/` |

### [Five quick knowledge checks](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/dash07-assignment-a7-and-reference.html#five-quick-knowledge-checks)

1. Name three differences between a static report and a dashboard.
2. Which pathway is the required core for A7?
3. In one sentence, why is the Quarto starter dashboard preferred over editing the Shiny app for A7?
4. Name two changes that count as "UI-text-only." Name two that do not.
5. What three sentences go in `privacy-check.md`?

### [Where this goes next](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/dash07-assignment-a7-and-reference.html#where-this-goes-next)

Next week ([Week 9](https://ehsanx.github.io/HDSx/weeks/week09-science-communication/)) takes one finding from your dashboard and turns it into a concise scientific communication product. The cleaner your A7 limitation sentence is, the easier the Week 9 plain-language summary will be.

## [Assignment 7: Dashboard KT Prototype](https://ehsanx.github.io/HDSx/assignments/assignment07-dashboard/README.html)

### [Purpose](https://ehsanx.github.io/HDSx/assignments/assignment07-dashboard/README.html#purpose)

This assignment introduces dashboard-style Knowledge Translation. You will run or render a small dashboard product, identify the audience and question, document one control or interaction, improve one audience-facing element, test the product, and state a limitation.

**What you are not doing in A7:** you are not building a full Shiny app, deploying a live dashboard, changing the dataset, or adding new analysis. You are making a small documentation or audience-facing text improvement to the starter dashboard. A live dashboard is not required unless the assignment says so. A static preview, screenshot, or rendered HTML page is acceptable when it clearly shows the KT product and passes the privacy check.

### [Learning Objectives](https://ehsanx.github.io/HDSx/assignments/assignment07-dashboard/README.html#learning-objectives)

- Explain how a dashboard differs from a static report.
- Identify an audience-specific KT question.
- Document one control, filter, or dashboard-style interaction.
- Connect one visualization to a plain-language interpretation.
- Test a dashboard product in Codespaces and record the result.

### [Inputs](https://ehsanx.github.io/HDSx/assignments/assignment07-dashboard/README.html#inputs)

- Week 8 index: `weeks/week08-dashboard-kt/index.qmd`
- Required core artifact in your personal workspace:
  `assignments/assignment07-dashboard/dashboard-starter.qmd`
- Walkthrough and reference: `weeks/week08-dashboard-kt/dash07-assignment-a7-and-reference.qmd`
- Shiny exemplar (instructor demonstration only; not an A7 submission pathway): `examples/nhanes-equity/app/app.R`
- Cached data in your personal workspace: `examples/nhanes-equity/data/nhanes_equity_v6.rds`
- CSV snapshot in your personal workspace: `examples/nhanes-equity/data/nhanes_equity_v6.csv`
- Adaptation template: `assignments/assignment07-dashboard/dashboard-adaptation-template.md`

### [Tasks](https://ehsanx.github.io/HDSx/assignments/assignment07-dashboard/README.html#tasks)

1. Create or use the folder `assignments/assignment07-dashboard/submission/`.
2. Copy `assignments/assignment07-dashboard/dashboard-starter.qmd` to
   `assignments/assignment07-dashboard/submission/dashboard.qmd`. Adapt and
   render this copy from the repository root. The Shiny exemplar is a
   demonstration and is not an approved A7 submission pathway without prior
   instructor approval.
3. Choose one audience, such as a public-health analyst, student project team, or briefing group.
4. Write one audience-specific dashboard question.
5. Identify one control, filter, or dashboard-style interaction and the visualization it affects.
6. Identify one label, caption, help text, interpretation note, or README sentence that could be clearer for that audience.
7. Make one documentation-only or UI-text-only improvement. Do not change analytic logic for this assignment.
8. Re-render the starter dashboard with a different control value and record the test result.
9. Write one limitation statement that belongs in or beside the dashboard.
10. Complete the privacy-safe publishing check before sharing screenshots or rendered outputs.

### [AI-Use Expectations](https://ehsanx.github.io/HDSx/assignments/assignment07-dashboard/README.html#ai-use-expectations)

AI may help improve wording for labels, captions, or limitation statements. You must verify that the revised language still matches the dashboard output and does not imply causality, population inference, or access to row-level data. Include `ai-use-note.md`.

### [Reproducibility Requirements](https://ehsanx.github.io/HDSx/assignments/assignment07-dashboard/README.html#reproducibility-requirements)

- The dashboard or starter dashboard must run or render in GitHub Codespaces.
- Paths must be relative.
- The testing log must name the command or render path used.
- Screenshots must avoid exposing row-level data.
- The submitted adaptation must not require private credentials or local-only files.

### [What To Submit](https://ehsanx.github.io/HDSx/assignments/assignment07-dashboard/README.html#what-to-submit)

Place all submission files in:

```text
assignments/assignment07-dashboard/submission/
```

Submit these files:

- `dashboard-adaptation-note.md` [required]: audience, question, control/interaction, visualization, changed element, and KT rationale.
- `dashboard.qmd` [required]: the adapted Quarto source used to create the preview.
- `before-after-text.md` [required] [brief — 1-3 focused bullets or sentences are enough]: original text and revised text.
- `testing-log.md` [required] [brief — 1-3 focused bullets or sentences are enough]: command or render path used, date tested, and result. A few lines is enough.
- `limitation-note.md` [required] [brief — 1-3 focused bullets or sentences are enough]: one limitation or caution suitable for the dashboard. One clear sentence is enough.
- `privacy-check.md` [required] [brief — 1-3 focused bullets or sentences are enough]: evidence that no row-level data, small-cell overclaim, or causal overclaim is shared. Three short sentences are enough.
- `dashboard-preview.png` [required]: screenshot or exported preview of the affected dashboard area. This is evidence, not a designed product — a plain screenshot is fine.
- `reproducibility-note.md` [required] [brief — 1-3 focused bullets or sentences are enough]: how the dashboard was run or rendered in Codespaces. One short paragraph is enough.
- `ai-use-note.md` [required]: what AI helped with and how you checked it, or a sentence saying AI was not used.

### [Submission Route](https://ehsanx.github.io/HDSx/assignments/assignment07-dashboard/README.html#submission-route)

Submit your GitHub repository link on Canvas after committing and syncing the required files.

### [Grading Checklist](https://ehsanx.github.io/HDSx/assignments/assignment07-dashboard/README.html#grading-checklist)

Canvas applies a 7-point rubric. This assignment is part of the best-4-of-6 set for Assignments 4-9:

| Criterion | Points |
|---|---:|
| Audience and dashboard question are specific | 1 |
| Control/filter or interaction and visualization are described accurately | 1 |
| Documentation-only or UI-text-only change improves clarity without changing analytic logic | 1.25 |
| Interpretation and limitation are descriptive and non-causal | 1 |
| Testing and reproducibility notes show a successful local check | 1 |
| Privacy-safe publishing check is complete | 0.75 |
| Dashboard source, preview, AI-use note, and required files are committed and synced | 1 |

### [Definition of Done](https://ehsanx.github.io/HDSx/assignments/assignment07-dashboard/README.html#definition-of-done)

You are done when the submitted `dashboard.qmd`, preview, and notes let a
reviewer identify the audience, control, visualization, text improvement, test
result, and limitation and reproduce the preview if needed.
