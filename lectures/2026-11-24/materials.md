# Course textbook: Week 10, Writing & Publishing Reports

The chapters of Week 10 of the course textbook, *Health Data Science: AI and Knowledge Translation* (HDSx), that the class worked from, in book order, followed by the Assignment 9 instructions they link to. Each heading links to that section of the published book: <https://ehsanx.github.io/HDSx/weeks/week10-reporting-publishing/>. The class didn't reach Private Preview (report04): it is listed under Links, and its text is in `materials-next-class.md`.

Taken from the book's source, github.com/ehsanx/HDSx at commit 4056e84. Comments and video embeds are left out.

## Links

- [Week 10: Writing & Publishing Reports](https://ehsanx.github.io/HDSx/weeks/week10-reporting-publishing/)
- [Report Goals](https://ehsanx.github.io/HDSx/weeks/week10-reporting-publishing/report01-overview-and-goals.html)
- [Report Structure](https://ehsanx.github.io/HDSx/weeks/week10-reporting-publishing/report02-report-structure.html)
- [Report Template: NHANES Equity Summary](https://ehsanx.github.io/HDSx/weeks/week10-reporting-publishing/report-template.html)
- [Citations and Grounding](https://ehsanx.github.io/HDSx/weeks/week10-reporting-publishing/report03-citations-and-grounding.html)
- [Assignment 9 and M3](https://ehsanx.github.io/HDSx/weeks/week10-reporting-publishing/report05-assignment-a9-and-m3.html)
- [Assignment 9: Reproducible Report](https://ehsanx.github.io/HDSx/assignments/assignment09-reporting/README.html)

**Not reached in class**

- [Private Preview](https://ehsanx.github.io/HDSx/weeks/week10-reporting-publishing/report04-private-preview.html)

## [Week 10: Writing & Publishing Reports](https://ehsanx.github.io/HDSx/weeks/week10-reporting-publishing/)

### [Overview](https://ehsanx.github.io/HDSx/weeks/week10-reporting-publishing/#overview)

This week turns a slide-sized finding into a short reproducible report. A report does more than present a result. It shows where the data came from, how the output was generated, what the evidence supports, and what remains uncertain.

The default publishing pathway is a private preview unless the data, repository, and group privacy checks show that public sharing is safe.

If you want the big picture first, the [Private Preview page](https://ehsanx.github.io/HDSx/weeks/week10-reporting-publishing/report04-private-preview.html) opens with a workflow diagram showing how editing, rendering, previewing, committing, and publishing fit together.

> **Required / Draft / Optional This Week**
>
> - **Required (graded):** the [Assignment 9](https://ehsanx.github.io/HDSx/assignments/assignment09-reporting/README.html) files and the group [M3 project update](https://ehsanx.github.io/HDSx/milestones/m3-project-update/README.html), explained in [report05](https://ehsanx.github.io/HDSx/weeks/week10-reporting-publishing/report05-assignment-a9-and-m3.html).
> - **Draft (class work that feeds A9/M3, not graded on its own):** the report outline, rendered template, and grounding audit from the class plan below.
> - **Optional (no penalty for skipping):** public publishing — the course default is a private preview ([report04](https://ehsanx.github.io/HDSx/weeks/week10-reporting-publishing/report04-private-preview.html)).
>
> Tags like `[required]` and `[optional]` are defined in [How To Read Submission Lists](https://ehsanx.github.io/HDSx/assignments/#how-to-read-submission-lists).

### [Objectives](https://ehsanx.github.io/HDSx/weeks/week10-reporting-publishing/#objectives)

By the end of the week you can:

- structure a short Quarto report around one descriptive question;
- generate one table and one figure from code;
- cite a data source using a BibTeX workflow;
- trace key claims to code output, citations, or limitations;
- choose a private or public preview route based on privacy and stewardship checks.

### [Connection](https://ehsanx.github.io/HDSx/weeks/week10-reporting-publishing/#connection)

Week 9 turned one finding into a concise slide story. Week 10 expands the same evidence into a reproducible report and M3 project update. Week 11 then stress-tests whether the report and KT product run in a fresh environment.

### [Dashboard Case Study: NHANES Equity](https://ehsanx.github.io/HDSx/weeks/week10-reporting-publishing/#dashboard-case-study-nhanes-equity)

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

### [Reading Order](https://ehsanx.github.io/HDSx/weeks/week10-reporting-publishing/#reading-order)

1. [report01 - Report Goals](https://ehsanx.github.io/HDSx/weeks/week10-reporting-publishing/report01-overview-and-goals.html)
2. [report02 - Report Structure](https://ehsanx.github.io/HDSx/weeks/week10-reporting-publishing/report02-report-structure.html)
3. [Report Template](https://ehsanx.github.io/HDSx/weeks/week10-reporting-publishing/report-template.html)
4. [report03 - Citations and Grounding](https://ehsanx.github.io/HDSx/weeks/week10-reporting-publishing/report03-citations-and-grounding.html)
5. [report04 - Private Preview](https://ehsanx.github.io/HDSx/weeks/week10-reporting-publishing/report04-private-preview.html)
6. [report05 - Assignment 9 and M3](https://ehsanx.github.io/HDSx/weeks/week10-reporting-publishing/report05-assignment-a9-and-m3.html)

### [Class Plan](https://ehsanx.github.io/HDSx/weeks/week10-reporting-publishing/#class-plan)

1. Start from one Week 9 claim or one M3-ready finding.
2. Draft a report outline: question, data, methods, results, limitations.
3. Render the [Report Template](https://ehsanx.github.io/HDSx/weeks/week10-reporting-publishing/report-template.html) and identify the table, figure, citation, and limitation.
4. Add or revise one citation/source note.
5. Complete a grounding audit for three claims.
6. Decide whether the preview should stay private or can be public-safe.

For step 3, always name the file you are rendering. In your personal workspace,
use:

```bash
quarto render assignments/assignment09-reporting/submission/report.qmd
```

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

### [Student Output](https://ehsanx.github.io/HDSx/weeks/week10-reporting-publishing/#student-output)

By the end of class each group has a report outline, a rendered template or draft report, a citation/source note, three grounded claims, and an M3 feedback request.

### [Links](https://ehsanx.github.io/HDSx/weeks/week10-reporting-publishing/#links)

- Assignment: [Assignment 9 - Reproducible Report](https://ehsanx.github.io/HDSx/assignments/assignment09-reporting/README.html)
- Milestone: [M3 - Project Update](https://ehsanx.github.io/HDSx/milestones/m3-project-update/README.html)
- Final portfolio: [Final Portfolio](https://ehsanx.github.io/HDSx/milestones/final-portfolio/README.html)

### [Definition of Done](https://ehsanx.github.io/HDSx/weeks/week10-reporting-publishing/#definition-of-done)

- The report source renders.
- One table and one figure are generated by code.
- Citations resolve.
- The limitation section avoids unsupported causal or population-level claims.
- The preview route protects data and group privacy.

### [What Students Leave With](https://ehsanx.github.io/HDSx/weeks/week10-reporting-publishing/#what-students-leave-with)

A short report draft and project update that can be reviewed in Week 11 for reproducibility, clarity, auditability, and KT value.

## [Report Goals](https://ehsanx.github.io/HDSx/weeks/week10-reporting-publishing/report01-overview-and-goals.html)

### [Where This Fits](https://ehsanx.github.io/HDSx/weeks/week10-reporting-publishing/report01-overview-and-goals.html#where-this-fits)

Slides help an audience understand one message quickly. Dashboards help an audience explore one question. Reports show the audit trail: data, methods, code-generated evidence, interpretation, limitations, citations, and reproducibility.

Week 10 asks you to make that audit trail visible.

### [Who Is the Report For?](https://ehsanx.github.io/HDSx/weeks/week10-reporting-publishing/report01-overview-and-goals.html#who-is-the-report-for)

Write the main report for a non-technical decision-maker: someone who could act on your finding but does not read code. Keep the body in plain language — question, evidence, what it means, what it does not prove. Put technical material such as code detail, package notes, and render instructions in a technical appendix at the end. This is the same audience as your A8 slides, so the two should feel consistent.

### [The Report Is Not Bigger Slides](https://ehsanx.github.io/HDSx/weeks/week10-reporting-publishing/report01-overview-and-goals.html#the-report-is-not-bigger-slides)

A report should answer:

- What question is being asked?
- Which data support the answer?
- What was included or excluded?
- Which outputs were generated by code?
- What does the result mean?
- What does the result not prove?
- How can another person rerun or inspect it?

### [Reuse Earlier Work](https://ehsanx.github.io/HDSx/weeks/week10-reporting-publishing/report01-overview-and-goals.html#reuse-earlier-work)

The report should reuse artifacts instead of creating a new analysis from scratch.

| Earlier artifact | Report role |
|---|---|
| A5 corrected plot | Figure |
| A5 caption | Figure caption and limitation |
| A6 Table 1 | Descriptive table |
| A6 methods note | Methods paragraph |
| A6 provenance note | Data source paragraph |
| A7 dashboard note | Audience and KT context |
| A8 slide claim | Results paragraph |

### [Keep the Scope Descriptive](https://ehsanx.github.io/HDSx/weeks/week10-reporting-publishing/report01-overview-and-goals.html#keep-the-scope-descriptive)

The term project does not require formal modelling, prediction, causal inference, or hypothesis testing. A strong report can be descriptive if it is transparent, reproducible, and useful for the intended audience.

### [Report and M3](https://ehsanx.github.io/HDSx/weeks/week10-reporting-publishing/report01-overview-and-goals.html#report-and-m3)

M3 is a project update, not a final report. The draft should show:

- what evidence is ready;
- what still needs feedback;
- how the dashboard-style product connects to the report;
- what reproducibility risks remain.

### [Check Yourself](https://ehsanx.github.io/HDSx/weeks/week10-reporting-publishing/report01-overview-and-goals.html#check-yourself)

Before writing paragraphs, write one sentence:

> This report answers ______ for ______ using ______, and the main limitation is ______.

If that sentence is hard to finish, narrow the report question.

## [Report Structure](https://ehsanx.github.io/HDSx/weeks/week10-reporting-publishing/report02-report-structure.html)

### [A Beginner-Friendly Structure](https://ehsanx.github.io/HDSx/weeks/week10-reporting-publishing/report02-report-structure.html#a-beginner-friendly-structure)

Use this structure for A9 and M3 unless your project clearly needs a small adaptation:

1. Question
2. Data source
3. Methods
4. Results
5. Limitations
6. Reproducibility and AI-use note

The structure is simple on purpose. It gives readers enough information to understand, check, and reuse the work.

### [Question](https://ehsanx.github.io/HDSx/weeks/week10-reporting-publishing/report02-report-structure.html#question)

A good report question is specific:

> How does mean BMI vary by income group among adults age 20-80 in the prepared NHANES classroom dataset?

Avoid broad questions such as:

> What affects health?

### [Data Source](https://ehsanx.github.io/HDSx/weeks/week10-reporting-publishing/report02-report-structure.html#data-source)

Name:

- the original data source;
- the version or snapshot used;
- the access route;
- restrictions or stewardship cautions.

Use your A6 provenance/stewardship note as the starting point.

### [Methods](https://ehsanx.github.io/HDSx/weeks/week10-reporting-publishing/report02-report-structure.html#methods)

State choices before showing results:

- cohort or inclusion criteria;
- variables used;
- missingness handling;
- whether the summary is descriptive, unweighted, weighted, predictive, or causal.

For this course, most reports should be descriptive unless the instructor explicitly approved another approach.

### [Results](https://ehsanx.github.io/HDSx/weeks/week10-reporting-publishing/report02-report-structure.html#results)

Include at least:

- one code-generated table;
- one code-generated figure;
- a short paragraph that states the pattern without overstating it.

Do not paste screenshots when code can generate the output.

### [Limitations](https://ehsanx.github.io/HDSx/weeks/week10-reporting-publishing/report02-report-structure.html#limitations)

Limitations belong in the report, not only in an appendix. Include limitations that affect interpretation, such as unweighted summaries, missing data, prepared classroom data, small cells, or restricted public sharing.

### [Reproducibility and AI Use](https://ehsanx.github.io/HDSx/weeks/week10-reporting-publishing/report02-report-structure.html#reproducibility-and-ai-use)

End with enough information for a reviewer:

- how the report was rendered;
- where data came from;
- where package/dependency notes live;
- what AI helped with;
- how AI-assisted content was checked.

## [Report Template: NHANES Equity Summary](https://ehsanx.github.io/HDSx/weeks/week10-reporting-publishing/report-template.html)

### [Standalone YAML](https://ehsanx.github.io/HDSx/weeks/week10-reporting-publishing/report-template.html#standalone-yaml)

If you copy this template into a project report outside the book, start the file with this YAML header:

```yaml
---
title: "NHANES Equity Summary"
format: html
bibliography: references.bib
---
```

### [Purpose](https://ehsanx.github.io/HDSx/weeks/week10-reporting-publishing/report-template.html#purpose)

This runnable template shows how to pair a dashboard with a short reproducible report. The dashboard supports exploration; the report fixes one question, documents the data, and cites the source.

### [Question](https://ehsanx.github.io/HDSx/weeks/week10-reporting-publishing/report-template.html#question)

How does mean BMI vary by income group among adults age 20-80 in the prepared NHANES Health Equity classroom dataset?

### [Data Source](https://ehsanx.github.io/HDSx/weeks/week10-reporting-publishing/report-template.html#data-source)

The report uses the cached CSV snapshot at `examples/nhanes-equity/data/nhanes_equity_v6.csv`. The source data are derived from CDC/NCHS NHANES public-use files [@cdc-nhanes].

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

### [Methods](https://ehsanx.github.io/HDSx/weeks/week10-reporting-publishing/report-template.html#methods)

We restricted the classroom dataset to adults age 20-80 and summarized BMI by income group. The summaries are unweighted and descriptive. They should not be interpreted as causal effects or national population estimates.

```r
analysis_df <- nhanes |>
  filter(Age >= 20, Age <= 80)

missingness <- analysis_df |>
  summarise(
    rows = n(),
    missing_bmi = sum(is.na(BMI)),
    missing_income = sum(is.na(IncomeGroup)),
    missing_age = sum(is.na(Age))
  )

kable(missingness, caption = "Missingness check for key report variables.")
```

### [Results](https://ehsanx.github.io/HDSx/weeks/week10-reporting-publishing/report-template.html#results)

```r
income_summary <- analysis_df |>
  filter(!is.na(BMI), !is.na(IncomeGroup)) |>
  group_by(IncomeGroup) |>
  summarise(
    n = n(),
    mean_bmi = mean(BMI),
    sd_bmi = sd(BMI),
    .groups = "drop"
  ) |>
  mutate(
    `BMI, mean (SD)` = sprintf("%.1f (%.1f)", mean_bmi, sd_bmi)
  ) |>
  select(IncomeGroup, n, `BMI, mean (SD)`)

kable(income_summary, caption = "Descriptive BMI summary by income group.")
```

```r
plot_df <- analysis_df |>
  filter(!is.na(BMI), !is.na(IncomeGroup)) |>
  group_by(IncomeGroup) |>
  summarise(
    n = n(),
    mean_bmi = mean(BMI),
    .groups = "drop"
  )

ggplot(plot_df, aes(x = IncomeGroup, y = mean_bmi)) +
  geom_col(fill = "#2C7FB8") +
  geom_text(aes(label = paste0("n=", n)), vjust = -0.4, size = 3.5) +
  labs(
    title = "Mean BMI by income group",
    subtitle = "Adults age 20-80; unweighted descriptive summary",
    x = "Income group",
    y = "Mean BMI"
  ) +
  expand_limits(y = 0) +
  theme_minimal(base_size = 12)
```

### [Limitations](https://ehsanx.github.io/HDSx/weeks/week10-reporting-publishing/report-template.html#limitations)

- The table and figure use a prepared classroom dataset rather than raw NHANES files.
- The summaries are unweighted.
- The comparison is descriptive and does not establish causality.
- Missing BMI or income group values are excluded from the grouped summary.

### [Plain-Language Summary](https://ehsanx.github.io/HDSx/weeks/week10-reporting-publishing/report-template.html#plain-language-summary)

In this classroom dataset, mean BMI differs across income groups. The result is useful for practicing reproducible reporting and dashboard interpretation, but it should be described as a descriptive pattern rather than a causal finding.

### [AI-Use and Audit Note](https://ehsanx.github.io/HDSx/weeks/week10-reporting-publishing/report-template.html#ai-use-and-audit-note)

Document any AI assistance used to draft code, captions, or interpretation. State exactly which output you checked against the code, data dictionary, or rendered report.

### [Publishing Checklist](https://ehsanx.github.io/HDSx/weeks/week10-reporting-publishing/report-template.html#publishing-checklist)

- Report renders from source.
- Citations resolve.
- Figures and tables are generated by code.
- Private preview is used unless the data, repository, and group privacy checks support public sharing.
- Public preview contains no restricted data, private links, credentials, or sensitive row-level examples.
- Staged files were reviewed before committing: no raw row-level data, credentials, `.RData` workspaces, or stray generated files, and `.gitignore` covers the data folder and rendered outputs — see the [pre-commit privacy checklist](https://ehsanx.github.io/HDSx/weeks/week10-reporting-publishing/report04-private-preview.html).
- Private repository access is granted to course staff when needed.
- Canvas submission includes the repository link, report path, and latest commit hash.

### [Grounding Audit Prompt](https://ehsanx.github.io/HDSx/weeks/week10-reporting-publishing/report-template.html#grounding-audit-prompt)

Select three claims from the report. For each claim, write the supporting evidence source: code chunk, table, figure, or citation. Revise any claim that cannot be traced to evidence in the report.

## [Citations and Grounding](https://ehsanx.github.io/HDSx/weeks/week10-reporting-publishing/report03-citations-and-grounding.html)

### [Why This Matters](https://ehsanx.github.io/HDSx/weeks/week10-reporting-publishing/report03-citations-and-grounding.html#why-this-matters)

Reports can sound confident even when claims are weakly supported. A grounding audit forces each important claim to point back to a source: code output, a table, a figure, a citation, or a stated limitation.

### [Citation Workflow](https://ehsanx.github.io/HDSx/weeks/week10-reporting-publishing/report03-citations-and-grounding.html#citation-workflow)

The course uses BibTeX references through `references.bib`. A report YAML header can include:

```yaml
---
title: "Project Report"
format: html
bibliography: ../../references.bib
---
```

Then cite a source in text:

```markdown
The NHANES classroom example is derived from CDC/NCHS NHANES public-use data [@cdc-nhanes].
```

If your project uses a different source, add the relevant bibliography entry to the report's local `references.bib` or to the project bibliography.

### [Grounding Audit](https://ehsanx.github.io/HDSx/weeks/week10-reporting-publishing/report03-citations-and-grounding.html#grounding-audit)

For A9, choose at least three claims and trace them.

| Claim | Evidence type | Evidence location | Decision |
|---|---|---|---|
| Mean BMI differs by income group. | Figure/table | Results plot and summary table | Keep, with descriptive wording |
| Income causes BMI differences. | None | Not supported | Remove or rewrite |
| The summary is unweighted. | Methods/code | Methods paragraph and code | Keep |

### [What Counts as Evidence](https://ehsanx.github.io/HDSx/weeks/week10-reporting-publishing/report03-citations-and-grounding.html#what-counts-as-evidence)

Evidence can be:

- a code-generated table;
- a code-generated figure;
- a data source citation;
- a methods paragraph;
- a limitation statement;
- a reproducibility log.

Evidence is not:

- an AI-generated sentence without verification;
- a visual impression with no source;
- a claim copied from a website without citation;
- a dashboard interaction that cannot be reproduced.

### [AI-Use Check](https://ehsanx.github.io/HDSx/weeks/week10-reporting-publishing/report03-citations-and-grounding.html#ai-use-check)

If AI helped draft report prose, audit the generated text for:

- invented sources;
- stronger claims than the code supports;
- causal language;
- missing limitations;
- mismatched variable names or statistics.

### [Before Moving On](https://ehsanx.github.io/HDSx/weeks/week10-reporting-publishing/report03-citations-and-grounding.html#before-moving-on)

If a claim cannot be grounded, do one of three things:

- add the missing evidence;
- soften the wording;
- remove the claim.

## [Assignment 9 and M3](https://ehsanx.github.io/HDSx/weeks/week10-reporting-publishing/report05-assignment-a9-and-m3.html)

### [Where This Fits](https://ehsanx.github.io/HDSx/weeks/week10-reporting-publishing/report05-assignment-a9-and-m3.html#where-this-fits)

This page connects Week 10 class work to [Assignment 9](https://ehsanx.github.io/HDSx/assignments/assignment09-reporting/README.html) and [M3: Project Update](https://ehsanx.github.io/HDSx/milestones/m3-project-update/README.html). It does not add new deliverables. It explains how the same work can support both.

### [A9 Submission Files](https://ehsanx.github.io/HDSx/weeks/week10-reporting-publishing/report05-assignment-a9-and-m3.html#a9-submission-files)

Each A9 file goes in `assignments/assignment09-reporting/submission/`.

#### [`report.qmd`](https://ehsanx.github.io/HDSx/weeks/week10-reporting-publishing/report05-assignment-a9-and-m3.html#report.qmd)

A rerunnable Quarto report with question, data, methods, results, limitations, citations, and AI-use or audit notes.

- **Verify:** render from the repository root or clearly documented project folder.

To render it, always name the file, for example: `quarto render assignments/assignment09-reporting/submission/report.qmd`.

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

#### [`report.html`](https://ehsanx.github.io/HDSx/weeks/week10-reporting-publishing/report05-assignment-a9-and-m3.html#report.html)

The rendered report.

After rendering, open the HTML file in browser preview. Confirm that the title, table, figure, citations, limitations, and references appear correctly before committing your work.

Yes, commit this HTML file. The course rule is simple: when an assessment
explicitly lists a rendered artifact, commit it with its source.

- **Verify:** table, figure, citations, and limitations appear.

#### [`references.bib`](https://ehsanx.github.io/HDSx/weeks/week10-reporting-publishing/report05-assignment-a9-and-m3.html#references.bib)

Bibliography entries used by the report. This may be a copied subset of the project bibliography if that makes the submission easier to inspect.

- **Verify:** citations resolve during render.

#### [`outputs/`](https://ehsanx.github.io/HDSx/weeks/week10-reporting-publishing/report05-assignment-a9-and-m3.html#outputs)

Use this folder only if your report writes external files such as CSV tables or exported figures.

- **Verify:** outputs are generated by code, not manually edited.

#### [`publishing-checklist.md`](https://ehsanx.github.io/HDSx/weeks/week10-reporting-publishing/report05-assignment-a9-and-m3.html#publishing-checklist.md)

Record either the private preview route or the public publishing route. Private preview is the default unless public sharing is safe.

#### [`grounding-audit.md`](https://ehsanx.github.io/HDSx/weeks/week10-reporting-publishing/report05-assignment-a9-and-m3.html#grounding-audit.md)

Trace at least three claims to evidence. Use [report03](https://ehsanx.github.io/HDSx/weeks/week10-reporting-publishing/report03-citations-and-grounding.html) as the model.

#### [`m3-update-note.md`](https://ehsanx.github.io/HDSx/weeks/week10-reporting-publishing/report05-assignment-a9-and-m3.html#m3-update-note.md)

State what is ready for project update review and what feedback would help most.

#### [`ai-use-note.md`](https://ehsanx.github.io/HDSx/weeks/week10-reporting-publishing/report05-assignment-a9-and-m3.html#ai-use-note.md)

Name what AI helped with and how the group checked the result.

### [Edit These, Not Those](https://ehsanx.github.io/HDSx/weeks/week10-reporting-publishing/report05-assignment-a9-and-m3.html#edit-these-not-those)

Edit the source `.qmd` and supporting text files. Do not manually edit generated HTML files, cached outputs, raw data, credentials, `.RData` workspaces, or system/configuration files unless instructed.

- **Edit:** `report.qmd`, `references.bib`, and the notes (`publishing-checklist.md`, `grounding-audit.md`, `m3-update-note.md`, `ai-use-note.md`).
- **Do not hand-edit:** `report.html` (re-render instead), files in `outputs/` (regenerate them from code), raw data files, and configuration files such as `_quarto.yml`.

### [M3 Submission Files](https://ehsanx.github.io/HDSx/weeks/week10-reporting-publishing/report05-assignment-a9-and-m3.html#m3-submission-files)

M3 uses `milestones/m3-project-update/submission/`.

The A9 report draft can support M3:

| A9 artifact | M3 connection |
|---|---|
| `report.qmd` | `report-draft.qmd` |
| `report.html` | `report-draft.html` |
| `publishing-checklist.md` | `reproducibility-note.md` |
| `grounding-audit.md` | evidence for `feedback-request.md` |
| dashboard preview from A7 | `dashboard-preview.md` |

Groups may reuse work, but the files should be placed in the required folders with the required names.

For M3, place the report draft and dashboard-style KT product in the locations listed below so peers can find both during review:

- **Report draft:** `milestones/m3-project-update/submission/report-draft.qmd` and `report-draft.html`.
- **Dashboard/KT product:** the retained A7 source is
  `assignments/assignment07-dashboard/submission/dashboard.qmd`. Then
  `milestones/m3-project-update/submission/dashboard-preview.md` points
  reviewers to that source plus its screenshot or rendered-preview path. A
  static preview is enough; a live dashboard is not required.

### [Feedback Request](https://ehsanx.github.io/HDSx/weeks/week10-reporting-publishing/report05-assignment-a9-and-m3.html#feedback-request)

A useful M3 feedback request is specific:

- Is the main claim supported by the table and figure?
- Is the audience clear?
- Is the limitation strong enough?
- Would the dashboard preview help the intended audience?
- What reproducibility issue should be fixed before Week 11?

### [Before Submitting](https://ehsanx.github.io/HDSx/weeks/week10-reporting-publishing/report05-assignment-a9-and-m3.html#before-submitting)

Before rendering for submission, search your code for local paths such as `/Users/`, `C:\`, `Downloads`, or `Desktop`. Replace them with project-relative paths. The Search panel (the magnifying glass icon in the left sidebar) checks every file at once.

Before committing, check the staged files. If you see raw row-level data, credentials, `.RData`, OS junk, or generated files that are not allowed, unstage them and check `.gitignore` before syncing. The full [pre-commit privacy checklist](https://ehsanx.github.io/HDSx/weeks/week10-reporting-publishing/report04-private-preview.html) is on the Private Preview page.

Check:

- report renders;
- table and figure are code-generated;
- citations resolve;
- preview route is private unless public-safe;
- M3 feedback request names the decisions that still need review;
- all required files are committed and synced.

## [Assignment 9: Reproducible Report](https://ehsanx.github.io/HDSx/assignments/assignment09-reporting/README.html)

### [Purpose](https://ehsanx.github.io/HDSx/assignments/assignment09-reporting/README.html#purpose)

This assignment expands a project finding into a short reproducible Quarto report. The report should regenerate a table and figure from code, cite the data source, state limitations, and prepare the work for M3 Project Update review. Write the main report for a non-technical decision-maker audience; technical detail such as code choices and sensitivity notes belongs in a technical appendix.

### [Learning Objectives](https://ehsanx.github.io/HDSx/assignments/assignment09-reporting/README.html#learning-objectives)

- Write a Quarto report that combines narrative, code, tables, figures, and citations.
- Generate at least one table and one figure from code.
- Use BibTeX citations and a visible source note.
- Include limitations and a grounding audit for claims.
- Prepare a preview or publishing check suitable for M3 review.

### [Inputs](https://ehsanx.github.io/HDSx/assignments/assignment09-reporting/README.html#inputs)

- Week 10 page: `weeks/week10-reporting-publishing/index.qmd`
- Report template in your personal workspace:
  `assignments/assignment09-reporting/report-template.qmd`
- Citations how-to: [Week 10 citations and grounding page](https://ehsanx.github.io/HDSx/weeks/week10-reporting-publishing/report03-citations-and-grounding.html) — start here if you have not used `references.bib` before
- Bibliography starter in your personal workspace:
  `assignments/assignment09-reporting/references.bib`
- M3 connection: `milestones/m3-project-update/README.md`
- Publishing checklist template: `assignments/assignment09-reporting/publishing-checklist-template.md`
- Grounding audit template: `assignments/assignment09-reporting/grounding-audit-template.md`

### [Tasks](https://ehsanx.github.io/HDSx/assignments/assignment09-reporting/README.html#tasks)

1. Create or use the folder `assignments/assignment09-reporting/submission/`.
2. Copy `report-template.qmd` and `references.bib` from
   `assignments/assignment09-reporting/` into its `submission/` folder. Rename
   the report copy `report.qmd`, then edit the copies rather than the starters.
3. Define one descriptive project question. If your project dataset is not ready, use the NHANES classroom dataset and explain that this is a practice report.
4. Load the data with a relative path.
5. Generate at least one table and one figure from code.
6. Add citations using a local `references.bib` file or the course bibliography workflow.
7. Write a limitations section that avoids causal overclaiming.
8. Complete a grounding audit: each claim should point to code output, a citation, or a stated limitation.
9. Complete a publishing check: GitHub Pages preview if available, or a private rendered HTML preview in the repository.
10. Write an M3 update note explaining what is ready for peer review and what feedback would be useful.
11. Before committing, search your submission files for absolute or local paths (for example `C:/` or `/Users/`) and replace any you find with relative paths.

### [AI-Use Expectations](https://ehsanx.github.io/HDSx/assignments/assignment09-reporting/README.html#ai-use-expectations)

AI may help outline the report, debug Quarto, improve wording, or identify unclear claims. You must verify every generated number, citation, and source claim against the rendered output and bibliography. Include `ai-use-note.md`.

### [Reproducibility Requirements](https://ehsanx.github.io/HDSx/assignments/assignment09-reporting/README.html#reproducibility-requirements)

- `report.qmd` must render in GitHub Codespaces.
- Tables and figures must be generated by code.
- Paths must be relative.
- Bibliography entries must resolve.
- Publishing preview must not require private local files.
- The report must complement the dashboard-style product rather than merely duplicate it.

### [What To Submit](https://ehsanx.github.io/HDSx/assignments/assignment09-reporting/README.html#what-to-submit)

Place all submission files in:

```text
assignments/assignment09-reporting/submission/
```

Submit these files:

- `report.qmd`: rerunnable Quarto report.
- `report.html`: rendered report committed with its required source.
- `references.bib`: bibliography entries used by the report.
- `outputs/`: generated table or figure files if the report writes external outputs.
- `publishing-checklist.md`: GitHub Pages or private preview check.
- `grounding-audit.md`: claim-by-claim check against code output, citation, or limitation.
- `m3-update-note.md`: what is ready for M3 review and what feedback is requested. At minimum, name one part of the report that is ready for review and ask one or two specific feedback questions — for example, "Is the cohort definition clear?" or "Does the limitations section cover the missing-data issue?" The [Week 10 A9/M3 page](https://ehsanx.github.io/HDSx/weeks/week10-reporting-publishing/report05-assignment-a9-and-m3.html) lists more example questions.
- `ai-use-note.md`: what AI helped with and how you checked it, or a sentence saying AI was not used.

### [Submission Route](https://ehsanx.github.io/HDSx/assignments/assignment09-reporting/README.html#submission-route)

Submit your GitHub repository link on Canvas after committing and syncing the required files.

### [Grading Checklist](https://ehsanx.github.io/HDSx/assignments/assignment09-reporting/README.html#grading-checklist)

Canvas applies a 7-point rubric. This assignment is part of the best-4-of-6 set for Assignments 4-9:

| Criterion | Points |
|---|---:|
| Report renders in Codespaces with relative paths | 1 |
| Includes one code-generated table and one code-generated figure | 1.25 |
| Citations resolve through BibTeX workflow | 1 |
| Limitations are accurate and visible | 1 |
| Grounding audit checks key claims against evidence | 1 |
| Publishing checklist and M3 update note are complete | 1 |
| AI-use note and required files are committed and synced | 0.75 |

The Task 3 fallback is fully acceptable for grading: a practice report built on the NHANES classroom dataset is marked with this same rubric, as long as the report states that it is a practice report.

### [Definition of Done](https://ehsanx.github.io/HDSx/assignments/assignment09-reporting/README.html#definition-of-done)

You are done when `report.qmd` renders to `report.html`, citations resolve, outputs are generated by code, and the M3 update note tells reviewers exactly what feedback you need.
