# Visualising NHANES with ggplot2: Grammar, Overplotting, Missingness and Honest Figures

Date: 2026-10-20

Instructor: Daniel Chen

## Summary

This session started the visualisation week. It was run like a modern technical interview: the instructor works alongside an AI coding agent, and students are asked to talk through their reasoning rather than write code. Using the NHANES Health Equity classroom dataset, the class built a first `ggplot2` scatter plot of weight by age one layer at a time. The plot showed two early problems. The first was **overplotting**, where so many points sit on top of each other that density cannot be seen; transparency (`alpha`) helps partly. The second was a message that 1,690 rows had been silently dropped for missing values. The instructor stressed that red console text is not always an error, but it should never be ignored.

Next came audience participation, with T-shirts as prizes. Students swapped weight for BMI and explained why BMI is a useful but imperfect proxy. They coloured points by gender, noticed that the number of dropped rows jumped to about 9,000, and suggested splitting the plot into panels (facets) by income group. A visual hunch, "maybe there are more women in the low-income group", was then checked with a table of counts generated live in Claude Code. That demo introduced `count()` and `pivot_wider()`, and the idea that the data shape a plot needs differs from the shape a report table needs.

The second half moved from making plots to judging them. Topics included survey weights (all class plots so far are unweighted), missingness analysis, small or hidden groups, and a worked BMI-by-income-across-cycles plot. That plot looked like a rising trend only because its y-axis was zoomed in. It also quietly lacked the COVID-era cycles, because an `n >= 30` filter had removed them upstream. The session ended with advice on prompting AI with specifics, writing your own labels and limitations, using log scales with care, and documenting prompts in homework. Assignment 5 and Milestone 1 are both due the following Monday.

## Key takeaways

- A `ggplot2` figure is built in layers: data, then `aes()` mappings, then a `geom_*()` added with `+`, then labels and theme.
- Code that runs and draws a plot can still have dropped thousands of rows with missing values, so always read the console messages, not just the figure.
- Overplotting hides how many people sit under each point; `alpha` transparency is the first fix, but summaries or counts are often needed.
- Do not trust an AI to interpret your figure: on well-known datasets it may report what it expects rather than what your plot shows.
- A good figure documents itself: the variables (y by x), the units, the data source, what each mark represents, and its limitations.
- Zoomed (truncated) axes and silently missing groups, such as dropped COVID years, can make a figure mislead even when the code is correct.
- NHANES is survey data, and everything plotted in class was unweighted, so it describes the sample, not the population.

## Knowledge Points

### 1. Class format and announcements ([Deadline and link to M1](https://ehsanx.github.io/HDSx/weeks/week06-visualization/viz07-assignment-a5-and-reference.html#deadline-and-link-to-m1))

*00:00:00–00:03:33*

- **Interview-style class**: the session was modelled on current technical interviews. The candidate works with an AI agent or "harness" (here Copilot), and the interviewer watches how they use it and asks follow-up questions.
- **The focus is reasoning, not typing**: interviewers increasingly assume you can produce code. What they assess is what you look for and how you respond to what comes back.
- **T-shirts**: Posit conference shirts were offered as rewards for taking part in the discussions.
- **Two things due next Monday**: the individual visualisation assignment (Assignment 5) and the group project's Milestone 1 proposal.
  - Milestone 1 is about planning the group project. Next week's exploratory data work builds on it.

### 2. Where the course has been ([Connection](https://ehsanx.github.io/HDSx/weeks/week06-visualization/#connection))

*00:03:33–00:05:14*

- **Recap of the course so far**:
  - R as a programming language;
  - version control (moving code from your editor to a shareable location);
  - the group project, coordinating with other people;
  - last week, Python.
- **Why Python was covered**: you do not need to write Python in this course. The point was that VS Code handles other languages too.
- **Languages share concepts**: with an AI agent, moving to another language is less scary if you know the general steps of your analysis. The words often differ, but the concepts are the same.
- **The core skill is still reading code**: being able to read through what was produced matters more than writing it.

### 3. Setting up: the NHANES data, and CSV vs RDS files ([Case Study Data Analysis](https://ehsanx.github.io/HDSx/weeks/week06-visualization/#case-study-data-analysis))

*00:05:14–00:08:57*

- **Working file**: the instructor made a copy of the Assignment 5 file, as students do for homework, and pasted in example code.
- **Loading the data**: the pasted code loads `library(tidyverse)` and reads the CSV at `examples/nhanes-equity/data/nhanes_equity_v6.csv` with `read_csv()`.
- **RDS files**: the same dataset also exists as an `.rds` file. An RDS file saves an R object directly out of R's memory.
  - It loads back into R faster and is usually smaller.
  - It cannot be opened by double-clicking into Excel or Google Sheets. Only R reads it, with `readRDS()`.
- **Other tools' formats**: SAS and Stata also have their own non-plain-text formats, optimised for their own software.
- **Open-source tools read other formats**: R can read SAS and Stata files, so you are not locked into one program.

### 4. Check that your file is really a Quarto file ([Setup](https://ehsanx.github.io/HDSx/weeks/week06-visualization/viz02-grammar-and-first-plot.html#setup))

*00:08:57–00:10:10*

- **Visual cues matter**: after pasting code, the instructor expected a "run cell" button on the code chunk, and none appeared.
- **Cause**: VS Code was treating the file as plain Markdown, not as a Quarto Markdown (`.qmd`) file.
- **Fix**: once the file is a proper `.qmd` file, syntax highlighting improves and the run-cell buttons appear.
- **Habit to build**: use small checks like this along the way to confirm you are in the right place before running anything.

### 5. The grammar of a ggplot ([The five moving parts](https://ehsanx.github.io/HDSx/weeks/week06-visualization/viz02-grammar-and-first-plot.html#the-five-moving-parts))

*00:10:10–00:15:36*

- **`ggplot()`**: the function from the `ggplot2` package, part of the tidyverse, used for all figures in the course. "gg" stands for **Grammar of Graphics**.
- **Data comes first**: the first argument is the data frame (`nhanes`). As in the rest of the tidyverse, this lets you pipe (`|>`) a cleaned data frame straight into a plot.
- **`aes()` (aesthetic mapping)**: how you point to columns, much as you point to a column in `filter()` or `select()`.
  - `aes(x = Age, y = Weight)` puts age on the x-axis and weight on the y-axis.
  - Swapping the axes is just swapping the names. This is the same choice you make by dragging variables in Excel.
- **`geom_*()` functions**: a family of functions that say *what to draw*.
  - It is `geom_point()`, not "geom_scatterplot", because a scatter plot is points drawn on the screen.
- **Documentation**: the instructor recommended the `ggplot2` documentation because it is very visual. Once you know the figure type you want, there are many examples.

### 6. Building the plot layer by layer ([Your first plot](https://ehsanx.github.io/HDSx/weeks/week06-visualization/viz02-grammar-and-first-plot.html#your-first-plot))

*00:15:36–00:21:57*

- **The plot pane stopped working**: plots were not appearing inside the editor, so the instructor moved the code into a new file to continue (see *What went wrong live*).
- **`ggplot()` alone** gives a blank square, a canvas. `ggplot2` is a layering system.
- **Adding the data** still gives a blank canvas: R has the data but no instructions about what to draw.
- **Adding `aes()`** draws the axes, scales and labels, but still no dots, because no geometry has been given.
- **Adding `+ geom_point()`**: the literal `+` adds a layer, and now a dot appears for each record.
- **Other geometries**:
  - error bars;
  - histograms;
  - `geom_smooth()` for a smoothed line;
  - `geom_sf()` for maps;
  - box plots.

### 7. Overplotting and transparency (`alpha`) ([Your first plot](https://ehsanx.github.io/HDSx/weeks/week06-visualization/viz02-grammar-and-first-plot.html#your-first-plot))

*00:21:57–00:25:30*

- **Overplotting**: so many points drawn on top of each other that you cannot tell whether an area holds 1,000 people or 15.
- **What a scatter plot is still good for**: a broad view of the relationship. Here, weight rises through the early years, plateaus, perhaps drops a little in later years, and there are a few outliers.
- **`alpha` (alpha transparency)**: an argument to `geom_point()` that makes points partly see-through, so overlapping regions look darker. It is the "first line of defence".
- **Effect in class**: the less common, heavier weights stood out, but the dense middle was still overplotted. Other approaches are needed there.
- **Units**: the instructor first guessed pounds, then confirmed that weight is in **kilograms**. That makes a 200 kg point a very large outlier.

### 8. "Removed rows containing missing values" ([Silent missingness](https://ehsanx.github.io/HDSx/weeks/week06-visualization/viz04-misleading-design.html#silent-missingness))

*00:25:30–00:29:47*

- **The message**: re-running the plot showed that `ggplot2` removed **1,690 rows** containing missing values.
- **Red text is not always an error**: the code worked and the figure was drawn, but the message reports something you need to deal with.
- **Contrast with earlier weeks**: `group_by()` + `summarise()` made missingness obvious by returning `NA`. You then had to choose `na.rm = TRUE` deliberately. `ggplot2` drops the rows quietly instead.
- **Why the rows are dropped**: if age *or* weight (either or both) is missing, there is no position on one axis. Plotting such rows at zero would be deceptive, because zero is not the same as `NA`.
- **Your next question** should be where the missingness is and how much of it there is.
  - In your own research data, collected from medical records or interviews, unexpected missingness may be alarming.

> [!WARNING]
>
> If an AI agent hands you plot code and you only look at the figure, you can miss that it dropped 1,690 rows of your data. Always read R's console output as well as the plot.

### 9. Matching the figure to the variable type ([Three things to check on every plot](https://ehsanx.github.io/HDSx/weeks/week06-visualization/viz02-grammar-and-first-plot.html#three-things-to-check-on-every-plot))

*00:29:47–00:33:04*

- **Continuous vs categorical**:
  - Age is a **continuous** number with a numeric range, even though it is recorded in whole years. It is unlike a coded category such as cancer stage 0–4.
  - Weight in kg, with decimals, is also continuous.
- **Two continuous variables** suggest a scatter plot as the first attempt. Another option is to bin age into groups and count per group.
- **Checking the age range**: the class ran `filter()` to keep `Age >= 80`, then counted the ages. The dataset stops at **85**, which matched what the figure showed.
- **Spotting overplotting**: the column of points at age 80 holds about 2,000 points. A scatter plot may not be the best summary of this data.

### 10. Labels, themes and self-documenting figures ([Three things to check on every plot](https://ehsanx.github.io/HDSx/weeks/week06-visualization/viz02-grammar-and-first-plot.html#three-things-to-check-on-every-plot))

*00:33:04–00:36:28*

- **Have a reason for the plot**: an LLM will happily give you a scatter plot of age and weight. You need to know why the plot exists and what part of the story it tells.
- **`labs()`**: another layer that adds `title`, `subtitle`, `x` and `y` labels.
- **`theme_minimal()`**: a cleaner overall look, added as a further layer.
- **Units**: put the unit in the axis label, for example "Weight (kg)". If space is tight, the unit can go in the title or subtitle, as long as it is documented somewhere in the figure.
- **Self-documenting figures**: readers often look at a figure before (or instead of) the text around it. A poorly labelled figure frustrates people, and they skip it.

### 11. Don't let the AI interpret your plot ([A note on what NOT to ask the AI](https://ehsanx.github.io/HDSx/weeks/week06-visualization/viz05-ai-prompts-and-audit.html#a-note-on-what-not-to-ask-the-ai))

*00:36:28–00:40:17*

- **Images as input**: many AI tools accept images, and nothing stops you pasting your figure into ChatGPT or Copilot and asking "what do you see?".
- **The problem**: NHANES is heavily published on and used in classes. A model may recognise the dataset and report findings from its training data instead of reading your image.
- **The talk example**: at a Scientific Python conference talk in July, presenters flipped a sign in the well-known cars dataset, so that fuel efficiency *rose* with horsepower. They plotted it and asked an LLM to describe the figure. It confidently reported the original inverse relationship while claiming to see the image.
- **Your role**: the LLM can write code and help guide you, but you must stop, slow down, and write your own interpretation.

> [!WARNING]
>
> An LLM looking at a figure of a well-known dataset may confidently report the finding it *expects* rather than what your figure actually shows. Interpretation is your job.

### 12. What a title and labels should say ([What a "good" descriptive plot does](https://ehsanx.github.io/HDSx/weeks/week06-visualization/viz01-overview-and-goals.html#what-a-good-descriptive-plot-does))

*00:40:17–00:44:00*

- **"y by x"**: the convention from statistics is to name variables as y by x (dependent by independent), for example "Weight by age".
- **Name the data source**: put it in the title, subtitle, or a footnote. Shorthand such as "NHANES weight by age" is fine if the detail appears elsewhere.
- **Say what each mark represents**: points may also be coloured or sized by other variables. Be explicit, for example "one point per record".
- **Break exercise**: before a five-minute break, the class was asked two questions:
  - How would you incorporate (or calculate) BMI?
  - What other variable would you overlay, and how?

### 13. Interview exercise: swapping weight for BMI

*00:49:14–00:55:29*

- **A student's proposal**: BMI is a function of weight, so set the y-axis to BMI. It works because BMI is also continuous, so the plot is still a scatter.
- **What BMI is**: weight standardised by height. 100 kg means something different at seven feet tall than at 1.5 m.
- **A proxy with limits**: BMI is useful in general populations, but it is a proxy with problems; it fails for athletes, for example.
- **Interview framing**: the follow-up questions ("why does that work?", "why BMI over weight?") test your thinking. Naming BMI as a *proxy* that standardises for height is the strong answer.
- **Update the labels too**: after switching to BMI, the title and y-axis label had to change.
- **The shape changed**: the curve flattened compared with weight. BMI is not just a change of units; it accounts for something else.
  - Standardise where you can when comparing, but every transformation has pros and cons.

### 14. Adding a categorical variable with colour

*00:55:29–01:01:45*

- **Other continuous variables**: a student listed PIR (poverty-income ratio) and waist as continuous candidates for scatter plots.
- **Categorical variables**: might call for a different plot, such as a box plot, or for colouring the points. A student suggested colouring by gender.
- **In code**: you add `color = <the gender column>` inside `aes()`. Saying "colour it by gender" is exactly what you would type to the agent.
- **Predict before you look**: anticipating what you expect to see (for example, men weighing more) helps you notice when a result is weird or unhelpful.
- **Visual polish**: darker points, legend position, removing gridlines and similar tweaks are tasks the LLM is good at, mostly under `theme()`. Hold off on these until later.
- **Missing rows jumped**: dropped rows went from 1,690 to about 9,000. Records missing gender cannot be plotted either.
- **Reading the result**: the heaviest outlier is male, and there seemed to be more red points in one region. Overplotting still makes any conclusion shaky.

### 15. Binning and facets

*01:01:45–01:07:20*

- **Binning**: a student suggested categorising a continuous variable, such as BMI or weight, into low, medium and high.
  - The dataset's income group variable (low, middle, high income) was probably built this way from a household income number.
- **Constraint**: keep gender on colour. How do you add income group as well?
- **Facets**: split the plot into panels by a category.
  - `facet_wrap()` takes one categorical variable.
  - `facet_grid()` lays panels out in two dimensions for two categorical variables.
- **Live attempt**: the first try at the facet code did not work and needed a correction before the panels appeared.
- **Describing panels**: compare what is the same and what differs between, for example, the high- and low-income panels. Remember that overplotting limits conclusions.

### 16. Testing a visual hunch with a count table, using Claude Code

*01:07:20–01:15:18*

- **The hunch**: "maybe there are more females in the low-income group." How would you prove it to yourself? Students suggested a frequency table or count.
- **Why check**: if a check confirms a pattern, it can go into the figure (for example in a subtitle) or into the study's story.
- **Claude Code**: the instructor used Claude Code in place of Copilot; it looks slightly different but works much the same. The prompt asked for a table of counts of gender by income group, placed at a specific line in the file.
- **Cost**: the query showed a running cost of about US$0.25 per query at per-token prices. The instructor's October usage would have been about US$4,000 at those prices, far above a ~$20/month subscription. This is why people call AI usage unsustainable.
- **What came back**: code using `count()` plus `pivot_wider()`. The instructor removed `pivot_wider()` at first to keep things simple.

### 17. Reading AI code: `count()`, small chunks, and `pivot_wider()`

*01:15:18–01:24:36*

- **`count()`**: a new function with a self-explanatory name. It is shorthand for `group_by()` + `summarise(n = n())`, and you can ask the LLM to rewrite it that way to check.
- **Result**: high-income counts were similar for the two genders. Low income showed roughly 2,000 more females.
  - That is a valid exploratory observation; whether it is "significant" is another question.
- **Ask small questions**: small prompts produce small chunks of code that are easier to review. For data work you must understand the dataset, and details like this may matter later.
- **`pivot_wider()`**: reshapes the table so that each row is an income group, with separate male and female columns. It is like an Excel pivot table, and it is often more compact for a report. `pivot_longer()` goes the other way.
  - The instructor noted that this version dropped the missing counts; there is probably an argument to keep them.
- **Plot shape vs report shape**: `ggplot2` needs a *long* table with a `gender` column to point to, not separate male and female columns. A wide table is often better for presentation.
- **Put conclusions in the figure**: a short table before the figure gives context. If the figure's point is simple (for example, the female count in the low-income group), state it in the figure.

> [!WARNING]
>
> Don't just hand the homework to the LLM and say "go and do it." For real work you need to understand the data yourself, because small details the model doesn't flag can matter later.

### 18. Linear models, and weighted vs unweighted survey data ([Weighted-vs-unweighted ambiguity](https://ehsanx.github.io/HDSx/weeks/week06-visualization/viz04-misleading-design.html#weighted-vs-unweighted-ambiguity))

*01:27:03–01:30:56*

- **Linear models (an aside)**: later health statistics courses build from t-tests to linear models (straight lines). Generalised linear models transform that straight line into other shapes, but they still start from a straight line.
- **Combining variables vs weighting**: BMI combines variables. Survey weighting is a different idea.
- **Why weights exist**: a random sample rarely captures every demographic in the right proportion. For example, sampling UBC students in the early morning reaches a different group than sampling late at night.
- **How weights work**: surveys compare the sample to census data and boost the under-represented groups. A weight column carries this information.
- **Class data is unweighted**: no weight variable was used today, and it may not be in the classroom subset. The plots show exactly what was collected, not the population.

> [!WARNING]
>
> With health survey data, be explicit about whether you used weighted or raw (unweighted) values. Everything plotted in class was unweighted and does not represent the population.

### 19. Missingness analysis and hidden small groups ([Hidden small-cell counts](https://ehsanx.github.io/HDSx/weeks/week06-visualization/viz04-misleading-design.html#hidden-small-cell-counts))

*01:30:56–01:39:57*

- **Dropping the `NA` group**: dropping the `NA` income group from the count table was fine for that point, but any dropped data calls for a **missingness analysis**.
- **Missing not at random**: check whether data are missing for an essentially random reason. An extreme example: no low-income women at all. Is that because the population is absent, because of how data were collected, or because rows were lost when data were combined?
- **Mostly empty columns**: sometimes 90% of a column is `NA`. You may decide it is not useful, or analyse only the people who answered.
- **Captions carry the details**: the figure shows the main point; how much was missing and what was dropped goes in the caption, with more in the body text.
- **Hidden or small cell counts**: tiny groups are often removed because they are barely visible. Be mindful of what you lose.
- **Questioning categories**: gender appears only as male and female. Was the data collected that way, or were low-frequency categories dropped on import? For a study of LGBTQIA+ populations, this would be very concerning.

### 20. Reading a polished figure and spotting a zoomed axis ([Truncated y-axis exaggeration](https://ehsanx.github.io/HDSx/weeks/week06-visualization/viz04-misleading-design.html#truncated-y-axis-exaggeration))

*01:39:57–01:43:49*

- **Reading the code aloud**: the plot of mean BMI by income group across NHANES `Cycle` uses:
  - `color` and `group` for income group;
  - `geom_line()` and `geom_point()`;
  - a colour palette;
  - a manual y-axis setting;
  - `labs()` for title, x, y and legend;
  - a theme setting the base font size;
  - rotated x-axis text;
  - the legend moved to the bottom.
- **Matching code to output**: the larger font, angled x labels and bottom legend are all visible in the figure.
- **The zoomed axis**: the y-axis does not start at zero, so BMI appears to rise over time. Without the zoom, the lines look relatively flat.
- **Why it is common**: zoomed axes appear constantly in general-public communication to exaggerate claims ("BMI is rising, buy our product"). It takes a single line of code.

> [!WARNING]
>
> Zooming the y-axis can create a dramatic trend out of an almost flat line. It is very easy to do, with one line of code, and very common in public-facing figures. Watch for it.

### 21. The missing COVID years and the n ≥ 30 filter ([Prepare a Descriptive Summary](https://ehsanx.github.io/HDSx/weeks/week06-visualization/viz03-worked-example.html#prepare-a-descriptive-summary))

*01:43:49–01:51:36*

- **What was missing**: the 2019–2021 cycles (the COVID years) do not appear on the figure. The instructor called this very subtle and said he almost missed it himself.
- **Cause**: upstream, the summary step kept only groups with `n >= 30`. Nothing in the figure reveals that the years were dropped.
- **The "30" rule of thumb**: a simplified convention from t-test-style statistics so that later statistics work without low-count adjustments. Power analysis is the fuller treatment.
- **How to fix the display**:
  - facet with a visible gap (awkward if only one point is left);
  - a jagged axis break;
  - keep the years and draw them with a dotted line, which was the instructor's preferred prompt.
- **How to discover gaps**: look at the unique values or counts of the x variable (`Cycle`). Are all years there? If not, why?
  - Summarised data from elsewhere often omits or flags COVID years.
- **Confounding**: COVID-era changes (for example, excess deaths in life insurance data from 2020–2022) may reflect COVID rather than the effect you are studying.

> [!WARNING]
>
> Don't treat a dataset blindly as is. Years or groups can vanish upstream, as the COVID cycles did here, and external events like COVID can confound what you see.

### 22. Prompting, labels and limitations ([Three prompt templates that work](https://ehsanx.github.io/HDSx/weeks/week06-visualization/viz05-ai-prompts-and-audit.html#three-prompt-templates-that-work))

*01:51:36–01:57:13*

- **Give it the data, not an image**: don't ask it to "recreate this image".
- **Be specific**: name the variables and columns and the figure type. State data types where they are unclear, for example "`Cycle` is categorical, income group is categorical, this is continuous."
- **More context, better answers**: with context, you can also ask "is there another way to visualise this?". Being specific requires knowing your data, which is why summary counts matter.
- **The context gap**: a web chat interface cannot see your earlier code, such as the `n >= 30` filter. Write the labels, title and legend yourself, or prompt for them in detail and let the LLM copy-edit.
- **Make limitations visible**: a dotted line for the missing years, plus a note on the n ≥ 30 filter, does more than paragraphs of text.
  - Beware the "IKEA effect" of over-valuing your own work.
  - Honest, limitation-aware figures earn more trust.
- **Truncation can be valid**: a BMI of zero barely exists, so not starting at zero can be fine. Just don't use it to exaggerate a relationship.

### 23. Log scales

*01:57:13–02:00:09*

- **The problem**: when values span several orders of magnitude, a giant bar swamps tiny bars and the small ones are unreadable.
- **The log-scale option**: putting the axis on a log scale keeps everything on one figure.
- **The cost**: log scales are mentally taxing for general audiences, so public communication tends to avoid them.
- **Alternatives**: split low and high groups, or use facets.
- **When it fits**: if your story is a linear relationship on a log scale, that's fine. Think about who will read the figure; astronomers, for example, work in log scales routinely.
- **Summary**: pay attention to axis values. Not every axis must start at zero, but have a reason.

### 24. Homework expectations and documenting prompts ([The paper-trail rule (still in force)](https://ehsanx.github.io/HDSx/weeks/week06-visualization/viz05-ai-prompts-and-audit.html#the-paper-trail-rule-still-in-force))

*02:00:09–02:03:10*

- **Two items due next Monday**:
  - the individual visualisation assignment;
  - the group project proposal (Milestone 1).
- **The proposal is just a proposal**: work with your dataset, think through the problems and what you expect to see, and do a quick look at what is in the data. The aim is to confirm that everyone has access to the data and can load it.
- **Document your prompts**: the course assumes you use AI. What you are asked to record is the prompt that produced each piece of code.
  - Prompts need not be verbatim.
  - Summarise multi-turn exchanges rather than pasting whole transcripts.
- **Why it helps**: think of it as what you would type to reproduce the code. A prompt also helps you later understand code you don't fully follow.
- **Office hours**: third floor, in front of the elevator.
  - From the stairs, go past the double doors on your right.
  - From the elevator, walk slightly left.

## Code from class

### Loading the NHANES data

Textbook: [Load the cached NHANES CSV](https://ehsanx.github.io/HDSx/weeks/week06-visualization/viz02-grammar-and-first-plot.html#load-the-cached-nhanes-csv)

```r
library(tidyverse)

candidate_paths <- c(
  "examples/nhanes-equity/data/nhanes_equity_v6.csv",
  "../../examples/nhanes-equity/data/nhanes_equity_v6.csv"
)
data_path <- candidate_paths[file.exists(candidate_paths)][1]   # use whichever path exists
nhanes <- read_csv(data_path, show_col_types = FALSE)

glimpse(nhanes)                                                  # column names and types
```

The instructor pasted pre-written example code that loads the tidyverse and reads this CSV. The textbook's version is shown here.

### Building the weight-by-age scatter plot

Textbook: [Your first plot](https://ehsanx.github.io/HDSx/weeks/week06-visualization/viz02-grammar-and-first-plot.html#your-first-plot)

```r
ggplot()                                      # blank canvas
ggplot(nhanes)                                # data, but nothing to draw yet
ggplot(nhanes, aes(x = Age, y = Weight))      # axes appear, no points
ggplot(nhanes, aes(x = Age, y = Weight)) +
  geom_point()                                # scatter plot; heavily overplotted
```

The class built the plot one layer at a time as shown above. It then added transparency, labels and a theme. The textbook's finished version:

```r
ggplot(nhanes, aes(x = Age, y = Weight)) +
  geom_point(alpha = 0.2) +                  # translucent points to show overlap
  labs(
    title = "Weight by age, NHANES Health Equity classroom dataset",
    subtitle = "One point per record; unweighted, descriptive only",
    x = "Age (years)",
    y = "Weight (kg)"
  ) +
  theme_minimal()
```

Running this prints a message that 1,690 rows with missing values were removed. The figure still appears.

### Checking the top of the age range

```r
nhanes |>
  filter(Age >= 80) |>     # keep only the oldest participants
  count(Age)               # how many at each age: the data stops at 85
```

### Swapping weight for BMI, then colouring by gender

The class changed `y = Weight` to `y = BMI` and updated the title and y-axis label to match. It then added `color =` the gender column inside `aes()`, which raised the dropped-row count to about 9,000. Faceting by income group followed. The exact gender column name and facet code were not captured, so they are not reproduced here.

### Mean BMI by income group across NHANES cycles

Textbook: [Seeing it: a before/after pair](https://ehsanx.github.io/HDSx/weeks/week06-visualization/viz04-misleading-design.html#seeing-it-a-beforeafter-pair)

```r
bmi_by_income_cycle <- nhanes |>
  filter(!is.na(BMI), !is.na(IncomeGroup), !is.na(Cycle), Age >= 20, Age <= 80) |>
  group_by(Cycle, IncomeGroup) |>
  summarise(n = n(), mean_bmi = mean(BMI), .groups = "drop") |>
  filter(n >= 30)                              # this line silently drops the COVID-era cycles

ggplot(
  bmi_by_income_cycle,
  aes(x = Cycle, y = mean_bmi, color = IncomeGroup, group = IncomeGroup)
) +
  geom_line(linewidth = 1.2) +
  geom_point(size = 2.5) +
  scale_color_brewer(palette = "Dark2") +
  coord_cartesian(ylim = c(27.5, 31.5)) +      # the "manual y-axis" zoom that exaggerates the trend
  labs(
    title = "Income level causes BMI to rise across NHANES cycles",
    x = "NHANES cycle",
    y = "Mean BMI",
    color = "Income group"
  ) +
  theme_minimal(base_size = 12) +
  theme(axis.text.x = element_text(angle = 45, hjust = 1), legend.position = "bottom")
```

The instructor read this code aloud and identified two problems: the manual y-axis zoom and the missing 2019–2021 cycles. Its causal title was not discussed in class.

### What went wrong live

- **File not recognised as Quarto**: no run-cell buttons appeared because VS Code treated the file as plain Markdown. Making it a proper `.qmd` file fixed the highlighting and buttons.
- **Plots not showing in the editor pane**: plots would not open in the usual window. The instructor copied the code into a new file to carry on.
- **First facet attempt failed**: the facet code written from memory did not work on the first try. After a correction, the panels by income group appeared.

## Questions

- **Q:** (question inaudible) A student asked for clarification of the BMI exercise: was it about *how* to use BMI or *why*?
  **A:** Both. First, how to switch the plot to BMI (put it on the y-axis). Second, why you might prefer BMI over weight. The strong answer is that BMI is a *proxy* that standardises weight by height, which makes it useful in general populations despite its flaws (for example, for athletes).

## Assignments

- [ ] [Assignment 5: Visualization Audit](https://ehsanx.github.io/HDSx/assignments/assignment05-visualization/README.html): individual. Due Monday, 4 PM, the Monday after this class. Document the prompts you used for your code.
- [ ] [M1: Project Proposal](https://ehsanx.github.io/HDSx/milestones/m1-proposal/README.html): group. Due the same Monday (deadline posted in Canvas). Plan the project, confirm everyone can access and load the data, and take a quick look at what is in it.

## Textbook

- [Week 6: Assignment 5 Walkthrough — Deadline and link to M1](https://ehsanx.github.io/HDSx/weeks/week06-visualization/viz07-assignment-a5-and-reference.html#deadline-and-link-to-m1): the two deadlines announced at the start.
- [Week 6: Connection](https://ehsanx.github.io/HDSx/weeks/week06-visualization/#connection): recap of how last week's Python work leads into visualisation.
- [Week 6: Case Study Data Analysis](https://ehsanx.github.io/HDSx/weeks/week06-visualization/#case-study-data-analysis): the NHANES CSV and RDS files.
- [Grammar of a ggplot: Setup](https://ehsanx.github.io/HDSx/weeks/week06-visualization/viz02-grammar-and-first-plot.html#setup): working in a `.qmd` file.
- [Grammar of a ggplot: Load the cached NHANES CSV](https://ehsanx.github.io/HDSx/weeks/week06-visualization/viz02-grammar-and-first-plot.html#load-the-cached-nhanes-csv): loading code.
- [Grammar of a ggplot: The five moving parts](https://ehsanx.github.io/HDSx/weeks/week06-visualization/viz02-grammar-and-first-plot.html#the-five-moving-parts): data, `aes()` and `geom_*()`.
- [Grammar of a ggplot: Your first plot](https://ehsanx.github.io/HDSx/weeks/week06-visualization/viz02-grammar-and-first-plot.html#your-first-plot): the weight-by-age scatter, `alpha`, labels and theme.
- [How a Plot Can Mislead: Silent missingness](https://ehsanx.github.io/HDSx/weeks/week06-visualization/viz04-misleading-design.html#silent-missingness): the removed-rows message.
- [Grammar of a ggplot: Three things to check on every plot](https://ehsanx.github.io/HDSx/weeks/week06-visualization/viz02-grammar-and-first-plot.html#three-things-to-check-on-every-plot): checking ranges, units and labels.
- [AI Prompts: A note on what NOT to ask the AI](https://ehsanx.github.io/HDSx/weeks/week06-visualization/viz05-ai-prompts-and-audit.html#a-note-on-what-not-to-ask-the-ai): why not to trust an AI's reading of a figure.
- [Why Visualize: What a "good" descriptive plot does](https://ehsanx.github.io/HDSx/weeks/week06-visualization/viz01-overview-and-goals.html#what-a-good-descriptive-plot-does): titles, data source and what marks represent.
- [How a Plot Can Mislead: Weighted-vs-unweighted ambiguity](https://ehsanx.github.io/HDSx/weeks/week06-visualization/viz04-misleading-design.html#weighted-vs-unweighted-ambiguity): survey weights.
- [How a Plot Can Mislead: Hidden small-cell counts](https://ehsanx.github.io/HDSx/weeks/week06-visualization/viz04-misleading-design.html#hidden-small-cell-counts): dropped small groups.
- [How a Plot Can Mislead: Seeing it: a before/after pair](https://ehsanx.github.io/HDSx/weeks/week06-visualization/viz04-misleading-design.html#seeing-it-a-beforeafter-pair): the BMI-by-cycle plot code.
- [How a Plot Can Mislead: Truncated y-axis exaggeration](https://ehsanx.github.io/HDSx/weeks/week06-visualization/viz04-misleading-design.html#truncated-y-axis-exaggeration): the zoomed axis.
- [Worked Example: Prepare a Descriptive Summary](https://ehsanx.github.io/HDSx/weeks/week06-visualization/viz03-worked-example.html#prepare-a-descriptive-summary): the `n >= 30` filter behind the missing COVID years.
- [AI Prompts: Three prompt templates that work](https://ehsanx.github.io/HDSx/weeks/week06-visualization/viz05-ai-prompts-and-audit.html#three-prompt-templates-that-work): prompting with specifics.
- [AI Prompts: The paper-trail rule (still in force)](https://ehsanx.github.io/HDSx/weeks/week06-visualization/viz05-ai-prompts-and-audit.html#the-paper-trail-rule-still-in-force): documenting prompts in homework.

---

- prompt: prompt-notes.md @ 47ff9ea
- prompt-hash: d3f96f95a529
- model: claude-opus-5-5 (requested: opus)
- backend: claude
- inputs: transcript-plaud.md, materials.md
- generated: 2026-12-02
