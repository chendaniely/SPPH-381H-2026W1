# Visualising NHANES with ggplot2: review questions, tier 2 — Understand

Date: 2026-10-20

Instructor: Daniel Chen

*Tier 2 of 5: Understand. Explain each answer in your own words before you read it; tier 1 (Remember) covers the facts, tiers 3 to 5 put them to use.*

## 1. Class format and announcements ([Deadline and link to M1](https://ehsanx.github.io/HDSx/weeks/week06-visualization/viz07-assignment-a5-and-reference.html#deadline-and-link-to-m1))

*00:00:00–00:03:33*

- **Q:** Why did the instructor run this class like a modern technical interview, with an AI coding agent open alongside the code?
    - **A:** Many technical interviews no longer care much about the code a candidate types, because everyone is now trusted to be able to produce code. Instead, the candidate gets a problem and a coding harness, and the interviewer watches how they work with the agent and asks questions about it. The class copied that format. *(00:00:58)*

- **Q:** In this interview-style format, what does the instructor want students to pay attention to, rather than typing code?
    - **A:** Students should pay attention to what they are looking for in the output, and to the follow-up questions they would ask next. Here that means doing so for visualisation. The skill being exercised is the reasoning around the agent's work, not the keystrokes. *(00:01:53)*

- **Q:** Why is Milestone 1, the group project plan, due this week rather than later?
    - **A:** Milestone 1 is where groups plan out their project. Having that plan in place means that next week, when the class covers more exploratory data work, students will have more of the pieces needed to work through an actual project. *(00:02:52)*

## 2. Where the course has been ([Connection](https://ehsanx.github.io/HDSx/weeks/week06-visualization/#connection))

*00:03:33–00:05:14*

- **Q:** Why did the course spend a week on Python if students don't need to write Python in this class?
    - **A:** The main point was to show that the tools the class uses, such as VS Code, can handle other programming languages as well. The aim was not to teach Python coding. *(00:04:17)*

- **Q:** Explain why moving to another programming language is less scary when you work with a coding agent.
    - **A:** If you know the general steps of what you are trying to accomplish in your data work, the agent can help you translate those steps into the new language. Knowing the steps of the analysis matters more than knowing one language's syntax. *(00:04:17)*

- **Q:** How do the words used in different programming languages compare with the concepts behind them?
    - **A:** If you "squint your eyes", many of the words are the same across languages. Where a word differs, the concept behind it is exactly the same. That is why the key skill is being able to read through the actual code. *(00:04:17)*

## 3. Setting up: the NHANES data, and CSV vs RDS files ([Case Study Data Analysis](https://ehsanx.github.io/HDSx/weeks/week06-visualization/#case-study-data-analysis))

*00:05:14–00:08:57*

- **Q:** What is the difference between the NHANES file ending in `.csv` and the one ending in `.rds`?
    - **A:** An RDS object is saved directly out of R: it is essentially the object's memory footprint saved to a file. Because of that, you can't double-click it and open it in Excel, Google Sheets or another spreadsheet program, as you can with a plain-text CSV. *(00:07:11)*

- **Q:** Why might you choose a format like RDS, which isn't plain text, even though other programs can't open it?
    - **A:** An RDS file is a little faster to load back into R, and the file is typically a little smaller. Formats that are not plain text bring benefits like these. *(00:07:11)*

- **Q:** Explain why software like SAS and Stata save data in their own formats.
    - **A:** These formats exist for similar reasons to RDS: they are optimised for the tool you are working with. The instructor added that sometimes they are just regular files the vendor has mangled, so that you are stuck in their software. *(00:08:05)*

- **Q:** Why are you not locked into SAS just because a dataset arrives as a SAS file?
    - **A:** Open-source tools typically end up letting you read other programs' data files. R, for example, can read SAS and Stata files. So you are not limited to working with SAS files only in SAS. *(00:08:05)*

## 4. Check that your file is really a Quarto file ([Setup](https://ehsanx.github.io/HDSx/weeks/week06-visualization/viz02-grammar-and-first-plot.html#setup))

*00:08:57–00:10:10*

- **Q:** When the instructor pasted R code into the Assignment 5 copy and no "run cell" button appeared, what did that missing button indicate?
    - **A:** The file was being treated as a normal Markdown file, not as a Quarto Markdown (`.qmd`) file. That is why the usual way to run individual cells wasn't showing up. *(00:08:57)*

- **Q:** Why does the instructor stress paying attention to visual cues in the editor before running code?
    - **A:** Visual cues are a way of understanding the tool you're working with. Small checks along the way, like expecting a run-cell button, confirm that you're in the right spot before you go further. *(00:08:57)*

- **Q:** How does working in the file change once it is a proper `.qmd` file?
    - **A:** Once the file is a proper Quarto file, the code is syntax highlighted better. The run-cell button also appears, so you can run things properly. *(00:08:57)*

## 5. The grammar of a ggplot ([The five moving parts](https://ehsanx.github.io/HDSx/weeks/week06-visualization/viz02-grammar-and-first-plot.html#the-five-moving-parts))

*00:10:10–00:15:36*

- **Q:** Why does `ggplot()` take the data frame as its first argument?
    - **A:** Across much of the tidyverse, the data frame is the first object a function takes. That makes it easier to pipe a data frame with `|>` straight from your cleaning code into your plotting code. *(00:10:58)*

- **Q:** Explain what `aes()` does in `ggplot(nhanes, aes(x = Age, y = Weight))`, and how it compares with pointing to columns in data cleaning.
    - **A:** `aes()` (short for aesthetic) is how you point to the columns you want plotted: here, age on the x-axis and weight on the y-axis. It is like `filter()` or `select()` in data cleaning, where you also have to point to a column to say which one to use. *(00:12:55)*

- **Q:** How does choosing variables in `aes()` compare with making a chart in Excel?
    - **A:** Even in Excel, you have to click and drag to choose which variable goes on the x-axis and which on the y-axis. In ggplot you make the same choice in `aes()`. Swapping the axes is just swapping the names. *(00:13:45)*

- **Q:** Why is the scatter plot function called `geom_point()` and not something like "geom_scatterplot"?
    - **A:** The `geom_` functions say what should be drawn on the screen. A scatter plot is just a bunch of points, so you are drawing points, and `geom_point()` is the name for that. *(00:14:42)*

- **Q:** What role do the `geom_` functions play in a ggplot, compared with `aes()`?
    - **A:** `aes()` says which columns to plot. The `geom_` family says what type of figure to make with them: a scatter plot, bar graph, line graph, histogram and so on. These functions are part of the "grammar of graphics", the "gg" in ggplot. *(00:13:45)*

- **Q:** Why did the instructor recommend the ggplot documentation in particular?
    - **A:** It is very visual. Once you know what type of figure you're looking for, there are many examples you can work from. *(00:13:45)*

## 6. Building the plot layer by layer ([Your first plot](https://ehsanx.github.io/HDSx/weeks/week06-visualization/viz02-grammar-and-first-plot.html#your-first-plot))

*00:15:36–00:21:57*

- **Q:** Why does running `ggplot()` on its own give a blank square?
    - **A:** ggplot is a layering system. `ggplot()` alone just gives you a blank canvas on which to put your figure. *(00:18:46)*

- **Q:** Why is the plot still empty after you give `ggplot()` the NHANES data frame?
    - **A:** All ggplot has been given is a dataset. It has no further information about which columns to plot or what to draw, so it has nothing to show. *(00:19:38)*

- **Q:** After adding `aes(x = Age, y = Weight)`, the axes appeared but no dots. Why?
    - **A:** The aesthetic mapping adds the axes and their components, but ggplot hasn't been told what to draw on the screen yet. The dots only appear once a geometry such as `geom_point()` is added. *(00:20:18)*

- **Q:** What does the `+` between `ggplot(...)` and `geom_point()` mean?
    - **A:** It is a literal plus, because you are adding a different or additional layer to the ggplot. Each `geom_`, label or theme is stacked on as another layer. *(00:20:18)*

## 7. Overplotting and transparency (`alpha`) ([Your first plot](https://ehsanx.github.io/HDSx/weeks/week06-visualization/viz02-grammar-and-first-plot.html#your-first-plot))

*00:21:57–00:25:30*

- **Q:** Explain what "overplotting" means in the weight-by-age scatter plot, and why it is a problem.
    - **A:** So many points are drawn on top of one another that you lose the context of how many people are in a particular area. Maybe a thousand people sit in one area and only fifteen in another, but you can't tell what's going on. *(00:21:57)*

- **Q:** Despite overplotting, what is a scatter plot of `Age` and `Weight` still useful for?
    - **A:** A scatter plot gives a general sense of the overall pattern or relationship between two variables. Here, at a top level, weight increases in the earlier years, plateaus, and maybe drops a little in later years, with a few outliers. *(00:22:51)*

- **Q:** How does setting `alpha` in `geom_point()` help with overplotting?
    - **A:** `alpha` makes the points slightly transparent. Where transparent points overlap, the area looks darker, so in theory darker regions show where there are more people. The instructor called it the first line of defence. *(00:23:46)*

- **Q:** Why was `alpha` only a partial fix in the NHANES plot?
    - **A:** It helped the higher, more unusual weights stand out from the rest of the population. But the dense middle of the plot still had the overplotting problem, so other approaches are needed there. *(00:24:45)*

- **Q:** Why did it matter for reading the plot whether weight was in pounds or kilograms?
    - **A:** The instructor first assumed pounds, then found the weight is in kilograms. That changes how you read the points: two hundred kilos is a very big outlier. *(00:25:30)*

## 8. "Removed rows containing missing values" ([Silent missingness](https://ehsanx.github.io/HDSx/weeks/week06-visualization/viz04-misleading-design.html#silent-missingness))

*00:25:30–00:29:47*

- **Q:** When ggplot printed in red that it removed 1,690 rows containing missing values, did the code fail? Explain.
    - **A:** No. Even though the text is red, it doesn't mean the code errored: the figure was still drawn. But the message tells you about something you need to go and deal with. *(00:25:58)*

- **Q:** How does the way ggplot handles missing values compare with the way `group_by()` and `summarise()` handled them in earlier weeks?
    - **A:** With `group_by()` and `summarise()`, missingness was obvious because the summary showed `NA`. You then had to add `na.rm = TRUE` as an explicit, deliberate choice. ggplot instead drops the rows and only mentions it in a message outside the figure. *(00:26:57)*

- **Q:** Why is this missing-values message a particular danger when an AI agent writes your plotting code?
    - **A:** If you ask for two variables and the agent gives you the code, you may only look at the figure. You could then miss the console message saying that, yes, there is a figure, but sixteen hundred rows of your data were dropped. You have to pay attention to R's actual response outside the figure. *(00:26:57)*

- **Q:** Explain what the 1,690 removed rows represent in the age-by-weight plot.
    - **A:** They are rows where age or weight is missing: it could be one of them or both. Without one of the values, ggplot doesn't know where to draw the point on that axis, so it can't plot the row. *(00:27:55)*

- **Q:** Why would plotting rows with a missing value at zero, instead of dropping them, be deceptive?
    - **A:** You would get a bunch of dots along the bottom. That would suggest a lot of zeros in one dimension, and a zero does not mean the same thing as `NA`. *(00:28:46)*

- **Q:** Why might unexpected missingness be alarming in your own research data?
    - **A:** If you collected the data yourself, straight from medical records or through interviews, you probably wouldn't expect missing values. Finding them is a signal that something needs looking into. *(00:28:46)*

## 9. Matching the figure to the variable type ([Three things to check on every plot](https://ehsanx.github.io/HDSx/weeks/week06-visualization/viz02-grammar-and-first-plot.html#three-things-to-check-on-every-plot))

*00:29:47–00:33:04*

- **Q:** Why is `Age` treated as a continuous variable even though it is usually recorded in whole numbers?
    - **A:** Age falls within a numeric range. It is not like a category such as cancer stage zero to four, which is a number used as a category. Weight in kilograms, with its decimal part, is continuous too. *(00:29:47)*

- **Q:** Why is a scatter plot the natural first choice for `Age` and `Weight`?
    - **A:** Picking the figure depends on the variables you're working with. With two continuous variables, a scatter plot is the first way to start. Another option is to group age into bins and count per group. *(00:30:40)*

- **Q:** What was the point of filtering NHANES to `Age >= 80` and counting the ages?
    - **A:** It checked the top of the age range in the data against the figure. The ages stop at 85, which matched what the plot showed, so the figure agreed with the dataset. *(00:31:39)*

- **Q:** Interpret the column of points at age 80 in the scatter plot.
    - **A:** That one column holds about two thousand points, which is the overplotting problem again. A scatter plot may not be the best way to summarise this data, and another approach may be needed. *(00:32:31)*

## 10. Labels, themes and self-documenting figures ([Three things to check on every plot](https://ehsanx.github.io/HDSx/weeks/week06-visualization/viz02-grammar-and-first-plot.html#three-things-to-check-on-every-plot))

*00:33:04–00:36:28*

- **Q:** If an LLM can give you a scatter plot of age and weight on request, why do you still need your own reason for the plot?
    - **A:** You should know why you are looking at the plot: whether it goes into an analysis or is part of the story you're telling. That reason is what decides the labels you put on it. *(00:33:04)*

- **Q:** How are labels added to a ggplot with `labs()`, compared with how points are added?
    - **A:** In the same way: `labs()` is another layer added with `+` on top of the figure. It can set a `title`, `subtitle`, `x` and `y`. *(00:34:02)*

- **Q:** Why should the unit, such as kilograms, appear in the axis label for weight, and what can you do if space is tight?
    - **A:** For variables like weight it is really important to state the unit, and this class's view is to put units in. If space is constrained, the units can go in the title or subtitle instead, as long as they are documented somewhere in the figure. *(00:34:37)*

- **Q:** Why should a figure be "self-documenting" even though it will have a caption and surrounding text?
    - **A:** Readers of a research paper mostly look just at the figure, and only read the text around it if the figure isn't enough. Figures that aren't labelled well frustrate people, and there's a high chance they skip to the next one. *(00:36:28)*

## 11. Don't let the AI interpret your plot ([A note on what NOT to ask the AI](https://ehsanx.github.io/HDSx/weeks/week06-visualization/viz05-ai-prompts-and-audit.html#a-note-on-what-not-to-ask-the-ai))

*00:36:28–00:40:17*

- **Q:** Why might an AI tool asked "what do you see?" about your NHANES figure not really be reading your image?
    - **A:** NHANES is very popular, with thousands of papers and many class examples online. The model may recognise it as NHANES and report a finding from its training data, rather than from what your image shows. *(00:37:26)*

- **Q:** Explain the cars-dataset experiment from the conference talk, and what it showed.
    - **A:** The presenters flipped the sign in the raw cars data, so the figure showed fuel efficiency rising with horsepower. When asked what it saw, the LLM confidently reported the original inverse relationship it expected. It said it saw the image, but it wasn't actually reading the data. *(00:39:21)*

- **Q:** Given how LLMs read figures, how should the work be divided between you and the LLM?
    - **A:** The LLM can write the code and maybe help guide what you're seeing. But you made the plot for a particular reason, so you have to stop, slow down, and provide and document your own interpretation. *(00:39:21)*

## 12. What a title and labels should say ([What a "good" descriptive plot does](https://ehsanx.github.io/HDSx/weeks/week06-visualization/viz01-overview-and-goals.html#what-a-good-descriptive-plot-does))

*00:40:17–00:44:00*

- **Q:** Explain the "y by x" convention for naming the variables in a title such as "weight by age".
    - **A:** The convention, coming from statistics, reports variables as y by x. In research terms, that is the dependent variable by the independent variable. So the title should say which variables are plotted, in that order. *(00:40:17)*

- **Q:** Why should a figure say where its data comes from?
    - **A:** It is always really important to know where the dataset is from, because contextualising your data matters. It can go in the title, or in shorthand such as "NHANES weight by age", with the full dataset name in a footnote or subtitle. *(00:41:45)*

- **Q:** Why be explicit about what each point represents, especially in health data?
    - **A:** A point might also be coloured or sized by some variable, so many things can be attached to it. You need to say what the variables are and what each mark is meant to represent. *(00:41:45)*

## 13. Interview exercise: swapping weight for BMI

*00:49:14–00:55:29*

- **Q:** Why can you put `BMI` on the y-axis in place of `Weight` and still use a scatter plot?
    - **A:** BMI is also continuous data, so you'd still expect scatter-style data against age. BMI is built from weight and other measurements that are also continuous. *(00:50:52)*

- **Q:** Explain why BMI can be a better choice than weight alone.
    - **A:** BMI combines weight and height, so it standardises weight by height. A hundred kilos might make sense for someone seven feet tall, but means something different at one and a half metres. That makes BMI a useful proxy in general populations. *(00:52:35)*

- **Q:** Why is BMI called a proxy "with problems"?
    - **A:** It is a useful variable but not a perfect one. For example, it totally fails for athletes. Proxies like this have limits you need to keep in mind. *(00:52:35)*

- **Q:** In an interview setting, what makes "why use BMI over weight?" well answered?
    - **A:** The interviewer is trying to see your thinking, so name BMI as a proxy. Then explain that it is a good proxy because it standardises based on people's height. *(00:53:07)*

- **Q:** After switching the plot to BMI, the curve looked flatter than for weight. What does that change of shape tell you?
    - **A:** BMI isn't just a shift in units. It accounts for something else, height, so the shape of the figure actually changed. When comparing, try to standardise as many variables as you can. *(00:54:58)*

- **Q:** Why is standardising a variable like this not automatically an improvement?
    - **A:** Sometimes it is useful and sometimes not. Any transformation you make has pros and cons attached to it. *(00:55:29)*

## 14. Adding a categorical variable with colour

*00:55:29–01:01:45*

- **Q:** How does talking through "colour the points by gender" relate to the code you end up with?
    - **A:** That conversation is essentially what you type to the agent. You don't need to know how the code works, only to think through the problem. In code, it becomes a `color` mapping for gender inside `aes()`, which the LLM will give you. *(00:58:14)*

- **Q:** Why is it helpful to predict what you expect to see before an AI tool returns a figure?
    - **A:** Anticipating the result lets you recognise whether what comes back makes sense, looks weird, or is still not helpful. You may already have expectations from earlier data summaries, for example that men might weigh more than women. *(00:57:24)*

- **Q:** Why did the instructor suggest holding off on visual fixes like darker points, legend position or removing grid lines?
    - **A:** The LLM is really good at that kind of fine-tuning, and over time you'll learn that most of it sits under `theme()`. These cosmetic changes can wait until later. *(00:59:13)*

- **Q:** Why is it hard to draw conclusions from the gender-coloured scatter, such as "there's more red here"?
    - **A:** There is so much overplotting that you have no idea how many points sit underneath other points. So even if one area looks redder, you don't know what's hidden behind it. *(01:00:10)*

- **Q:** Explain why the number of removed rows jumped from 1,690 to about nine thousand after colouring by gender.
    - **A:** Adding another variable means ggplot also can't plot any point that is missing a gender value. So rows missing age, weight or gender are now all dropped. *(01:01:09)*

## 15. Binning and facets

*01:01:45–01:07:20*

- **Q:** Explain what "binning" a continuous variable means, using the NHANES income group variable as an example.
    - **A:** Binning turns a continuous variable into categories such as low, medium and high. The income group variable (low, middle, high income) probably came from a numeric household income, either entered as a category or estimated and then binned. *(01:02:38)*

- **Q:** Why did the instructor keep pushing students to describe what they wanted rather than the code?
    - **A:** The goal was to get students to stop thinking about the code at all. Instead, they should think about the actual data and the problem they have. *(01:03:35)*

- **Q:** Why use facets, rather than colour, to add income group to the BMI scatter plot?
    - **A:** Colour was already used for gender, so it couldn't be used again. Faceting splits the plot into panels by the category, giving a built-in way to show another categorical variable. *(01:04:55)*

- **Q:** Compare `facet_grid()` and `facet_wrap()`.
    - **A:** `facet_grid()` is two-dimensional, like a grid, so you can split by two categorical variables. `facet_wrap()` splits by one categorical variable. *(01:04:55)*

- **Q:** When comparing the high-income and low-income panels, why compare only what is plotted rather than draw conclusions?
    - **A:** Everything is still overplotted, so conclusions are hard to make. You can describe what looks the same or different, such as possibly more female points in one group. But that impression needs testing in another way. *(01:07:20)*

## 16. Testing a visual hunch with a count table, using Claude Code

*01:07:20–01:15:18*

- **Q:** Why turn a visual impression like "there seem to be more red points in the low-income panel" into a count table?
    - **A:** You do a small sub-analysis to prove to yourself that what you are seeing is actually true. That matters because the overplotted figure can't show it. *(01:09:17)*

- **Q:** If the count table confirms the hunch, how can that finding be used?
    - **A:** You might put it into the figure, for example as a subtitle. Or it might become part of your study, such as one about gender breakdowns in these health metrics. *(01:10:09)*

- **Q:** Explain why the instructor said people describe AI usage as not sustainable.
    - **A:** At per-token prices, the single query cost about 25 US cents. The instructor's October usage would have been about four thousand dollars, far more than a twenty-dollar-a-month subscription. That gap is why people talk about AI usage being unsustainable. *(01:14:19)*

- **Q:** Why did the instructor remove `pivot_wider()` from the AI's code at first?
    - **A:** It wasn't needed for the question at hand, a table of counts of gender by income group. So it was taken out for the moment and discussed later. *(01:14:19)*

## 17. Reading AI code: `count()`, small chunks, and `pivot_wider()`

*01:15:18–01:24:36*

- **Q:** How does `count()` relate to code the class had already seen, and how could you check it?
    - **A:** `count()` essentially does `group_by()` plus `summarise()` with `n` under the hood, just more easily. To check your understanding, you can ask the LLM to rewrite it as a group-by-summarise. *(01:15:18)*

- **Q:** Interpret the finding of roughly two thousand more females than males in the low-income group.
    - **A:** It supports the hunch that there are more points in the low-income female group. In exploratory work, where you aren't making claims but describing what is happening in the data, that is a valid distinction to make. Whether it is "significant" is a separate question. *(01:16:15)*

- **Q:** Why did the class talk through the problem before writing or prompting for any code?
    - **A:** Talking it through first gives you a rough idea of what you want to see, and maybe a hypothesis. Then you prompt the LLM for one very specific thing and get a small chunk of code to work from. This is part of data exploration. *(01:17:14)*

- **Q:** Why prompt in small, specific questions rather than asking for a large analysis?
    - **A:** Small questions get the model to give you smaller chunks of code. Smaller chunks are much easier to review, read and make sense of. *(01:18:12)*

- **Q:** Why did the instructor warn against handing the whole homework to the LLM and saying "go and do it"?
    - **A:** For real or important work, you need to understand the data yourself, working with the AI. Small details, like the extra two thousand women in the low-income group, can matter later. The model might not pick them up, but your own exploration will. *(01:19:09)*

- **Q:** Explain what `pivot_wider()` did to the gender-by-income count table.
    - **A:** Before, the table had an income group column, a gender column and a count. After pivoting, each row became one income group, with separate columns for male and female. The data frame is literally pivoted, like an Excel pivot table. The instructor noted this version dropped the missing counts. *(01:20:09)*

- **Q:** Why does ggplot need the long version of the table, while the wide version may suit a report better?
    - **A:** ggplot needs variables it can point to: a gender variable, not separate female and male columns. The wide view may be more space-efficient for presenting the table in a report. One shape is useful for the code, another for the report. *(01:21:58)*

- **Q:** Why put a simple conclusion, such as the extra low-income females, directly in the figure?
    - **A:** If that's the reason you're showing the plot, people quickly glancing through it see what you're trying to say. They don't have to read all the surrounding text to get it. *(01:23:49)*

## 18. Linear models, and weighted vs unweighted survey data ([Weighted-vs-unweighted ambiguity](https://ehsanx.github.io/HDSx/weeks/week06-visualization/viz04-misleading-design.html#weighted-vs-unweighted-ambiguity))

*01:27:03–01:30:56*

- **Q:** How does a generalised linear model compare with a linear model, as described in class?
    - **A:** A linear model draws a straight line. A generalised linear model transforms or "mangles" that straight line into some other shape, but it still begins with a straight line. *(01:27:11)*

- **Q:** How is survey weighting different from combining variables, as BMI does?
    - **A:** BMI combines several variables, weight and height, into one. Weighting is a different way of dealing with variables, especially in surveys. It adjusts how much each response counts, rather than combining columns. *(01:28:09)*

- **Q:** Explain why health survey data often comes with weights.
    - **A:** A random sample rarely gets the same response proportions across every demographic group. For example, sampling UBC students early in the morning reaches a different kind of student than late at night. So some groups end up over- or under-represented. *(01:29:05)*

- **Q:** How do survey weights correct for that imbalance?
    - **A:** The survey compares what was sampled with census data and boosts the counts of the demographics it has fewer of. A weight column in the data carries this adjustment. *(01:29:05)*

- **Q:** Since no weight variable was used in any of this class's plots, what do the plots represent?
    - **A:** They are unweighted: they plot exactly what was collected. They make no transformation to be representative of the actual population according to the census. With health survey data, you must be very clear whether you used weighted or raw values. *(01:30:03)*

## 19. Missingness analysis and hidden small groups ([Hidden small-cell counts](https://ehsanx.github.io/HDSx/weeks/week06-visualization/viz04-misleading-design.html#hidden-small-cell-counts))

*01:30:56–01:39:57*

- **Q:** Dropping the `NA` income group from the count table was fine for that point. Why should it still lead to a missingness analysis?
    - **A:** When you remove part of your data, especially in a technical write-up, you need to check that whatever is missing is missing for essentially a random reason. *(01:30:56)*

- **Q:** Explain why finding no low-income women in a dataset would be an example of missingness that isn't random.
    - **A:** You'd have to ask why they aren't there. Does the population not exist, did data collection fail to select them, or were the values dropped when the data were combined? Any of these is a non-random reason, so you need a thorough count of what is missing. *(01:31:54)*

- **Q:** If a column is ninety percent `NA`, what options does that leave you?
    - **A:** You might decide the column isn't useful for the overall analysis. Or you might look at it only among the people who answered that question. *(01:31:54)*

- **Q:** Why do details about missing and dropped data usually go in the figure caption rather than in the figure?
    - **A:** The figure itself should show the main point, the reason it exists. The caption can carry details about the data, such as how much was missing and what was dropped. If more words are needed, they go in the body text. *(01:32:50)*

- **Q:** Why be cautious about removing a small group just because it is barely visible on the chart?
    - **A:** Small groups are often removed because their numbers are much lower than the rest and hard to see. But a small group could be something you actually care about, such as a very-high-income group. You need to be mindful of what you lose. *(01:33:47)*

- **Q:** Why should seeing only "male" and "female" in the gender variable raise questions?
    - **A:** You need to find out whether the data were collected with only those two options, or whether the other, low-frequency options were dropped, for example on import. For a research question about LGBTQIA groups, that would be very concerning. *(01:34:50)*

## 20. Reading a polished figure and spotting a zoomed axis ([Truncated y-axis exaggeration](https://ehsanx.github.io/HDSx/weeks/week06-visualization/viz04-misleading-design.html#truncated-y-axis-exaggeration))

*01:39:57–01:43:49*

- **Q:** How did reading the mean-BMI-by-cycle code aloud help explain the figure that came out?
    - **A:** The code includes a theme setting the font size, an `angle` on the x-axis text, and `legend.position = "bottom"`. In the figure, the font is bigger, the x-axis labels are rotated so they don't sit on top of each other, and the colour legend is at the bottom. Each line of code matched a visible change. *(01:41:52)*

- **Q:** Explain how the manually set y-axis on the mean BMI plot changes what a reader concludes.
    - **A:** The y-axis doesn't start at zero, so BMI looks like it is increasing over time. Looked at without the zoom, the lines look relatively flat. So the "increase" may be largely an effect of the zoom. *(01:41:52)*

- **Q:** Why did the instructor flag zoomed axes as something to watch for especially in public-facing figures?
    - **A:** Zoomed axes appear very often in non-scientific, general-public communication. They exaggerate claims like "BMI is increasing, so buy our product". And it is very easy to do, literally one line of code. *(01:42:50)*

## 21. The missing COVID years and the n ≥ 30 filter ([Prepare a Descriptive Summary](https://ehsanx.github.io/HDSx/weeks/week06-visualization/viz03-worked-example.html#prepare-a-descriptive-summary))

*01:43:49–01:51:36*

- **Q:** Why are the 2019 to 2021 COVID-era cycles missing from the mean-BMI-by-cycle figure?
    - **A:** Higher up, before plotting, the summary step kept only groups with `n >= 30`, and that filter dropped those cycles. *(01:46:57)*

- **Q:** Why is this missing data so easy to overlook in the finished figure?
    - **A:** Nothing in or around the figure suggests that anything was dropped; the years simply don't show up. The instructor called it very subtle and admitted he pretty much didn't catch it himself. *(01:46:09)*

- **Q:** Explain the purpose of the "at least 30 per group" rule of thumb behind `n >= 30`.
    - **A:** It is an overly simplified rule, common in t-test-style statistics, for making the later statistics work. With every group above 30, you don't need extra statistics to account for low counts. A stats class and power analysis cover this properly. *(01:47:27)*

- **Q:** How could you discover that whole cycles were missing, even when given data that was already summarised?
    - **A:** Look at the x variable, `Cycle`, through its unique values or a count. Check that all the years are covered; if some are missing, work out why. *(01:48:18)*

- **Q:** Why does data from elsewhere often leave out or flag the COVID years?
    - **A:** Something unusual happened in those years, with many confounding problems. Including them would require a whole set of other adjustments, so providers often just leave them out. *(01:49:13)*

- **Q:** Why did the instructor prefer keeping the COVID years and drawing them with a dotted line, over a facet gap?
    - **A:** A facet with a gap is simple, but if only one point is left on the other side it looks weird, just a dot on its own. A dotted line keeps the years visible and flags that something is different there. *(01:46:09)*

- **Q:** Explain how COVID can confound what you see in a dataset, using the life-insurance example.
    - **A:** Extra deaths in 2020 to 2022 might reflect a real change in the death rate, or simply COVID. Either way, you'd need to adjust for COVID deaths rather than treat the raw counts as they are. Models built without thinking about those years can also end up off. *(01:51:06)*

## 22. Prompting, labels and limitations ([Three prompt templates that work](https://ehsanx.github.io/HDSx/weeks/week06-visualization/viz05-ai-prompts-and-audit.html#three-prompt-templates-that-work))

*01:51:36–01:57:13*

- **Q:** Why name variables, columns, figure type and data types (such as "`Cycle` is categorical") in a plotting prompt?
    - **A:** It isn't always clear what a data type is. Spelling these things out gets you a much better first answer. And with more context, you can also ask follow-ups like "is there another way to visualise this?" *(01:52:35)*

- **Q:** Why does being specific in a prompt depend on understanding your dataset?
    - **A:** To be more verbose or accurate in your wording, you have to know what's actually in your data. That's why code looking at summary counts matters, and why the class worked through the problem rather than saying "go and write the analysis". *(01:52:35)*

- **Q:** Explain why an LLM in a web chat interface may write misleading labels for your figure.
    - **A:** It can't read your code top to bottom, so it doesn't know you filtered to groups of thirty or more. It may produce good ggplot code, but it won't know about your data processing. *(01:53:34)*

- **Q:** Given that context gap, how should labels, titles and legends be written?
    - **A:** Write them yourself, or prompt for them in a lot of detail. The LLM then mostly does copy-editing, making your wording clearer. *(01:54:32)*

- **Q:** Why does a dotted line for the missing COVID years do more than written text?
    - **A:** No amount of text makes the missing years as clear as a dotted line, which shows that something weird is there. Combined with a note that groups were filtered on counts of thirty, it makes the figure work on its own and gives it much more context. *(01:55:29)*

- **Q:** Why does a figure that openly shows its limitations earn more trust?
    - **A:** We all have an "IKEA effect" that makes our own work look better than it is. To an outside reader, dotted lines and emphasised limitations, plus a clear story, suggest the work was fact-checked. That makes the figure more believable. *(01:56:18)*

- **Q:** When can starting a BMI axis above zero be acceptable?
    - **A:** There is almost no such thing as a zero BMI, so truncating the axis can be valid when it makes sense. Only do it when you aren't overemphasising a relationship that isn't there. Not starting at zero doesn't automatically make a figure wrong. *(01:56:18)*

## 23. Log scales

*01:57:13–02:00:09*

- **Q:** Explain the problem a log scale solves when values span several orders of magnitude.
    - **A:** You end up with a giant bar next to very tiny bars. The large count completely overwhelms the smaller ones, so they become hard to see. A log scale fits everything on one figure. *(01:58:08)*

- **Q:** Why does public communication tend to avoid log scales?
    - **A:** A log scale is a mentally taxing jump for many people, who are not used to reading it. So they try to tell the story without one. *(01:59:00)*

- **Q:** Instead of a log scale, how can you deal with bars of very different sizes?
    - **A:** You might split up the lower and higher groups, or create facets. Then the bigger counts no longer overwhelm the smaller ones. *(01:58:08)*

- **Q:** When is a log scale an appropriate choice?
    - **A:** It's fine when it is the story you are telling, for example a linear relationship that happens to be on a log scale. It also suits an audience used to it, such as astronomers, who already work in exponential notation. Think about who will look at your figure. *(01:59:00)*

## 24. Homework expectations and documenting prompts ([The paper-trail rule (still in force)](https://ehsanx.github.io/HDSx/weeks/week06-visualization/viz05-ai-prompts-and-audit.html#the-paper-trail-rule-still-in-force))

*02:00:09–02:03:10*

- **Q:** Why does the Milestone 1 proposal include a quick look at what is in your dataset?
    - **A:** It makes sure everyone in the group has access to the data and can load it. It also gets you thinking about what's in the data. That is all the proposal is looking for. *(02:00:51)*

- **Q:** Why does the course ask you to document the prompts behind your code, rather than the code itself?
    - **A:** The course assumes you use AI for everything, and writing code by hand isn't what it is asking you to do. The prompts are what you're meant to document. *(02:01:48)*

- **Q:** How does writing down your prompts help you later?
    - **A:** If you don't fully understand a piece of code, rereading the prompt can guide you to what that part was generally meant to do. Think of it as what you would type to reproduce the code. *(02:01:48)*

- **Q:** Why summarise a multi-turn exchange instead of pasting the whole conversation?
    - **A:** A full transcript gets very long very fast. A summary of what you were asking for is enough, and it doesn't have to be verbatim. *(02:02:40)*

---

- prompt: prompt-recall-2-understand.md @ a4a33f4
- prompt-hash: 11fa82d241b9
- model: claude-opus-5-5 (requested: opus)
- backend: claude
- inputs: transcript-plaud.md, materials.md
- notes-input: notes-class-main--claude-opus-5-5.md @ 74452a6c6bdc
- generated: 2026-12-02
