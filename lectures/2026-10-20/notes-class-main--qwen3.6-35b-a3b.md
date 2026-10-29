# Data Visualization with ggplot2 and AI-Assisted Auditing

Instructor: Daniel Chen

## Summary

This session introduced the fundamentals of data visualization in R using `ggplot2`, emphasizing how to construct, audit, and refine plots to accurately represent health datasets. The instructor covered the grammar of graphics, explaining how data, aesthetic mappings, geometries, scales, and labels combine to form a coherent visual claim. A major focus was placed on common pitfalls in health data visualization, particularly overplotting and silent missing value removal. Students learned how to use transparency (`alpha`) to reveal data density and how to interpret warnings about dropped rows when plotting.

The class shifted from basic scatter plots to more complex visualizations by incorporating continuous proxies like BMI, coloring points by categorical variables (e.g., gender), and using faceting to compare subgroups across income levels. The instructor demonstrated an AI-augmented workflow, prompting tools to generate count summaries and reshape data with `pivot_wider()`, while stressing that students must actively audit every AI output for column name accuracy, missingness handling, and appropriate axis scales. The session concluded with practical guidance on avoiding misleading visualizations, such as truncated axes and unreported data exclusions, and outlined expectations for the upcoming visualization assignment and project proposal.

## Knowledge Points

### 1. The Grammar of `ggplot2`

- **`ggplot()`**: The core function for building visualizations in the tidyverse. It implements the Grammar of Graphics, which treats plots as layered constructs.
- **Mapping (`aes`)**: Short for aesthetics. This argument tells `ggplot` which dataframe columns to assign to visual properties like `x`, `y`, `color`, `size`, or `shape`.
- **Geometry (`geom_*`)**: Functions that determine the actual shape drawn on the plot. For example, `geom_point()` creates scatter plots, while `geom_line()` connects summary statistics. The geometry is added using a `+` operator, layering it onto the base plot.
- **Labels & Theme (`labs`, `theme_minimal`)**: Layers that control titles, axis units, subtitles, captions, and overall styling. Labels make plots self-documenting; themes control non-data ink like grid lines and fonts.

### 2. Handling Overplotting & Density

- **Overplotting**: Occurs when too many data points overlap on a single plot, obscuring distribution and density. It makes it impossible to tell if a cluster represents 15 or 1,000 observations.
- **Alpha Transparency**: The `alpha` parameter in `geom_point()` controls point opacity (0 = fully transparent, 1 = fully opaque). Setting `alpha = 0.2` allows overlapping points to blend; darker regions indicate higher observation density, revealing underlying patterns without hiding data.

### 3. Silent Missing Values in Plots

- Unlike aggregation functions that explicitly require `na.rm = TRUE` to handle `NA` values, `ggplot()` automatically drops any row containing a missing value in a mapped aesthetic.
- **Warning message**: R prints a red warning stating how many rows were removed (e.g., "removed 1690 rows"). This is not an error; the plot still renders. However, students must proactively check missingness counts rather than assuming the plot shows the full dataset.

### 4. Working with Multiple Variables

- **Coloring by categorical variables**: Adding `color = Variable` inside `aes()` splits points by category. This is useful for comparing subgroups (e.g., gender) on a single scatter plot.
- **Faceting**: `facet_wrap(~ Variable)` splits the plot into separate panels based on a categorical variable. This preserves continuous axes while isolating groups, preventing visual crowding when comparing multiple categories.
- **`count()` function**: A tidyverse shortcut for `group_by() + summarise(n = n())`. It rapidly tallies observations by one or more categorical variables, making it easy to verify visual impressions numerically.
- **`pivot_wider()`**: Reshapes data from long to wide format. For example, converting a single "Gender" column with rows "Male" and "Female" into separate columns, which can improve table readability in reports or dashboards.

### 5. Survey Weights vs. Unweighted Data

- **Weighted data**: Adjusts raw observations to reflect population demographics, correcting for survey design and non-response bias.
- **Unweighted data**: Summarizes only the observed records in the dataset. Classroom demonstrations and initial exploratory plots typically use unweighted data. Applying weights requires specific survey packages and explicit coding; default plots do not apply them.

### 6. Avoiding Misleading Visualizations

- **Axis truncation**: Starting a y-axis above zero exaggerates minor differences, making flat trends appear dramatic. Honest visualization either starts at zero or explicitly justifies the truncation in the caption.
- **Hidden small cell counts**: Groups with very few observations can be visually drowned out or misleadingly plotted alongside large groups. Filter these out (`n >= 30`) or annotate them visibly.
- **Silent exclusions**: Dropping rows due to missing data, cohort restrictions, or low counts must be disclosed in the subtitle or caption. Omitting this information misleads readers about data completeness.
- **AI prompting discipline**: Provide concrete variable names, data types, and explicit constraints (e.g., "unweighted," "no smoothing," "include units"). Request smaller, specific code chunks to make auditing easier, and always verify AI output against `glimpse()` and missingness checks.

## Code from class

### Loading the dataset and creating a baseline scatter plot

Textbook: [Grammar of a ggplot, and Your First Plot](https://ehsanx.github.io/HDSx/weeks/week06-visualization/viz02-grammar-and-first-plot.html)

```r
library(tidyverse)

nhanes <- read_csv("examples/nhanes-equity/data/nhanes_equity_v6.csv", show_col_types = FALSE)

ggplot(nhanes, aes(x = Age, y = Weight)) +
  geom_point(alpha = 0.2) +
  labs(
    title = "Weight by age, NHANES Health Equity classroom dataset",
    subtitle = "One point per record; unweighted, descriptive only",
    x = "Age (years)",
    y = "Weight (kg)"
  ) +
  theme_minimal()
```

The instructor demonstrated building the plot layer by layer. Starting with `ggplot()` and `aes()` produces a blank canvas with axes. Adding `geom_point()` draws the observations. The `alpha = 0.2` argument was applied immediately to address overplotting, allowing density to show through color intensity.

### Exploring age distribution and overplotting

```r
nhanes |>
  filter(Age >= 80) |>
  count(Age)
```

Running this revealed that the dataset's age range caps at 85. When plotted, this concentration caused severe overplotting along the x-axis, demonstrating why continuous variables sometimes need binning or faceting for clearer visualization.

### AI-assisted counting and reshaping income/gender data

```r
# AI-generated code during class
nhanes |>
  count(Gender, IncomeGroup) |>
  pivot_wider(names_from = Gender, values_from = n)
```

The instructor prompted the AI assistant to generate a cross-tabulation. `count()` tallied observations by gender and income group. `pivot_wider()` transformed the long-format output into wide-format columns for easier reporting. The instructor emphasized that smaller AI-generated chunks are easier to audit than monolithic scripts.

### Faceting by categorical variables

```r
ggplot(nhanes, aes(x = Age, y = Weight)) +
  geom_point(alpha = 0.1) +
  facet_wrap(~ IncomeGroup) +
  labs(title = "Weight by age, faceted by income group", x = "Age (years)", y = "Weight (kg)") +
  theme_minimal()
```

Facetting splits the scatter plot into separate panels for each income group. This approach preserves the continuous nature of age and weight while allowing side-by-side comparison of demographic subgroups, reducing visual clutter compared to relying solely on color mapping.

### What went wrong live

- **Missing run buttons & syntax highlighting**: The instructor initially pasted code into a standard Markdown file (`.md`) instead of a Quarto file (`.qmd`). This prevented the cell execution buttons from appearing and caused poor syntax highlighting. Fixed by creating a new `.qmd` file.
- **Plot pane not rendering**: The RStudio/VS Code plot viewer failed to display the figure in the expected side panel. The instructor bypassed this by using the standard Quarto render workflow and confirming output in the console.
- **Initial `facet_wrap` syntax error**: A typo when typing the faceting formula caused an immediate error. The instructor corrected the syntax on the fly, demonstrating real-time debugging during live demos.

## Questions

- **Q:** How can BMI be incorporated into the scatter plot instead of raw weight, and why would that be useful?
  **A:** Replace `y = Weight` with `y = BMI` inside `aes()`. BMI is a continuous proxy that standardizes weight relative to height, making it a more physiologically relevant metric for comparing body composition across individuals of different statures. While imperfect for certain populations (e.g., athletes), it provides a standardized measure for general population health data.

- **Q:** How do you visualize a third categorical variable (like income group) without losing the color mapping for gender, and how can you prove what you see in the plot?
  **A:** Use `facet_wrap(~ IncomeGroup)` to create separate panels for each income level while keeping `color = Gender` active. To verify visual impressions numerically, use `count(Gender, IncomeGroup)` to generate exact tallies. This prevents overreliance on potentially misleading density patterns caused by overplotting.

- **Q:** Why did the COVID years (2019–2021) disappear from a time-series BMI plot, and how should they be handled visually?
  **A:** The dataset applied a filter requiring `n >= 30` per group to satisfy statistical assumptions. During the pandemic, data collection dropped below this threshold, silently removing those years. To handle this honestly, either keep the years but draw a dotted line to indicate missing data, explicitly note the exclusion in the caption, or adjust the filter threshold while documenting the limitation.

## Assignments

- [ ] Assignment 5: Visualization Audit (individual due next Monday)
- [ ] Milestone 1: Group Project Proposal (due next Monday)

## Textbook

- [viz02 — Grammar of a ggplot, and Your First Plot](https://ehsanx.github.io/HDSx/weeks/week06-visualization/viz02-grammar-and-first-plot.html): Provided the exact baseline scatter plot code, alpha transparency usage, and the five-part grammar framework demonstrated in class.
- [viz03 — Worked Example: Descriptive BMI Visualization](https://ehsanx.github.io/HDSx/weeks/week06-visualization/viz03-worked-example.html): Referenced for the pattern of filtering missing values, computing descriptive summaries, and writing limitation-aware captions.
- [viz04 — How a Plot Can Mislead](https://ehsanx.github.io/HDSx/weeks/week06-visualization/viz04-misleading-design.html): Supplied the audit categories (truncated axes, silent missingness, hidden small-cell counts) that structured the class discussion on visualization ethics and AI auditing.
- [viz05 — AI Prompts You Can Defend](https://ehsanx.github.io/HDSx/weeks/week06-visualization/viz05-ai-prompts-and-audit.html): Outlined the prompting discipline taught during class: providing variable names, data types, explicit constraints, and requesting small code chunks for easier verification.

---

- prompt: prompt-notes.md @ fae1d38
- prompt-hash: 6b9690e1e746
- model: qwen3.6-35b-a3b (requested: qwen3.6-35b-a3b)
- backend: local (llama-swap)
- inputs: transcript-plaud.md, materials.md
- generated: 2026-10-28
