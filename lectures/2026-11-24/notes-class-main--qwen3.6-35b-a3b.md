# Final Project Report vs. Presentation & Quarto Reporting

Date: 2026-11-24

Instructor: Daniel Chen

## Summary

This session pivoted from slide-based presentations to the technical requirements of a reproducible written report for the final project. The instructor emphasized that in modern data science, generating code is no longer the bottleneck; the critical skill is guiding AI assistants, validating their output, and documenting the iterative thought process that led to the final analysis. Using a cherry blossom case study, the class traced how a simple question evolves through multiple analytical steps (location → density → street mapping → path routing) and why acknowledging limitations (e.g., blooming times) is essential.

The technical focus centered on Quarto, a computational document format that combines narrative, code, and output. The instructor walked through the report template's YAML metadata, demonstrating how to structure a document for a non-technical audience (slides) versus a technical audience (the report). Key Quarto features covered included global code echoing, prettier table rendering with `kable()`, automatic figure numbering via labels, and BibTeX citation management. The session concluded by clarifying submission logistics: the peer review assignment is replaced by a 30-minute one-on-one meeting with the instructor to review project readiness, and students must explicitly document how AI was used and how its output was verified.

## Knowledge Points

### 1. Iterative Analysis and Thought Process

- **Thought process over syntax**: Because AI models can now generate working code instantly, technical interviews and professional workflows prioritize your reasoning, prompting strategy, and validation steps over manual typing.
- **Iterative questioning**: Analysis rarely follows a straight line. A simple request (e.g., "find cherry blossoms") often requires multiple refinements: identifying species names, calculating geographic density, snapping point data to street networks, and finally routing paths. Each step raises new questions and requires new tools.
- **Limitations are non-negotiable**: Every analysis has boundaries. In the cherry blossom example, mapping all trees ignores blooming schedules. You must explicitly state what your data can and cannot prove to avoid misleading your audience.

### 2. Presentation vs. Written Report Audiences

- **Presentation (Reveal.js slides)**: Designed for a non-technical or general audience. Content should be concise, visual, and structured around a clear narrative. Technical details and long captions belong in slide speaker notes, not on the slide itself.
- **Written report (Quarto `.qmd`)**: Functions as an audit trail for a technical or peer audience. It must include the data source, methods, code-generated evidence, plain-language interpretation, and a limitations section. The report proves how the presentation's claims were derived.

### 3. Quarto Report Structure and Metadata

- **YAML header**: The metadata block at the top of a Quarto file controls how the document renders. Key fields include `title`, `subtitle`, `author`, and `bibliography`.
- **Global execution options**: Under the `execute:` key, you can set parameters that apply to every code chunk in the document. Setting `echo: true` ensures the source code is displayed alongside its output, which is critical for reproducibility and peer review. You can also suppress package startup messages with `message: false, warning: false`.
- **Figure labels and cross-referencing**: Assigning a chunk label (e.g., `#fig-bmi-income`) allows Quarto to automatically number figures and create clickable cross-references in your text (e.g., `@fig-bmi-income`). This updates numbering dynamically if you rearrange chunks, preventing manual formatting errors.

### 4. Grounding, Limitations, and AI Use

- **Grounding audit**: Every major claim in your report must be traceable to a specific source: a code-generated table, a figure, a citation, or a stated limitation. If a claim cannot be grounded, it should be softened or removed.
- **Avoiding technical jargon traps**: Words like "significant" have strict statistical meanings. In descriptive reporting, avoid causal language (e.g., "X causes Y") and stick to describing relationships or patterns.
- **AI-use documentation**: Because AI likely assisted with code generation or drafting, you must explicitly state which tool was used, what prompts were given, and how you verified the output. This transparency replaces traditional human code review in modern workflows.

## Code from class

### Setting up the report YAML

```yaml
---
title: "NHANES Equity Summary"
format: html
bibliography: references.bib
execute:
  echo: true
  message: false
  warning: false
---
```

`Textbook: [Report Template: NHANES Equity Summary](https://ehsanx.github.io/HDSx/weeks/week10-reporting-publishing/report-template.html)`

This header tells Quarto to render an HTML document, link to a BibTeX bibliography file, and globally display code output. The `message: false` and `warning: false` flags suppress the red tidyverse startup text that clutters reports.

### Displaying tables with `kable()`

```r
library(knitr)

kable(missingness, caption = "Missingness check for key report variables.")
```

`Textbook: [Report Template: NHANES Equity Summary](https://ehsanx.github.io/HDSx/weeks/week10-reporting-publishing/report-template.html)`

Raw R data frame output is difficult for non-technical readers to parse. The `kable()` function converts data frames into clean, formatted tables that integrate smoothly into reports.

### Figure labeling and cross-referencing

````markdown
```{{r #fig-bmi-income}}
# plotting code here
```
```
As shown in `@fig-bmi-income`, mean BMI varies by income group.
````

When you prefix a code chunk with `#fig-` followed by a unique label, Quarto captures the output as a numbered figure. Referencing it in markdown text with `@label` automatically inserts the correct number and updates if the document layout changes.

### Referencing sources with BibTeX

```markdown
The NHANES classroom example is derived from CDC/NCHS NHANES public-use data [@cdc-nhanes].
```

`Textbook: [Citations and Grounding](https://ehsanx.github.io/HDSx/weeks/week10-reporting-publishing/report03-citations-and-grounding.html)`

Citations in Quarto use the `@keyword` syntax. The keyword must exactly match an entry in your `references.bib` file. When rendered, Quarto automatically formats and numbers these citations and generates a reference list at the end of the document.

## Questions

- **Q:** How should we handle the peer review assignment since the discussion board isn't working as expected?
  **A:** The instructor is canceling the peer review submission. Instead, groups should schedule a 30-minute one-on-one meeting via the provided link. The instructor will act as the peer reviewer, walk through your project artifacts, and verify you have everything needed for the final report and presentation. One team member needs to book the slot.

- **Q:** Do we need to specify which AI model we're using in our code comments?
  **A:** You don't need to track the exact auto-switching model (e.g., Haiku vs. GPT-o1), but you must explicitly document that you used an AI assistant, how you prompted it, and how you verified its output. Include an `ai-use-note.md` file or comments showing the original code vs. the AI-modified version.

## Assignments

- [ ] Assignment 9: Reproducible Report — Consolidate project findings into a Quarto report with a table, figure, citations, limitations, grounding audit, and AI-use note.
- [ ] M3 Project Update — Schedule a 30-minute instructor meeting to review project readiness and finalize the presentation/report structure.

## Textbook

- [Week 10: Writing & Publishing Reports](https://ehsanx.github.io/HDSx/weeks/week10-reporting-publishing/): Overview of the shift from slides to reports, dashboard case study, and class objectives.
- [Report Goals](https://ehsanx.github.io/HDSx/weeks/week10-reporting-publishing/report01-overview-and-goals.html): Audience distinction (non-technical vs. technical), scope limits (descriptive only), and the "Definition of Done" checklist.
- [Report Structure](https://ehsanx.github.io/HDSx/weeks/week10-reporting-publishing/report02-report-structure.html): Standard six-part report template (Question, Data source, Methods, Results, Limitations, Reproducibility/AI-use).
- [Report Template: NHANES Equity Summary](https://ehsanx.github.io/HDSx/weeks/week10-reporting-publishing/report-template.html): Runnable Quarto template used as the class foundation, showing YAML setup, `kable()`, figure generation, and limitation statements.
- [Citations and Grounding](https://ehsanx.github.io/HDSx/weeks/week10-reporting-publishing/report03-citations-and-grounding.html): BibTeX workflow, grounding audit methodology, and AI-use verification steps.
- [Assignment 9 and M3](https://ehsanx.github.io/HDSx/weeks/week10-reporting-publishing/report05-assignment-a9-and-m3.html): Submission file structure, rendering instructions, and M3 update note requirements.
- [Assignment 9: Reproducible Report](https://ehsanx.github.io/HDSx/assignments/assignment09-reporting/README.html): Full task list, rubric, and AI-use expectations for the final report deliverable.

---

- prompt: prompt-notes.md @ fae1d38
- prompt-hash: 6b9690e1e746
- model: qwen3.6-35b-a3b (requested: qwen3.6-35b-a3b)
- backend: local (llama-swap)
- inputs: transcript-plaud.md, materials.md
- generated: 2026-11-26
