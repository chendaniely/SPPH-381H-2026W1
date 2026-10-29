> Date Time: 2026-10-20 11:03:55
>
> Location: Location
>
> Instructor: Daniel Chen

## Summary

This lecture introduces and progressively develops data visualization principles and practical implementation using R's `ggplot2` package with the NHANES dataset. Daniel Chen outlines the interactive, participation-focused class structure—mirroring modern AI-assisted technical interviews—and reviews course logistics and upcoming deliverables. The session then builds through the Grammar of Graphics syntax, overplotting solutions, missing data handling, BMI as a derived variable, encoding categorical variables via color and faceting, AI-assisted incremental coding, data reshaping, survey weighting, misleading visualization practices, and strategies for making figures trustworthy and self-documenting.

---

## Knowledge Points

### 1. Course Logistics and Technical Interview Pedagogy

- **Interactive Class Format and AI-Assisted Workflows**
  - The session incorporates audience participation incentivized by t-shirt giveaways to simulate modern technical interviews.
  - Modern technical interviews increasingly provide candidates with an AI coding harness (e.g., GitHub Copilot) and evaluate how candidates interact with the tool, formulate questions, and reason through exploratory tasks rather than memorizing raw syntax.
- **Deadlines and Project Milestones**
  - Assignment 4 was due prior to this session on 2026-10-19.
  - Individual Assignment 5 (focused on data visualization) is due Monday, 2026-10-27.
  - Milestone 1 for the collaborative group project (planning and setup) is also due Monday, 2026-10-27.
- **Office Hours**
  - Office hours are on the third floor in front of the elevator. From the stairs, pass the double doors on the right; from the elevator, walk slightly to the left.

---

### 2. Programming Concepts and Data Storage Formats

- **Cross-Language Data Science Concepts**
  - Prior topics covered core R, version control, group collaboration, and an introduction to Python.
  - Development environments such as VS Code accommodate multiple languages; core data manipulation and visualization concepts remain consistent across languages, making translation straightforward with AI tools once foundational principles are understood.
- **File Formats: CSV vs. RDS and Statistical Software Formats**
  - `.csv` files are plain-text formats viewable in standard spreadsheet software (Google Sheets, Excel).
  - `.rds` files are native R memory objects serialized to disk, offering faster load times and smaller file footprints.
  - R includes interoperability libraries capable of reading proprietary formats from SAS and Stata.
- **Quarto (.qmd) vs. Standard Markdown (.md)**
  - Quarto Markdown (`.qmd`) files support code chunk execution, interactive run-cell buttons, and enhanced syntax highlighting compared to standard `.md` files.

---

### 3. Grammar of Graphics and `ggplot2` Fundamentals

- **The `ggplot()` Base Function and Piping**
  - `ggplot2` implements the Grammar of Graphics framework in R.
  - Calling `ggplot()` alone produces a blank canvas; layers are added incrementally.
  - The first argument is typically the data frame (e.g., NHANES), integrating seamlessly with the tidyverse pipe operator (`|>`) for smooth transitions from data cleaning into plotting.
- **Aesthetic Mapping (`aes()`)**
  - `aes()` maps data frame columns to visual properties (e.g., `x = age`, `y = weight`), establishing coordinate axes.
- **Geometric Objects (`geom_*`)**
  - `geom_point()` — scatter plots (relationships between two continuous variables)
  - `geom_smooth()` — smoothed trend lines
  - `geom_histogram()` — histograms
  - `geom_boxplot()` — box plots (suitable for categorical comparisons)
  - `geom_line()` — line graphs
  - `geom_sf()` — spatial map figures

---

### 4. Overplotting and Mitigation

- Overplotting occurs when numerous data points overlap heavily, obscuring point density and distribution (e.g., thousands of observations concentrated at specific age values like 80–85).
- Primary mitigation: adjust the `alpha` parameter in `geom_point()` to control transparency so darker regions visually indicate higher density.
- Additional strategies: jittering, alternative plot types (e.g., box plots for categorical comparisons), and sub-analyses to verify visual impressions numerically.

---

### 5. Handling Missing Data in Visualizations

- Missing values in plotted variables cause `ggplot2` to drop rows and display an informational warning (e.g., removing 1,690 rows containing missing values).
- Unlike `group_by()` + `summarize()` where missingness returns explicit `NA`s (requiring `na.rm = TRUE`), visualization functions silently omit points because coordinates cannot be plotted without valid values on both axes.
- Adding variables (e.g., gender) increases excluded rows; noted change from ~1,690 missing to ~9,000 missing after adding gender.
- Analysts must inspect and account for missingness rather than ignoring non-fatal console messages, especially with clinical or research data.
- Non-random missingness (e.g., complete absence of a demographic group) can indicate sampling bias, flawed data collection, or data merging errors.
- Columns where a high percentage (e.g., 90%) of values are `NA` may need to be excluded from primary analyses or restricted to subgroup studies.
- Missing data handling decisions should be clearly documented in figure captions or main text.

---

### 6. Best Practices for Data Visualization and Labeling

- **Self-Documenting Figures**
  - Figures should be self-contained and interpretable independently without requiring adjacent body text.
  - Use the `labs()` layer for `title`, `subtitle`, `x`, `y` labels, and optional `theme_minimal()`.
  - By statistical convention, relationships are titled "Y by X" (dependent variable vs. independent variable).
  - Axis titles must explicitly include units (e.g., kilograms for weight, years for age).
  - Data source provenance (e.g., NHANES) should appear in the title, subtitle, or footnotes.
  - Key conclusions (e.g., "2,000 more females in the low-income group") should be embedded directly within the figure so readers can quickly interpret the takeaway.
- **Evaluating Figures from the Audience's Perspective**
  - The instructor cautioned against the "IKEA effect," in which people overvalue work they created; reviewing a figure as an outside reader can reveal unclear omissions, labels, or presentation choices.

---

### 7. Critical Use of AI and LLMs in Data Analysis

- **Limitations of LLMs in Image and Plot Interpretation**
  - Multimodal LLMs may exhibit bias by relying on prior training data rather than verifying actual visual data.
  - Experiments demonstrated that LLMs hallucinated expected real-world correlations rather than actual plotted inverted trends when given familiar datasets with deliberately inverted relationships.
  - Human analysts must critically interpret their own plots, understand data nuances, and provide narrative context rather than relying passively on automated AI interpretations.
- **Incremental Prompting for Code Generation**
  - Prompting with small, specific questions yields manageable code chunks that are easier to read, review, and understand.
  - Relying on AI to generate entire assignments without step-by-step engagement hinders data understanding and critical exploration.
  - Common visual adjustments (legend placement, grid line removal, theme changes) can be delegated to LLMs; analysts should focus on conceptual decisions (variables, encodings, standardizations).
- **LLM Tooling and Costs**
  - Claude Code functions similarly to GitHub Copilot while displaying real-time token and query costs (~$0.25 per query); monthly API costs can accumulate rapidly, illustrating sustainability challenges for subscription-based pricing.
- **Providing Context in Prompts**
  - Supply the actual dataset rather than only an image; specify variable and column names, figure type, data types, and subgroup filters.
  - An AI tool may generate usable ggplot code while unaware of earlier data-processing decisions; the analyst must supply that context and take responsibility for titles, labels, and explanations of limitations.

---

### 8. BMI as a Derived Variable

- BMI is a function of weight and height; it is continuous and suitable as a scatter plot y-axis variable.
- Using BMI standardizes comparisons by accounting for height (e.g., high weight is reasonable for a very tall individual but less so for a shorter one).
- BMI is a widely used proxy in general population analyses but has known limitations, especially for athletes, because muscle mass affects weight without reflecting adiposity.
- Switching from weight to BMI alters the figure's shape: previously stronger patterns may flatten when height is accounted for, showing less dramatic trends because height information is added, changing visual relationships.
- Any transformation has pros and cons; analysts must evaluate whether standardization helps or hinders interpretation for the task at hand.

---

### 9. Handling Categorical Variables in Scatter Plots

- **Color Encoding**
  - Map categorical variables (e.g., gender) to color via `color = gender` inside `aes()` to reveal separation or differences between categories.
  - Overplotting complicates conclusions; apparent differences (e.g., more points of one color in a region) may be misleading without quantification.
- **Faceting**
  - `facet_wrap()` — splits by a single categorical variable.
  - `facet_grid()` — two-dimensional faceting across two categorical variables.
  - Faceting by income group (low, medium, high) allows pattern comparison across categories while retaining color encoding for additional variables.

---

### 10. Continuous Variables and Binning

- Continuous variables suitable for scatter plots include PIR, waist, weight, and MEC.
- Continuous variables can be binned into categories (e.g., low, medium, high income), facilitating categorical analyses and faceting, though binning may lose granularity.
- Income groups often derive from continuous household income values later categorized for analysis.

---

### 11. Validating Visual Impressions with Summary Statistics

- When visual overplotting suggests differences (e.g., more females in a low-income facet), conduct numerical summaries to validate.
- **`count()` function** simplifies frequency calculations; under the hood it performs `group_by()` + `summarize(n = n())`.
- Frequency distributions or counts by category provide concrete evidence that can be reported as tables, numeric annotations, or figure subtitles.
- **NHANES finding:** High-income groups show roughly equal gender distributions; low-income groups display a notable disparity of approximately 2,000 more female than male observations.

---

### 12. Data Reshaping: Long vs. Wide Format

- **`pivot_wider()`** reshapes data by transforming categorical values into distinct columns (e.g., turning gender values into separate male/female columns per income group row), similar to Excel pivot tables. Reshaped wide tables may omit missing counts by default unless explicitly configured.
- **`pivot_longer()`** performs the inverse transformation.
- **Tidy/Long Format:** Required for `ggplot2`, which needs distinct variable columns (e.g., a single `gender` column) to map aesthetic attributes.
- **Wide Format:** More space-efficient and readable for summary tables in reports or manuscripts.

---

### 13. Survey Data Characteristics and Weighting

- **Weighted vs. Unweighted Data**
  - Random sampling rarely yields exact demographic proportions matching the general population across income, gender, race, or time of day sampled.
  - Census data is frequently used to reweight sample data by boosting counts of underrepresented demographics.
  - Analysts must be explicit about whether they are analyzing raw unweighted data or weighted data transformed to represent the actual population.
- **Standardization and Derived Metrics**
  - Standardized metrics (such as BMI) combine multiple variables to provide meaningful proxies in health analyses.

---

### 14. Misleading Visualization Practices

- **Axis Truncation and Zooming**
  - Truncating or manually zooming the y-axis rather than starting at zero can visually exaggerate minor fluctuations (e.g., making a relatively flat mean BMI trend appear as a steep, alarming increase over time).
  - This distortion is common in public communications and marketing.
  - Not every axis must start at zero (e.g., zero BMI may not be meaningful), but truncation should not be used to exaggerate relationships that are not genuinely present.
- **Log Scales**
  - When values span several orders of magnitude, a linear scale can make large counts overwhelm smaller ones; a log scale may help but can be harder for a general audience to interpret.
  - Alternatives include splitting lower and higher values or using facets; the choice should reflect the intended audience and the story the figure conveys.

---

### 15. Checking Data for Missing Time Periods and External Influences

- **Detecting Omitted Years**
  - A plotted figure may omit years (e.g., 2019–2021 including COVID years) without clearly indicating the gap.
  - Omissions can result from data-processing decisions (e.g., filtering groups below a count threshold of ~30, a common but simplified rule of thumb in health analyses).
  - COVID-era data may be excluded or marked because unusual conditions and confounding factors make interpretation difficult.
  - Inspect the data directly (e.g., examine unique values or counts of a `cycle` variable) rather than relying only on the plot.
- **Considering External Factors and Confounding**
  - Data should not be treated blindly as unaffected by outside events. Consider whether external factors (e.g., COVID-19) cause data to behave differently during particular periods.
  - Omitting COVID-era observations can leave a model without values it later needs to handle; including them without adjustment can also cause poor performance. The appropriate treatment must be made explicit.
- **Making Gaps Visible in Figures**
  - Approaches include facets to separate plot portions, a jagged break in the axis, or retaining the omitted period and representing it with a dotted line.
  - A visible dotted line paired with a clear note about filtering criteria helps a figure communicate its limitations even when viewed independently.

---

### 16. Course Approach: Thinking Over Coding

- The course prioritizes conceptual thinking about data and visualization choices over coding mechanics; LLMs can implement code details.
- Students are encouraged to describe desired outcomes and encodings in plain language, letting AI generate the necessary code.
- Documenting prompts used to generate code is required in homework; a concise summary of what was asked is acceptable rather than a full transcript, but enough detail should be recorded to reproduce the code.

---

## Questions

- [Insert Question/Confusion]

---

## Assignments

- [ ] 1. Complete and submit Individual Assignment 5 on data visualization by Monday, 2026-10-27.
- [ ] 2. Complete and submit Milestone 1 (planning phase) for the group project by Monday, 2026-10-27; explore the dataset, consider the analytical problem and expected findings, and confirm all group members can access and load the data.
- [ ] 3. Recreate the original weight-based scatter plot and then switch the y-axis to BMI; adjust the title and axis labels to reflect BMI. Compare the shapes of both plots and document observed differences, noting potential reasons (standardization by height).
- [ ] 4. Add gender to the BMI scatter plot via color encoding; assess overplotting and propose at least two visual adjustments (e.g., reduce alpha, jitter, increase point size) for clarity.
- [ ] 5. Facet the BMI scatter plot by income group (low, medium/normal, high) using `facet_wrap()` or `facet_grid()`; interpret similarities and differences across facets.
- [ ] 6. Quantify gender composition within each income group using frequency distributions or counts; report results in a table and optionally annotate or subtitle the faceted plot with key findings.
- [ ] 7. Identify continuous variables in the dataset (e.g., PIR, waist, weight, MEC) and propose at least one alternative visualization (scatter or box plot) incorporating a categorical variable.
- [ ] 8. Investigate missing data impact when adding variables (e.g., gender): compute missing counts before and after adding the variable; document implications and propose handling strategies for NAs.
- [ ] 9. Practice reshaping datasets using `pivot_wider()` and `pivot_longer()` to switch between reporting table layouts and tidy formats suitable for `ggplot2`.
- [ ] 10. Review current visualization examples to identify anomalies or misleading features (e.g., truncated y-axis, omitted years, filtering effects); make limitations clear in the visualization.
- [ ] 11. When working with datasets and figures, check for missing years and filtering effects, consider external factors such as COVID-19, and represent gaps explicitly in visualizations.
- [ ] 12. Draft plain-language prompts for an LLM to perform visual tweaks (legend placement, grid line removal, theme adjustments), focusing on outcome descriptions rather than code specifics.
- [ ] 13. Document the AI prompts used to generate code in homework; a concise summary of prompts and relevant back-and-forth is acceptable; a full transcript is not required.
