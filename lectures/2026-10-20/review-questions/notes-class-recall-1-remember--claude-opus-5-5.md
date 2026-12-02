# Visualising NHANES with ggplot2: review questions, tier 1 — Remember

Date: 2026-10-20

Instructor: Daniel Chen

*Tier 1 of 5: Remember. Answer each question before you read its answer; tiers 2 to 5 build on these.*

## 1. Class format and announcements ([Deadline and link to M1](https://ehsanx.github.io/HDSx/weeks/week06-visualization/viz07-assignment-a5-and-reference.html#deadline-and-link-to-m1))

*00:00:00–00:03:33*

- **Q:** What kind of event was this visualization class modelled on?
    - **A:** Current technical interviews. In these, a candidate works with an AI agent or coding harness while the interviewer watches and asks questions about how they use it. *(00:00:58)*

- **Q:** Which AI agent did the instructor name as the one the class works with in this interview-style format?
    - **A:** Copilot. *(00:00:58)*

- **Q:** State what the instructor said many technical interviewers no longer care much about.
    - **A:** The code you write, because they trust that everyone can write the code. *(00:00:58)*

- **Q:** What were the T-shirts in class for?
    - **A:** To motivate audience participation. They were Posit conference shirts with the R packages printed on the back. *(00:00:58, 00:49:14)*

- **Q:** List the two things due next Monday that were announced at the start of class.
    - **A:** The individual assignment on visualization, and Milestone 1 of the group project. *(00:01:53)*

- **Q:** What are students doing in Milestone 1 of the group project?
    - **A:** Planning out their group project. *(00:01:53)*

## 2. Where the course has been ([Connection](https://ehsanx.github.io/HDSx/weeks/week06-visualization/#connection))

*00:03:33–00:05:14*

- **Q:** List the topics the instructor recapped from earlier in the course.
    - **A:** R as a programming language, version control, the group project, and Python last week. *(00:03:33)*

- **Q:** What did the instructor say version control lets you do?
    - **A:** It moves your code from whatever coding interface you use to a location that is shareable. *(00:03:33)*

- **Q:** Do students need to code in Python in this course?
    - **A:** No. *(00:04:17)*

- **Q:** State the main point of last week's Python material.
    - **A:** The tools the class works with, here VS Code, can handle other programming languages. *(00:04:17)*

- **Q:** According to the instructor, what is the same across programming languages even when the words differ?
    - **A:** The concepts. *(00:04:17)*

- **Q:** What skill did the instructor say much of this comes down to?
    - **A:** Being able to read through the actual code. *(00:05:14)*

## 3. Setting up: the NHANES data, and CSV vs RDS files ([Case Study Data Analysis](https://ehsanx.github.io/HDSx/weeks/week06-visualization/#case-study-data-analysis))

*00:05:14–00:08:57*

- **Q:** Which homework assignment did the class work through in this session?
    - **A:** Assignment 5. *(00:03:33)*

- **Q:** Name the dataset used for all of the class demos.
    - **A:** NHANES. Today's file was the NHANES equity CSV. *(00:06:16)*

- **Q:** Which package does the pasted setup code load?
    - **A:** `tidyverse`. *(00:06:16)*

- **Q:** What is an RDS file?
    - **A:** An object saved directly out of R. It is essentially the computer's memory footprint saved to a file. *(00:07:11)*

- **Q:** List the benefits of RDS files that the instructor gave.
    - **A:** They load back into R a little faster, and the file is typically a little smaller. *(00:07:11)*

- **Q:** Can you double-click an RDS file to open it in Excel or Google Sheets?
    - **A:** No. RDS files are not plain-text spreadsheet files. *(00:07:11)*

- **Q:** Name the two other statistical software packages the instructor said have their own data formats.
    - **A:** SAS and Stata. *(00:07:11)*

- **Q:** Can R read files saved by SAS?
    - **A:** Yes. Open-source tools like R can read other programs' data files, so you are not limited to opening SAS files in SAS. *(00:08:05)*

## 4. Check that your file is really a Quarto file ([Setup](https://ehsanx.github.io/HDSx/weeks/week06-visualization/viz02-grammar-and-first-plot.html#setup))

*00:08:57–00:10:10*

- **Q:** What visual cue did the instructor look for after pasting code into the file?
    - **A:** A button for running the code cell. *(00:08:57)*

- **Q:** What was the file being treated as when the run buttons did not appear?
    - **A:** A normal Markdown file instead of a Quarto Markdown (QMD) file. *(00:08:57)*

- **Q:** What does QMD stand for?
    - **A:** Quarto Markdown. *(00:08:57)*

- **Q:** List what changes once the file is a proper Quarto file.
    - **A:** Syntax highlighting improves, and the run-cell button appears. *(00:08:57)*

## 5. The grammar of a ggplot ([The five moving parts](https://ehsanx.github.io/HDSx/weeks/week06-visualization/viz02-grammar-and-first-plot.html#the-five-moving-parts))

*00:10:10–00:15:36*

- **Q:** What does the "gg" in `ggplot` stand for?
    - **A:** Grammar of Graphics. *(00:10:58)*

- **Q:** What is the first thing given to `ggplot()`?
    - **A:** The data frame (`nhanes`). *(00:10:58)*

- **Q:** State what the instructor said putting the data frame first makes easier in the tidyverse.
    - **A:** It makes it easier to pipe objects from data cleaning straight into plotting. *(00:10:58)*

- **Q:** What does `aes` stand for in `ggplot2`?
    - **A:** Aesthetic. It is the notation for pointing to columns (variables) in the data frame. *(00:12:55)*

- **Q:** In `aes(x = Age, y = Weight)`, which variable goes on which axis?
    - **A:** Age goes on the x-axis and weight on the y-axis. *(00:12:55)*

- **Q:** What prefix do the `ggplot2` functions that specify the type of figure share?
    - **A:** `geom_`. *(00:13:45)*

- **Q:** Which `geom_` function draws a scatter plot?
    - **A:** `geom_point()`. It is not called "geom_scatterplot" because a scatter plot is a bunch of points drawn on the screen. *(00:14:42)*

- **Q:** What did the instructor say he likes about the `ggplot2` documentation?
    - **A:** It is very visual, with many examples to work from once you know the type of figure you want. *(00:13:45)*

## 6. Building the plot layer by layer ([Your first plot](https://ehsanx.github.io/HDSx/weeks/week06-visualization/viz02-grammar-and-first-plot.html#your-first-plot))

*00:15:36–00:21:57*

- **Q:** What went wrong with the plots on the instructor's computer?
    - **A:** Plots were not opening inside the usual editor window, so he copied the code into a new file to continue. *(00:17:20, 00:18:13)*

- **Q:** What do you get if you run `ggplot()` on its own?
    - **A:** A blank square, a blank canvas. *(00:18:46)*

- **Q:** What kind of system did the instructor call `ggplot2`?
    - **A:** A layering system. *(00:18:46)*

- **Q:** What does the plot show after the data frame is given to `ggplot()`, but nothing else?
    - **A:** Still nothing: it has a dataset but no further information to work with. *(00:19:38)*

- **Q:** What appears once `aes(x = Age, y = Weight)` is added, and what is still missing?
    - **A:** The axes and their components appear, but there are no dots yet. *(00:20:18)*

- **Q:** Which symbol adds a new layer such as `geom_point()` to a ggplot?
    - **A:** A literal `+`. *(00:20:18)*

- **Q:** What do `geom_smooth()` and `geom_sf()` draw?
    - **A:** `geom_smooth()` draws a smoothed-out line, and `geom_sf()` plots things on a map. *(00:21:02)*

- **Q:** Besides points, smoothed lines and maps, list the other geometries the instructor pointed out in the tab-complete list.
    - **A:** Error bars, histograms and box plots. *(00:21:02)*

## 7. Overplotting and transparency (`alpha`) ([Your first plot](https://ehsanx.github.io/HDSx/weeks/week06-visualization/viz02-grammar-and-first-plot.html#your-first-plot))

*00:21:57–00:25:30*

- **Q:** What is the term for so many points drawn on top of one another that you can't tell how many people are in an area?
    - **A:** Overplotting. *(00:21:57)*

- **Q:** What did the instructor say scatter plots are good for?
    - **A:** Getting an overall view of what is happening: the general pattern or relationship between two variables. *(00:22:51)*

- **Q:** State the overall pattern of weight by age that the instructor described in the NHANES scatter plot.
    - **A:** Weight increases in the earlier years, then plateaus, and may drop a little in later years, with a couple of outliers. *(00:22:51)*

- **Q:** Which argument to the points is the first attempt at dealing with overplotting?
    - **A:** `alpha`. *(00:22:51)*

- **Q:** What does `alpha` stand for, and what does it do?
    - **A:** Alpha transparency. It makes the points slightly transparent. *(00:23:46)*

- **Q:** On a plot with `alpha` transparency, what do darker regions show?
    - **A:** More people, because overlapping transparent points look darker. *(00:23:46)*

- **Q:** In what units is the `Weight` variable measured?
    - **A:** Kilograms. The instructor first assumed pounds, then corrected it, and noted that 200 kg is a very big outlier. *(00:25:30)*

## 8. "Removed rows containing missing values" ([Silent missingness](https://ehsanx.github.io/HDSx/weeks/week06-visualization/viz04-misleading-design.html#silent-missingness))

*00:25:30–00:29:47*

- **Q:** How many rows did R report removing when the weight-by-age scatter plot was rerun, and why?
    - **A:** 1,690 rows, because they contained missing values. *(00:25:58)*

- **Q:** Does red text in the R console always mean the code errored?
    - **A:** No. The code worked and the figure was still drawn, but the message reports something you need to deal with. *(00:25:58)*

- **Q:** In earlier weeks, what did `group_by()` with `summarise()` show when it met a missing value?
    - **A:** The summarized number showed `NA`. *(00:26:57)*

- **Q:** Which argument did the class add in earlier weeks to tell a summary not to count missing values?
    - **A:** `na.rm = TRUE`. *(00:26:57)*

- **Q:** What did the instructor warn you can miss if an AI agent gives you plot code and you look only at the figure?
    - **A:** That the plot dropped about sixteen hundred rows of your data. You must pay attention to R's actual response outside the figure. *(00:26:57)*

- **Q:** Which rows does the age-by-weight plot drop?
    - **A:** Any row where age or weight is missing, whether one or both. *(00:27:55)*

- **Q:** State the instructor's point about zero and `NA`.
    - **A:** A zero does not mean the same thing as `NA`. Plotting missing values as dots at zero would be deceiving. *(00:28:46)*

- **Q:** What should your next question be after seeing the missing-values message?
    - **A:** Where the missingness is in your dataset, and how much of it there is. *(00:27:55)*

## 9. Matching the figure to the variable type ([Three things to check on every plot](https://ehsanx.github.io/HDSx/weeks/week06-visualization/viz02-grammar-and-first-plot.html#three-things-to-check-on-every-plot))

*00:29:47–00:33:04*

- **Q:** What type of variable did the instructor call age?
    - **A:** Continuous: a number with a numeric range, even though it usually comes in whole-number increments. *(00:29:47)*

- **Q:** What example of a categorical number did the instructor contrast with age?
    - **A:** Cancer stages: stage zero, one, two, three, four. *(00:29:47)*

- **Q:** What type of variable is weight in this dataset?
    - **A:** Continuous. It is measured in kilograms and has a decimal component. *(00:29:47)*

- **Q:** Which figure is the first way to start working with two continuous variables?
    - **A:** A scatter plot. *(00:30:40)*

- **Q:** What did the class's code do to check the top of the age range?
    - **A:** It filtered to `Age >= 80` and then counted how many records there were at each age. *(00:30:40, 00:31:39)*

- **Q:** What is the oldest age in the class's NHANES dataset?
    - **A:** 85. *(00:31:39)*

- **Q:** About how many points sit in the column at age 80 on the scatter plot?
    - **A:** About two thousand. *(00:32:31)*

## 10. Labels, themes and self-documenting figures ([Three things to check on every plot](https://ehsanx.github.io/HDSx/weeks/week06-visualization/viz02-grammar-and-first-plot.html#three-things-to-check-on-every-plot))

*00:33:04–00:36:28*

- **Q:** What did the instructor say you should have before looking at a plot an LLM gives you?
    - **A:** A reason for looking at that plot: why you want it and how it fits the story you are telling. *(00:33:04)*

- **Q:** Which `ggplot2` layer adds labels to a figure?
    - **A:** `labs()`, short for labels. *(00:34:02)*

- **Q:** List the labels the class added with `labs()`.
    - **A:** `title`, `subtitle`, `x` and `y`. *(00:34:02)*

- **Q:** Which theme layer did the instructor add alongside the labels?
    - **A:** `theme_minimal()`. *(00:34:02)*

- **Q:** For which variable did the instructor say it is really important to put the unit in the label?
    - **A:** Weight. *(00:34:37)*

- **Q:** Where can units go if you are really short of space?
    - **A:** In the subtitle or the title, as long as they are documented somewhere in the figure. *(00:34:37)*

- **Q:** What word did the instructor use for a figure that a reader can understand on its own?
    - **A:** Self-documenting. *(00:35:35)*

- **Q:** State what readers tend to do with figures that are not labelled well.
    - **A:** They get frustrated, and there is a high chance they skip to the next figure. *(00:36:28)*

## 11. Don't let the AI interpret your plot ([A note on what NOT to ask the AI](https://ehsanx.github.io/HDSx/weeks/week06-visualization/viz05-ai-prompts-and-audit.html#a-note-on-what-not-to-ask-the-ai))

*00:36:28–00:40:17*

- **Q:** At which conference was the talk about AI reading figures given, and when?
    - **A:** The Scientific Python conference, in July. *(00:36:28)*

- **Q:** Can many AI models and agents take images as input?
    - **A:** Yes. *(00:37:26)*

- **Q:** State the risk the instructor named in asking an AI to read a figure of NHANES data.
    - **A:** NHANES is so widely used that the AI may recognise it and report findings from its training data instead of really looking at your image. *(00:37:26)*

- **Q:** Which dataset did the presenters in the conference talk use, and what relationship does it normally show?
    - **A:** The cars dataset. As horsepower increases, miles per gallon (fuel efficiency) goes down. *(00:38:25)*

- **Q:** What did the presenters change in the cars data?
    - **A:** They flipped a sign in the raw data, so the figure showed fuel efficiency increasing with horsepower. *(00:38:25)*

- **Q:** What did the LLM report when asked what it saw in the altered figure?
    - **A:** It very confidently reported the original inverse relationship, while saying it saw the image. *(00:39:21)*

- **Q:** What did the instructor say you must provide yourself at this step?
    - **A:** Your own interpretation of what you are seeing. This is where you have to stop and slow down. *(00:40:17)*

## 12. What a title and labels should say ([What a "good" descriptive plot does](https://ehsanx.github.io/HDSx/weeks/week06-visualization/viz01-overview-and-goals.html#what-a-good-descriptive-plot-does))

*00:40:17–00:44:00*

- **Q:** What is the convention for naming the two variables in a figure's title or subtitle?
    - **A:** "y by x". *(00:40:17)*

- **Q:** In "y by x", which of y and x is the dependent variable and which the independent?
    - **A:** y is the dependent variable and x is the independent variable. *(00:40:17)*

- **Q:** Besides the variables, what else should a figure's title or footnote mention?
    - **A:** Where the dataset comes from. For example, a shorthand such as "NHANES weight by age", with the sub-dataset in a footnote or subtitle. *(00:41:15, 00:41:45)*

- **Q:** List the things the instructor said a point might also be associated with, which is why you should say what each mark represents.
    - **A:** A point might be coloured by a variable or sized by a variable. *(00:41:45)*

- **Q:** What two questions did students think about over the first break?
    - **A:** How to incorporate (or calculate) BMI, and what other variable would be useful to overlay on the plot, and how. *(00:43:51)*

## 13. Interview exercise: swapping weight for BMI

*00:49:14–00:55:29*

- **Q:** What did the student propose for bringing BMI into the age plot?
    - **A:** Setting the y-axis to BMI. *(00:50:23)*

- **Q:** What two measurements does BMI combine?
    - **A:** Weight and height. *(00:51:57)*

- **Q:** What kind of variable did the instructor call BMI?
    - **A:** A useful proxy that tries to standardise weight and height together. *(00:52:35)*

- **Q:** Name the group for which the instructor said BMI totally fails.
    - **A:** Athletes. *(00:52:35)*

- **Q:** What else had to change on the plot after switching from weight to BMI?
    - **A:** The title and the axis label, which needed to say BMI. *(00:54:11)*

- **Q:** How did the shape of the BMI-by-age plot compare with the weight-by-age plot?
    - **A:** It flattened a little and was less dramatic. BMI is not just a change of units. *(00:54:11, 00:54:58)*

- **Q:** What did the instructor say you need to do whenever you compare between groups?
    - **A:** Find a way to standardise as many of the variables as you can, keeping in mind that every transformation has pros and cons. *(00:54:58, 00:55:29)*

## 14. Adding a categorical variable with colour

*00:55:29–01:01:45*

- **Q:** List the other continuous variables the student named as candidates for scatter plots.
    - **A:** PIR, and waist. *(00:55:53)*

- **Q:** What type of plot did the student suggest for categorical variables?
    - **A:** A different type of plot, such as a box plot. *(00:56:36)*

- **Q:** What did the student suggest for adding gender to the scatter plot?
    - **A:** Colouring the points by gender. *(00:56:36)*

- **Q:** Where in the code do you put `color = gender` to colour points by gender?
    - **A:** Inside `aes()`. *(00:58:14)*

- **Q:** Which part of `ggplot2` holds visual fine-tuning such as legend position and gridlines?
    - **A:** `theme`. The instructor said the LLM is really good for these visual fixes, but to hold off on them for now. *(00:59:13)*

- **Q:** Which gender was the heaviest outlier, at roughly what age?
    - **A:** Male, somewhere in his forties. *(01:00:10)*

- **Q:** About how many rows were reported missing after colouring by gender, compared with before?
    - **A:** About nine thousand, up from 1,690. Rows missing gender cannot be plotted either. *(01:01:09)*

## 15. Binning and facets

*01:01:45–01:07:20*

- **Q:** What is it called to turn a continuous variable into categories such as low, medium and high?
    - **A:** Binning. *(01:02:38)*

- **Q:** Which variable in the dataset did the instructor give as an example of a binned variable?
    - **A:** Income group (low, medium and high income), which probably came from household income asked as a number. *(01:02:38)*

- **Q:** What constraint was placed on adding income group to the coloured scatter plot?
    - **A:** Gender had to stay on colour, so colour could not be used for income group. *(01:04:05)*

- **Q:** Name the two facet functions and how many categorical variables each takes.
    - **A:** `facet_grid()` is two-dimensional and takes two categorical variables. `facet_wrap()` takes one categorical variable. *(01:04:55)*

- **Q:** Did the instructor's first attempt at the facet code work?
    - **A:** No. It needed a correction before the panels appeared. *(01:05:32, 01:06:02)*

- **Q:** What does faceting do to a plot?
    - **A:** It breaks the plot up by a categorical variable into separate panels. *(01:06:02)*

## 16. Testing a visual hunch with a count table, using Claude Code

*01:07:20–01:15:18*

- **Q:** What hunch did the faceted scatter plot suggest about gender and income?
    - **A:** That there might be more females in the low-income group. *(01:07:20)*

- **Q:** What did a student suggest to check this hunch?
    - **A:** A frequency distribution. *(01:08:39)*

- **Q:** If the check confirms the pattern, where did the instructor say you might put that finding?
    - **A:** Into the figure, for example as a subtitle, or into the study itself. *(01:10:09)*

- **Q:** Which AI tool did the instructor use for the demo, and how did he compare it with Copilot?
    - **A:** Claude Code. It looks slightly different from Copilot but pretty much is the same. *(01:12:29)*

- **Q:** What did the instructor's prompt to Claude Code ask for?
    - **A:** A table of counts of gender by income group, put in line fifty-six. *(01:12:29)*

- **Q:** About how much did that one query cost at per-token pricing?
    - **A:** About twenty-five cents US. *(01:13:23)*

- **Q:** What was the instructor's October spend at per-token prices, compared with a typical subscription?
    - **A:** About four thousand dollars, against a subscription of, for example, twenty dollars a month. This is why people talk about AI usage being unsustainable. *(01:13:23, 01:14:19)*

- **Q:** List the functions in the code Claude Code generated.
    - **A:** `count()` and `pivot_wider()`. The instructor removed `pivot_wider()` at first. *(01:14:19)*

## 17. Reading AI code: `count()`, small chunks, and `pivot_wider()`

*01:15:18–01:24:36*

- **Q:** What does `count()` do under the hood?
    - **A:** Essentially `group_by()` plus `summarise()` with `n`. *(01:15:18)*

- **Q:** What kind of variables does `count()` let you count?
    - **A:** Categorical variables. *(01:15:18)*

- **Q:** What did the count table show for the low-income group?
    - **A:** About 2,000 more females than males. The high-income counts looked roughly the same. *(01:15:18, 01:16:15)*

- **Q:** What size of code chunk did the instructor say to aim for by asking small questions?
    - **A:** Smaller chunks, because they are a lot easier to review, read and make sense of. *(01:18:12)*

- **Q:** What did the instructor warn against doing with homework and an LLM?
    - **A:** Pasting in the assignment and telling the LLM to go do it. For important, real work you must use the AI to understand the data, because small details the model may not pick up can matter later. *(01:19:09)*

- **Q:** What did `pivot_wider()` do to the gender-by-income count table?
    - **A:** Each row became one income group, with separate columns for male and female. *(01:20:09)*

- **Q:** What did the `pivot_wider()` output leave out?
    - **A:** It dropped the missing counts. *(01:20:09)*

- **Q:** Name the function that goes the other way from `pivot_wider()`, and the Excel feature it resembles.
    - **A:** `pivot_longer()`. Both resemble Excel's pivot tables. *(01:20:09)*

- **Q:** What does `ggplot2` need to point to in the data, rather than separate male and female columns?
    - **A:** A variable called gender. *(01:21:58)*

## 18. Linear models, and weighted vs unweighted survey data ([Weighted-vs-unweighted ambiguity](https://ehsanx.github.io/HDSx/weeks/week06-visualization/viz04-misleading-design.html#weighted-vs-unweighted-ambiguity))

*01:27:03–01:30:56*

- **Q:** What does a linear model draw, and what does a generalized linear model do with it?
    - **A:** A linear model draws a straight line. A generalized linear model transforms that straight line into some other shape, but it still begins with a straight line. *(01:27:11)*

- **Q:** Name the way of handling variables in surveys that the instructor contrasted with combining variables as in BMI.
    - **A:** Weighted versus unweighted data. *(01:28:09)*

- **Q:** What example did the instructor use to show that a random sample can over-represent some groups?
    - **A:** Randomly sampling UBC students. Sampling early in the morning reaches a different type of student than sampling late at night. *(01:28:09, 01:29:05)*

- **Q:** What does survey weighting do?
    - **A:** It compares the sample to census data and boosts the counts of the demographic groups you have less of. *(01:29:05)*

- **Q:** What did the instructor warn you to be very clear about with health survey data?
    - **A:** Whether you are using the weighted counts or the raw counts and values from the dataset itself. *(01:29:05)*

- **Q:** What column do survey datasets such as NHANES typically include for weighting?
    - **A:** A column that says weight. *(01:30:03)*

- **Q:** Were the class's plots weighted or unweighted?
    - **A:** Unweighted. The weight variable was not used, and it may not exist in the class subset, so the plots show exactly what was collected. *(01:30:03)*

## 19. Missingness analysis and hidden small groups ([Hidden small-cell counts](https://ehsanx.github.io/HDSx/weeks/week06-visualization/viz04-misleading-design.html#hidden-small-cell-counts))

*01:30:56–01:39:57*

- **Q:** What did the instructor say you should do if you drop a group such as the `NA` income group?
    - **A:** A missingness analysis, to make sure things are missing for an essentially random reason. *(01:30:56)*

- **Q:** What extreme example of missingness that is not random did the instructor give?
    - **A:** A dataset with no low-income women at all. *(01:30:56)*

- **Q:** What proportion of `NA` did the instructor say some columns can have?
    - **A:** Ninety percent. *(01:31:54)*

- **Q:** Where in a report do you usually say how much was missing and what was dropped?
    - **A:** In the figure caption, with more in the body text if you need more words. *(01:32:50)*

- **Q:** Name the issue in which a very small group gets removed because it is barely visible beside larger ones.
    - **A:** Hidden or small cell counts. *(01:32:50, 01:33:47)*

- **Q:** Which categories does the gender variable in the class dataset have?
    - **A:** Only male and female. *(01:33:47)*

- **Q:** For which kind of research question did the instructor say having only two gender categories would be very concerning?
    - **A:** A research question about the LGBTQIA group. *(01:34:50)*

## 20. Reading a polished figure and spotting a zoomed axis ([Truncated y-axis exaggeration](https://ehsanx.github.io/HDSx/weeks/week06-visualization/viz04-misleading-design.html#truncated-y-axis-exaggeration))

*01:39:57–01:43:49*

- **Q:** Which variables does the polished plot use for its x-axis and y-axis?
    - **A:** Cycle on the x-axis and mean BMI on the y-axis. *(01:39:58, 01:41:52)*

- **Q:** Which two `geom_` functions does the polished plot use?
    - **A:** `geom_line()` and `geom_point()`, so it draws lines and dots. *(01:39:58)*

- **Q:** List the settings the instructor read out from the rest of the polished plot's code.
    - **A:** A colour palette, a manual setting of the y-axis, labels for the title, x, y and colour legend, and a theme setting the font size. *(01:40:53)*

- **Q:** What do the theme settings do to the x-axis text and the legend?
    - **A:** They rotate the x-axis text at an angle and move the colour legend to the bottom. *(01:40:53)*

- **Q:** What is wrong with the y-axis of the mean BMI plot?
    - **A:** It doesn't start from zero; it is zoomed in. *(01:41:52)*

- **Q:** What does the BMI line look like with and without the zoom?
    - **A:** Zoomed in, BMI looks like it is increasing over time. Without the zoom it looks like a relatively flat line. *(01:41:52)*

- **Q:** Where did the instructor warn that zoomed-in axes are very common, and how much code do they take?
    - **A:** In general-public communication, to overexaggerate claims. Doing it takes one line of code. *(01:42:50)*

## 21. The missing COVID years and the n ≥ 30 filter ([Prepare a Descriptive Summary](https://ehsanx.github.io/HDSx/weeks/week06-visualization/viz03-worked-example.html#prepare-a-descriptive-summary))

*01:43:49–01:51:36*

- **Q:** Which years are missing from the mean BMI by cycle figure?
    - **A:** 2019 to 2021, the COVID years. *(01:44:28)*

- **Q:** What step upstream removed the COVID-era cycles?
    - **A:** A filter after `group_by()` and `summarise()` that kept only groups with at least 30 records (`filter(n >= 30)`). *(01:46:57, 01:48:18)*

- **Q:** Where does the rule of thumb of at least thirty people per group come from?
    - **A:** It is a simplified rule from t-test-related statistics, used to avoid extra statistics for low counts. *(01:47:27)*

- **Q:** Which stats topic did the instructor name as the fuller treatment of sample size?
    - **A:** Power analysis. *(01:47:27)*

- **Q:** List the ways the instructor gave for showing the missing years on the figure.
    - **A:** A facet with a gap, a jagged line through the axis, or keeping those years and drawing them with a dotted line. *(01:45:18)*

- **Q:** Which fix did the instructor say he would prompt for first?
    - **A:** Keeping the COVID years and using a dotted line. *(01:46:09)*

- **Q:** How can you discover that years are missing from a variable such as `Cycle`?
    - **A:** Take the unique values of `Cycle`, or count them, and check whether all the years are there. *(01:48:18)*

- **Q:** What example did the instructor give from life insurance data?
    - **A:** Extra deaths in 2020 to 2022, where you must ask whether they reflect a real rate or are because of COVID. *(01:50:07, 01:51:06)*

- **Q:** State the instructor's closing warning about datasets in this part of class.
    - **A:** Don't take your dataset and treat it blindly as is. Think about the external factors, such as COVID, that can affect your data. *(01:51:36)*

## 22. Prompting, labels and limitations ([Three prompt templates that work](https://ehsanx.github.io/HDSx/weeks/week06-visualization/viz05-ai-prompts-and-audit.html#three-prompt-templates-that-work))

*01:51:36–01:57:13*

- **Q:** What should you give the AI instead of an image you want recreated?
    - **A:** The actual dataset. *(01:51:36)*

- **Q:** List what the instructor said to tell the AI in a plotting prompt.
    - **A:** The variable names, the columns you want, the type of figure, and data types where they are unclear, such as "Cycle is a categorical". *(01:51:36)*

- **Q:** What follow-up can you ask once the AI has enough context about your data?
    - **A:** Whether there is another way to visualise the data. *(01:52:35)*

- **Q:** What doesn't an AI used through a web interface know about your earlier code?
    - **A:** That you filtered your data, for example to counts of thirty or more, because it can't read your code from top to bottom. *(01:53:34, 01:54:32)*

- **Q:** Which parts of a figure did the instructor say you should write yourself, or prompt for in a lot of detail?
    - **A:** The labels, the title and the legend. The LLM essentially copy-edits your wording. *(01:54:32)*

- **Q:** What did the instructor say does more than any amount of text to show that the COVID years are missing?
    - **A:** A dotted line. *(01:55:29)*

- **Q:** Name the bias the instructor mentioned, where things we make seem better to us than they are.
    - **A:** The IKEA effect. *(01:55:29)*

- **Q:** What example did the instructor give of when not starting an axis at zero can be valid?
    - **A:** BMI, because there is almost no such thing as a zero BMI. Truncate only if you are not overemphasising a relationship that isn't there. *(01:56:18)*

## 23. Log scales

*01:57:13–02:00:09*

- **Q:** When did the instructor say you might put an axis on a log scale?
    - **A:** When values span multiple orders of magnitude, so a giant bar overwhelms very tiny bars. *(01:57:13, 01:58:08)*

- **Q:** Why do general-public communications usually avoid log scales, according to the instructor?
    - **A:** Log scales are a mentally more taxing jump for most people to read. *(01:58:08)*

- **Q:** List the alternatives to log scaling that the instructor gave.
    - **A:** Splitting lower versus higher values, or creating facets of the plot. *(01:58:08)*

- **Q:** Which group of people did the instructor say log-scales everything?
    - **A:** Astronomers. *(01:59:00)*

## 24. Homework expectations and documenting prompts ([The paper-trail rule (still in force)](https://ehsanx.github.io/HDSx/weeks/week06-visualization/viz05-ai-prompts-and-audit.html#the-paper-trail-rule-still-in-force))

*02:00:09–02:03:10*

- **Q:** List the two items due next week, as restated at the end of class.
    - **A:** The individual visualization homework assignment, and the project proposal with your group. *(02:00:09)*

- **Q:** Does the project proposal require a full report?
    - **A:** No, it is just a proposal. You work on your dataset, think through the problems and what you expect to see, and confirm everyone can access and load the data. *(02:00:09, 02:00:51)*

- **Q:** What does the course ask you to document in your homework when using AI?
    - **A:** The prompt you used to get each piece of code. The course assumes you use AI for everything. *(02:00:51)*

- **Q:** Do prompts have to be copied verbatim?
    - **A:** Not necessarily. A comment saying generally what you prompted for is fine. *(02:01:48)*

- **Q:** Should you paste the whole AI conversation into your homework?
    - **A:** No. It gets very long very fast, so summarise what you were asking for. *(02:02:40)*

- **Q:** Where are the instructor's office hours?
    - **A:** On the third floor, right in front of the elevator. *(02:02:40)*

---

- prompt: prompt-recall-1-remember.md @ a4a33f4
- prompt-hash: 01819167624a
- model: claude-opus-5-5 (requested: opus)
- backend: claude
- inputs: transcript-plaud.md, materials.md
- notes-input: notes-class-main--claude-opus-5-5.md @ 74452a6c6bdc
- generated: 2026-12-02
