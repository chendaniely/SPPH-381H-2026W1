# Course textbook: Week 9, Communication of Scientific Findings

The chapters of Week 9 of the course textbook, *Health Data Science: AI and Knowledge Translation* (HDSx), that the class worked from, in book order, followed by the Assignment 8 instructions they link to. Each heading links to that section of the published book: <https://ehsanx.github.io/HDSx/weeks/week09-science-communication/>. The class didn't reach Peer Feedback (comm04): it is listed under Links, and its text is in `materials-next-class.md`.

Taken from the book's source, github.com/ehsanx/HDSx at commit 4056e84. Comments and video embeds are left out.

## Links

- [Week 9: Communication of Scientific Findings](https://ehsanx.github.io/HDSx/weeks/week09-science-communication/)
- [Why Communication Is KT](https://ehsanx.github.io/HDSx/weeks/week09-science-communication/comm01-overview-and-goals.html)
- [Claim, Evidence, Limitation](https://ehsanx.github.io/HDSx/weeks/week09-science-communication/comm02-claim-evidence-limitation.html)
- [Revealjs Starter](https://ehsanx.github.io/HDSx/weeks/week09-science-communication/comm03-revealjs-starter.html)
- [Assignment 8 Walkthrough](https://ehsanx.github.io/HDSx/weeks/week09-science-communication/comm05-assignment-a8-and-reference.html)
- [Assignment 8: Scientific Communication](https://ehsanx.github.io/HDSx/assignments/assignment08-communication/README.html)

**Not reached in class**

- [Peer Feedback](https://ehsanx.github.io/HDSx/weeks/week09-science-communication/comm04-peer-feedback.html)

## [Week 9: Communication of Scientific Findings](https://ehsanx.github.io/HDSx/weeks/week09-science-communication/)

### [Overview](https://ehsanx.github.io/HDSx/weeks/week09-science-communication/#overview)

Science communication means explaining scientific evidence clearly and responsibly for a specific audience. In this course, that means turning one audited health data finding into a short, plain-language message that includes evidence, limitations, and appropriate caution.

This week turns one audited result into a short scientific communication product. The goal is not to make a slide deck bigger. The goal is to make one claim easier to understand, easier to verify, and harder to overstate.

You will reuse work you already have: a corrected plot from Assignment 5, a Table 1 or methods note from Assignment 6, and a dashboard adaptation or limitation statement from Assignment 7.

> **Required / Draft / Optional This Week**
>
> - **Required (graded):** the [Assignment 8](https://ehsanx.github.io/HDSx/assignments/assignment08-communication/README.html) files, explained in [comm05](https://ehsanx.github.io/HDSx/weeks/week09-science-communication/comm05-assignment-a8-and-reference.html), plus the peer-feedback exchange in [comm04](https://ehsanx.github.io/HDSx/weeks/week09-science-communication/comm04-peer-feedback.html).
> - **Draft (class work that feeds A8, not graded on its own):** the claim-evidence-limitation table and the 3-5 slide draft from the class plan below.
> - **Optional (no penalty for skipping):** extra slides beyond the 3-5 slide story — the deck and the outline are graded identically, so do not pad.
>
> Tags like `[required]` and `[optional]` are defined in [How To Read Submission Lists](https://ehsanx.github.io/HDSx/assignments/#how-to-read-submission-lists).

### [Objectives](https://ehsanx.github.io/HDSx/weeks/week09-science-communication/#objectives)

By the end of the week you can:

- identify an audience and decision context for one result;
- write a claim that includes evidence and a visible limitation;
- build or outline a short Quarto revealjs slide story;
- cite the data source for a figure, table, or dashboard screenshot;
- use peer feedback to improve clarity without inflating the claim.

> **Key Terms This Week**
>
> - **Knowledge translation (KT):** turning evidence into a form that helps a specific person understand it, question it, or act on it.
> - **Decision context:** the decision, conversation, or question your audience is facing when they see your result.
> - **Audience-facing text:** writing meant for your audience to read directly — not notes for yourself or your team.
> - **Claim-evidence-limitation:** the three-part pattern used for every message in this course: what you say, what supports it, and what it cannot prove.
> - **Plain-language takeaway:** the one sentence a non-expert should remember, written without jargon.

### [Connection](https://ehsanx.github.io/HDSx/weeks/week09-science-communication/#connection)

Week 8 built a small dashboard-style KT product. Week 9 turns one dashboard finding, plot, or table into a concise slide story. Week 10 then expands the same evidence into a reproducible Quarto report.

### [Dashboard Case Study: NHANES Equity](https://ehsanx.github.io/HDSx/weeks/week09-science-communication/#dashboard-case-study-nhanes-equity)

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

### [Reading Order](https://ehsanx.github.io/HDSx/weeks/week09-science-communication/#reading-order)

Work through the pages in order. Each page asks you to reuse an artifact rather than start over.

1. [comm01 - Why Communication Is KT](https://ehsanx.github.io/HDSx/weeks/week09-science-communication/comm01-overview-and-goals.html)
2. [comm02 - Claim, Evidence, Limitation](https://ehsanx.github.io/HDSx/weeks/week09-science-communication/comm02-claim-evidence-limitation.html)
3. [comm03 - Revealjs Starter](https://ehsanx.github.io/HDSx/weeks/week09-science-communication/comm03-revealjs-starter.html)
4. [comm04 - Peer Feedback](https://ehsanx.github.io/HDSx/weeks/week09-science-communication/comm04-peer-feedback.html)
5. [comm05 - Assignment 8 Walkthrough](https://ehsanx.github.io/HDSx/weeks/week09-science-communication/comm05-assignment-a8-and-reference.html)

The raw starter file is [starter-slides.qmd](https://github.com/ehsanx/HDSx/blob/main/weeks/week09-science-communication/starter-slides.qmd). Use it as a renderable template, not as a reading page.

### [Class Plan](https://ehsanx.github.io/HDSx/weeks/week09-science-communication/#class-plan)

1. Choose one finding from A5, A6, or A7.
2. Write the audience and decision context in one sentence.
3. Build a claim-evidence-limitation table for that finding.
4. Draft a 3-5 slide story using the revealjs starter or a structured slide outline.
5. Exchange peer feedback focused on clarity, evidence, limitation, and source note.
6. Revise one slide sentence or limitation statement before submission.

### [Student Output](https://ehsanx.github.io/HDSx/weeks/week09-science-communication/#student-output)

By the end of class each student has a draft slide deck or outline, a plain-language summary sentence, a peer feedback note, a source note, and an AI-use note if AI helped with wording or structure.

### [Links](https://ehsanx.github.io/HDSx/weeks/week09-science-communication/#links)

- Assignment: [Assignment 8 - Scientific Communication](https://ehsanx.github.io/HDSx/assignments/assignment08-communication/README.html)
- Portfolio component: [Presentation (narrated deck)](https://ehsanx.github.io/HDSx/milestones/m5-presentation/README.html)
- Reusable starter: [starter-slides.qmd](https://github.com/ehsanx/HDSx/blob/main/weeks/week09-science-communication/starter-slides.qmd)

### [Definition of Done](https://ehsanx.github.io/HDSx/weeks/week09-science-communication/#definition-of-done)

- The slide story has a named audience.
- The main claim is supported by one visible plot, table, or dashboard output.
- The limitation appears on the slide or in nearby notes.
- The source note names the dataset or source.
- Peer feedback led to at least one concrete revision.

### [What Students Leave With](https://ehsanx.github.io/HDSx/weeks/week09-science-communication/#what-students-leave-with)

A short, audience-facing communication product that can be reused later in the narrated presentation deck and final portfolio.

## [Why Communication Is KT](https://ehsanx.github.io/HDSx/weeks/week09-science-communication/comm01-overview-and-goals.html)

### [Where This Fits](https://ehsanx.github.io/HDSx/weeks/week09-science-communication/comm01-overview-and-goals.html#where-this-fits)

You already have descriptive evidence. A plot, a Table 1, and a dashboard prototype can all be technically correct and still fail if the intended audience cannot tell what matters.

Science communication means explaining scientific evidence clearly and responsibly for a specific audience. In this course, that means turning one audited health data finding into a short, plain-language message that includes evidence, limitations, and appropriate caution.

Communication is part of knowledge translation. It turns evidence into a form that helps a person make sense of a question, ask a better follow-up, or avoid a bad interpretation.

### [The Week 9 Task](https://ehsanx.github.io/HDSx/weeks/week09-science-communication/comm01-overview-and-goals.html#the-week-9-task)

This week asks for one small communication product:

- one audience;
- one question;
- one figure, table, or dashboard output;
- one plain-language takeaway;
- one limitation;
- one source note.

That is enough. More slides are not automatically better.

### [Match the Message to the Audience](https://ehsanx.github.io/HDSx/weeks/week09-science-communication/comm01-overview-and-goals.html#match-the-message-to-the-audience)

Before writing, identify your audience: experts may need methods, policymakers may need decision relevance, patients may need clear practical meaning, and the public may need plain language and careful context.

| Audience | What they usually need | What that means for your message |
|---|---|---|
| Experts (analysts, researchers) | Methods and definitions | Name the data source, the variables, and how groups were formed |
| Policymakers | Decision relevance | Lead with the takeaway and say what decision or discussion it informs |
| Patients | Clear practical meaning | Explain what the finding means in everyday terms, without causing alarm |
| General public | Plain language and careful context | Avoid jargon and keep the limitation right next to the claim |

The finding and the evidence stay the same. What changes is the emphasis, the wording, and how much technical detail you show.

### [What Counts as Evidence](https://ehsanx.github.io/HDSx/weeks/week09-science-communication/comm01-overview-and-goals.html#what-counts-as-evidence)

Use work from earlier weeks:

| Earlier artifact | How it can support Week 9 |
|---|---|
| A5 corrected plot | Evidence slide or visual example |
| A5 caption | Source, statistic, exclusion, and limitation wording |
| A6 Table 1 | Descriptive context or supporting table |
| A6 methods note | Data and cohort explanation |
| A6 provenance note | Source and stewardship note |
| A7 dashboard adaptation | Audience and KT purpose |
| A7 limitation/privacy check | Caution slide or speaker note |

### [Keep the Claim Small](https://ehsanx.github.io/HDSx/weeks/week09-science-communication/comm01-overview-and-goals.html#keep-the-claim-small)

Good Week 9 claims sound like this:

> In this prepared classroom dataset, mean BMI differs across income groups, but the comparison is descriptive and unweighted.

Weak Week 9 claims sound like this:

> Income causes BMI differences.

The second claim is not supported by the course workflow. The first claim is cautious, understandable, and grounded in the evidence students have actually produced.

### [AI Use](https://ehsanx.github.io/HDSx/weeks/week09-science-communication/comm01-overview-and-goals.html#ai-use)

AI may help simplify wording, draft speaker notes, or suggest slide order. It must not invent sources, make results stronger than the code supports, or remove limitations to make a message sound cleaner.

### [Check Yourself](https://ehsanx.github.io/HDSx/weeks/week09-science-communication/comm01-overview-and-goals.html#check-yourself)

Before moving on, answer:

- Who is the audience?
- What decision, conversation, or question does the communication support?
- Which prior artifact is the evidence?
- What limitation must remain visible?

## [Claim, Evidence, Limitation](https://ehsanx.github.io/HDSx/weeks/week09-science-communication/comm02-claim-evidence-limitation.html)

### [The Core Pattern](https://ehsanx.github.io/HDSx/weeks/week09-science-communication/comm02-claim-evidence-limitation.html#the-core-pattern)

Every scientific communication product in this course should keep three pieces together:

1. **Claim:** what you want the audience to understand.
2. **Evidence:** the plot, table, dashboard output, code result, or citation that supports it.
3. **Limitation:** what the evidence cannot prove.

If one piece is missing, the message is either hard to trust or too easy to overstate.

### [Build the Table First](https://ehsanx.github.io/HDSx/weeks/week09-science-communication/comm02-claim-evidence-limitation.html#build-the-table-first)

Before opening revealjs, make a small table.

| Piece | Draft |
|---|---|
| Audience | Public-health analyst preparing a briefing |
| Question | How does mean BMI vary by income group in the classroom NHANES dataset? |
| Claim | Mean BMI differs across income groups in the prepared dataset. |
| Evidence | A5 corrected plot and A6 Table 1 |
| Limitation | Descriptive, unweighted, classroom snapshot; not causal or population-weighted |
| Source note | CDC/NCHS NHANES public-use data, prepared for classroom use |

This table is not an extra deliverable. It is a drafting tool for A8.

### [Reuse Earlier Work](https://ehsanx.github.io/HDSx/weeks/week09-science-communication/comm02-claim-evidence-limitation.html#reuse-earlier-work)

#### [From A5](https://ehsanx.github.io/HDSx/weeks/week09-science-communication/comm02-claim-evidence-limitation.html#from-a5)

Use the corrected plot and caption. The caption already names the statistic, source, exclusions, and limitation. Shorten it for a slide, but do not remove the limitation.

#### [From A6](https://ehsanx.github.io/HDSx/weeks/week09-science-communication/comm02-claim-evidence-limitation.html#from-a6)

Use the Table 1, methods note, and provenance/stewardship note. They help the audience understand who is included, which values are missing, and why the result is descriptive.

#### [From A7](https://ehsanx.github.io/HDSx/weeks/week09-science-communication/comm02-claim-evidence-limitation.html#from-a7)

Use the audience note and limitation/privacy check. They remind you that a KT product is designed for someone, not for everyone.

### [Plain-Language Revision](https://ehsanx.github.io/HDSx/weeks/week09-science-communication/comm02-claim-evidence-limitation.html#plain-language-revision)

Technical draft:

> The grouped BMI means show heterogeneity across IncomeGroup strata.

Plain-language revision:

> Average BMI is not the same across income groups in this classroom dataset.

Limitation sentence:

> This is a descriptive, unweighted comparison and does not show that income causes BMI differences.

Here is a second example, this time about missing data.

Technical draft:

> Rows with missing BMI values were excluded via `filter(!is.na(BMI))` prior to aggregation.

Plain-language revision:

> Before calculating the group averages, we left out people whose BMI was not recorded.

Limitation sentence:

> The averages describe only people with a recorded BMI, so groups with more missing values are less fully represented.

### [What Not to Do](https://ehsanx.github.io/HDSx/weeks/week09-science-communication/comm02-claim-evidence-limitation.html#what-not-to-do)

Avoid these common shortcuts:

- turning a descriptive pattern into a causal statement;
- hiding the limitation in tiny text;
- showing a figure without naming the data source;
- copying a dashboard screenshot that exposes row-level data;
- asking AI to "make it more persuasive" without checking accuracy.

### [Slide-Level Check](https://ehsanx.github.io/HDSx/weeks/week09-science-communication/comm02-claim-evidence-limitation.html#slide-level-check)

For each slide, ask:

- What is the one claim?
- Where is the evidence?
- Where is the limitation?
- Is the source visible or easy to find?

If a peer cannot answer those questions, revise before submission.

## [Revealjs Starter](https://ehsanx.github.io/HDSx/weeks/week09-science-communication/comm03-revealjs-starter.html)

### [Where This Fits](https://ehsanx.github.io/HDSx/weeks/week09-science-communication/comm03-revealjs-starter.html#where-this-fits)

This page explains how to use the slide starter shipped in your personal
workspace at `assignments/assignment08-communication/starter-slides.qmd`. The
copy in this course book is a reference; do not assume it appears in the same
Explorer as your personal work.

You may also submit a structured slide outline for A8. Both options are graded identically — pick the format that fits where you are. The revealjs path is recommended if you want practice with Quarto slides before M5.

### [Copy, Then Render](https://ehsanx.github.io/HDSx/weeks/week09-science-communication/comm03-revealjs-starter.html#copy-then-render)

The workspace starter is configured for its submitted location. Copy and rename
it first using the steps below, then render the submitted `slides.qmd`; do not
render or edit the untouched template in place.

### [Copy the Starter into Your A8 Folder](https://ehsanx.github.io/HDSx/weeks/week09-science-communication/comm03-revealjs-starter.html#copy-the-starter-into-your-a8-folder)

The starter stays in the weeks folder as a template. Your graded files belong in the assignment submission folder.

Before editing, copy
`assignments/assignment08-communication/starter-slides.qmd` within your
personal workspace into `assignments/assignment08-communication/submission/`
and rename it `slides.qmd`. Render from the repository root so the required
`slides.qmd` and `slides.html` are created in the correct folder.

Step by step in VS Code:

1. In your personal workspace Explorer, open
   `assignments/assignment08-communication/`, right-click
   `starter-slides.qmd`, and choose **Copy**.
2. Right-click the `assignments/assignment08-communication/submission/` folder and choose **Paste**.
3. Right-click the pasted copy, choose **Rename**, and type `slides.qmd`.
4. Edit `slides.qmd` there, then render it by name:

```bash
quarto render assignments/assignment08-communication/submission/slides.qmd
```

If you choose the outline path instead, name your file `slide-outline.qmd` in the same submission folder.

### [The Three-Slide Story](https://ehsanx.github.io/HDSx/weeks/week09-science-communication/comm03-revealjs-starter.html#the-three-slide-story)

The starter uses three content slides:

1. **Question and audience:** who needs the result and why.
2. **Evidence:** one plot, table, or dashboard output.
3. **Limitation and next step:** what the result does not prove and what the audience should do next.

For A8, 3-5 slides is enough. A short, honest deck is better than a long deck full of weak claims.

### [Add Evidence](https://ehsanx.github.io/HDSx/weeks/week09-science-communication/comm03-revealjs-starter.html#add-evidence)

You can add evidence in three ways:

- insert a figure exported from A5;
- copy a small table from A6;
- include a screenshot or preview of the A7 dashboard output if it does not expose row-level data.

Use relative paths for images. For example:

```markdown
![](../../assignment05-visualization/submission/corrected-plot.png)
```

That example is relative to the A8 `submission/` folder. If the path does not
work, keep the figure beside your slide deck and use a local relative path such
as:

```markdown
![](corrected-plot.png)
```

### [Add a Source Note](https://ehsanx.github.io/HDSx/weeks/week09-science-communication/comm03-revealjs-starter.html#add-a-source-note)

The starter includes a citation to `@cdc-nhanes`. Keep a source note near the evidence slide. If you use your project dataset instead of the NHANES example, replace the source note with the source that matches your project.

### [Speaker Notes](https://ehsanx.github.io/HDSx/weeks/week09-science-communication/comm03-revealjs-starter.html#speaker-notes)

Speaker notes are useful, but they are not a place to hide essential limitations. Put the key limitation on the slide or in a visible caption. Use notes for backup details such as cohort definition, package versions, or AI-use checks.

### [Before Submitting](https://ehsanx.github.io/HDSx/weeks/week09-science-communication/comm03-revealjs-starter.html#before-submitting)

Check that:

- the deck or outline renders;
- the main evidence is visible;
- the limitation is not hidden;
- the source note is present;
- the AI-use note says what AI helped with and what you checked.

## [Assignment 8 Walkthrough](https://ehsanx.github.io/HDSx/weeks/week09-science-communication/comm05-assignment-a8-and-reference.html)

### [Where This Fits](https://ehsanx.github.io/HDSx/weeks/week09-science-communication/comm05-assignment-a8-and-reference.html#where-this-fits)

This page connects the Week 9 studio work to [Assignment 8](https://ehsanx.github.io/HDSx/assignments/assignment08-communication/README.html). It does not add new deliverables. It explains what each required file should contain and how to check it before submitting.

Assignment 8 is due the Monday after Week 9 class, 4 PM. It also gives you reusable material for the final portfolio's narrated presentation deck.

### [The Six A8 Files](https://ehsanx.github.io/HDSx/weeks/week09-science-communication/comm05-assignment-a8-and-reference.html#the-six-a8-files)

Each file goes in `assignments/assignment08-communication/submission/`.

#### [1. `slides.qmd` or `slide-outline.qmd`](https://ehsanx.github.io/HDSx/weeks/week09-science-communication/comm05-assignment-a8-and-reference.html#slides.qmd-or-slide-outline.qmd)

Use one of these options:

- `slides.qmd`: a revealjs deck based on the personal-workspace
  `assignments/assignment08-communication/starter-slides.qmd`;
- `slide-outline.qmd`: a structured outline if you are not ready to render revealjs.

Both options are graded identically — choose the format that fits where you are.
If you choose the outline for A8, convert the revised outline into a renderable
`slides.qmd` for the presentation deck. The outline remains fully eligible for the
A8 score; the deck is the later slide-production stage.

To create `slides.qmd`, copy the starter within your personal workspace from
`assignments/assignment08-communication/` into its `submission/` folder and
rename it before editing. Render from the personal-workspace root so
`slides.html` is created in the correct place. Step-by-step instructions are in
[comm03](https://ehsanx.github.io/HDSx/weeks/week09-science-communication/comm03-revealjs-starter.html).

Include 3-5 slides or sections: context, evidence, takeaway, limitation, and next step.

- **Verify:** the source file renders or is readable as a complete outline.

#### [2. `slides.html` or `slide-outline.html`](https://ehsanx.github.io/HDSx/weeks/week09-science-communication/comm05-assignment-a8-and-reference.html#slides.html-or-slide-outline.html)

This is the rendered output. If you use revealjs, the result should open in the browser as slides.

- **Verify:** open the rendered file and check that the evidence and limitation are visible.

#### [3. `plain-language-summary.md`](https://ehsanx.github.io/HDSx/weeks/week09-science-communication/comm05-assignment-a8-and-reference.html#plain-language-summary.md)

Write 150-250 words for the intended audience. Use plain language, but keep the evidence honest.

Include:

- who the audience is;
- what the main result says;
- what the result does not prove;
- what action, question, or conversation should follow.

#### [4. `peer-feedback.md`](https://ehsanx.github.io/HDSx/weeks/week09-science-communication/comm05-assignment-a8-and-reference.html#peer-feedback.md)

Use the feedback table from [comm04](https://ehsanx.github.io/HDSx/weeks/week09-science-communication/comm04-peer-feedback.html). Include the feedback you received and one sentence explaining what you changed.

- **Verify:** at least one revision is tied to a peer comment.

#### [5. `source-note.md`](https://ehsanx.github.io/HDSx/weeks/week09-science-communication/comm05-assignment-a8-and-reference.html#source-note.md)

Name the dataset or source behind the evidence. For the NHANES classroom example, the source note can say:

> Source: prepared classroom snapshot derived from CDC/NCHS NHANES public-use data. Results are descriptive and unweighted.

For a term project, replace this with the correct project source.

#### [6. `ai-use-note.md`](https://ehsanx.github.io/HDSx/weeks/week09-science-communication/comm05-assignment-a8-and-reference.html#ai-use-note.md)

If AI helped draft, simplify, or reorganize your communication, state:

- what it helped with;
- what you changed;
- how you checked the claim against the evidence.

If you did not use AI, write one sentence saying so.

### [Reproducibility Check](https://ehsanx.github.io/HDSx/weeks/week09-science-communication/comm05-assignment-a8-and-reference.html#reproducibility-check)

Before submission:

- the deck or outline source is committed;
- the rendered HTML is committed;
- any image paths are relative;
- the evidence can be traced to A5, A6, A7, or project files;
- the source note and limitation are visible;
- the AI-use note is specific.

### [Accessibility Check](https://ehsanx.github.io/HDSx/weeks/week09-science-communication/comm05-assignment-a8-and-reference.html#accessibility-check)

Slides should be readable in a live presentation. Check:

- titles are short;
- body text is large enough;
- figure labels are readable;
- color is not the only way to distinguish groups;
- the final slide gives the audience a clear next step.

### [Where This Goes Next](https://ehsanx.github.io/HDSx/weeks/week09-science-communication/comm05-assignment-a8-and-reference.html#where-this-goes-next)

Week 10 expands the same communication discipline into a report: the claim becomes a results paragraph, the evidence becomes a code-generated table or figure, and the limitation becomes part of the written interpretation.

## [Assignment 8: Scientific Communication](https://ehsanx.github.io/HDSx/assignments/assignment08-communication/README.html)

### [Purpose](https://ehsanx.github.io/HDSx/assignments/assignment08-communication/README.html#purpose)

This assignment turns one result from your analysis or dashboard into a short audience-specific communication product. You will create a small slide deck or slide outline, write a plain-language summary, cite the data source, and use peer feedback to improve the claim.

### [Learning Objectives](https://ehsanx.github.io/HDSx/assignments/assignment08-communication/README.html#learning-objectives)

- Translate one technical result into a clear audience-facing takeaway.
- Build a short Quarto revealjs deck or structured slide outline.
- Use one figure or table from prior work as evidence.
- State a limitation and source note beside the claim.
- Give and apply peer feedback on clarity, evidence, and KT value.

### [Inputs](https://ehsanx.github.io/HDSx/assignments/assignment08-communication/README.html#inputs)

- Week 9 page: `weeks/week09-science-communication/index.qmd`
- Peer feedback page: `weeks/week09-science-communication/comm04-peer-feedback.qmd`
- Renderable slide starter in your personal workspace:
  `assignments/assignment08-communication/starter-slides.qmd`
- Slide-outline starter in your personal workspace:
  `assignments/assignment08-communication/slide-outline-template.qmd`
- Peer-feedback template in your personal workspace:
  `assignments/assignment08-communication/peer-feedback-template.md`
- Prior work from Assignment 5, 6, or 7
- Submission folder: `assignments/assignment08-communication/submission/`

### [Tasks](https://ehsanx.github.io/HDSx/assignments/assignment08-communication/README.html#tasks)

1. Create or use the folder `assignments/assignment08-communication/submission/`.
2. Choose one figure, table, or dashboard finding from prior work.
3. Define the audience in one sentence.
4. Write one plain-language takeaway that a non-technical reader can understand.
5. Create either `slides.qmd` as a revealjs deck or `slide-outline.qmd` as a
   structured slide outline. Copy the corresponding starter from
   `assignments/assignment08-communication/` in your personal workspace into
   its `submission/` folder and rename it before editing. Do not edit the
   original starter.
6. Include 3-5 slides or slide sections: context, evidence, takeaway, limitation, and next step.
7. Add one source note or citation for the dataset.
8. Complete the in-studio partner review early enough to make at least one A8
   revision before submission. Also complete the Canvas Discussion exchange by
   the standard syllabus deadline — Monday after the Week 9 class, 4:00 PM.
   Canvas feedback may inform the presentation deck or final-portfolio revisions; it is not the
   feedback source required before the initial A8 submission.
9. Revise at least one sentence or slide based on feedback.
10. Document any AI assistance used for simplification, slide wording, or feedback synthesis.

### [AI-Use Expectations](https://ehsanx.github.io/HDSx/assignments/assignment08-communication/README.html#ai-use-expectations)

AI may help simplify jargon, suggest slide structure, or tighten wording. You must verify that the simplified text still matches the evidence, citation, and limitation. AI must not invent findings, sources, or audience needs. Include `ai-use-note.md`.

### [Reproducibility Requirements](https://ehsanx.github.io/HDSx/assignments/assignment08-communication/README.html#reproducibility-requirements)

- The deck or outline must render in GitHub Codespaces.
- Any figure or table must be traceable to prior code or a submitted output.
- Source notes and citations must be visible.
- Paths must be relative.
- Peer feedback must be specific enough to act on.

### [What To Submit](https://ehsanx.github.io/HDSx/assignments/assignment08-communication/README.html#what-to-submit)

Place all submission files in:

```text
assignments/assignment08-communication/submission/
```

Submit these files:

- `slides.qmd` or `slide-outline.qmd` [required]: source file for the communication product — submit one of the two.
- `slides.html` or `slide-outline.html` [required]: rendered output. Commit this
  required HTML with its source.
- `plain-language-summary.md` [required]: 150-250 word audience-facing summary.
- `peer-feedback.md` [required]: feedback received and one revision made. Expected length: the completed feedback form plus one or two sentences describing the revision you made — do not write an essay.
- `source-note.md` [required] [brief — 1-3 focused bullets or sentences are enough]: dataset/source note and citation information.
- `ai-use-note.md` [required]: what AI helped with and how you checked it, or a sentence saying AI was not used.

### [Submission Route](https://ehsanx.github.io/HDSx/assignments/assignment08-communication/README.html#submission-route)

Submit your GitHub repository link on Canvas after committing and syncing the required files.

### [Grading Checklist](https://ehsanx.github.io/HDSx/assignments/assignment08-communication/README.html#grading-checklist)

Canvas applies a 7-point rubric. This assignment is part of the best-4-of-6 set for Assignments 4-9. The full revealjs deck and the structured slide outline are graded identically — choosing the outline does not lower your possible score.

| Criterion | Points |
|---|---:|
| Audience and KT purpose are specific | 1 |
| Slide deck or outline has a clear 3-5 part story | 1.25 |
| Figure/table evidence is traceable and accurately described | 1 |
| Plain-language summary is clear and avoids overclaiming | 1 |
| Source note and limitation are visible | 1 |
| Peer feedback is specific and revision is documented | 1 |
| AI-use note and render/sync requirements are complete | 0.75 |

### [Definition of Done](https://ehsanx.github.io/HDSx/assignments/assignment08-communication/README.html#definition-of-done)

You are done when a peer can read the deck or outline, identify the main takeaway, see the evidence and limitation, and understand what changed after feedback.

If you submit an outline for A8, it receives the same A8 score as a deck. The
narrated presentation deck is a later stage and requires `slides.qmd`, so convert
the revised A8 story into a renderable deck for the portfolio rather than treating
the A8 outline as final slides.
