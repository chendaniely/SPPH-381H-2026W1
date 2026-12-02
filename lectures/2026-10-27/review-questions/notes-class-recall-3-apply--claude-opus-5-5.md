# Cohort, missingness and Table 1 with an AI agent: review questions, tier 3 — Apply

Date: 2026-10-27

Instructor: Daniel Chen

*Tier 3 of 5: Apply. Work each situation through before you read the answer; tiers 1 (Remember) and 2 (Understand) cover the facts and reasons it relies on.*

## 1. Resetting the Codespace and why it broke

*00:00:30–00:04:38*

- **Q:** You open a brand-new Codespace. Your `.qmd` files are the right file type, but nothing is colour-coded. What probably happened, and how do you fix it?
    - **A:** You probably clicked cancel or the X on the trust prompt, so VS Code opened in restricted mode and does not trust the workspace. Go to **Manage** and choose to trust the workspace. Next time, click **Trust Folder and Continue** when the Codespace loads. *(00:01:45)*

- **Q:** A Codespace you created this week has broken extensions. A teammate's Codespace from two weeks ago works fine. What explains the difference, and what kind of fix stops it happening again?
    - **A:** Each new container installed the newest versions of the extensions, and those new versions broke things. The older Codespace still had the earlier versions. The fix is to pin the known-good versions in the dev container configuration, so every new workspace installs the same versions instead of downloading the latest ones. *(00:02:42)*

- **Q:** You need to change a configuration file whose syntax you have never learned, such as a dev container spec. What do you give the AI assistant so it can make the change?
    - **A:** Describe the problem and the outcome you want, for example "these extensions broke; keep the versions from today and reload exactly those versions each time." Let the model handle the syntax. The skill you supply is knowing what needs to be done and saying it clearly. *(00:03:41)*

## 2. The setup chunk and the course's approach to code ([Case Study Data Analysis](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/#case-study-data-analysis))

*00:09:31–00:12:54*

- **Q:** Your setup chunk defines `candidate_paths` with two possible locations of `nhanes_equity_v6.csv`, then runs `candidate_paths[file.exists(candidate_paths)][1]`. On your computer only the second path exists. What does this line return, and why is the chunk written this way?
    - **A:** `file.exists()` marks which paths exist, the subset keeps only those, and `[1]` takes the first one, which here is the second path. People set up their machines in different ways, so the chunk lists every likely location and keeps the one that actually exists. *(00:09:31)*

- **Q:** You are starting Assignment 6. Where do you work on the file?
    - **A:** Copy the assignment into your submissions folder and work from that copy, not the original. *(00:09:31)*

- **Q:** You are doing your assignment inside your own Codespace and find the extra candidate-path code cluttering your document. What can you do, and which part must you keep?
    - **A:** Tell the LLM you do not need all the extra path-finding code and have it simplify the chunk. Keep the line that loads the NHANES dataset, because that is the point of the chunk. *(00:10:28)*

- **Q:** The agent's code runs, but after reading it you see a way it could be better. What are your two options?
    - **A:** Edit the code by hand, or send the agent a follow-up prompt asking for the change. As you get more practice you may find yourself editing small things by hand more often. *(00:11:58)*

## 3. First look with `glimpse()` and disguised missing values

*00:12:54–00:19:24*

- **Q:** You run `glimpse()` on the freshly loaded NHANES data frame. What should the output show you?
    - **A:** About 105,000 rows and 18 columns. For each column it lists the data type and the first few values, including any values read in as missing. *(00:12:54)*

- **Q:** In your console output, a column shows `NA`, but it is not the red capital `NA` you usually see. What is likely going on, and what do you do?
    - **A:** It is probably the text string `"NA"`, not a true missing value. Either fix how the file is read, or add a cleaning step that converts the string `"NA"` (and empty strings) into real `NA`. Otherwise R will not count those values as missing. *(00:13:53)*

- **Q:** Your table or figure has two separate "NA" categories. What does that tell you?
    - **A:** One is the real missing value. The other is something else that only looks missing, such as a string. A cleaning step was missed, and you need to recode the fake one as real `NA` so the missing counts are correct. *(00:14:47)*

- **Q:** Your BMI column has no `NA` values but contains several values of `99`. What do you do before celebrating complete data?
    - **A:** Go back to the original source and read the codebook, which may say that `99` in that column means missing. If so, the data only looks complete because someone hard-coded a number for missing, and you have to recode it. *(00:15:42)*

- **Q:** You told the AI to "deal with the missingness" in your survey data, and the code it wrote handles `NA`. Can you assume all missing values are handled?
    - **A:** No. The model may not know how missingness is coded in your data, so it might not catch every form of missing value. Checking the data and the codebook yourself is still your job. *(00:14:47)*

- **Q:** `glimpse()` shows no missing values in the first rows of `IncomeGroup`. Do you conclude the column is complete?
    - **A:** No. `glimpse()` only happens to reveal some gaps and is not a reliable check. `IncomeGroup` does contain missing values that the preview does not show. Tabulate the missing values with code instead. *(00:17:54)*

## 4. Writing the cohort prompt ([Define the Analysis Cohort](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda03-worked-example.html#define-the-analysis-cohort))

*00:19:24–00:25:39*

- **Q:** You are about to prompt "I have this dataset, go and filter it and analyse it." Predict the quality of the result and how to improve the prompt.
    - **A:** You will rarely get a good result from a prompt that vague. Say *how* to filter and *what* to analyse, using as many words as you need to guide the agent in the direction you want. *(00:20:20)*

- **Q:** The agent could probably guess from the file path that your data is NHANES. Should you still describe the dataset in your prompt?
    - **A:** Yes. Saying what the data contains is always better. It also lets you ask follow-up questions, such as which variables or cohorts people commonly use with a well-known public dataset. *(00:21:14)*

- **Q:** The AI describes a relationship in your data that matches what everyone "knows" about such data. How might it have gone wrong?
    - **A:** The model may be answering from its training knowledge, not from your data. In one example, a common car dataset was altered so that miles per gallon rose with horsepower, and the LLM still reported the original real-world relationship. Stay skeptical and check what your own data shows. *(00:22:07)*

- **Q:** You want adults aged 20 to 80, including both 20 and 80. How do you word the filter in your prompt?
    - **A:** State the exact condition: keep rows where age is greater than or equal to 20 and age is less than or equal to 80, inclusive. Precise wording makes it easier to check that the generated code filters correctly. *(00:23:02)*

- **Q:** You ask the agent to filter NHANES to your cohort but do not say what to call the result. What might happen, and how do you prevent it?
    - **A:** It might overwrite the original data frame or pick its own name. If you need a specific name for reproducibility, tell it to save the result to a variable called `analysis_df`. *(00:23:55)*

- **Q:** You ask for "a count table of the cohort" without saying what it should contain. What do you expect, and how do you get the same table every time?
    - **A:** The agent will make up its own columns. To get roughly the same result every time, say exactly what you want: a variable called `cohort_counts` with two rows, and the columns you want in it. *(00:24:46)*

## 5. Causation, survey weights and why missingness comes first ([What "descriptive, unweighted, non-causal" means](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda01-overview-and-goals.html#what-descriptive-unweighted-non-causal-means))

*00:25:39–00:31:19*

- **Q:** You fit a linear regression and income group comes out statistically significant for BMI. Can you write that income causes differences in BMI?
    - **A:** No. A model, figure or significant result on its own says nothing about causation. Showing that one thing causes another depends mostly on how the study was designed and run, not on the statistical model. *(00:26:37)*

- **Q:** An AI's interpretation of your results uses the word "cause". How do you treat the rest of its interpretation?
    - **A:** Treat "cause" as a big red flag and do not trust the rest of what it says. A descriptive analysis like this one cannot support a causal claim. *(00:26:37)*

- **Q:** Your summary of NHANES did not use the survey weights. What does that limit in how you interpret it?
    - **A:** The results are unweighted, so they move away from what the survey design was built to estimate. You cannot use them to say anything about the population, and certainly not that one thing caused another. *(00:27:33)*

- **Q:** You want to get to a figure quickly just to make sure your code works. What must you still do before you trust what the figure shows?
    - **A:** Go back and check each step, including the missingness check, one piece at a time. The textbook puts the missingness check first, and that is a good rule of thumb, but either way it must be done, because valid statistics depend on the data being collected randomly. *(00:29:26)*

- **Q:** You spot-check the rows where a variable is missing and see a clear pattern in who is missing. What does that mean for your analysis?
    - **A:** The missingness is not random, which is a sign that something odd is going on. You might decide not to use that variable. If you do use it, any finding about it carries a big caveat about the group that is missing. *(00:30:24)*

## 6. Reading the agent's code ([Counting missingness](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda02-cohort-and-missingness.html#counting-missingness))

*00:31:19–00:39:43*

- **Q:** The agent's code seems to filter rows correctly, but it is full of square brackets and dollar signs instead of `filter()`. What do you do?
    - **A:** It may be correct but written in a non-tidyverse style. Add a line to your prompt asking for tidyverse code. Your saved code should be maintainable and readable by others, not only correct. *(00:32:17)*

- **Q:** You dictate "keep people with age greater than twenty" to the agent. What filter do you expect, and what goes wrong?
    - **A:** You will likely get `Age > 20` instead of `Age >= 20`. Every 20-year-old is then silently dropped, and the code gives no error. The upper bound has the same risk. Always check that the comparison in the code matches what you meant. *(00:34:04)*

- **Q:** The missingness code tests each value with `is.na()` and then adds up the results for each column. Predict what the sum gives you.
    - **A:** `is.na()` returns `TRUE` for a missing value and `FALSE` otherwise. When summed, `TRUE` counts as 1 and `FALSE` as 0, so the sum is the number of missing values in that column. *(00:35:56)*

- **Q:** The agent's missingness code starts by selecting only a few columns. What do you check?
    - **A:** Check whether those are the columns you actually want to look at. If a variable you care about is not in the selection, its missingness will not be counted. That is your visual cue to ask whether this is what you want. *(00:35:01)*

- **Q:** You paste your missingness prompt into a chat app that cannot see your files, and you are working on a private company dataset. What do you expect from the code it writes?
    - **A:** It has no access to your data, so it will probably make up column names. With NHANES it can guess correctly only because NHANES is a common public dataset. You would also have to copy and paste the code back into your document yourself, which an in-editor agent avoids. *(00:38:46)*

## 7. Verifying the agent's claims, and your own

*00:39:43–00:43:30*

- **Q:** The agent says "rows with missing age are dropped by this filter, since `filter()` discards NA conditions." Predict what `analysis_df` looks like for other columns.
    - **A:** Only rows with missing `Age` were dropped. Other columns in `analysis_df` still contain missing values, because the filter tested age alone. *(00:39:43)*

- **Q:** You filtered to ages 20 to 80. How do you check that the filter worked?
    - **A:** Look at the `Age` values, or have the agent write code to check them. You should not see a 19 and you should not see an `NA`. Ask yourself how you would convince yourself, or someone else, that the step worked. *(00:42:32)*

- **Q:** The agent writes "there are no missing values" and you are not sure whether it means the age column or the whole data frame. What do you do?
    - **A:** Ask a follow-up question to pin down what the statement means. Be skeptical of the agent's results, and of your own thinking too. *(00:41:37)*

- **Q:** You want your analysis to check itself after each filter. How do you get those checks written now that an agent writes most of the code?
    - **A:** Write the checks into your prompt, for example "confirm no ages below 20 and no missing ages remain". Have the agent generate that code, then run it and read the result. *(00:43:30)*

## 8. Cohort counts and flow diagrams ([Documenting the cohort in code](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda02-cohort-and-missingness.html#documenting-the-cohort-in-code))

*00:43:30–00:47:21*

- **Q:** You build `cohort_counts` with a "Prepared CSV rows" step and an age 20–80 step. Predict the two numbers.
    - **A:** About 105,000 rows to start, and about 57,000 after the age restriction. Almost half the rows are removed. *(00:43:30)*

- **Q:** You apply an exclusion criterion to your cohort. What do you record about that step?
    - **A:** How many people were in the group before the step, how many left and why, and how many remain. Also state the reason for the restriction itself. This is what a flow diagram documents. *(00:44:26)*

- **Q:** One exclusion step removes 60% of your cohort. How do you react?
    - **A:** Treat it as something to investigate: why did so many leave at that step? If your criteria exclude almost everyone, that should trigger a review of the criteria. *(00:46:21)*

- **Q:** Your dataset has several rows per person. How do you count people at each step?
    - **A:** Counting rows only works when each row is one person. Count the number of unique IDs instead, or process the data so that each row is one person. *(00:47:21)*

## 9. Planning documents are context for the AI

*00:49:40–00:52:04*

- **Q:** Your agent keeps suggesting analyses for a research direction your group has already abandoned. What is the likely cause, and what is the fix?
    - **A:** It is reading your outdated planning documents, which are part of its context. Tell it "that was a dead end, I'm going in this direction now, please update my planning documents", then review its changes. *(00:51:07)*

- **Q:** A planning document is out of date. You can update it or delete it. Which do you choose in this course?
    - **A:** Update it by telling the model the new direction and reviewing the result. Deleting outdated files so the model cannot read them is an option the instructor has used, but the course does not suggest it. *(00:51:07)*

- **Q:** You want the agent to suggest other variables or directions worth exploring. What helps it give better suggestions?
    - **A:** Point it at your planning documents. They give it context about your research question and your reasons, and with enough context its suggestions improve. *(00:52:04)*

## 10. Reading the missingness table and checking denominators ([3. Percent without a denominator](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda04-descriptive-statistics-claims.html#percent-without-a-denominator))

*00:52:04–01:00:14*

- **Q:** Your missingness table shows `Age` with 0 missing, `BMI` about 2% and `IncomeGroup` about 10%. What does the `Age` row tell you?
    - **A:** There are no missing values in `Age`. That confirms what the earlier visual check suggested, with an actual count. *(00:53:02)*

- **Q:** Using the same table, how many rows are missing both `BMI` and income group, or either one?
    - **A:** You cannot tell from this table, and you cannot get it by adding the two columns. Each row counts missing values in that column alone. Rows missing both would need a separate calculation. *(00:53:02)*

- **Q:** The percent-missing code divides by `nrow(nhanes)` instead of `nrow(analysis_df)`. Predict the effect.
    - **A:** Every percentage comes out roughly half as large, because the age filter removed about half the rows from the denominator. The code gives no error. A one-word difference like this is easy to lose in a large block of generated code, so check the numerator and denominator of every percentage. *(00:55:07)*

- **Q:** You switch from a Claude model to an LLM running on your own computer to generate the missingness code. What do you expect to change about your review?
    - **A:** A local model is likely to be less capable and more prone to mistakes like the wrong denominator. Different models behave differently, so you still have to review what the code actually does. *(00:56:03)*

- **Q:** You hand-edit a table to swap the order of the values, and the code still runs. What do you check?
    - **A:** That the labels moved with the numbers. It is easy to flip the numbers but not the labels. The code does not error, but the table is wrong, and a later statement based on it would be backwards. *(00:59:29)*

## 11. Prompting for a Table 1 ([Table 1-Style Summary](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda03-worked-example.html#table-1-style-summary))

*01:00:14–01:07:55*

- **Q:** You prompt for a demographic table without naming the data frame. What might happen, and how would you notice?
    - **A:** The agent may use the full NHANES data instead of `analysis_df`. You might notice from odd minimum or maximum ages, or an average age that differs from what you expect. Name the data frame directly in the prompt. *(01:02:29)*

- **Q:** You cannot remember the term "Table 1" when writing your prompt. What do you write instead?
    - **A:** Say you are trying to write a demographic summary. Always tell the model your final goal, then give as much detail as you can on how to reach it, as if you were writing homework instructions for a student. *(01:04:22)*

- **Q:** Your dataset has no weight column. Do you still say "unweighted" in your Table 1 prompt?
    - **A:** You could leave it out, since experienced analysts would assume it with no weight variable in use. Writing it is still worthwhile, because it reminds you what the table is and is not. *(01:05:17)*

- **Q:** Your first Table 1 comes back with `NA` in every summary cell. What do you add?
    - **A:** Ask for `na.rm = TRUE`, so the mean and SD are calculated only for people with values present. *(01:06:16)*

- **Q:** You asked for a summary "broken down by income group". Before reading the code, what do you expect to find in it?
    - **A:** A `group_by()` and `summarise()`, or at least some form of grouping on `IncomeGroup`. Predicting the code from your request gives you something concrete to check when it arrives. *(01:06:16)*

## 12. Where the agent edits, the `mean_sd()` helper, and `.by` versus `group_by()`

*01:07:55–01:16:46*

- **Q:** You ask the agent for one change, and it edits several places in your document. What do you do?
    - **A:** Check each place it changed, not only the section you were working on. Headers in the document help tell the agent where to work. *(01:07:55)*

- **Q:** While writing Table 1, the agent adds a line near the top that drops every row with any missing value. What happens to your missingness table, and why does that matter?
    - **A:** The missingness table will show zeros for every variable. You lose the record of where rows were dropped and why, which you need when describing how the data was processed. Keep missing values until a clearly labelled step where you choose to drop them. *(01:09:46)*

- **Q:** A pregnancy column is about half missing in a dataset with roughly equal numbers of men and women. What check tells you whether that is a coding problem?
    - **A:** About half missing is expected here. Check whether you have pregnant men: if you do, that is a coding problem, or a real case you need to understand. This is one reason not to drop all missing values as soon as you load the data. *(01:09:46)*

- **Q:** The agent wrote `mean_sd()` using `sprintf("%.1f (%.1f)", mean(...), sd(...))`. Predict what one cell of the output looks like, and what type it is.
    - **A:** A mean with one decimal place followed by the SD in parentheses, also with one decimal place. The cell is a character string, not a number. *(01:14:55)*

- **Q:** You want to plot mean BMI with error bars, but you only have `mean_sd()` strings. What do you ask for?
    - **A:** Ask for the mean and SD as separate numeric columns, kept separate, and then a separate summary table for the formatted view. The formatted strings are text and cannot be plotted. *(01:15:51)*

- **Q:** The agent groups with a `.by` argument inside `summarise()`, a style you have not learned. What can you do?
    - **A:** Prompt something like "Can you use group by for income?" The agent moves the grouping into `group_by()` followed by `summarise()`. Both work. You can also ask why it chose `.by`, or make the edit by hand. *(01:12:38)*

## 13. Write down what you expect, and use `na.rm` deliberately ([2. SD reported without `na.rm = TRUE`](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda04-descriptive-statistics-claims.html#sd-reported-without-na.rm-true))

*01:16:46–01:21:01*

- **Q:** Your Table 1 lists income groups alphabetically. What do you ask the agent?
    - **A:** Ask it to sort `IncomeGroup` by the actual group values, low to high or high to low, instead of alphabetically. Alphabetical order makes no sense for income groups. *(01:16:46)*

- **Q:** You filtered out missing income and grouped by `IncomeGroup` with `na.rm = TRUE` in the summaries. What expectation comment do you write, and what would surprise you?
    - **A:** Expect three rows (low, middle, high) and no `NA` in any summary value. A fourth row means missing income is being counted somewhere, for example by a setting in the grouping or summary. An `NA` value means the missing-value handling is not working. *(01:18:24)*

- **Q:** You build a table from data you have already cleaned so that it should have no missing values. Do you include `na.rm = TRUE`?
    - **A:** Leave it out on purpose. If an `NA` appears, the code shows it, and that warns you that something upstream changed, such as a removed missing-value step. Write code so that results go visibly wrong when your assumptions break. *(01:20:10)*

## 14. Reading Table 1 ([When to prefer mean(SD) vs median(IQR)](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda04-descriptive-statistics-claims.html#when-to-prefer-meansd-vs-medianiqr))

*01:21:01–01:26:41*

- **Q:** Using your Table 1 by income group, which group has the highest mean BMI, and what is that group's age SD?
    - **A:** The low-income group, with a mean BMI of 29.4. Its age SD is 18.1, higher than the high-income group's. Its mean age is 47.4. *(01:21:44)*

- **Q:** You compare ages in an undergraduate class and in a master's program. Predict how the mean and SD differ.
    - **A:** The master's students will have a higher mean age and a larger SD. Some came straight from undergrad and others have been out of school for years. The undergraduates will cluster around 20 with a narrow spread. *(01:22:42)*

- **Q:** You report BMI and age by income group for a health paper. What do you put in the table?
    - **A:** N for each group, plus mean and standard deviation for each continuous variable such as BMI and age, broken down by the grouping variable in your research question. *(01:24:38)*

- **Q:** You are summarising Vancouver house prices, with some multi-million-dollar outliers. Which centre do you report, and how do you confirm there are outliers?
    - **A:** Report the median, which signals to readers that there are outliers. Confirm the outliers by plotting the values, for example with a `ggplot` box plot. *(01:25:08)*

- **Q:** You decide to report only the median. What do you prepare anyway?
    - **A:** The mean, and other numbers you might be asked for. Someone will often ask for both, so as an analyst have the calculation ready even if it is not in the report. *(01:26:02)*

## 15. Reordering income groups with a factor

*01:26:47–01:31:09*

- **Q:** You ask the agent to sort income group by its actual values, and it asks permission to run R code that prints the counts of `IncomeGroup`. Why does it need to?
    - **A:** It can read your code, but it cannot see the values in your session. It has to print the data to the screen and read it back to learn that the groups are high, low and middle, plus missing. *(01:28:19)*

- **Q:** After the same request, what do you look for in the code to confirm it is reordering correctly?
    - **A:** The word `factor` (with levels) inside a `mutate()`, because `mutate()` modifies an existing column. Then check that the levels are in the order low, middle, high. *(01:29:16)*

- **Q:** The generated code keeps getting longer and harder to review. How do you change your prompting?
    - **A:** Make your prompts more specific, so each step produces fewer lines that you can run, explore and understand. Make changes in small steps, not one giant request. *(01:30:12)*

## 16. What each statistic claims ([The five common statistics](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda04-descriptive-statistics-claims.html#the-five-common-statistics))

*01:31:09–01:36:35*

- **Q:** Your table shows N for the low-income group. Can you use it to say the sample represents low-income people?
    - **A:** No. N only says how many people in this dataset are in that group. Representativeness would need survey weights, knowledge of how the data was collected, and analysis of who is missing. *(01:31:09)*

- **Q:** Could a properly weighted NHANES result be reported as describing Canada?
    - **A:** No. NHANES is a survey conducted in the United States, so even a representative result describes the US, not Canada. *(01:31:59)*

- **Q:** You have the mean and SD of age, and you suspect the distribution is skewed. How do you check?
    - **A:** Plot the distribution of the values and look at whether they lean to one side. The mean and SD cannot show skew, and skew can rule out some statistical methods later. *(01:33:46)*

- **Q:** You calculate both the mean and the median of a variable and they differ a lot. What do you conclude?
    - **A:** A large gap points to outliers in the data. If the two are roughly equal, outliers are probably not a problem. *(01:35:11)*

- **Q:** You want to know the range covered by the bulk of your data, not the extremes. What do you prompt for?
    - **A:** The IQR, the interquartile range, which gives the range of the middle 50% of the data. *(01:36:04)*

## 17. Asking the AI to interpret results, and overclaiming risks ([Interpretation](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda05-ai-audit-categories.html#interpretation))

*01:36:35–01:46:44*

- **Q:** You ask the agent "What can this table honestly claim?" without pasting the table. Predict what you get.
    - **A:** Either generic guidance with placeholders like "X percentage", because it has no numbers, or code it writes and runs itself to recompute the results. You have not reviewed that code, and its conclusions rest on it. *(01:38:28)*

- **Q:** You want a trustworthy interpretation of your audited Table 1. In order, what goes into the prompt?
    - **A:** Paste the actual table values (formatting does not matter much). Say it is unweighted and descriptive, and where it comes from. Then ask what it can honestly claim and for three overclaiming risks. The answer can then use your real numbers. *(01:39:24)*

- **Q:** Mean BMI for the high-income group is slightly lower than for the other groups. Can you claim high income means lower BMI? What quick check do you use?
    - **A:** No, the gaps are small. As a rough eyeball check, add and subtract each group's SD from its mean. If the ranges overlap with other groups, the difference is probably not enough to claim. This is not a formal test. *(01:44:05)*

- **Q:** Your NHANES data may come from the 2010s. How does that limit your claims?
    - **A:** Any claim describes the population in that year, not today. Much has changed, for example US dietary guidance was recently redefined. *(01:45:50)*

- **Q:** Before presenting your results, how can the AI help you avoid misstatements?
    - **A:** Ask it what common mistakes or misstatements people make about this kind of data. That stops you making them, and prepares you to question other people's claims. *(01:42:17)*

## 18. Silent errors: labels, `na.rm`, and the wrong data frame ([Three common beginner mistakes](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda04-descriptive-statistics-claims.html#three-common-beginner-mistakes))

*01:46:44–01:52:29*

- **Q:** You copy and paste a row in your Table 1 code to add another variable, or swap age and BMI. What do you check?
    - **A:** That each label still matches the variable and function actually being calculated. Copy-paste edits easily leave a label attached to the wrong column. *(01:46:44)*

- **Q:** Your table uses `na.rm = TRUE` and you report "19,000 people". What question should you be ready for?
    - **A:** "How many did you start with?" Since `na.rm = TRUE` drops missing values, you need to know how much was missing, and have that calculation ready to show. *(01:47:37)*

- **Q:** Your Table 1 code accidentally starts from `nhanes` instead of `analysis_df`. Predict what happens.
    - **A:** No error and no red text, just a table with different numbers. Low-income mean BMI falls from about 29 to about 25, because younger people, who weigh less, are now included. *(01:49:26)*

- **Q:** The table looks fine and the code ran. In what order do you work backwards to confirm a number?
    - **A:** Is it labelled correctly, with the right function on the right variable? Is it grouped by the right variable, such as `IncomeGroup`? Does it start from the right data frame, `analysis_df`? *(01:49:26)*

- **Q:** You are tempted to ask the same agent to confirm its own code is right. How much should that settle it?
    - **A:** Not much. It is like letting the examinee mark their own exam: sometimes fine, but you are responsible for what you submit. Prompt in small chunks you can review and understand yourself. *(01:51:21)*

## 19. Reproducibility and writing interpretations ([Reproducibility](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda05-ai-audit-categories.html#reproducibility))

*01:52:29–01:59:36*

- **Q:** While exploring, some of your code ended up only in the chat. Why does that matter when you submit?
    - **A:** Your submitted code is staged, committed, pushed and then run from your repository. It must run from top to bottom without whatever lives only in the chat. The agent cannot check this for you. *(01:54:17)*

- **Q:** How do you prove your document runs from top to bottom?
    - **A:** Restart R by trashing the session, then on the last cell use **Run Above** and **Run Cell**. Or render the document, which always runs every chunk from a clean slate. *(01:55:14)*

- **Q:** The numbers in your rendered HTML differ from the ones you saw running chunks by hand. What does that tell you?
    - **A:** Something is out of sync, for example an unsaved edit, an undo after running, or code run while rendering. Spot-check the rendered numbers, and decide whether the difference is expected or not. *(01:56:12)*

- **Q:** Most rows in your cohort are in the middle-income group. You write "Most of America is middle income." Fix the sentence.
    - **A:** Write only what the table shows: "Most of our data comes from the middle-income group." A descriptive table cannot support claims about the country. *(01:58:06)*

## 20. Stewardship: agents can leak your data ([Stewardship](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda05-ai-audit-categories.html#stewardship))

*01:59:36–02:03:35*

- **Q:** The agent asks "can I run this code?", and the code reads your raw dataset. With sensitive health data, what do you do?
    - **A:** Do not allow it. That permission prompt is essentially the only safeguard against your data being sent to the model, and nothing stops you clicking allow. This is why many hospitals forbid using these external models directly. *(02:00:19)*

- **Q:** You use an agent to analyse a spreadsheet of your own school grades. What do you consider first?
    - **A:** What will be sent to the model. The file may contain your student ID number, and the agent may write code that reads everything or dumps the data as text into the chat. *(02:02:31)*

- **Q:** At a workplace, your organisation's model is deployed on its own servers under an agreement with the provider. How cautious do you need to be about clicking allow?
    - **A:** In that setup you are probably okay saying yes. The security team usually arranges it because they assume staff will allow everything. Even so, ask how much you trust the provider. *(02:02:01)*

## 21. Prettier tables: `kable()`, Great Tables and `tableone`

*02:04:34–02:08:47*

- **Q:** Your Table 1 appears in the rendered HTML as raw console-style text. What do you use?
    - **A:** `kable()` from knitr, the software that turns Quarto documents into other formats. Give it a data frame and it prints a neatly formatted table in HTML or PDF output. *(02:06:20)*

- **Q:** Your wide table still looks poor with `kable()`. Where do you go next?
    - **A:** `kable()` is simple and does its best with many columns. For very polished tables, try a package such as Great Tables, or ask an AI "I'm working in R, what are ways to make these tables look prettier?" *(02:06:20)*

- **Q:** You want the standard health-paper Table 1 layout from the `tableone` package. How do you prompt for it, and what might you have to change?
    - **A:** Give the model the package's documentation and ask it to generate a Table 1 from your results. The function assumes your data has a particular format, so you may need to reshape it first. *(02:07:47)*

## 22. Starting a fresh chat: turns, context and cost

*02:08:47–02:12:43*

- **Q:** After a very long chat, the agent's answers are wandering off topic. What do you do?
    - **A:** Start a new chat with `/clear` or the **+** button, and say what context to use, for example "only look at this demo .qmd". Long conversations make the model drift. *(02:09:39)*

- **Q:** Instead of a new chat, you type "disregard all of the previous things". Predict how well that works.
    - **A:** Not reliably. On every turn the model re-reads the whole conversation from the top, so the earlier material is still read. You then have to trust that it follows your instruction to ignore it. *(02:10:35)*

- **Q:** You pay per token and want to start a new topic. Same chat or new one?
    - **A:** A new one. Each turn you pay for the model to re-read the entire conversation, so carrying an unrelated history costs money. *(02:10:35)*

- **Q:** Your analysis is done and you want an AI review. Where do you run it?
    - **A:** In a new chat, so it is not influenced by side conversations or code it ran on its own. Keep old history out of its context window. *(02:12:43)*

## 23. Using AI as a reviewer with the four audit categories ([The four categories](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda05-ai-audit-categories.html#the-four-categories))

*02:12:43–02:23:45*

- **Q:** You want an AI audit of your finished analysis. In order, what do you do, and what goes in the prompt?
    - **A:** First do your own review pass. Then, in a fresh chat, ask for a separate section on each of correctness, reproducibility, interpretation and stewardship. Structure in the prompt gives structure in the output, with each issue tagged by category. *(02:13:40)*

- **Q:** A review finds a column labelled SD, but the code computes `var()`. What is wrong, and what do you fix?
    - **A:** The code computes the variance, not the standard deviation, so the label does not match the statistic. Change the function to `sd()`, or change the label to match what is calculated. *(02:15:31)*

- **Q:** A teammate's document runs `na.omit()` at the very top. What does the review flag, and what do you decide?
    - **A:** Every missing value is dropped at the start, so any later missingness count would be zero. Decide whether that was intended. If you expect missing values, drop them only in a clearly labelled later step, so they stay visible in tables until then. *(02:16:27)*

- **Q:** A comment says the code downloads a fresh copy of the data, but the code reads a local CSV. The review flags it. What do you do?
    - **A:** Decide whether the mismatch is expected. For example, you may already have a fresh copy and be iterating quickly. Then make the comment and code agree. Comments are breadcrumbs, which is why the mismatch was caught. *(02:17:49)*

- **Q:** The document says "the differences in BMI across income groups are statistically significant, which shows that income determines BMI." What problems do you flag?
    - **A:** The causal claim: income "determines" BMI cannot come from a descriptive table. And the significance claim: no statistical test was done. Both are interpretation problems. *(02:18:44)*

- **Q:** You run a generic "what do you think of this analysis?" review instead of a structured one. What do you expect to lose?
    - **A:** It may do an okay job, but it can miss issues. It missed the unsupported "statistically significant" claim, and its output was less organised. The more specifically you name what to check, the better the review. *(02:21:10)*

---

- prompt: prompt-recall-3-apply.md @ a4a33f4
- prompt-hash: c587751add14
- model: claude-opus-5-5 (requested: opus)
- backend: claude
- inputs: transcript-plaud.md, materials.md
- notes-input: notes-class-main--claude-opus-5-5.md @ 14cf7182623d
- generated: 2026-12-02
