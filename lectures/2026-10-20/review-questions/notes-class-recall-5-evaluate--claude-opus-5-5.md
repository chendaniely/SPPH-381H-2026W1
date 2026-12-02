# Visualising NHANES with ggplot2: review questions, tier 5 — Evaluate

Date: 2026-10-20

Instructor: Daniel Chen

*Tier 5 of 5: Evaluate. Decide and justify your verdict before you read the answer; the criteria are the ones given in class.*

## 1. Overplotting and transparency (`alpha`) ([Your first plot](https://ehsanx.github.io/HDSx/weeks/week06-visualization/viz02-grammar-and-first-plot.html#your-first-plot))

*00:21:57–00:25:30*

- **Q:** A teammate adds `alpha` to `geom_point()` in the `Age` by `Weight` scatter plot and says the overplotting problem is now solved. Assess that claim.
    - **A:** Not solved. The instructor called `alpha` only the "first line of defense." In class it made the less common, heavier weights stand out, but the dense middle of the plot was still overplotted, so other approaches are needed there. *(00:24:45)*

- **Q:** A classmate reads the dense band of the raw `Age` by `Weight` scatter plot and concludes how many people sit in each region. Is that a sound reading of an overplotted scatter plot?
    - **A:** No. Overplotting means you cannot tell whether an area holds a thousand people or fifteen, because points are drawn on top of one another. A scatter plot is good for a broad, top-level view of the relationship, not for judging how many people are in a region. *(00:21:57)*

## 2. "Removed rows containing missing values" ([Silent missingness](https://ehsanx.github.io/HDSx/weeks/week06-visualization/viz04-misleading-design.html#silent-missingness))

*00:25:30–00:29:47*

- **Q:** An AI agent gives you code for an `Age` by `Weight` scatter plot. The figure looks fine, so you paste it into your report without reading the console, which shows red text about removed rows. Is the figure ready?
    - **A:** No. Red text is not always an error, and the figure still appeared. But the message said 1,690 rows with missing values had been dropped, and you miss that if you only look at the figure. Your next step should be to find out where the missingness is and how much there is. *(00:26:57)*

- **Q:** Someone suggests that, instead of dropping records with a missing `Age` or `Weight`, the plot should draw them at zero on the missing axis so that no data is lost. Is that a better choice?
    - **A:** No. A row of dots along the bottom would suggest that many people have a value of zero, and that is deceptive, because zero does not mean the same thing as `NA`. Dropping these points from the plot makes sense, but the dropped count still has to be dealt with. *(00:28:46)*

## 3. Matching the figure to the variable type ([Three things to check on every plot](https://ehsanx.github.io/HDSx/weeks/week06-visualization/viz02-grammar-and-first-plot.html#three-things-to-check-on-every-plot))

*00:29:47–00:33:04*

- **Q:** After checking the top of the age range with `filter(Age >= 80)` and a count, a teammate keeps the `Age` by `Weight` scatter plot as the way to show how many people are aged 80. Judge that choice.
    - **A:** It is a poor choice. About 2,000 points sit along the single column at age 80, so the scatter plot is overplotted exactly where the question is asked. The instructor concluded that another way of summarising the data was needed, such as grouping age and counting per group. *(00:32:31)*

## 4. Labels, themes and self-documenting figures ([Three things to check on every plot](https://ehsanx.github.io/HDSx/weeks/week06-visualization/viz02-grammar-and-first-plot.html#three-things-to-check-on-every-plot))

*00:33:04–00:36:28*

- **Q:** An AI assistant's scatter plot labels the y-axis just "Weight", with no unit anywhere in the figure. Would you put it in a report?
    - **A:** Not as is. For variables like weight, it is important to give the actual unit, here kilograms. A figure should be self-documenting, because readers often look only at the figure, and they skip poorly labelled ones out of frustration. *(00:34:37)*

- **Q:** Space is tight, so a teammate leaves the units out of the axis labels and states them in the subtitle instead. Is that acceptable?
    - **A:** Yes. The instructor said that when space is constrained you can put units or labels in the title or subtitle, as long as they are documented somewhere in the figure. *(00:35:35)*

## 5. Don't let the AI interpret your plot ([A note on what NOT to ask the AI](https://ehsanx.github.io/HDSx/weeks/week06-visualization/viz05-ai-prompts-and-audit.html#a-note-on-what-not-to-ask-the-ai))

*00:36:28–00:40:17*

- **Q:** You paste your NHANES scatter plot into ChatGPT and ask "what do you see?". It confidently describes a pattern and says it looked at your image. Should its description become your figure's finding?
    - **A:** No. NHANES appears in a huge number of papers and classes, so the model may recognise the dataset and report findings from its training data rather than from your image. In the talk the instructor described, the sign in the cars data had been flipped, and an LLM still confidently reported the original relationship. Interpretation is your job: slow down and write it yourself. *(00:39:21)*

## 6. What a title and labels should say ([What a "good" descriptive plot does](https://ehsanx.github.io/HDSx/weeks/week06-visualization/viz01-overview-and-goals.html#what-a-good-descriptive-plot-does))

*00:40:17–00:44:00*

- **Q:** A figure's title reads "Age and weight", with no mention of where the data come from anywhere in the figure. Critique it.
    - **A:** It falls short on two counts. The convention is to name variables as y by x ("Weight by age"). The data source should also appear, in the title, the subtitle or a footnote, because contextualising your dataset is really important. *(00:41:45)*

## 7. Interview exercise: swapping weight for BMI

*00:49:14–00:55:29*

- **Q:** A teammate argues that switching the y-axis from `Weight` to `BMI` is only a change of units, so the new plot needs no fresh interpretation. Defend or reject this.
    - **A:** Reject it. In class the shape of the plot changed: it flattened compared with weight, because BMI accounts for height and is not just a shift in units. Any transformation has pros and cons, so it needs its own reading. *(00:54:58)*

- **Q:** After the switch to `BMI`, the plot keeps its old title and y-axis label for weight. Is it ready?
    - **A:** No. When the variable changes, the title and axis label must change with it; in class they were updated to say BMI. *(00:54:11)*

- **Q:** A study of elite athletes plans to use BMI as its measure of body size because BMI standardises weight by height. Assess this plan.
    - **A:** It is risky. BMI is a useful proxy in the general population because it combines weight and height. However, it is a proxy with problems, and the instructor said it "totally fails for athletes." *(00:52:35)*

## 8. Adding a categorical variable with colour

*00:55:29–01:01:45*

- **Q:** After colouring the scatter plot by gender, a teammate reports "the same 1,690 missing rows as before" in the caption. Is that accurate?
    - **A:** No. After the gender colour was added, about 9,000 rows were dropped instead of 1,690, because points missing gender cannot be plotted either. The console message has to be re-read every time a variable is added. *(01:01:09)*

- **Q:** From the gender-coloured scatter plot, a classmate concludes that one region has more female participants because it "looks more red." Is that conclusion justified?
    - **A:** No. The plot is so overplotted that you cannot know how many points are hidden behind other points, so a colour impression is not evidence. *(01:00:10)*

## 9. Binning and facets

*01:01:45–01:07:20*

- **Q:** After faceting the BMI scatter plot by income group, a teammate wants to report that the low-income panel contains more women. Is the faceted figure enough to support that claim?
    - **A:** No. Everything was still overplotted, so conclusions from the panels are hard. At most the panels suggest a hypothesis that needs to be shown another way, visually or numerically. *(01:07:20)*

## 10. Testing a visual hunch with a count table, using Claude Code

*01:07:20–01:15:18*

- **Q:** A small sub-analysis confirms that the low-income group has more women. A teammate wants to leave this out of the figure entirely. Recommend what to do.
    - **A:** Include it. Once a small sub-analysis proves to you that what you see is true, you might put that finding into the figure, for example as a subtitle, or make it part of your study's story. *(01:10:09)*

## 11. Reading AI code: `count()`, small chunks, and `pivot_wider()`

*01:15:18–01:24:36*

- **Q:** The AI's code uses `count()`, a function you have not been taught. Should you accept the table without checking?
    - **A:** No. You can check it against code you already know: `count()` does a `group_by()` + `summarise()` with `n` under the hood. You can also ask the LLM to rewrite it that way and compare the results. *(01:15:18)*

- **Q:** The count table shows about 2,000 more females than males in the low-income group. A teammate wants to call this a significant difference. Judge that wording.
    - **A:** It overreaches. Whether the gap is significant is "probably, maybe, maybe not." In exploratory data work, where you are not trying to make claims, it is valid only as an observation about what is happening in this data. *(01:16:15)*

- **Q:** A classmate pastes the whole homework into an LLM and says "go and do it" instead of asking small questions. Assess this approach for real data work.
    - **A:** It is a poor approach. Small, specific prompts give small chunks of code that are much easier to review and understand. For real work you need to understand the data yourself, because details the model does not flag, such as the gender gap in the low-income group, may matter later. *(01:19:09)*

- **Q:** A teammate wants to feed the `pivot_wider()` output, with separate male and female columns, straight into `ggplot()` and colour by gender. Is that table the right shape for the plot?
    - **A:** No. `ggplot()` has to point to a variable, here a single gender column, not separate male and female columns. The wide table is a good format for a report, while the long table is the one the plot needs. *(01:21:58)*

- **Q:** You plan to use the `pivot_wider()` table in a report as the complete gender-by-income breakdown. Is it complete?
    - **A:** Not necessarily. The instructor noticed that this version dropped the missing counts. Check for that, and look for an argument that keeps them, before presenting the table as complete. *(01:20:09)*

## 12. Linear models, and weighted vs unweighted survey data ([Weighted-vs-unweighted ambiguity](https://ehsanx.github.io/HDSx/weeks/week06-visualization/viz04-misleading-design.html#weighted-vs-unweighted-ambiguity))

*01:27:03–01:30:56*

- **Q:** A teammate presents the class's NHANES weight-by-age plot as showing how weight changes with age in the population. Is that acceptable?
    - **A:** No. No weight variable was used anywhere in the class analysis, so the data are unweighted. The plots show exactly what was collected and are not adjusted to represent the population. With health survey data you must be very clear whether you used weighted or raw values. *(01:30:03)*

## 13. Missingness analysis and hidden small groups ([Hidden small-cell counts](https://ehsanx.github.io/HDSx/weeks/week06-visualization/viz04-misleading-design.html#hidden-small-cell-counts))

*01:30:56–01:39:57*

- **Q:** A teammate drops the `NA` income group from the gender-by-income table because it is small and off-topic, and writes nothing more about it. Is that enough?
    - **A:** Dropping it for that point is okay. However, the write-up still needs a missingness analysis, to check that data are missing for an essentially random reason. An extreme example would be a dataset with no low-income women at all, which could be caused by data collection or by rows lost when data were combined. *(01:31:54)*

- **Q:** A teammate puts the missing-value counts directly onto the figure itself, crowding the main comparison. Is that the right place for them?
    - **A:** Not usually. The figure should show its main point. How much is missing and what was dropped typically goes in the figure caption, with any further detail in the body text. *(01:32:50)*

- **Q:** A study of LGBTQIA+ health uses this dataset, where gender appears only as male and female, without asking why. Assess this.
    - **A:** It is very concerning. You need to find out whether the data were collected with only two options, or whether other, low-frequency categories were dropped on import. Checking what is actually missing from your data matters because missing categories make visualisations misleading. *(01:34:50)*

## 14. Reading a polished figure and spotting a zoomed axis ([Truncated y-axis exaggeration](https://ehsanx.github.io/HDSx/weeks/week06-visualization/viz04-misleading-design.html#truncated-y-axis-exaggeration))

*01:39:57–01:43:49*

- **Q:** The mean BMI by `IncomeGroup` across `Cycle` plot uses a manual y-axis setting and shows lines climbing steeply. A teammate concludes "BMI is clearly increasing over time." Judge the conclusion.
    - **A:** It is unsafe. The y-axis does not start at zero, and without the zoom the lines look relatively flat. Zoomed axes are a common way to exaggerate claims in public-facing figures, and they take only one line of code. *(01:42:50)*

## 15. The missing COVID years and the n ≥ 30 filter ([Prepare a Descriptive Summary](https://ehsanx.github.io/HDSx/weeks/week06-visualization/viz03-worked-example.html#prepare-a-descriptive-summary))

*01:43:49–01:51:36*

- **Q:** The BMI-by-cycle figure omits the 2019–2021 cycles because an upstream `filter(n >= 30)` removed them. Its only hint is the n = 30 rule. Is that disclosure adequate?
    - **A:** No. The instructor said dropping groups at n = 30 is not "loud enough" to tell a reader that a big chunk of data, the COVID years, is missing. Nothing around the figure suggests why those years disappeared. *(01:44:28)*

- **Q:** To flag the missing COVID cycles, a teammate proposes a facet with a gap, even though only one point would sit in the second panel. Is there a better option?
    - **A:** Yes. A facet with only one point "looks weird," and the instructor was not sure `ggplot2` can draw a jagged axis break. His next prompt would ask to keep the COVID years and draw them with a dotted line. *(01:46:09)*

- **Q:** You receive already-summarised data by `Cycle` and plot it straight away without checking which cycles are present. Is that acceptable?
    - **A:** No. Take the unique values or counts of `Cycle` and check whether all the years are covered. If any are missing, find out why, because summarised data from elsewhere often leaves out or flags the COVID years. *(01:48:18)*

- **Q:** An analysis of life-insurance deaths treats the extra deaths in 2020–2022 as raw counts with no further thought. Assess this.
    - **A:** It is risky. COVID is a confounder: differences in those years may come from COVID rather than from the effect you are studying. You may need extra processing to adjust for it, and you should talk about it if it is relevant to your dataset. *(01:51:06)*

## 16. Prompting, labels and limitations ([Three prompt templates that work](https://ehsanx.github.io/HDSx/weeks/week06-visualization/viz05-ai-prompts-and-audit.html#three-prompt-templates-that-work))

*01:51:36–01:57:13*

- **Q:** You give an AI assistant a picture of a figure and ask it to "recreate this image." Is that a good prompt?
    - **A:** No. Give it the actual dataset and be as specific as you can: the variable names, the columns, the figure type, and data types where they are unclear (for example, that `Cycle` is categorical). The more specific you are, the better the first answer. *(01:52:35)*

- **Q:** You prompt a web chat interface for a finished plot and accept its title and legend as written. You had filtered the data upstream with `filter(n >= 30)`. Are those labels trustworthy?
    - **A:** No. A web chat cannot see your earlier processing, so it does not know you filtered the data. You should write the labels, title and legend yourself, or prompt for them in detail and let the LLM only copy-edit. *(01:54:32)*

- **Q:** A mean BMI plot does not start its y-axis at zero. A reviewer rejects it on that ground alone. Is the rejection justified?
    - **A:** Not automatically. A BMI of zero barely exists, so truncating the axis can be valid. It becomes a problem only when the truncation overemphasises a relationship that is not there. *(01:56:18)*

## 17. Log scales

*01:57:13–02:00:09*

- **Q:** For a general-public report, a teammate puts a bar chart's axis on a log scale so that a tiny group and a huge group fit on one figure. Recommend for or against.
    - **A:** Probably against. Log scales are mentally taxing for most people, which is why public-facing figures tend to avoid them. Splitting low and high groups or using facets serves that audience better. A log scale fits only when it is the story you are telling, or the readers work in log scale anyway. *(01:59:00)*

## 18. Homework expectations and documenting prompts ([The paper-trail rule (still in force)](https://ehsanx.github.io/HDSx/weeks/week06-visualization/viz05-ai-prompts-and-audit.html#the-paper-trail-rule-still-in-force))

*02:00:09–02:03:10*

- **Q:** For Assignment 5, a student pastes the entire multi-turn chat transcript as the record of their prompts. Is that what is asked for?
    - **A:** No. The full transcript gets very long very fast. A summary of what you asked for is fine, and the prompt does not have to be verbatim. The test is what you would actually type to reproduce that code. *(02:02:40)*

- **Q:** A student submits working, AI-generated code with no record of the prompts, reasoning that the code is what gets graded. Judge that.
    - **A:** It misses the point. The course assumes you use AI, and the prompts are the thing you are asked to document, because writing code by hand is not what the course is asking for. A prompt also helps you later understand code you do not fully follow. *(02:01:48)*

---

- prompt: prompt-recall-5-evaluate.md @ a4a33f4
- prompt-hash: 2db01fac3469
- model: claude-opus-5-5 (requested: opus)
- backend: claude
- inputs: transcript-plaud.md, materials.md
- notes-input: notes-class-main--claude-opus-5-5.md @ 74452a6c6bdc
- generated: 2026-12-02
