> Date Time: 2026-10-27 10:51:16
>
> Location: [Insert Location]
>
> Instructor: Daniel Chen

## Summary

The lecture focuses on best practices and security considerations when using AI coding assistants and Large Language Models (LLMs) (such as Claude and ChatGPT) for statistical data analysis in R, specifically using the NHANES dataset. Instructor Daniel Chen demonstrates development environment management (VS Code Dev Containers, Quarto, and Typst), structured prompt engineering, and rigorous code verification. Key topics include data wrangling, missing data detection and handling, cohort definition and flow documentation, constructing and formatting standard "Table One" baseline demographic summaries (stratified by variables such as income group), statistical interpretation (avoiding causal overreach and addressing survey weights), distribution checks (mean, standard deviation, median, IQR), and structured AI-driven code auditing across correctness, interpretation, data stewardship, and reproducibility.

## Knowledge Points

### 1. Development Environment, Tooling, and Security

* **VS Code Dev Containers and Workspace Trust**
  - Launching a Codespace or Dev Container requires selecting "Trust Folder and Continue" to avoid restricted mode, which disables syntax highlighting and extension functionality.
  - Environment stability is improved by hardpinning specific package and extension versions rather than fetching unverified updates on startup.
  - Claude and LLMs can be prompted with precise error logs to diagnose container and configuration issues.
* **Document and PDF Rendering with Quarto and Typst**
  - Use `quarto render` rather than `quarto preview` to ensure a clean, top-to-bottom build.
  - Using Typst for PDF rendering provides enhanced features (e.g., native emoji support) compared to standard LaTeX workflows.
  - An integrated PDF viewer extension enables generated documents to display directly within VS Code rather than opening as raw HTML.
* **Data Privacy, Governance, and Security with LLMs**
  - LLMs can generate and execute code that interacts with local files; built-in confirmation prompts ("Can I run this code?") serve as safeguards against unintended data exposure.
  - Regulated settings (e.g., healthcare institutions) often restrict public commercial APIs in favor of isolated, private enterprise deployments with strict legal agreements preventing training on proprietary data.

### 2. Prompting Strategies, LLM Mechanics, and Code Auditing

* **Context Provision and Specificity**
  - Vague prompts yield poor code or generic prose with placeholders. Prompts should provide exact data frame names (e.g., `analysis_df`), specific variable names, and explicit structure requirements.
  - LLMs do not inherently know runtime or console outputs; pasting raw summary tables directly into the prompt enables accurate interpretation without triggering unreviewed code execution.
* **LLM Knowledge Priors vs. Data Reality**
  - LLMs leverage broad internal training data on public datasets like NHANES (correctly identifying capitalization or common variables), but they may hallucinate column names on proprietary data or fail to recognize intentional data modifications (e.g., flipped relationships).
  - Analysts must review generated code critically, verifying that natural language instructions match logical operators (e.g., `>= 20 & <= 80` vs. `> 20 & < 80`).
* **Context Windows, Conversational Turns, and Cost Efficiency**
  - Each interaction in an LLM chat constitutes a "turn." Models reread the entire context history on every turn rather than maintaining stateful memory.
  - Long chat histories lead to context drift and linearly increasing token costs. Starting fresh sessions (e.g., via `/clear`) isolates relevant `.qmd` files and prevents code contamination.
* **Structured Multi-Criteria Code Auditing**
  - Rather than open-ended questions, structured prompts should direct the model to audit code across four criteria:
    - **Correctness:** Logic errors, edge cases, and mapping discrepancies between code and descriptions.
    - **Interpretation:** Mislabeling metrics (e.g., labeling `var()` as `SD`) or drawing unsupported conclusions.
    - **Data Stewardship:** Preserving data integrity, avoiding indiscriminate row dropping, and respecting privacy.
    - **Reproducibility:** Clean, top-to-bottom script execution.

### 3. Data Exploration, Cohort Selection, and Missing Data

* **Initial Inspection and Cohort Filtering**
  - The initial NHANES dataset contains ~105,000 rows and 18 columns, explored via `glimpse()`.
  - Filtering for specific cohorts (e.g., adults aged 20–80) reduces the sample significantly (e.g., to ~57,000 rows in `analysis_df`). Health research requires transparent documentation and flow tracking for all inclusion/exclusion criteria.
* **Identifying and Cleaning Missing Values**
  - In R, true missing values are represented as `NA`. String literals (`"NA"`), empty strings, or numerical missing codes (e.g., `99` for BMI or income in survey codebooks) must be explicitly recoded to `NA`.
  - The R function `filter()` automatically drops `NA` rows for the evaluated condition, but does not remove `NA`s in un-filtered columns.
* **Missingness Mechanics and Denominator Accuracy**
  - AI-generated missingness calculations often sum `is.na()` booleans across columns.
  - Calculated missingness percentages must use the appropriate denominator (e.g., the filtered `analysis_df` cohort vs. the baseline dataset).
  - Avoid global missing-data drops (e.g., `na.omit()` at the top of a script) so that baseline missingness patterns can be analyzed and reported downstream.

### 4. Demographic Tables ("Table One") and Summary Statistics

* **Purpose and Structure of "Table One"**
  - "Table One" describes the baseline demographic profile of a study cohort, reporting non-missing counts ($N$), central tendencies, and spreads across stratified groups (e.g., income groups).
  - Publication-ready tables can be generated and styled using packages like `knitr::kable()`, `gt`, or `tableone`.
* **Summary Functions and Formatting Helpers**
  - Continuous variables (e.g., age, BMI) are commonly reported as mean and standard deviation via custom formatting helpers (e.g., a `mean_sd` function returning `"mean (sd)"` formatted to one decimal place).
  - When aggregating summary statistics, pass `na.rm = TRUE` to avoid missing output values, while remaining aware that silent dropping requires prior missingness documentation.
* **Tidyverse Conventions and Categorical Factor Ordering**
  - Preferred R workflow utilizes `group_by()` followed by `summarize()`.
  - Categorical variables must be converted to factors using `mutate()` to enforce logical ordering (e.g., low $\rightarrow$ medium $\rightarrow$ high) rather than alphabetical sorting.
  - Documenting expected table structures (number of rows, expected levels) prior to code execution aids in rapid verification.

### 5. Statistical Principles, Interpretation, and EDA

* **Correlation vs. Causation and Survey Weights**
  - Regression models, p-values, and summary figures do not establish causality; causal claims require specific experimental or robust quasi-experimental study designs.
  - Unweighted analyses simplify calculations but omit complex survey design factors, limiting the generalizability of findings.
* **Mean, Standard Deviation, Median, and IQR**
  - Standard deviation describes spread around the mean but does not capture skewness or non-normality.
  - When datasets contain heavy tails or outliers, median and Interquartile Range (IQR) should be evaluated alongside mean and SD. Noticeable differences between the mean and median signal distribution skew.
  - Exploratory Data Analysis (EDA) should include visual distribution checks (histograms, density plots, boxplots) alongside summary tables.
* **Limits of Generalizability and Reporting**
  - Results from specific samples (e.g., U.S. NHANES data) cannot be extrapolated to external populations (e.g., Canada) or across distinct historical time periods without methodological adjustments.
  - Minor descriptive differences between sample subgroups should not be reported as conclusive differences without formal hypothesis testing.

### 6. Workflow Reproducibility and Version Control

* **End-to-End Reproducibility**
  - Analytical pipelines must run cleanly from top to bottom. Verification requires clearing the workspace / restarting the R session and executing all cells sequentially or rendering to HTML/PDF.
* **Version Control**
  - Regular staging, committing, and pushing to Git ensures code integrity, transparent collaboration, and traceable project milestones.

## Questions

- [Insert Question/Confusion]

## Assignments

- [ ] 1. Complete and submit Assignment 6 via URL submission on Canvas.
- [ ] 2. Complete Milestone 2, filtering project data and generating summary/demographic tables based on the Milestone 1 proposal.
- [ ] 3. Delete and recreate the codespace environment to synchronize updates and verify document rendering (HTML/PDF).
- [ ] 4. Open the starter Quarto file containing planted errors (`planted error starter QMD` / `demo.qmd`) and execute all code cells.
- [ ] 5. Run a structured prompt in a clean AI chat session instructing the model to audit the document across correctness, interpretation, data stewardship, and reproducibility.
- [ ] 6. Create an unweighted Table One-style demographic summary from `analysis_df` (adults aged 20–80) grouped by income group and at least one additional variable using `group_by()` and `summarize()`.
- [ ] 7. Implement a `mean_sd` helper function formatting continuous variables as `"value (sd)"` to one decimal place, ensuring `na.rm = TRUE` is handled correctly.
- [ ] 8. Verify and enforce logical factor ordering for categorical variables (e.g., income tiers as low, medium, high) using `mutate()` and `factor()`.
- [ ] 9. Generate exploratory distribution plots (histograms, boxplots) and calculate median/IQR to evaluate skewness and outliers for continuous variables.
- [ ] 10. Audit filtering boundary logic (`age >= 20 & age <= 80`), denominator counts, and missingness calculations across all tables.
- [ ] 11. Write non-overreaching written interpretations for all tables and figures, clearly documenting sample limitations and exclusions.
- [ ] 12. Stage, commit, and push clean, reproducible analysis code to the Git repository.
- [ ] 13. If enrolled in Group 2 or Group 5, contact instructor Daniel Chen regarding group reassignments.
