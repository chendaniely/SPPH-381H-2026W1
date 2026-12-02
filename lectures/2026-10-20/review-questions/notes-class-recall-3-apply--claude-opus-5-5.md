# Visualising NHANES with ggplot2: review questions, tier 3 — Apply

Date: 2026-10-20

Instructor: Daniel Chen

*Tier 3 of 5: Apply. Work each situation through before you read the answer; tiers 1 (Remember) and 2 (Understand) cover the facts and reasons it relies on.*

## 1. Choosing a file format: CSV or RDS ([Case Study Data Analysis](https://ehsanx.github.io/HDSx/weeks/week06-visualization/#case-study-data-analysis))

*00:05:14–00:08:57*

- **Q:** A colleague without R wants to open your copy of the NHANES equity data in Excel or Google Sheets. You have both `nhanes_equity_v6.csv` and `nhanes_equity_v6.rds`. Which do you send, and why?
    - **A:** Send the `.csv` file. An RDS file is an R object saved straight out of R's memory, so you cannot double-click it and open it in a normal spreadsheet program. A CSV is plain text that any tool can open. *(00:07:11)*

- **Q:** You reload the same large dataset into R many times while you work, and only R will ever read it. Which of the two formats do you choose, and what do you gain?
    - **A:** Choose the `.rds` file. It loads back into R faster, and the file is usually smaller than the plain-text CSV. The trade-off is that it is optimised for R and not readable by spreadsheet programs. *(00:07:11)*

- **Q:** A collaborator sends you a data file saved from SAS or Stata, and you want to analyse it in R. Do you need SAS or Stata to work with it?
    - **A:** No. Open-source tools such as R can read data files from other statistical software, including SAS and Stata files. You are not limited to working with SAS files in SAS. *(00:08:05)*

## 2. The grammar of a ggplot ([The five moving parts](https://ehsanx.github.io/HDSx/weeks/week06-visualization/viz02-grammar-and-first-plot.html#the-five-moving-parts))

*00:10:10–00:15:36*

- **Q:** Your plot uses `aes(x = Age, y = Weight)`, and you decide you want weight on the x-axis and age on the y-axis instead. What do you change?
    - **A:** Swap the two column names inside `aes()`, so that it reads `aes(x = Weight, y = Age)`. `aes()` (aesthetic mapping) is where you point each axis to a column of the data frame. Moving variables between axes is the same choice as dragging variables onto the axes in Excel. *(00:12:55)*

- **Q:** You want a scatter plot of age against weight. You look for a function called `geom_scatterplot()` and cannot find it. Which `geom_*()` function do you use instead, and why does it have that name?
    - **A:** Use `geom_point()`. The `geom_*()` functions name what is drawn on the screen, and a scatter plot is a set of points. *(00:14:42)*

- **Q:** You have cleaned the NHANES data with `filter()` and want to plot the result without saving an intermediate object. How can you get the cleaned data into `ggplot()`?
    - **A:** Pipe it straight in with `|>`. As in the rest of the tidyverse, the first argument of `ggplot()` is the data frame. That design is what lets you pipe objects from cleaning straight into plotting. *(00:10:58)*

## 3. Building the plot layer by layer ([Your first plot](https://ehsanx.github.io/HDSx/weeks/week06-visualization/viz02-grammar-and-first-plot.html#your-first-plot))

*00:15:36–00:21:57*

- **Q:** You run `ggplot()` by itself, and then `ggplot()` with the `nhanes` data frame. What do you expect to see each time?
    - **A:** Both runs give a blank square. `ggplot()` alone is an empty canvas in a layering system. With only the data added, R has a dataset but no instructions about what to draw. *(00:19:38)*

- **Q:** You run `ggplot(nhanes, aes(x = Age, y = Weight))` and get axes labelled Age and Weight, but no dots. What is missing, and how do you add it?
    - **A:** No geometry has been specified, so R knows the axes but not what to draw on them. Add a layer with a literal `+`, for example `+ geom_point()`. A dot then appears for each record. *(00:20:18)*

- **Q:** You want to add a smoothed line to a scatter plot, or later to plot health data on a map. Which family of functions do you look in, and which functions fit each task?
    - **A:** Look in the `geom_*()` family; tab-completion lists the options. `geom_smooth()` draws a smoothed-out line, and `geom_sf()` plots things on a map. The same family also has histograms, box plots and error bars. *(00:21:02)*

## 4. Overplotting and transparency ([Your first plot](https://ehsanx.github.io/HDSx/weeks/week06-visualization/viz02-grammar-and-first-plot.html#your-first-plot))

*00:21:57–00:25:30*

- **Q:** Your weight-by-age scatter plot is a solid mass of dots, and you cannot tell whether an area holds a thousand people or fifteen. What is this problem called, and what is your first fix?
    - **A:** This is overplotting: too many points drawn on top of one another. The first line of defence is the `alpha` argument in `geom_point()`, which makes points partly transparent. *(00:23:46)*

- **Q:** You add `alpha` to `geom_point()` on the weight-by-age plot. Predict what changes, and what does not.
    - **A:** Overlapping regions look darker, so density shows up. The less common, heavier weights stand out as lighter points. The dense middle of the plot is still overplotted, so other approaches are needed there. *(00:24:45)*

- **Q:** One point on your weight-by-age plot sits at about 200. Before you call it an outlier, what do you check?
    - **A:** Check the unit of the variable. Weight in this dataset is in kilograms, not pounds, so 200 kg is a very big outlier rather than an ordinary heavy weight. *(00:25:30)*

## 5. "Removed rows containing missing values" ([Silent missingness](https://ehsanx.github.io/HDSx/weeks/week06-visualization/viz04-misleading-design.html#silent-missingness))

*00:25:30–00:29:47*

- **Q:** You run AI-suggested plot code. The figure appears, but red text in the console says that 1,690 rows containing missing values were removed. Did the code fail, and what do you do next?
    - **A:** It did not fail: red text is not always an error, and you still got a figure. But R has dropped 1,690 rows of your data. Your next step is to find out where the missingness is and how much there is. If you look only at the figure, you can miss this entirely. *(00:25:58)*

- **Q:** A record has a value for age but no value for weight. Will it appear on the age-by-weight scatter plot?
    - **A:** No. If either age or weight is missing (one of them or both), the point has no position on one axis. `ggplot2` therefore removes the row and counts it in the removed-rows message. *(00:27:55)*

- **Q:** To get rid of the warning, you consider replacing missing weights with 0 so that every row is plotted. What would the figure show, and why is that a problem?
    - **A:** You would get a row of dots along the bottom of the plot. That is deceptive: it says these people weigh zero, and zero does not mean the same thing as `NA`. *(00:28:46)*

- **Q:** With `group_by()` + `summarise()`, a missing value showed up as `NA` in your summary. With `ggplot()`, it only shows up as a console message. How do you handle each one deliberately?
    - **A:** In the summary, the `NA` result is obvious, and you choose explicitly to add `na.rm = TRUE`. In a plot, the rows are dropped quietly, so you must read the console message and count the missing values yourself. *(00:26:57)*

- **Q:** You collected your own research data from medical records or interviews, and a plot reports rows removed for missing values. How should you react?
    - **A:** Treat it as potentially alarming. With data collected that way, you probably would not expect missing values. Investigate rather than accept the dropped rows. *(00:28:46)*

## 6. Matching the figure to the variable type ([Three things to check on every plot](https://ehsanx.github.io/HDSx/weeks/week06-visualization/viz02-grammar-and-first-plot.html#three-things-to-check-on-every-plot))

*00:29:47–00:33:04*

- **Q:** You need to decide whether age (in whole years) and cancer stage (0, 1, 2, 3, 4) are continuous or categorical before choosing a plot. How do you classify each?
    - **A:** Age is continuous: it is a number on a numeric range, even though it is recorded in whole-number increments. Cancer stage is a category, even though it is written with numbers. *(00:29:47)*

- **Q:** You have two continuous variables, age and weight in kilograms. What type of figure do you try first? What is an alternative if that figure is too crowded?
    - **A:** Start with a scatter plot, the first way to work with two continuous variables. Alternatively, you can group age into age groups and count per group. *(00:30:40)*

- **Q:** You want to confirm where the age range in your NHANES data stops, and check it against what the scatter plot shows. What code do you run?
    - **A:** Filter the data to `Age >= 80` with `filter()`, then count how many records there are at each age. In this dataset, the ages above 80 only go up to 85. That matches the right-hand edge of the figure. *(00:31:39)*

- **Q:** On the weight-by-age scatter plot, a single vertical column of points sits at age 80. What does that tell you about the plot?
    - **A:** That column holds about 2,000 points, so it is a clear case of overplotting. A scatter plot may not be the best way to summarise this part of the data. *(00:32:31)*

## 7. Labels, themes and self-documenting figures ([Three things to check on every plot](https://ehsanx.github.io/HDSx/weeks/week06-visualization/viz02-grammar-and-first-plot.html#three-things-to-check-on-every-plot))

*00:33:04–00:36:28*

- **Q:** You want to add a title, a subtitle and clearer axis labels to your weight-by-age scatter plot, and give it a cleaner look. What do you add to the code?
    - **A:** Add another layer with `+ labs()`, setting `title`, `subtitle`, `x` and `y`. Then add `+ theme_minimal()` for the cleaner look. *(00:34:02)*

- **Q:** You are labelling the y-axis of a plot of body weight. What must the label include? Where else can that information go if space is tight?
    - **A:** Include the unit, for example "Weight (kg)". If you are really constrained for space, the unit can go in the title or subtitle instead, as long as it is documented somewhere in the figure. *(00:34:37)*

- **Q:** An AI assistant gives you working code for a scatter plot of age and weight. Before you keep the figure in your analysis, what do you need beyond working code?
    - **A:** You need a reason for looking at this plot, and a clear idea of how it fits the story you are telling. If you keep it, label it in enough detail that someone looking only at the figure understands it. *(00:33:04)*

## 8. Don't let the AI interpret your plot ([A note on what NOT to ask the AI](https://ehsanx.github.io/HDSx/weeks/week06-visualization/viz05-ai-prompts-and-audit.html#a-note-on-what-not-to-ask-the-ai))

*00:36:28–00:40:17*

- **Q:** You paste your NHANES scatter plot into ChatGPT or Copilot and ask "What do you see?". What risk do you face with this particular dataset?
    - **A:** NHANES is a very popular dataset, with many published papers and examples online. The model may recognise it and report findings from its training data instead of actually reading your image. *(00:37:26)*

- **Q:** You deliberately flip the sign in a well-known dataset, so that fuel efficiency now rises with horsepower. You plot it and ask an LLM to describe the figure. Predict its answer.
    - **A:** It is likely to report the original, expected finding with confidence: that horsepower and fuel efficiency are inversely related. It may even claim to see your image. It is reporting what it expects, not what your plot shows. *(00:39:21)*

- **Q:** You have an LLM-written figure that you plan to put in a report. Who writes the interpretation, and how?
    - **A:** You do. The LLM can write the code and help guide you, but you made the plot for a reason. You must stop, slow down and document your own interpretation of what you see. *(00:40:17)*

## 9. What a title and labels should say ([What a "good" descriptive plot does](https://ehsanx.github.io/HDSx/weeks/week06-visualization/viz01-overview-and-goals.html#what-a-good-descriptive-plot-does))

*00:40:17–00:44:00*

- **Q:** Your plot has BMI on the y-axis and age on the x-axis. How do you name the two variables in the title?
    - **A:** Follow the "y by x" convention, which names the dependent variable before the independent one: "BMI by age". *(00:40:17)*

- **Q:** Your title is getting long, and you still need to say that the data come from a specific NHANES classroom subset. Where can that information go?
    - **A:** Shorten the title, for example to "NHANES weight by age". Then put the specific dataset in a subtitle or a footnote. Naming where the data come from somewhere in the figure is what matters. *(00:41:45)*

- **Q:** Your scatter plot's points are coloured by a variable. What else must the labels make explicit for a reader?
    - **A:** State what each point represents, for example one record. Also say what the colour (or size) encodes, and give the variables with their units. Points can carry several encodings, so be explicit about each one. *(00:41:45)*

## 10. Swapping weight for BMI

*00:49:14–00:55:29*

- **Q:** You want your age scatter plot to show BMI instead of weight. What do you change in the mapping, and why does a scatter plot still work?
    - **A:** Set the y-axis to the BMI column instead of weight in `aes()`. BMI is also continuous, so a scatter plot is still appropriate. *(00:50:52)*

- **Q:** You have switched the y variable from weight to BMI and rerun the plot. What else in the code must you update?
    - **A:** Update the title and the y-axis label so that they say BMI. Otherwise the figure is mislabelled: it still claims to show weight. *(00:54:11)*

- **Q:** Predict how the BMI-by-age plot will look compared with the weight-by-age plot.
    - **A:** It keeps a similar shape (a slight rise, then a dip), but it is flatter and less dramatic. BMI is not just a change of units: it accounts for height, so the shape of the figure itself changes. *(00:54:58)*

- **Q:** In an interview, you are asked why you might use BMI rather than weight. What answer shows your thinking?
    - **A:** BMI combines weight with height. That makes it a useful proxy in general populations: 100 kg means something different at seven feet tall than at one and a half metres. Also name its limits: it is a proxy, and it fails for athletes. *(00:53:07)*

## 11. Adding a categorical variable with colour

*00:55:29–01:01:45*

- **Q:** You want to see gender on your BMI-by-age scatter plot. You tell the AI to "colour it by gender". What does the code change look like?
    - **A:** Inside `aes()`, add `color =` set to the gender column. Then each point is coloured by gender, with a legend. *(00:58:14)*

- **Q:** After you add colour by gender, the console reports about 9,000 rows removed, up from 1,690. Why did the number jump?
    - **A:** You added another variable to the mapping. Any record that is missing gender also cannot be plotted, on top of the records missing age or BMI. *(01:01:09)*

- **Q:** You see what looks like more red points in one region of the coloured scatter plot. Can you conclude that one gender is more common there?
    - **A:** No, not from this figure. There is so much overplotting that you cannot tell how many points sit behind each visible point. Treat it as a hunch to check another way. *(01:00:10)*

- **Q:** Before you run the colour-by-gender plot, what should you do, and why?
    - **A:** Predict what you expect to see, for example that men weigh more than women. Anticipating the result helps you notice when what comes back makes sense, looks weird, or is still not helpful. *(00:58:14)*

- **Q:** You want darker points, the legend moved to the bottom and the gridlines removed. How do you handle these tweaks, and when?
    - **A:** Visual fine-tuning like this is a good job for the LLM, and most of it falls under `theme()`. Hold off on it until the content of the figure is settled. *(00:59:13)*

- **Q:** You want to look at a categorical variable instead of another continuous one, without being limited to a scatter plot. What can you consider?
    - **A:** Consider a different type of plot suited to categorical variables, such as a box plot. Alternatively, keep the scatter plot and colour the points by the category. *(00:56:36)*

## 12. Binning and facets

*01:01:45–01:07:20*

- **Q:** You want to turn a continuous variable such as BMI or weight into a categorical one. What do you do?
    - **A:** Bin it into categories such as low, medium and high. The dataset's income group variable (low, middle, high income) was probably built the same way, from household income as a number. *(01:02:38)*

- **Q:** Your BMI-by-age plot already uses colour for gender, and you also want to bring in income group. Colour is taken. What do you use?
    - **A:** Use facets, which split the plot into separate panels, one for each category of income group. *(01:04:55)*

- **Q:** You need panels for one categorical variable in one case, and laid out by two categorical variables in another. Which facet function fits each case?
    - **A:** Use `facet_wrap()` for one categorical variable. Use `facet_grid()` for two: a grid is two-dimensional, so each variable gets one dimension. *(01:04:55)*

- **Q:** Your plot is now faceted by income group. How do you compare the high-income and low-income panels without overclaiming?
    - **A:** Describe what is the same and what differs between the panels, for example whether one panel seems to have more female points. Every panel is still overplotted, so treat any difference as something to check, not as a conclusion. *(01:07:20)*

## 13. Testing a visual hunch with a count table

*01:07:20–01:15:18*

- **Q:** A faceted plot makes you suspect there are more females in the low-income group. How do you check this, either numerically or visually?
    - **A:** Make a small summary: a table of counts (a frequency table) of gender by income group. A small sub-analysis like this proves to yourself whether what you see in the plot is true. *(01:09:17)*

- **Q:** You ask an AI agent for the table of counts. How do you word the request so that you get a small, focused piece of code?
    - **A:** Ask for one specific thing, and say where it should go. For example: "Can we get a table of counts of gender by income group, and put it in line 56." *(01:12:29)*

- **Q:** Your count check confirms there are more females in the low-income group. What can you do with that finding in the figure?
    - **A:** You can put it into the figure, for example as a subtitle. Or it may become part of your study's story about gender breakdowns in these health metrics. *(01:10:09)*

- **Q:** The agent returns `count()` code followed by `pivot_wider()`, but right now you only need the counts. What do you do?
    - **A:** Remove the `pivot_wider()` step for now, since you don't need it, and keep the `count()` part. Code that is smaller and limited to what you asked for is easier to read and check. *(01:14:19)*

## 14. Reading AI code: `count()`, small chunks and `pivot_wider()`

*01:15:18–01:24:36*

- **Q:** AI-written code uses `count()`, which you have not learned. How do you check what it does, using functions you already know?
    - **A:** `count()` does a `group_by()` + `summarise()` with `n` under the hood. You can ask the LLM to rewrite it as a group-by-summarise and compare the results. Its name already tells you that it counts things. *(01:15:18)*

- **Q:** The count table shows roughly 2,000 more females than males in the low-income group, while high-income counts look about equal. What claim can you make?
    - **A:** In exploratory work, you can state the observation: there are about 2,000 more female records in the low-income group in this data. Whether that difference is "significant" is a separate question. *(01:16:15)*

- **Q:** Your count table has three columns: income group, gender and count. Predict the result of `pivot_wider()` applied to it.
    - **A:** Each row becomes one income group, with a separate column for male and one for female, holding the counts. It works like a pivot table in Excel. Also check whether the missing counts were dropped; there is probably an argument to keep them. *(01:20:09)*

- **Q:** You want to make a bar graph from the gender-by-income counts with `ggplot()`. Do you use the long table or the wide (`pivot_wider()`) table?
    - **A:** Use the long table. `ggplot()` needs variables it can point to, such as a gender column. A wide table has separate male and female columns instead. *(01:21:58)*

- **Q:** You want to show the same counts as a table in a report. Which shape do you choose?
    - **A:** The wide, pivoted version is often better here, because it is more space-efficient in a report. The shape that suits your code is often not the shape that suits your report. *(01:21:07)*

- **Q:** You are tempted to give the agent the whole task at once instead of asking small questions. Why prompt in small pieces when working with data?
    - **A:** Small questions get small chunks of code, which are much easier to review and make sense of. They also make you understand your data along the way. Small details the model doesn't flag, like a 2,000-record difference, may matter later. *(01:18:12)*

## 15. Weighted versus unweighted survey data ([Weighted-vs-unweighted ambiguity](https://ehsanx.github.io/HDSx/weeks/week06-visualization/viz04-misleading-design.html#weighted-vs-unweighted-ambiguity))

*01:27:03–01:30:56*

- **Q:** You randomly sample UBC students early in the morning, and certain demographic groups are over- or under-represented. How does a survey correct for this?
    - **A:** It compares the sample with census data and boosts the counts of the demographic groups that are under-represented. That weighting is usually carried in a weight column in the survey data. *(01:29:05)*

- **Q:** You made every plot from the NHANES classroom data without using any survey weight variable. How do you describe what the plots show?
    - **A:** Say that they are unweighted. They show exactly what was collected, not a representation of the actual population. With health survey data, always be clear about whether you used weighted values or raw values. *(01:30:03)*

- **Q:** You want to present weighted estimates from a subset of NHANES. What do you check first?
    - **A:** Check that the subset actually contains a survey weight variable, and that your code uses it. If the weight variable is not there, or is not used, your results are unweighted and must be described that way. *(01:30:03)*

## 16. Missingness analysis and hidden small groups ([Hidden small-cell counts](https://ehsanx.github.io/HDSx/weeks/week06-visualization/viz04-misleading-design.html#hidden-small-cell-counts))

*01:30:56–01:39:57*

- **Q:** You drop the `NA` income group from your gender-by-income count table because it is small and not your point. What must you do because you dropped it?
    - **A:** Do a missingness analysis: count what is missing, and check whether it is missing for an essentially random reason. Dropping it for the figure is fine, but you need to know what you removed. *(01:30:56)*

- **Q:** Your data turn out to have no low-income women at all. What possible causes do you investigate?
    - **A:** Check whether this population really doesn't exist in your source, or whether something went wrong with data collection: for example, they were not selected. Also check whether rows were lost when data were combined. This is missingness that is not random. *(01:31:54)*

- **Q:** One column in your dataset is about 90% `NA`. What are your options?
    - **A:** You can decide it is not a useful column for the overall analysis. Or you can analyse only the people who answered that question. Either way, count the missingness first. *(01:31:54)*

- **Q:** You have dropped missing records before making a figure. Where do you report how many were missing and what was dropped?
    - **A:** Report it in the figure caption, not necessarily in the figure itself. The figure shows the main point; if you need more words, they go in the body text. *(01:32:50)*

- **Q:** One group in your bar chart is so small you can barely see it, and you are tempted to remove it from the visualisation. What do you consider first?
    - **A:** Check whether the small group is something you actually care about, for example a very high-income group. If it is, keep it. Hidden or dropped small groups are another way a visualisation can mislead. *(01:33:47)*

- **Q:** The gender variable in your data has only two values, male and female, and your research question is about LGBTQIA+ populations. What do you check?
    - **A:** Check whether the data were collected with only those two options, or whether other categories were dropped as low-frequency counts when the data were imported. For this research question, that would be very concerning. *(01:34:50)*

## 17. Reading a polished figure and spotting a zoomed axis ([Truncated y-axis exaggeration](https://ehsanx.github.io/HDSx/weeks/week06-visualization/viz04-misleading-design.html#truncated-y-axis-exaggeration))

*01:39:57–01:43:49*

- **Q:** You are reading plot code that maps `x = Cycle`, `y = mean_bmi`, `color = IncomeGroup` and `group = IncomeGroup`, and then adds `geom_line()` and `geom_point()`. Predict what will be drawn.
    - **A:** One coloured line per income group connects the mean BMI values across cycles, with a dot at each cycle. `geom_line()` draws the lines, `geom_point()` the dots, and `group` ties the points of each income group together. *(01:39:58)*

- **Q:** The same code ends with `theme(axis.text.x = element_text(angle = 45, hjust = 1), legend.position = "bottom")`. Predict the effect on the figure.
    - **A:** The x-axis labels are rotated, so the cycle names don't pile on top of one another. The colour legend moves to the bottom of the figure. *(01:41:52)*

- **Q:** A plot of mean BMI across NHANES cycles appears to show BMI clearly rising. What do you check, and what might you find?
    - **A:** Check the y-axis: it may not start at zero, because of a manual zoom on the y-axis. Remove the zoom, and the lines may look relatively flat, so you would no longer claim that BMI is really rising over time. *(01:42:50)*

- **Q:** A public advertisement shows a steeply rising BMI trend to sell a health product. What do you suspect, and how easy is it to produce?
    - **A:** Suspect a zoomed-in y-axis that exaggerates the trend; it is very common in general-public communication. It takes a single line of code. *(01:42:50)*

## 18. The missing COVID years and the n ≥ 30 filter ([Prepare a Descriptive Summary](https://ehsanx.github.io/HDSx/weeks/week06-visualization/viz03-worked-example.html#prepare-a-descriptive-summary))

*01:43:49–01:51:36*

- **Q:** Your mean-BMI-by-cycle plot has no 2019–2021 cycles, and nothing in the figure explains why. Where do you look for the cause?
    - **A:** Look upstream of the plot, in the summary code. There, `group_by()` + `summarise()` counted each group and then a filter kept only groups with `n >= 30`. Removing that filter brings the COVID years back. *(01:46:57)*

- **Q:** You suspect that some cycles may be missing from data you were given, possibly already summarised by someone else. How do you check?
    - **A:** Take the x variable, `Cycle`, and look at its unique values or count it. Check that all the years are there. If some are missing, find out why. Data from elsewhere often leave out the COVID years. *(01:48:18)*

- **Q:** You keep the summary filter but want readers to see that the COVID cycles are missing. How could you show the gap in the figure?
    - **A:** Prompt for the COVID years to be kept and drawn with a dotted line; this is probably the way to go. Facets with a gap are possible but look odd if only one point remains on one side. A jagged break line may not be easy in `ggplot2`. *(01:46:09)*

- **Q:** You are modelling life insurance deaths and see a jump in 2020–2022. What must you consider before you treat it as a real change in the rate?
    - **A:** Consider COVID as an external, confounding factor: the extra deaths may come from COVID rather than from what you are studying. You may need to adjust for it rather than treat the raw counts as is. *(01:51:06)*

## 19. Prompting, labels and limitations ([Three prompt templates that work](https://ehsanx.github.io/HDSx/weeks/week06-visualization/viz05-ai-prompts-and-audit.html#three-prompt-templates-that-work))

*01:51:36–01:57:13*

- **Q:** You have a figure you like and want the AI to make one like it. Do you give it the image or the data?
    - **A:** Give it the actual dataset, not an image to recreate. Then be as specific as you can about what you want. *(01:51:36)*

- **Q:** You are writing a prompt for a plot of mean BMI across cycles by income group. What do you put in it?
    - **A:** Name the variables and columns, and the type of figure. State the data types where they could be unclear, for example "Cycle is categorical, income group is categorical, this is continuous." The more context you give, the better the first answer. *(01:52:35)*

- **Q:** You filtered your data to groups with at least 30 records, then asked a web chat interface for `ggplot2` code. Who should write the title, labels and legend, and why?
    - **A:** You should, or you should prompt for them in great detail and let the LLM copy-edit your wording. A web chat cannot see your earlier code, so it does not know you filtered the data. *(01:54:32)*

- **Q:** Your BMI plot's y-axis does not start at zero. When is that acceptable?
    - **A:** It can be valid, because a BMI of zero barely exists. But only if you are not using the truncated axis to exaggerate a relationship that isn't there. *(01:56:18)*

## 20. Log scales

*01:57:13–02:00:09*

- **Q:** Your bar chart has one giant bar and several tiny ones, with values spanning several orders of magnitude, so the small bars are unreadable. What scale option keeps everything on one figure?
    - **A:** Put the axis on a log scale. Then values with few zeros and values with many zeros can both be seen on the same figure. *(01:58:08)*

- **Q:** The same chart is for a general-public audience. What do you do instead of a log scale?
    - **A:** Split the lower and higher groups, or use facets, so the large counts don't swamp the small ones. Log scales are mentally taxing for most people, so public communication tends to avoid them. *(01:58:08)*

- **Q:** The story you want to tell is a linear relationship that happens to appear on a log scale, for an audience used to log scales. Should you use one?
    - **A:** Yes: if that is the story, a log scale is fine. Think about who will read the figure. Astronomers, for example, work in log scales routinely. *(01:59:00)*

## 21. Homework and documenting prompts ([The paper-trail rule (still in force)](https://ehsanx.github.io/HDSx/weeks/week06-visualization/viz05-ai-prompts-and-audit.html#the-paper-trail-rule-still-in-force))

*02:00:09–02:03:10*

- **Q:** It took several back-and-forth turns with the AI to get working code for an assignment. What do you document next to the code?
    - **A:** Write down the prompt in a comment. It does not have to be verbatim, and you do not need the whole transcript: summarise what you asked for. Write it as what you would type to reproduce the code. *(02:02:40)*

- **Q:** Weeks later, you return to a chunk of AI-written code that you don't fully understand. What helps you work out what it does?
    - **A:** Read the prompt you documented next to the chunk. It should guide you to what that part of the code is generally doing. *(02:01:48)*

- **Q:** You are starting the Milestone 1 group proposal. What does it need from your dataset at this stage?
    - **A:** It is just a proposal, not the full report. Confirm that everyone has access to the data and can load it, take a quick look at what is in it, and think through the problems and what you expect to see. *(02:00:51)*

---

- prompt: prompt-recall-3-apply.md @ a4a33f4
- prompt-hash: c587751add14
- model: claude-opus-5-5 (requested: opus)
- backend: claude
- inputs: transcript-plaud.md, materials.md
- notes-input: notes-class-main--claude-opus-5-5.md @ 74452a6c6bdc
- generated: 2026-12-02
