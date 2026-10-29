# Data Visualization with ggplot2: Building, Reading and Auditing Plots

Instructor: Daniel Chen

## Summary

This Week 6 session introduced data visualization in R with `ggplot2`, using the NHANES Health Equity classroom dataset. The class was run like a modern technical interview. In those interviews the candidate works with an AI coding agent, and the interviewer cares less about the code than about how the candidate reasons. Students were asked questions in front of the class, with T-shirts as the prize, and the instructor kept steering them away from code and toward the data: which variables to plot, why, what they expected to see, and how they would check it.

The first half built a scatter plot of weight by age one layer at a time. From that plot the class covered the grammar of `ggplot()`: the data, the `aes()` mapping, `geom_*` layers, `labs()` and themes. It also covered overplotting and transparency (`alpha`), and the warning ggplot prints when it silently drops rows with missing values. In a live discussion the class switched the y-axis to BMI, coloured the points by gender, and split the plot into panels by income group. The instructor then used Claude Code, which works much like Copilot, to produce a table of gender-by-income-group counts. That table confirmed a pattern that was hard to see in an overplotted figure.

The second half covered ways a plot can mislead. The class read through the textbook's mean-BMI-by-income-group plot. Its y-axis is zoomed in so that a nearly flat trend looks like a steep rise. It also quietly drops the COVID-era NHANES cycles because of an `n >= 30` filter applied earlier in the code. The instructor also covered survey weights: everything plotted in class was **unweighted** and does not describe the population. Other topics were missingness that is not random, small cell counts, log scales, and how to prompt an AI for plot code you can defend. A key warning: an AI that "looks at" your figure may report what it expects from its training data rather than what your plot actually shows.

Two pieces of work are due next Monday: the individual Assignment 5 (visualization) and the group project's Milestone 1 proposal. In all homework, document the prompts you used to get your code. The instructor's office hours are on the third floor, right in front of the elevator.

## Knowledge Points

### 1. How the session (and the course) is run

- **Interview-style class**: many technical interviews now give you a problem and an AI coding agent (a "harness" such as Copilot or Claude Code), then watch how you work with it. The interviewer assumes you can get code written and assesses your reasoning instead: which questions you ask, which follow-ups, and what you check.
- **Course arc so far**:
  - R as a language.
  - Version control, to move code to a shareable location.
  - The group project.
  - Python (Week 5).
- **Why Python mattered**: the point was not to learn Python. It was to show two things:
  - VS Code handles many languages.
  - With AI help, moving to another language is not scary if you know the general steps. The concepts are the same even when the words differ.

### 2. File formats: CSV vs RDS ([textbook: viz01](https://ehsanx.github.io/HDSx/weeks/week06-visualization/viz01-overview-and-goals.html#what-you-produce-this-week))

- **CSV (`.csv`)**: a plain-text table that any program can open, including Excel and Google Sheets. The class data is `nhanes_equity_v6.csv`.
- **RDS (`.rds`)**: a file saved directly out of R, essentially R's in-memory object written to disk.
  - You can't double-click it into a spreadsheet.
  - It loads back into R faster and is usually smaller.
- **Other tools' formats**: SAS and Stata also have their own formats, optimised for their own software.
  - Some formats are deliberately awkward to open elsewhere, which keeps you tied to that software.
  - Open-source tools like R can usually read them anyway. R can read SAS and Stata files.

### 3. Check that you are in the right kind of file

- **Visual cues matter**: in a Quarto (`.qmd`) file, code cells get syntax highlighting and a "run cell" button.
- **What went wrong in class**: the instructor's pasted file was being treated as a plain Markdown file, so the run button was missing.
- **The habit**: if the run button or highlighting is missing, check the file type before anything else.

### 4. The grammar of a ggplot ([textbook: viz02](https://ehsanx.github.io/HDSx/weeks/week06-visualization/viz02-grammar-and-first-plot.html#the-five-moving-parts))

- **`ggplot2`**: the plotting package in the tidyverse. "gg" stands for **Grammar of Graphics**, the idea that a plot is built from separate parts.
- **Layering system**: `ggplot()` on its own draws a blank canvas, and each part is added on top with a literal `+`.
- **Data first**: the first argument to `ggplot()` is the data frame.
  - This is the same tidyverse convention that lets you pipe (`|>`) a cleaned data frame straight into a plot.
  - Giving only the data still draws nothing, because ggplot hasn't been told what to plot.
- **`aes()` (aesthetic mapping)**: how you point at columns.
  - `aes(x = Age, y = Weight)` puts age on the x-axis and weight on the y-axis.
  - Swapping them swaps the axes.
  - This is the code version of choosing x and y columns in Excel.
  - Once `aes()` is added, the axes appear, but there are still no dots.
- **`geom_*` functions (geometries)**: say what to draw. Tab-completion after typing `geom_` lists them all. Examples mentioned:
  - `geom_point()` draws a scatter plot. A scatter plot is just points, so it is not called "geom_scatter".
  - `geom_histogram()`, `geom_boxplot()`, and error bars.
  - `geom_smooth()` draws a smoothed line.
  - `geom_sf()` draws maps.
- **`labs()`**: adds labels as another layer: `title`, `subtitle`, `x`, `y` (and `color` for the legend).
- **`theme_minimal()`**: a clean overall look.
- **Fine-tuning belongs to `theme()`**: legend position, gridlines, angled axis text and font size all live there.
  - These cosmetic tweaks are a good job to hand to the AI.
  - Hold off on them until the content of the plot is right.
- **ggplot documentation**: the instructor recommends it because it is very visual. Once you know what kind of figure you want, there are many examples to work from.

### 5. Pick the plot to suit the variable types

- **Continuous variable**: a number on a range.
  - Age is continuous even though it's recorded in whole years. It is unlike, for example, cancer stages 0–4, which are categories.
  - Weight (kg, with decimals) is continuous.
- **Two continuous variables**: a scatter plot is the first thing to try.
- **Categorical variables**: call for a different plot (e.g. a box plot), or a different encoding inside the same plot:
  - colour, e.g. colour points by gender;
  - **facets**, e.g. split into panels by income group.
- **Binning**: you can turn a continuous variable into categories, such as low/medium/high.
  - The dataset's income-group variable (low, middle and high income) was probably made this way, from an income number or an estimate.

### 6. Overplotting

- **Overplotting**: so many points stacked on top of one another that you can't tell where most people are. A region with 1,000 people can look the same as a region with 15.
  - The column at age 80 had about 2,000 points on one line.
  - Age 80 is a single column because the dataset stops at 85 and the top ages appear to be grouped. A quick `filter()` and `count()` confirmed the plot matched the data.
- **What a scatter plot is still good for**: a top-level view of the overall pattern. Here, weight rises through the early years, plateaus, and maybe dips in later years, with some outliers.
  - The instructor first guessed the units were pounds, then checked: they are kilograms, so 200 kg is a very large outlier.
- **`alpha` (transparency)**: the first line of defence. Semi-transparent points overlap into darker regions where there are more people.
  - It helped for the sparse high-weight points.
  - The dense middle stayed overplotted.
- **Don't draw conclusions from an overplotted plot**: "there seem to be more red dots here" can't be trusted when you can't see what's underneath. Check with a summary instead (see section 9).

### 7. Missing values: read R's output, not just the picture

- **Rows dropped silently**: the weight-by-age plot printed a message that it removed 1,690 rows containing missing values.
  - The text was red, but **red is not an error**. The plot still drew.
  - The rows were still dropped from your figure.
- **Why they're dropped**: a point needs both an x and a y value, so a row missing either one can't be placed.
  - Drawing it at zero would be deceptive: **zero does not mean the same thing as `NA`**.
- **Compare with earlier weeks**: with `group_by()` + `summarise()`, a missing value made the result `NA`, which was obvious. You then deliberately added `na.rm = TRUE`. In plotting, the drop happens quietly.
- **Adding variables drops more rows**: when the class coloured points by gender, the dropped count jumped from 1,690 to roughly 9,000. Any row missing gender now couldn't be plotted either.
- **What to do next**:
  - Count where the missingness is.
  - Ask why it's there.
  - Note it and come back to it, or treat it as alarming. In your own research data, pulled from medical records or interviews, you might not expect missing values at all.
- **⚠️ Missingness should be close to random**: suppose there were no low-income women at all. That is not random. Either the population doesn't exist or something went wrong in collection, filtering or merging.
  - Do a missingness analysis before trusting a figure.
  - Some columns are 90% `NA`, and may be useless for the main analysis or only useful for the people who answered that question.
- **⚠️ Dropping the `NA` group or small groups** to tidy a plot is fine only if you disclose it.
  - The instructor's example: the dataset records gender as only male and female. Why? Was the data collected with only two options, or were low-frequency categories dropped on import?
  - For a study of LGBTQIA populations that would be very concerning.
- **Where to disclose**: usually the figure caption covers how many rows are missing, what is missing and what was dropped. The figure itself shows the main point. If you need more words, they go in the body text.

### 8. Labelling: figures should be self-documenting ([textbook: viz02](https://ehsanx.github.io/HDSx/weeks/week06-visualization/viz02-grammar-and-first-plot.html#your-first-plot))

- **Readers look at the figure first**: they only read the surrounding text if the figure isn't enough. If it's poorly labelled, they usually skip it.
- **Name the variables**: the convention (from statistics) is **y by x**, i.e. the dependent variable by the independent variable. Example: "Weight by age".
- **Give units**: "Weight (kg)". For age, units are less essential, but this class expects them.
  - If space is tight, units can go in the title or subtitle, as long as they're somewhere in the figure.
- **Give the data source**: in the title, subtitle or a footnote. You can shorten it, e.g. "NHANES weight by age", with details in a subtitle.
- **Say what each mark is**: for example, "one point per record", and what colour or size mean if they're used.
- **Put a simple conclusion on the figure if that is why it exists**: for example, if the study is about low-income groups, state the finding in the title or subtitle so readers get the point at a glance.

### 9. Check what you think you see, using a summary table

- **The question**: after faceting by income group, the low-income panel looked "more red" (more female). How do you prove that to yourself? Use a count table of gender by income group.
- **`count()`**: counts rows in each combination of categories. It is shorthand for `group_by()` + `summarise(n = n())`.
  - You can check this yourself, or ask the AI to rewrite the code with `group_by()`/`summarise()`.
- **Result**:
  - The high-income male and female counts were roughly equal.
  - Low income had about 2,000 more females than males.
  - Middle income was in the 17,000s for both.
  - This is a valid exploratory observation. You are describing the data, not making claims. Whether it's "significant" is a separate question.
- **`pivot_wider()`**: reshapes a table so each row is one income group, with separate `female` and `male` columns, like an Excel pivot table. The reverse is `pivot_longer()`.
  - The AI's version dropped the missing-count row. There is probably an argument to keep it.
- **Two shapes of the same data**:
  - **Long format** (columns `IncomeGroup`, gender, count) is what ggplot needs, because `aes()` must point to a column such as gender, not to separate male/female columns.
  - **Wide format** is often more compact for a table in a report.
  - A tidy version of such a table can sit next to the figure to give it context.

### 10. Working with AI assistants

- **Think through the problem before prompting**:
  - Say which variables, why, and what you expect to see.
  - Predicting the result helps you spot when the answer comes back weird or unhelpful.
  - Your plain-language reasoning ("colour the points by gender") is essentially the prompt. The code is just `color = ` inside `aes()`.
- **Ask small, specific questions**: they get small chunks of code, which are much easier to read and review.
- **Don't just hand the AI your homework**: for real work you need to understand your data.
  - Small findings, like 2,000 extra women in the low-income group, may matter later.
  - The model won't pick up on them for you.
- **⚠️ Don't trust an AI's reading of your figure**: models can take images as input, but the instructor cited a talk at the Scientific Python conference (July). Researchers:
  - took the well-known cars dataset, where more horsepower means lower fuel efficiency;
  - deliberately flipped a sign in the raw data;
  - plotted it and asked an LLM what it saw.

  The LLM confidently reported the *original* inverse relationship, from its training data, while claiming to have looked at the image. NHANES is in thousands of papers, so the same risk applies here. Write the interpretation yourself, because the story is yours.
- **Prompting tips** ([textbook: viz05](https://ehsanx.github.io/HDSx/weeks/week06-visualization/viz05-ai-prompts-and-audit.html#template-1-start-from-the-data-not-the-picture)):
  - Give it the data, not an image to recreate.
  - Name the data frame, the columns and the plot type.
  - State data types where they're unclear, e.g. "`Cycle` is categorical, income group is categorical, this one is continuous".
  - More context gives a better first answer, and lets you ask useful follow-ups like "is there another way to visualize this?".
  - You can only be that specific if you've looked at your data.
- **Context gaps**:
  - Copilot only "sees" what it reads or prints from your files, so it can miss earlier steps.
  - A web chat interface knows nothing about your code. For example, it won't know you filtered to groups of 30 or more.
  - So write titles, legends and labels yourself, or prompt for them in detail. Use the AI mainly to polish the wording.
- **Cost**:
  - The Claude Code query in class would have cost about US$0.25 at per-token prices.
  - The instructor's October usage would be about $4,000 at those prices, against a roughly $20/month subscription.
  - This gap is why people call current AI usage unsustainable.

### 11. Survey weights: ⚠️ unweighted is not the population ([textbook: viz03](https://ehsanx.github.io/HDSx/weeks/week06-visualization/viz03-worked-example.html#goal))

- **Why weights exist**: a random sample won't contain every demographic group in its true proportion. Even the time of day you sample affects who responds.
- **What weights do**: survey producers compare the sample to census data and boost under-represented groups.
- **NHANES and the class data**: NHANES-type surveys usually have a weight column. The classroom subset probably doesn't include it, and nothing in class used one.
- **⚠️ Every plot today is unweighted**: it shows exactly what was collected, not an estimate representative of the population. Always state plainly whether you used weighted or unweighted values.
- **Combining vs weighting**: BMI combines variables. Weighting is a different idea, which adjusts how much each response counts.

### 12. BMI as a variable

- **What BMI is**: a combination of weight and height. It standardises weight for height. 100 kg means something different at seven feet tall than at 1.5 m.
- **It is a proxy**: useful in general populations, but it fails for athletes. Every transformation has pros and cons.
- **Swapping weight for BMI changed the shape of the plot, not just the units**: the rise-then-dip pattern became flatter and less dramatic. BMI accounts for something extra, namely height.
- **General principle**: when comparing, standardise as many variables as you sensibly can.
- **When you change a variable, update the title and axis labels too**. A student spotted this was the next problem after the switch.

### 13. How a plot can mislead ([textbook: viz04](https://ehsanx.github.io/HDSx/weeks/week06-visualization/viz04-misleading-design.html#six-failure-modes))

- **⚠️ Truncated or zoomed y-axis**:
  - In the mean-BMI-by-cycle plot, one line (`coord_cartesian(ylim = ...)`) zooms the y-axis so BMI looks like it's rising steeply.
  - Unzoomed, the line looks roughly flat.
  - This is extremely common in public and commercial communication, e.g. "BMI is rising, buy our product".
  - **But** not every axis must start at 0. A BMI of 0 is essentially impossible, so truncating can be valid. Only do it when it doesn't exaggerate a relationship.
- **⚠️ Hidden missing time periods**:
  - The same plot silently has no 2019–2021 cycles. The COVID years are gone.
  - Nothing in the figure shows this. It happened upstream, where the summary kept only groups with `filter(n >= 30)`.
  - **How to catch it**: look at the unique values of the x variable (`Cycle`), or count them. Are all years present? If not, find out why.
  - **How to show it**:
    - Keep the gap years and draw them with a dotted line. This is the instructor's preferred prompt.
    - Or split into facets with a visible gap. This looks odd if one side is a single point.
    - A jagged break line is a third option, which the instructor wasn't sure ggplot supports.
    - A dotted line does more than any amount of caption text.
- **COVID as a confounder**:
  - COVID-era data is often flagged or excluded by data providers because it needs extra adjustment.
  - Models trained without those years, or with them unadjusted, can behave badly.
  - The instructor's insurance example: extra deaths in 2020–2022. Was that a real rate change, or COVID? Always ask what external factors could make your data behave differently over time.
- **The "n ≥ 30" rule of thumb**: a simplified convention, from t-test style statistics, of wanting at least 30 people per group. Power analysis is the proper version.
- **Hidden small cell counts**: tiny groups, such as an `NA` group or a very small income band, look the same as large ones in a plot. People often drop them because they're barely visible. Be deliberate about it and disclose it.
- **Log scales**:
  - When values span several orders of magnitude, big bars swamp small ones. A log axis puts everything on one figure.
  - General audiences find log scales hard to read, so public-facing figures often split into facets or lower/higher panels instead.
  - Log scales are fine when that is the story, e.g. a linear relationship on a log scale. Astronomers log-scale everything.
- **Straight-line models**: early health statistics courses use t-tests and linear models, which draw a straight line. Generalised linear models transform that straight line into other shapes, but they still begin from a straight line. Be careful about that.
- **Trust**: figures that clearly mark their limitations (dotted lines, stated exclusions, honest axes) and say what to look at are more credible. Beware the "IKEA effect" of overrating your own work.

## Code from class

No command log was provided for this session. The code below is the textbook code the transcript shows the class working from, plus code spoken clearly in class.

### Loading the NHANES data

Textbook: [Load the cached NHANES CSV](https://ehsanx.github.io/HDSx/weeks/week06-visualization/viz02-grammar-and-first-plot.html#load-the-cached-nhanes-csv)

```r
library(tidyverse)                       # loads ggplot2 along with dplyr, readr, etc.

candidate_paths <- c(
  "examples/nhanes-equity/data/nhanes_equity_v6.csv",
  "../../examples/nhanes-equity/data/nhanes_equity_v6.csv"
)
data_path <- candidate_paths[file.exists(candidate_paths)][1]   # use whichever path exists
nhanes <- read_csv(data_path, show_col_types = FALSE)

glimpse(nhanes)                          # column names and types
```

The instructor also mentioned the same data cached as `nhanes_equity_v6.rds`, which is R's own format.

### Building the weight-by-age scatter plot one layer at a time

Textbook: [Your first plot](https://ehsanx.github.io/HDSx/weeks/week06-visualization/viz02-grammar-and-first-plot.html#your-first-plot)

```r
ggplot()                                  # blank canvas
ggplot(nhanes)                            # data given, still nothing to draw
ggplot(nhanes, aes(x = Age, y = Weight))  # axes appear, no points yet
ggplot(nhanes, aes(x = Age, y = Weight)) +
  geom_point()                            # scatter plot; heavily overplotted
```

The class then added transparency, labels and a theme. The finished textbook version:

```r
ggplot(nhanes, aes(x = Age, y = Weight)) +
  geom_point(alpha = 0.2) +               # semi-transparent points to show overlap
  labs(
    title = "Weight by age, NHANES Health Equity classroom dataset",
    subtitle = "One point per record; unweighted, descriptive only",
    x = "Age (years)",
    y = "Weight (kg)"
  ) +
  theme_minimal()
```

Running this printed a message that 1,690 rows containing missing values had been removed. The plot still drew; see Knowledge Point 7.

### Checking the top of the age range

```r
nhanes |>
  filter(Age >= 80) |>                    # keep only rows aged 80+
  count(Age)                              # how many records at each age
```

The ages stopped at 85. This confirmed the dense column near 80 on the plot was real data rather than a plotting artefact.

### Changing and extending the scatter plot (done live, exact code not recorded)

- **BMI instead of weight**: `y = Weight` was changed to `y = BMI`, and the title and y-axis label were updated to say BMI.
- **Gender as colour**: points were coloured by gender by adding `color = ` mapped to the gender column inside `aes()`. The dropped-rows count rose to roughly 9,000.
- **Income-group panels**: the plot was split into panels by income group with a facet function.
  - `facet_wrap()` takes one categorical variable.
  - `facet_grid()` lays out a two-dimensional grid and can take two.
- **Count table from Claude Code**: the instructor asked Claude Code for "a table of counts of gender by income group". It returned code using `count()` followed by `pivot_wider()`. The instructor first removed the `pivot_wider()` step, then came back to explain it.

### The flawed mean-BMI-by-cycle plot

Textbook: [Seeing it: a before/after pair](https://ehsanx.github.io/HDSx/weeks/week06-visualization/viz04-misleading-design.html#seeing-it-a-beforeafter-pair)

The summary behind the plot. The last line is where the COVID cycles disappear:

```r
bmi_by_income_cycle <- nhanes |>
  filter(!is.na(BMI), !is.na(IncomeGroup), !is.na(Cycle), Age >= 20, Age <= 80) |>
  group_by(Cycle, IncomeGroup) |>
  summarise(n = n(), mean_bmi = mean(BMI), .groups = "drop") |>
  filter(n >= 30)                         # drops small groups, including the 2019–2021 cycles
```

The plot the instructor read aloud line by line:

```r
ggplot(
  bmi_by_income_cycle,
  aes(x = Cycle, y = mean_bmi, color = IncomeGroup, group = IncomeGroup)  # group: one line per income group
) +
  geom_line(linewidth = 1.2) +                  # lines...
  geom_point(size = 2.5) +                      # ...and dots
  scale_color_brewer(palette = "Dark2") +       # colour palette
  coord_cartesian(ylim = c(27.5, 31.5)) +       # ⚠️ manual zoom: exaggerates a nearly flat trend
  labs(
    title = "Income level causes BMI to rise across NHANES cycles",
    x = "NHANES cycle",
    y = "Mean BMI",
    color = "Income group"                      # legend title
  ) +
  theme_minimal(base_size = 12) +               # larger base font
  theme(axis.text.x = element_text(angle = 45, hjust = 1),  # rotated x-axis labels
        legend.position = "bottom")
```

In class the discussion focused on the zoomed axis and the missing COVID years. The textbook's "after" version removes the zoom with `expand_limits(y = 0)` and rewrites the title so it doesn't claim causation.

### What went wrong live

- **Run button missing in the notes file**: the pasted file was being treated as plain Markdown, not Quarto (`.qmd`). There was no cell-run button and syntax highlighting was poor. It worked once the file was a proper `.qmd`.
- **Plots not appearing in the VS Code plot pane**: the instructor's plots stopped opening inside the editor window. He worked around it by copying the code into a new file and carrying on. He later suspected someone else was using the same setup at the same time.
- **Faceting syntax from memory**: the first attempt at adding the income-group facet didn't run. After a couple of tries the syntax was corrected and the panels appeared. The transcript doesn't record the exact fix. When unsure of facet syntax, check the ggplot documentation or ask the AI.

## Questions

- **Q:** During the BMI discussion, a student asked whether the instructor's question was about *how* to use BMI in the plot or *why*.
  **A:** Both, asked in turn. First, how you would switch the plot to BMI: put `BMI` on the y-axis. Then, why you'd use BMI over weight. In an interview the expected answer is that BMI is a proxy, and a useful one because it standardises weight for height. Naming it as a proxy matters.
- **Q:** (Mock interview, instructor to a student) How would you bring BMI into the weight-by-age plot, and why does that work?
  **A:** The student said to put BMI on the y-axis, since BMI is continuous and so still suits a scatter plot. The student also said BMI is more abstract than raw weight and best shown alongside it. The student didn't know how BMI is calculated. The instructor explained it combines weight and height, and noted that "I don't know" is an acceptable interview answer.
- **Q:** (Mock interview) Which other variables would be worth looking at alongside these?
  **A:** The student listed the other continuous variables (PIR, waist, and similar) for more scatter plots. For categorical variables they suggested a different plot type, such as a box plot, or colouring the points by gender. The instructor agreed: colour by gender if the research question is about gender differences. The plain-language reasoning is exactly what you'd type to the AI.
- **Q:** (Mock interview, second student) How else could you use a continuous variable like BMI?
  **A:** Bin it into categories such as low/medium/high. The instructor pointed out that the dataset's income-group variable was likely made this way.
- **Q:** (Mock interview) Gender already uses colour. How would you add income group as well?
  **A:** The student suggested splitting the plot by category. The instructor confirmed ggplot has this built in as facets: `facet_wrap()` for one variable, `facet_grid()` for a two-way grid.
- **Q:** (Mock interview) The low-income panel looks more female. How would you show that is actually true?
  **A:** Use a summary: a frequency table counting gender within each income group. The instructor ran this through Claude Code, and it showed about 2,000 more females in the low-income group. Leaving BMI out of this check is fine, because it is a sub-analysis to test what the eye suggests.
- **Q:** (Instructor to class) Apart from the zoomed axis, what else is wrong with the mean-BMI-by-cycle plot?
  **A:** One student pointed to the BMI axis not starting at zero. Another raised the groups shown. The instructor said that was related, but the intended answer was the missing 2019–2021 COVID-era cycles. They were dropped silently by the `n >= 30` filter, with no visual cue. The instructor admitted it is subtle and he nearly missed it himself.

## Assignments

- [ ] **Assignment 5: Visualization Audit** (individual): due Monday next week. The textbook gives 4 PM.
- [ ] **Milestone 1: Project Proposal** (group): due the same Monday. It is a plan, not a report. Load the data, make sure everyone in the group can access it, look at what's in it, think through the questions and what you expect to see, and do a quick look at what's in the dataset.
- [ ] In all homework, **document the prompt you used for each piece of code**. You don't need a verbatim transcript of every back-and-forth; a summary of what you asked for is fine. Write it as if you had to reproduce the code: what would you type? This also helps you later when you meet code you don't fully understand.

## Textbook

- [Why Visualize, and What For: What you produce this week](https://ehsanx.github.io/HDSx/weeks/week06-visualization/viz01-overview-and-goals.html#what-you-produce-this-week): CSV vs RDS file formats.
- [Grammar of a ggplot: The five moving parts](https://ehsanx.github.io/HDSx/weeks/week06-visualization/viz02-grammar-and-first-plot.html#the-five-moving-parts): data, `aes()`, `geom_*`, scales, and labels/theme.
- [Grammar of a ggplot: Load the cached NHANES CSV](https://ehsanx.github.io/HDSx/weeks/week06-visualization/viz02-grammar-and-first-plot.html#load-the-cached-nhanes-csv): loading `nhanes_equity_v6.csv`.
- [Grammar of a ggplot: Your first plot](https://ehsanx.github.io/HDSx/weeks/week06-visualization/viz02-grammar-and-first-plot.html#your-first-plot): the weight-by-age scatter plot built in class.
- [Worked Example: Goal](https://ehsanx.github.io/HDSx/weeks/week06-visualization/viz03-worked-example.html#goal): weighted vs unweighted summaries.
- [How a Plot Can Mislead: Six failure modes](https://ehsanx.github.io/HDSx/weeks/week06-visualization/viz04-misleading-design.html#six-failure-modes): truncated axes, weighting ambiguity, silent missingness, hidden small cells.
- [How a Plot Can Mislead: Seeing it: a before/after pair](https://ehsanx.github.io/HDSx/weeks/week06-visualization/viz04-misleading-design.html#seeing-it-a-beforeafter-pair): the zoomed mean-BMI-by-cycle plot and the `n >= 30` filter that dropped the COVID cycles.
- [AI Prompts You Can Defend: Template 1 — Start from the data, not the picture](https://ehsanx.github.io/HDSx/weeks/week06-visualization/viz05-ai-prompts-and-audit.html#template-1-start-from-the-data-not-the-picture): prompting with data and variable names rather than images.
- [Assignment 5: Visualization Audit](https://ehsanx.github.io/HDSx/assignments/assignment05-visualization/README.html): the individual assignment due next Monday.
- [M1: Project Proposal](https://ehsanx.github.io/HDSx/milestones/m1-proposal/README.html): the group milestone due next Monday.

---

- prompt: prompt-notes.md @ fae1d38
- prompt-hash: 6b9690e1e746
- model: claude-opus-5-5 (requested: opus)
- backend: claude
- inputs: transcript-plaud.md, materials.md
- generated: 2026-10-28
