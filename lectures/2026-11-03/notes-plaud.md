## Summary

Daniel Chen’s lecture moves from course logistics and evaluation expectations to building an NHANES dashboard prototype from a parameterized Quarto analysis. The examples cover filtering and summarizing BMI by survey cycle and income group, refactoring repeated values, and turning those parameters into interactive controls in Shiny or Observable JS (OJS). Throughout, the instructor emphasizes that working code is only a baseline: analysts must verify calculations, document filtering and missing data, communicate the population and limitations accurately, and explain their decisions. AI can assist with coding and writing, but its outputs must be checked against the data and the analyst’s domain knowledge.

## Knowledge Points

### 1. Course logistics and evaluation

- Recent homework grades have been released. Students who received an unexpected zero because of a late submission may request a regrade. Not every homework assignment or component is graded, so students should check the grading information.
- For graded homework, the top four of six assignments count toward the final grade; the two lowest are dropped.
- A working report, figure, table, presentation, or dashboard is the minimum expected result, particularly given how readily AI tools can generate functional code. Grading—especially for presentations and group projects—also assesses whether students can explain their process, justify methodological choices, discuss technical hurdles and changes in approach, and acknowledge limitations.
- Understanding one’s own project and communicating that understanding are important both for the course and in technical job interviews.

### 2. Dashboard prototyping and code organization

- Refactoring static visualization and summary-table code is a useful first step toward interactivity. Put frequently changed values in variables and reuse them in filters, calculations, titles, and labels instead of hard-coding them in several places.
- Parameterized values can include an income group or age bounds. For example, the analysis can change from ages 20–80 to 30–80 without rewriting the filtering logic. Centralizing these values reduces errors and prepares the code for controls such as dropdowns or sliders.
- Check valid parameter values before using them. The NHANES income groups in the example are low, middle, and high. String matching is case-sensitive, so an incorrectly capitalized value can return an empty table. Defensive checks can stop execution for invalid values in a static report.
- After changing a parameter, save and rerun the relevant code. Confirm that the data, tables, figures, titles, and labels all reflect the same selection. If data use numeric codes, display meaningful labels rather than the codes themselves.
- The dashboard starter is used in GitHub Codespaces. The exercise is a prototype rather than a production dashboard; Codespaces port-forwarding limitations make Shiny less suitable for some deployed interactions in that environment.
- Browsers use JavaScript for interactive updates. R and Python Shiny packages abstract much of that JavaScript work. Quarto also supports Observable JS through `{ojs}` code chunks, which run JavaScript in the document without the same backend port-forwarding requirements.

### 3. NHANES filtering, missing data, and population scope

- The example uses an NHANES dataset containing approximately 105,000 rows before filtering. It restricts the analysis to people ages 20–80, inclusive, and focuses on BMI, income group, and survey cycle.
- Missing values may be removed during filtering or handled in summary calculations with `na.rm = TRUE`. Either way, analysts must track where missing data are excluded and report the resulting sample appropriately.
- Calculate the number of observations missing BMI, missing cycle, and missing both. Document these exclusions in the report, figure caption, or presentation. If a curated dataset is exported or reused, clearly state which rows or variables have already been excluded.
- Inclusion and exclusion criteria determine the population represented. The age limits exclude people under 20 and over 80, while missing-value exclusions further narrow the analysis. Explain where excluded observations went and why, and do not generalize beyond the population represented by the retained data.
- Figure captions should clearly state what the data show, how they were filtered, and what limitations apply. Readers often consult figures, titles, and captions before reading the full paper, so captions are an important place to communicate these details. Supporting information can also be placed in an appendix or backup slide.

### 4. Grouped summaries and interactive controls

- The example summarizes BMI by `cycle`, which represents survey periods. With 11 unique cycle values, a cycle-level summary should generally have about 11 rows. The summary includes a count and mean BMI.
- Grouping by both cycle and the three income groups would produce up to 33 rows. That may be unwieldy in a figure or dashboard, so an interactive income selection can show one group at a time, using a selected-income value in place of a fixed category.
- After `group_by()` and `summarize()`, check whether the resulting data remain grouped. Use `ungroup()` or the relevant summary behavior when needed; unintended grouping can affect later calculations.
- Shiny controls can include:
  - **Checkbox groups**, which work well for a small set of options and allow multiple selections.
  - **Dropdowns (`selectInput`)**, which keep longer lists out of the main interface and can support single or multiple selections.
  - **Searchable `selectize` dropdowns**, which are useful for long lists such as states or country codes.
- Preset choices prevent spelling, capitalization, spacing, and formatting mistakes. Give interactive applications a sensible default selection so they do not start with an empty or invalid filter.
- A typical Shiny layout places controls in a sidebar and results—such as plots, tables, or cards—in the main area. Descriptions of the data source, findings, and limitations can appear in explanatory text or an “About” section.
- Static reports can use strict validation that stops execution for invalid values. Interactive dashboards may instead use a safe default or fallback to avoid crashing, but the behavior should be intentional and understandable.
- In Shiny, user selections are accessed through values such as `input$selected_income`; reactive objects are generally called with parentheses, such as `dashboard_summary()`.

### 5. Visualization review

- The example plots mean BMI across survey cycles for a selected income group. Titles should update with the selection, and the same parameter should control both the data filter and the displayed title.
- Review axis scales when comparing charts. A truncated y-axis can make small changes appear large, and changing the y-axis range between groups makes visual comparisons unreliable. Use a consistent scale; a fixed lower bound can help, while starting at zero may make small year-to-year changes harder to see.
- The low-income example’s listed mean BMI values range from 28 to 34, with the highest listed mean in the 2021–2023 cycle. This is an unweighted descriptive summary, not evidence by itself of a meaningful trend.
- The example omits COVID-era cycles. Connecting observations on either side of a multi-year gap can make the interval appear shorter and imply a continuous trend. Check why cycles are absent. Where appropriate, represent missing cycles explicitly—for example, by inserting rows with `NA` values and displaying a break or dotted line—rather than implying continuity.

### 6. Using and checking AI-generated work

- Code that runs without errors is not proof that the analysis is correct. Before prompting an LLM, know basic facts about the data and expected results, such as row counts, categories, missingness, and the approximate number of output rows.
- Check AI-generated code against the intended variables and method. For example, a BMI summary by three income groups should use an appropriate grouping operation and produce roughly three group-level rows, subject to missing values.
- Verify important calculations independently. In the lecture, an LLM’s count of unique cycle values was checked using R’s `distinct()`; both methods returned 11. Investigate discrepancies, and inspect unfamiliar functions rather than accepting them blindly.
- An LLM may choose a different tool or language than expected, or rewrite existing code. Confirm that its approach answers the intended question and uses the correct data and variables.
- When asking an LLM to interpret results, provide verified tables or figures and relevant context: the data source, age range, whether results are weighted, the analysis purpose, and known limitations such as missing cycles. Clearly distinguish descriptive summaries from causal or correlational analyses.
- Ask the model to verify each claim against the supplied evidence. Models may rely on familiar patterns from training data rather than the specific dataset, and may identify trends or relationships that are not present.
- Use precise statistical language. Do not claim causation, correlation, or statistical significance without appropriate evidence. For descriptive results, cautious statements about observed values or ranges may be more appropriate than claims of a meaningful trend.
- Draft an explanation of the results before asking an LLM to revise it. Review and edit generated writing for accuracy, relevance, and the writer’s own voice rather than passing it along unedited. AI-assisted work may involve less code writing but more prompting, reading, and checking.
- When describing the example, clarify that it uses a preprocessed NHANES dataset and is unweighted. Do not generalize it to the entire U.S. population or another population, such as Canada, without evidence that supports that scope.

### 7. Group-project logistics

- A student asked about switching groups and obtaining access to a project repository. The instructor could not add the student directly because it was not his repository; other group members with access may be able to add them.
- Milestone 2 had not been graded at the time of the discussion, and the student said nothing had been submitted. No resolution to the repository-access issue was confirmed.

## Assignments

- [ ] Review recent homework grades and contact the instructor about any late submission that may need regrading.
- [ ] Copy the dashboard starter into the submissions folder and work in `dashboard.qmd`.
- [ ] Refactor the analysis by placing adjustable filters in clear variables and reusing them in calculations, tables, figures, titles, and labels.
- [ ] Implement and verify the age, income, and missing-value filters. Track and document the exclusions, including missing BMI, missing cycle, and observations missing both.
- [ ] Verify the number of unique cycle values independently and check that grouped summaries have the expected rows and calculations.
- [ ] Build or review an interactive income-group control using Shiny or, where appropriate, Observable JS/OJS. Consider suitable defaults and input validation.
- [ ] Review figures for misleading axis ranges and missing cycles; use consistent scales and represent gaps where appropriate.
- [ ] Provide an example audience, research question, and result in the dashboard prototype. Clearly state the population represented and the analysis limitations.
- [ ] When using an LLM, provide verified results and relevant context, then check and edit its code and descriptions for accuracy, appropriate scope, and voice.
- [ ] Follow up with group members about repository access if needed.
