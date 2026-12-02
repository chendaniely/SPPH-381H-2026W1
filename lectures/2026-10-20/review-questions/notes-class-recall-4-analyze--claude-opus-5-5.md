# Visualising NHANES with ggplot2: review questions, tier 4 — Analyze

Date: 2026-10-20

Instructor: Daniel Chen

*Tier 4 of 5: Analyze. Take each one apart yourself before you read the answer; tiers 1 to 3 cover the facts, reasons and steps it relies on.*

## 1. Building the plot layer by layer ([Your first plot](https://ehsanx.github.io/HDSx/weeks/week06-visualization/viz02-grammar-and-first-plot.html#your-first-plot))

*00:15:36–00:21:57*

- **Q:** Break down the weight-by-age scatter plot the class built one piece at a time, from `ggplot()` on its own to `+ geom_point()`. What does each step add to the figure, and why are there still no dots until the last step?
    - **A:** `ggplot()` on its own gives a blank square, because `ggplot2` is a layering system and this is only the canvas. Giving it the `nhanes` data frame still leaves the canvas blank: R has data but no instruction about which columns to use or what to draw. Adding `aes(x = Age, y = Weight)` draws the axes and their scales, but there are still no dots, because no geometry has been chosen. The literal `+` then adds a `geom_point()` layer, which tells `ggplot2` to draw points, and a dot appears for each record. *(00:20:18)*

## 2. Overplotting and transparency (`alpha`) ([Your first plot](https://ehsanx.github.io/HDSx/weeks/week06-visualization/viz02-grammar-and-first-plot.html#your-first-plot))

*00:21:57–00:25:30*

- **Q:** Examine the weight-by-age scatter plot before and after `alpha` was added to `geom_point()`. Which parts of the figure became readable with transparency, and which part stayed overplotted?
    - **A:** Without `alpha`, points sit on top of one another, so you cannot tell whether an area holds a thousand people or fifteen. Transparency makes overlapping regions darker, which in principle shows density. In class, it helped at the edges: the less common, heavier weights stood out, and a weight around 200 kg was revealed as a large outlier once the units were confirmed as kilograms. The dense middle of the plot was still overplotted, so `alpha` is only a "first line of defense", and other approaches are needed there. *(00:23:46)*

## 3. "Removed rows containing missing values" ([Silent missingness](https://ehsanx.github.io/HDSx/weeks/week06-visualization/viz04-misleading-design.html#silent-missingness))

*00:25:30–00:29:47*

- **Q:** Set the way `group_by()` + `summarise()` dealt with missing values in earlier weeks beside the way `ggplot2` dealt with them in the weight-by-age scatter plot. On what points do they differ, and where in a `ggplot2` workflow is the missingness easy to miss?
    - **A:** With `group_by()` + `summarise()`, a missing value made the summary itself show `NA`. You then had to add `na.rm = TRUE` deliberately, which is an explicit choice about how to handle it. `ggplot2` instead drops any row where age or weight (or both) is missing, still draws the figure, and only reports "removed 1,690 rows" in red console text that is not an error. If an AI agent hands you plot code and you look only at the figure, you can miss that it dropped about sixteen hundred rows of your data. Dropping is also preferable to plotting those rows at zero, which would be deceptive because zero is not the same as `NA`. *(00:26:57)*

## 4. Matching the figure to the variable type ([Three things to check on every plot](https://ehsanx.github.io/HDSx/weeks/week06-visualization/viz02-grammar-and-first-plot.html#three-things-to-check-on-every-plot))

*00:29:47–00:33:04*

- **Q:** Relate the `filter(Age >= 80)` count the class ran to the weight-by-age scatter plot. What did the count confirm about the figure, and what did it reveal about overplotting?
    - **A:** The `filter()` kept rows with `Age` of 80 or more, and the count showed that ages in the dataset stop at 85. That matched where the points end on the figure's x-axis, so the plot and the data agree. The count also showed that the single column of points at age 80 holds about two thousand records. That is overplotting a scatter plot cannot show. Taken together, the count suggested that a scatter plot may not be the best summary here; binning age into groups was one alternative mentioned. *(00:31:39)*

## 5. Don't let the AI interpret your plot ([A note on what NOT to ask the AI](https://ehsanx.github.io/HDSx/weeks/week06-visualization/viz04-misleading-design.html#silent-missingness))

*00:36:28–00:40:17*

- **Q:** Break down the cars-dataset experiment from the Scientific Python conference talk into its steps. What did each step contribute to showing that an LLM was not reading the image?
    - **A:** The presenters started from a well-known dataset in which fuel efficiency falls as horsepower rises. They deliberately flipped the sign in the raw data, so their figure showed fuel efficiency rising with horsepower. They then gave the LLM that figure and asked what it saw. The LLM confidently reported the original inverse relationship while saying it could see the image. Because the figure and the reported finding disagreed, the answer must have come from training data about a popular dataset, not from the image. The instructor warned that the same risk applies to NHANES, which is heavily published on. *(00:38:25)*

## 6. What a title and labels should say ([What a "good" descriptive plot does](https://ehsanx.github.io/HDSx/weeks/week06-visualization/viz01-overview-and-goals.html#what-a-good-descriptive-plot-does))

*00:40:17–00:44:00*

- **Q:** Take apart the labelled weight-by-age figure, built with `labs()` and `theme_minimal()`. Which job does each piece of text do in making the figure self-documenting?
    - **A:** The title or subtitle names the two variables in the "y by x" convention (dependent by independent), as in weight by age. The data source, here NHANES, appears in the title or in a subtitle or footnote, which puts the figure in context. The axis labels carry the units, such as kilograms for weight. If space is tight, units can go in the title or subtitle, as long as they are documented somewhere in the figure. Saying what each mark represents, for example one point per record, matters because points may also be coloured or sized by other variables. *(00:41:45)*

## 7. Interview exercise: swapping weight for BMI

*00:49:14–00:55:29*

- **Q:** Break down what changed when the scatter plot's y variable was switched from `Weight` to `BMI`. Which changes were cosmetic, and which change shows BMI is more than a change of units?
    - **A:** Moving to BMI worked because BMI is also continuous, so the scatter plot still made sense. The title and y-axis label then had to be rewritten to say BMI; that is a labelling fix. The more important change was the shape of the curve: compared with weight, it flattened and the rise-then-dip became less dramatic. That happens because BMI standardises weight by height. So BMI accounts for something else rather than just rescaling, and, like any transformation, it has pros and cons. *(00:54:58)*

## 8. Adding a categorical variable with colour

*00:55:29–01:01:45*

- **Q:** Trace the number of dropped rows from the first weight-by-age scatter plot to the version coloured by gender. Which step changed it, and what does that show about how `ggplot2` decides which rows to drop?
    - **A:** The first scatter plot, mapping only age and an outcome, removed 1,690 rows. Those rows were missing age or the y variable (one or both). After `color =` the gender column was added inside `aes()`, the message jumped to about nine thousand rows. The only cause was the extra variable: `ggplot2` also cannot plot any record that is missing gender. Each new mapping adds another way for a row to be dropped, so the message needs re-reading every time a variable is added. *(01:01:09)*

## 9. Binning and facets

*01:01:45–01:07:20*

- **Q:** Distinguish the ways the class discussed to bring categorical information into the BMI-by-age scatter plot: colour, binning, `facet_wrap()` and `facet_grid()`. What does each carry, and why was faceting chosen for income group?
    - **A:** Colour inside `aes()` was already used for gender, so it could not also carry income group. Binning turns a continuous variable into categories such as low, medium and high, which is how an income group variable was probably made from a household income number. Faceting splits the plot into panels by category. `facet_wrap()` takes one categorical variable, and `facet_grid()` lays panels out in two dimensions for two categorical variables. Faceting by income group therefore kept gender on colour, though overplotting within each panel still limited the conclusions. *(01:05:32)*

## 10. Testing a visual hunch with a count table, using Claude Code

*01:07:20–01:15:18*

- **Q:** Break down the workflow the class followed, from the faceted, gender-coloured plot to the count table made in Claude Code. What did each step contribute?
    - **A:** It began with a visual impression in the faceted plot: some regions looked redder, so perhaps there were more females in the low-income group. Because of overplotting, the impression alone could not be trusted, so the class turned it into a question that a frequency count could answer. The instructor then prompted Claude Code for one specific thing: a table of counts of gender by income group, placed at a specific line in the file. That returned a small chunk of code to read. If the count confirmed the hunch, the finding could go back into the figure, for example as a subtitle, or into the study's story. *(01:12:29)*

## 11. Reading AI code: `count()`, small chunks, and `pivot_wider()`

*01:15:18–01:24:36*

- **Q:** Separate the long table produced by `count()` from the wide table produced by `pivot_wider()`. How is each one laid out, what does each suit, and what did `pivot_wider()` lose in class?
    - **A:** `count()`, which works like `group_by()` + `summarise()` with `n`, gave one row per income group and gender combination, with an income group column, a gender column and a count. `pivot_wider()` reshaped it so that each row is one income group, with separate male and female columns. That is more compact and often better for a report. `ggplot2` needs the long shape, because it must point to a variable called gender, not to separate female and male columns. The instructor also noticed that this wider version dropped the missing counts. *(01:21:58)*

- **Q:** Examine the counts of gender by income group that the class got from `count()`. Which comparisons mattered for the hunch about the low-income group, and how far can the result be taken?
    - **A:** In the high-income group the female and male counts were roughly the same, and the middle-income counts were also similar. In the low-income group there were roughly two thousand more females than males, which is the comparison that supports the hunch. The instructor called this a valid exploratory observation about what is in the data. Whether the difference is "significant" is a separate question that the count does not answer. *(01:15:18)*

## 12. Linear models, and weighted vs unweighted survey data ([Weighted-vs-unweighted ambiguity](https://ehsanx.github.io/HDSx/weeks/week06-visualization/viz04-misleading-design.html#weighted-vs-unweighted-ambiguity))

*01:27:03–01:30:56*

- **Q:** Distinguish combining variables, as BMI does, from survey weighting. What problem does each address, how is each done, and which one applied to the plots made in class?
    - **A:** BMI combines several variables, weight and height, into one standardised measure for each person. Survey weighting addresses a different problem: a random sample rarely reaches every demographic in the same proportion, as with sampling UBC students early in the morning versus late at night. To correct for this, surveys compare the sample with census data and boost under-represented groups through a weight column. No weight variable was used in class, and it may not exist in the classroom subset, so every plot showed unweighted data, exactly as collected. With health survey data you must be explicit about which you used. *(01:29:05)*

## 13. Missingness analysis and hidden small groups ([Hidden small-cell counts](https://ehsanx.github.io/HDSx/weeks/week06-visualization/viz04-misleading-design.html#hidden-small-cell-counts))

*01:30:56–01:39:57*

- **Q:** Suppose a dataset had no low-income women at all. Separate the possible sources of that gap that the instructor listed, and say what each would mean for the analysis.
    - **A:** The population might genuinely not exist in the data, which would be a real feature. The data collection might not have selected for that group, which would be a sampling problem. Or something may have happened when data were combined, so that those values were silently dropped, which would be a processing error. Any of these makes the missingness non-random, which is why dropping data calls for a missingness analysis. The amount missing and what was dropped then belong in the figure caption, with more detail in the body text. *(01:31:54)*

- **Q:** Point out the stages at which a small or unexpected category can disappear before a figure is drawn, using the class's examples of the `NA` income group and the gender variable.
    - **A:** At the display stage, a small group such as the `NA` income group can be dropped because it takes up space and is barely visible beside larger counts. At the collection stage, a survey may have offered only male and female as options. At the import stage, low-frequency categories may have been dropped when the data were read in. For a study of LGBTQIA+ populations, seeing only two gender categories would be very concerning. You have to find out which stage caused it, because the figure alone cannot tell you. *(01:34:50)*

## 14. Reading a polished figure and spotting a zoomed axis ([Truncated y-axis exaggeration](https://ehsanx.github.io/HDSx/weeks/week06-visualization/viz04-misleading-design.html#truncated-y-axis-exaggeration))

*01:39:57–01:43:49*

- **Q:** Break down the mean-BMI-by-income-group-across-`Cycle` plot into the pieces of code the instructor read aloud. Match each piece to what it shows in the figure, and point out which piece changes the claim the figure makes.
    - **A:** `aes()` maps `Cycle` and mean BMI, with colour and grouping by income group. `geom_line()` and `geom_point()` draw the lines and dots, and a colour palette sets the colours. `labs()` sets the title, axis labels and legend title. Theme settings give the larger font, the angled x-axis text and the legend at the bottom; these are purely visual tweaks. The piece that changes the claim is the manual setting of the y-axis: because the axis does not start from zero, BMI appears to rise over time, while the unzoomed plot looks relatively flat. The instructor warned that this exaggeration takes one line of code and is very common in public-facing figures. *(01:41:52)*

## 15. The missing COVID years and the n ≥ 30 filter ([Prepare a Descriptive Summary](https://ehsanx.github.io/HDSx/weeks/week06-visualization/viz03-worked-example.html#prepare-a-descriptive-summary))

*01:43:49–01:51:36*

- **Q:** Trace the missing 2019–2021 cycles in the mean-BMI-by-income-group plot back through the steps that produced the figure. At which step were they lost, and why did nothing in the figure show it?
    - **A:** The data were grouped and summarised with `group_by()` + `summarise()`, which counted the records in each group. A later `filter()` then kept only groups with at least 30 records, the simplified rule of thumb from t-test-style statistics. The COVID-era cycles fell below that cutoff and were removed before plotting began. Nothing around the figure suggested why they were missing; the gap was so subtle that the instructor said he almost missed it. Removing the `n >= 30` filter would bring the COVID years back, and checking the unique values or counts of `Cycle` would have exposed the gap. *(01:46:57)*

## 16. Prompting, labels and limitations ([Three prompt templates that work](https://ehsanx.github.io/HDSx/weeks/week06-visualization/viz05-ai-prompts-and-audit.html#three-prompt-templates-that-work))

*01:51:36–01:57:13*

- **Q:** Differentiate what a coding harness such as Copilot can know about your analysis from what a web chat interface can know. How does that difference affect who should write the figure's labels and limitations?
    - **A:** A harness such as Copilot reads your files, though it may still miss a piece of code or lack context for a question asked out of the blue. A web chat interface cannot read your code from top to bottom, so it does not know you filtered to groups with more than thirty records. It can still produce good `ggplot2` code to copy and paste, but its title, labels and legend will ignore the processing you did. So you should write the labels, title, legend and limitations yourself, or prompt for them in detail, and let the LLM only copy-edit your wording. *(01:54:32)*

---

- prompt: prompt-recall-4-analyze.md @ a4a33f4
- prompt-hash: 1fe17cd65a6c
- model: claude-opus-5-5 (requested: opus)
- backend: claude
- inputs: transcript-plaud.md, materials.md
- notes-input: notes-class-main--claude-opus-5-5.md @ 74452a6c6bdc
- generated: 2026-12-02
