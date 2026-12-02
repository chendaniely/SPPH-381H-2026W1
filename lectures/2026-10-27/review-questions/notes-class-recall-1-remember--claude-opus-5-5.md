# Cohort, Missingness and Table 1 with an AI Agent: review questions, tier 1 — Remember

Date: 2026-10-27

Instructor: Daniel Chen

*Tier 1 of 5: Remember. Answer each question before you read its answer; tiers 2 to 5 build on these.*

## 1. Resetting the Codespace and why it broke last week

*00:00:30–00:04:38*

- **Q:** What should you have done with your old Codespace before this class?
    - **A:** You should have deleted it and opened a new one. *(00:00:47)*

- **Q:** Which button should you click when a new Codespace first loads?
    - **A:** **Trust Folder and Continue**. *(00:00:47)*

- **Q:** What mode does VS Code enter if you click cancel or the X instead of trusting the folder?
    - **A:** Restricted mode. *(00:00:47)*

- **Q:** What sign did the instructor name that VS Code is in restricted mode?
    - **A:** Files are not colour-coded properly, even though they are the right file type. *(00:00:47)*

- **Q:** Which menu do you open to trust the workspace if you ended up in restricted mode?
    - **A:** **Manage**, where you allow and trust the workspace. *(00:01:45)*

- **Q:** What broke the course environment last week?
    - **A:** An update to one of the extensions. Each new container installed the newest versions, and those versions broke. *(00:01:45)*

- **Q:** What fix did the instructor have Claude make to the dev container?
    - **A:** He had it hard-pin the extension versions, so each new workspace reloads the same versions instead of downloading new ones. *(00:02:42)*

## 2. Rendering with Quarto in the new environment

*00:04:38–00:07:15*

- **Q:** Which Quarto command should you use to build a document, and which one should you avoid?
    - **A:** Use `quarto render`. Do not use `quarto preview`. *(00:04:38)*

- **Q:** Which PDF option did the instructor say to pick when rendering?
    - **A:** The first option, Typst. LaTeX still works. *(00:04:38)*

- **Q:** What extra features did the instructor say Typst supports?
    - **A:** Things such as emojis. *(00:05:09)*

- **Q:** What did the instructor install so that rendered PDFs display inside VS Code?
    - **A:** A PDF-viewing extension. *(00:05:09)*

- **Q:** How did a rendered PDF open before this fix?
    - **A:** As raw HTML. *(00:05:09)*

- **Q:** What did the instructor name as the main reason the course still uses Codespaces?
    - **A:** The built-in chat window, so students do not have to pay for a subscription to an LLM provider. *(00:06:06)*

## 3. Assignment 6 and Milestone 2 ([Links](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/#links))

*00:07:15–00:09:31*

- **Q:** Which assignment is this week's work?
    - **A:** Assignment 6. *(00:07:15)*

- **Q:** In what form do you submit Assignment 6?
    - **A:** As a URL, the same submission process as before. *(00:07:15)*

- **Q:** What is the TA changing the earlier ungraded assignments to in the gradebook?
    - **A:** One point each, so they no longer all show as zeros. *(00:07:56)*

- **Q:** What did the instructor say Assignment 6 is the start of?
    - **A:** The assignments that are going to be graded. *(00:07:56)*

- **Q:** Which milestone is due next week?
    - **A:** Milestone 2. *(00:07:56)*

- **Q:** Where in the textbook is the assignment schedule?
    - **A:** On the left-hand side of the textbook. *(00:08:55)*

## 4. The setup chunk and the course's approach to code ([Case Study Data Analysis](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/#case-study-data-analysis))

*00:09:31–00:12:54*

- **Q:** Where do you copy the assignment before working on it?
    - **A:** Into the submissions portion, and you work from there. *(00:09:31)*

- **Q:** What does the setup chunk with several candidate paths do?
    - **A:** It lists every way the dataset might be found and keeps the one that actually exists, so the code runs on differently set-up computers. *(00:09:31)*

- **Q:** Which dataset did the class load and walk through this session?
    - **A:** The NHANES dataset. *(00:10:28)*

- **Q:** What did the instructor say this week is all about producing?
    - **A:** A cohort and the first table of demographics. *(00:11:04)*

- **Q:** According to the instructor, what is the main point of the course, if it is not typing code?
    - **A:** Knowing what to say and the words for what you want, then reading the code you get to find where it is not what you asked for. *(00:11:04)*

## 5. First look with `glimpse()` and disguised missing values

*00:12:54–00:19:24*

- **Q:** What does `library(tidyverse)` print when it runs?
    - **A:** Extra text telling you which packages got loaded. *(00:12:54)*

- **Q:** Which function did the instructor type to get a quick look at the NHANES data?
    - **A:** `glimpse()`. *(00:12:54)*

- **Q:** How many rows and columns did `glimpse()` report for the NHANES dataset?
    - **A:** About 105,000 rows and 18 columns. *(00:12:54)*

- **Q:** Besides the size, what does `glimpse()` show for each column?
    - **A:** Its data type and its first few values, including any values read in as missing. *(00:12:54)*

- **Q:** How does R display a truly missing value in the console?
    - **A:** As a red, capitalised `NA`. *(00:13:53)*

- **Q:** What might an `NA` that is not shown as a red capital `NA` be?
    - **A:** A text string "NA". It needs a fix at the reading step, or a cleaning step that converts it to a real missing value. *(00:13:53)*

- **Q:** What sign in a table or figure did the instructor say shows that a missing-value cleaning step was missed?
    - **A:** Two separate NA counts, one for the real `NA` and one for something else that looks like missing. *(00:14:47)*

- **Q:** Which number did the instructor say health surveys often use to code missing values?
    - **A:** 99. A BMI of 99, for example. *(00:15:42)*

- **Q:** Which document tells you that a value such as 99 should be treated as missing?
    - **A:** The codebook from the original data source. *(00:15:42)*

- **Q:** What did the instructor warn about telling an AI to "deal with the missingness"?
    - **A:** It might not catch every form of missingness, because it may not know how missing values appear in your data. *(00:14:47)*

- **Q:** List the columns with missing values that the class planned to work with.
    - **A:** Income group, BMI, education and marital status. *(00:18:21)*

## 6. Writing the cohort prompt ([Define the Analysis Cohort](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda03-worked-example.html#define-the-analysis-cohort))

*00:19:24–00:25:39*

- **Q:** How does the instructor now enter much of his prompt text?
    - **A:** He dictates it, using a computer shortcut that turns on the microphone. *(00:20:20)*

- **Q:** What kind of prompt did the instructor say will never get a good result?
    - **A:** A vague one, such as "I have this dataset. Go and filter it and analyze it." *(00:20:20)*

- **Q:** Besides pointing the agent at the data frame, what did the instructor say a prompt should describe?
    - **A:** What the dataset actually contains. *(00:21:14)*

- **Q:** In the talk the instructor described, which relationship was flipped in a common car dataset, and what did the LLM report?
    - **A:** They made miles per gallon go up as horsepower went up. The LLM still reported the original, non-flipped relationship. *(00:22:07)*

- **Q:** What age condition did the cohort prompt ask the agent to filter on?
    - **A:** Adults with age greater than or equal to 20 and less than or equal to 80, inclusive. *(00:23:02)*

- **Q:** Which variable name did the prompt tell the agent to save the filtered data to?
    - **A:** `analysis_df`. *(00:23:55)*

- **Q:** What might the agent do if you do not give it a variable name for the filtered data?
    - **A:** It might overwrite the original data frame. *(00:23:55)*

- **Q:** What count table did the prompt ask for, and how many rows should it have?
    - **A:** A table saved as `cohort_counts`, with two rows. *(00:24:46)*

- **Q:** What did the instructor say the model does if you do not specify the columns you want?
    - **A:** It starts making up columns. *(00:24:46)*

- **Q:** Besides the cohort counts, what other table did the prompt ask for?
    - **A:** A separate table of missing values. *(00:24:46)*

## 7. Causation, survey weights and why missingness comes first ([What "descriptive, unweighted, non-causal" means](https://ehsanx.github.io/HDSx/weeks/week01-health-data-ethics/../week07-eda-ai-audit/eda01-overview-and-goals.html#what-descriptive-unweighted-non-causal-means))

*00:25:39–00:31:19*

- **Q:** Which phrase did the instructor quote about correlation and causation?
    - **A:** Correlation doesn't equal causation. *(00:25:39)*

- **Q:** According to the instructor, what is needed to show causation, beyond the statistical model?
    - **A:** Setting up, developing and executing the experimental design. *(00:26:37)*

- **Q:** Which word in a model's interpretation did the instructor call a big red flag?
    - **A:** "Cause". If he sees it, he will not believe anything else he is told. *(00:26:37)*

- **Q:** What did the instructor say the class's analysis leaves out?
    - **A:** The survey weights. The analysis is unweighted. *(00:27:33)*

- **Q:** What did the instructor say survey weights are part of?
    - **A:** The survey design. *(00:27:33)*

- **Q:** According to the textbook as the instructor described it, which check comes first, before moving on to the rest?
    - **A:** The missingness check. *(00:28:31)*

- **Q:** What does the instructor try to reach quickly when he starts a project, before going back to check each step?
    - **A:** A model fit or a figure, to make sure the code works. *(00:28:31)*

- **Q:** What did the instructor say is a very big, important part of how statistics work?
    - **A:** Randomness in how the data is collected. *(00:30:24)*

- **Q:** When you spot-check missing values, what should you not be able to find?
    - **A:** A pattern in why the values are missing. If you can, something is wrong, and you might decide not to use that variable. *(00:30:24)*

## 8. Reading the agent's code ([Counting missingness](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda02-cohort-and-missingness.html#counting-missingness))

*00:31:19–00:39:43*

- **Q:** What does the last line of the instructor's prompt tell the model?
    - **A:** To write the R code in a particular style, using the tidyverse. *(00:31:19)*

- **Q:** Which code features did the instructor call a visual cue that the agent was not writing tidyverse code?
    - **A:** Lots of square brackets and dollar signs. *(00:32:17)*

- **Q:** Besides being correct, what two qualities should saved code have?
    - **A:** It should be maintainable and understandable to somebody else. *(00:32:17)*

- **Q:** Which model did the Copilot agent use that day?
    - **A:** Claude Sonnet. *(00:32:17)*

- **Q:** What age filter did the agent's code use?
    - **A:** Age greater than or equal to 20 and less than or equal to 80, matching the prompt. *(00:33:11)*

- **Q:** What did the instructor warn happens if you filter on age greater than 20 instead of greater than or equal to 20?
    - **A:** You literally miss every 20-year-old, and the same applies at the upper bound. *(00:34:04)*

- **Q:** In the agent's missingness code, what did the summary do for each column?
    - **A:** It tested whether each value was missing, which gives `TRUE` or `FALSE`, and added up the results. *(00:35:56)*

- **Q:** What numbers do `TRUE` and `FALSE` count as when summed?
    - **A:** `TRUE` counts as 1 and `FALSE` as 0. *(00:35:56)*

- **Q:** What was the first thing the agent's missingness code did before counting?
    - **A:** It selected the columns it wanted to look at. *(00:35:01)*

- **Q:** Which tool did the instructor paste the same prompt into for comparison?
    - **A:** The Claude desktop app. *(00:36:54)*

- **Q:** Which column name did the Claude desktop app guess correctly without seeing the data?
    - **A:** `Age`, with a capital A. *(00:37:51)*

- **Q:** What phrase did the instructor use for the desktop app guessing correctly on a common dataset?
    - **A:** It may be "hallucinating the right answer". *(00:37:51)*

- **Q:** What did the instructor say the desktop app might do with a dataset specific to a company?
    - **A:** Start making up column names. *(00:38:46)*

## 9. Verifying the agent's claims, and your own

*00:39:43–00:43:30*

- **Q:** What did the agent claim about rows with missing age?
    - **A:** That they are dropped by the filter, since `filter()` discards NA conditions. *(00:34:04)*

- **Q:** After the age filter, did `analysis_df` still contain missing values in other columns?
    - **A:** Yes. The filter only removed rows where age could not be evaluated. Other columns still have missing values. *(00:39:43)*

- **Q:** How did the instructor spot-check the age filter by hand?
    - **A:** He looked at the age values directly to confirm there were no missing values. *(00:40:41)*

- **Q:** Besides not trusting the AI's code, what else did the instructor say he does not trust?
    - **A:** His own thinking. *(00:40:41)*

- **Q:** What follow-up question did the instructor suggest asking when an agent's statement is ambiguous?
    - **A:** Does it mean there are no missing values in age, or no missing values in the whole data frame? *(00:41:37)*

- **Q:** What two things did the instructor say he checks after filtering on age?
    - **A:** That he shouldn't see a 19 in the data and shouldn't see an NA. *(00:42:32)*

- **Q:** What follow-up question does the instructor ask students after they give an answer?
    - **A:** How would you convince me, or yourself, that what you did worked? *(00:42:32)*

## 10. Cohort counts and flow diagrams ([Documenting the cohort in code](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda02-cohort-and-missingness.html#documenting-the-cohort-in-code))

*00:43:30–00:47:21*

- **Q:** What was the first row of the cohort count table named?
    - **A:** Prepared CSV rows. *(00:43:30)*

- **Q:** How many rows remained after the age 20–80 filter?
    - **A:** About 57,000, almost half of the original. *(00:43:30)*

- **Q:** In which kind of diagram do health studies report the count at each step?
    - **A:** Flow diagrams. *(00:44:26)*

- **Q:** List what you must report for each step of a cohort flow.
    - **A:** How many people were in the group, how many left after the filter, why they left, and how many are left. *(00:44:26)*

- **Q:** What are the criteria called that decide who may be in a clinical trial?
    - **A:** Inclusion and exclusion criteria. *(00:45:24)*

- **Q:** If each row does not represent one person, what can you count instead?
    - **A:** The number of unique IDs. *(00:47:21)*

## 11. Planning documents are context for the AI

*00:49:40–00:52:04*

- **Q:** What does reading your planning documents give the model?
    - **A:** Background on what is happening, why you are doing things a certain way, and your research question. *(00:50:10)*

- **Q:** What can you tell the model when your project changes direction?
    - **A:** That you are going in a new direction, and ask it to update your planning documents, then review the changes. *(00:51:07)*

- **Q:** What other option for an outdated document has the instructor used, though the course does not suggest it?
    - **A:** Deleting the outdated document so the model doesn't read it. *(00:51:07)*

- **Q:** What is the technical term for the documents and information the model reads to understand your work?
    - **A:** Context. *(00:51:07)*

## 12. Reading the missingness table and checking denominators ([Missingness Check](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda03-worked-example.html#missingness-check))

*00:52:04–01:00:14*

- **Q:** Roughly what percentage of BMI and of income group was missing in the class's missingness table?
    - **A:** Almost 2% for BMI and almost 10% for income group. *(00:52:04)*

- **Q:** What does a zero in the missingness table mean?
    - **A:** There are no missing values in that column, as for age. *(00:52:04)*

- **Q:** What does the per-column missingness table not tell you?
    - **A:** How many rows are missing in more than one column, such as both BMI and income group. You cannot get that by adding the columns. *(00:53:02)*

- **Q:** Which data frame's row count was the denominator of the percent missing?
    - **A:** The analysis data frame, `analysis_df`. *(00:54:13)*

- **Q:** What happens to the percentages if the full NHANES data is used as the denominator instead?
    - **A:** They come out about half as large, because the age filter removed about half the data. *(00:55:07)*

- **Q:** According to the instructor, what are the two most important numbers in a proportion?
    - **A:** The numerator and the denominator. *(00:55:07)*

- **Q:** Which kind of model did the instructor say might make the denominator mistake more often than Sonnet?
    - **A:** An LLM running on your local machine. *(00:56:03)*

- **Q:** What common mistake did the instructor demonstrate when changing the order of values by hand?
    - **A:** The numbers get flipped but the labels don't. The code doesn't error, but the output is wrong. *(00:58:54)*

## 13. What a Table 1 is, and prompting for one ([Table 1-Style Summary](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda03-worked-example.html#table-1-style-summary))

*01:00:14–01:07:55*

- **Q:** What is someone asking for when they ask for "Table One"?
    - **A:** Who is in your study: all the demographic breakdowns for the group you care about. *(01:00:14)*

- **Q:** Which data frame should the Table 1 prompt name, so the agent doesn't use the full NHANES data?
    - **A:** `analysis_df`, the adults aged 20 to 80. *(01:01:58)*

- **Q:** What might reveal that the agent used the full NHANES data by mistake?
    - **A:** Minimum, maximum or average age values that look a bit off. *(01:02:29)*

- **Q:** What can you ask for if you forget the term "Table 1"?
    - **A:** A demographic summary. *(01:04:22)*

- **Q:** What did the instructor say you should always tell the model?
    - **A:** What your final goal is, plus as much detail as possible on how to reach it. *(01:04:22)*

- **Q:** Which property of the analysis did the prompt state, even though experienced analysts would assume it?
    - **A:** That it is unweighted. *(01:04:22)*

- **Q:** Which argument did the prompt ask for, so that summary statistics drop missing values?
    - **A:** `na.rm = TRUE`. *(01:06:16)*

- **Q:** Which grouping variable is mandatory in this week's assignment?
    - **A:** Income group. You then pick one other variable to group by. *(01:06:16)*

- **Q:** Which function did the instructor expect to see in the code when asking for a breakdown by a variable?
    - **A:** `group_by()` followed by summarize, or at least group by somewhere. *(01:06:16)*

## 14. Where the agent edits, the `mean_sd()` helper, and `.by` versus `group_by()` ([Table 1-Style Summary](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda03-worked-example.html#table-1-style-summary))

*01:07:55–01:16:46*

- **Q:** What did the instructor say to watch for when an agent edits a document?
    - **A:** Where it inserts code, because one request can make changes in several places. *(01:07:55)*

- **Q:** If the agent drops every row with a missing value at the top of the document, what will the missingness table show?
    - **A:** Every count will be zero. *(01:08:49)*

- **Q:** What check did the instructor suggest for a pregnancy column?
    - **A:** Do I have pregnant men in my data set? *(01:09:46)*

- **Q:** What was the name of the helper function the prompt asked for?
    - **A:** `mean_sd`. *(01:10:45)*

- **Q:** How did the agent's first version of the Table 1 code group by income group?
    - **A:** It passed a `by` parameter (`.by`) instead of using `group_by()`. *(01:11:40)*

- **Q:** What follow-up prompt did the instructor give to change the grouping style?
    - **A:** "Can you use group by for income?" *(01:11:40)*

- **Q:** After that prompt, what did the Table 1 code use instead of the `.by` argument?
    - **A:** `group_by()` followed by `summarize`. *(01:12:38)*

- **Q:** What does `.1f` mean in the `mean_sd()` format string?
    - **A:** Format the number with one decimal place. *(01:14:03)*

- **Q:** In the `mean_sd()` output, which statistic is in parentheses?
    - **A:** The standard deviation. The mean comes first. *(01:14:03)*

- **Q:** What type of value does `mean_sd()` return?
    - **A:** A character string, not a number. *(01:14:55)*

## 15. Write down what you expect, and use `na.rm` deliberately

*01:16:46–01:21:01*

- **Q:** In what order did the income groups first appear in the Table 1?
    - **A:** Alphabetical order, which doesn't make sense for income groups. *(01:16:46)*

- **Q:** What are you expected to write in your homework next to each result?
    - **A:** A short comment saying what you expect the result to be. *(01:17:24)*

- **Q:** How many rows did the instructor expect in the income group Table 1?
    - **A:** About three, for low, medium and high income. *(01:18:24)*

- **Q:** Why should none of the Table 1 values come back as missing?
    - **A:** Because `na.rm = TRUE` is set explicitly. *(01:18:24)*

- **Q:** When does the instructor deliberately leave out `na.rm = TRUE`?
    - **A:** When he doesn't expect any missing values, so that an `NA` appearing signals that something earlier changed. *(01:19:13)*

## 16. Reading Table 1: N, mean and SD ([When to prefer mean(SD) vs median(IQR)](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda04-descriptive-statistics-claims.html#when-to-prefer-meansd-vs-medianiqr))

*01:21:01–01:26:41*

- **Q:** Which income group had the highest mean BMI in the Table 1, and what was it?
    - **A:** The low-income group, at 29.4. *(01:21:01)*

- **Q:** What was the age standard deviation of the low-income group?
    - **A:** 18.1, higher than the high-income group's. *(01:21:44)*

- **Q:** What was the mean age of the low-income group?
    - **A:** 47.4. *(01:21:44)*

- **Q:** What does a standard deviation describe?
    - **A:** The spread of values around the centre, or average. *(01:21:44)*

- **Q:** In the instructor's classroom-age analogy, how did his master's students compare with this class?
    - **A:** Their average age is higher and the spread is bigger. *(01:22:42)*

- **Q:** What does N report in a health paper's demographic table?
    - **A:** How many people in total are in that group or row. *(01:23:39)*

- **Q:** About how many non-missing values did the high-income group have?
    - **A:** About 16,500. *(01:23:39)*

- **Q:** Which two statistics should you almost always report for a continuous variable such as BMI or age?
    - **A:** The mean and the standard deviation. *(01:24:38)*

- **Q:** Which statistic might you report instead of the mean when there are massive outliers, as with Vancouver house prices?
    - **A:** The median. *(01:25:08)*

- **Q:** Which kind of `ggplot` plot did the instructor mention for finding outliers?
    - **A:** A box plot. *(01:25:08)*

## 17. Reordering income groups with a factor

*01:26:47–01:31:09*

- **Q:** What did the instructor prompt to fix the order of the income groups?
    - **A:** Can you sort the income group by the actual values? *(01:27:21)*

- **Q:** What R code did the agent ask permission to run?
    - **A:** It loaded the tidyverse, saved the dataset to a variable called `d`, and printed the count of `d` by income group. *(01:27:21)*

- **Q:** What income group values did the agent's printed counts show?
    - **A:** High, low and middle, plus missing. *(01:28:19)*

- **Q:** What does R call categorical values in a variable?
    - **A:** Factors. *(01:29:16)*

- **Q:** Which function did the agent use to reorder the income groups, and what does it do?
    - **A:** `mutate()`, which modifies an existing column. *(01:29:16)*

- **Q:** What order did the agent set for the income group levels?
    - **A:** Low, middle, high. *(01:30:12)*

## 18. What each statistic claims ([The five common statistics](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda04-descriptive-statistics-claims.html#the-five-common-statistics))

*01:31:09–01:36:35*

- **Q:** What is the only thing the N for the low-income group can tell you?
    - **A:** How many people in this dataset have the value low income. It can't tell you whether they represent the low-income population. *(01:31:09)*

- **Q:** In which country is NHANES conducted?
    - **A:** The United States, so even representative results wouldn't describe Canada. *(01:31:59)*

- **Q:** What can the mean and standard deviation not tell you about a distribution?
    - **A:** Its skew. *(01:32:53)*

- **Q:** What skew did the instructor expect in the ages of students in this class?
    - **A:** A very slight left skew, assuming most students are juniors or seniors. *(01:32:53)*

- **Q:** What is the easiest way to tell whether your data is skewed?
    - **A:** Plot the distribution of the variable, following last week's instructions, and look. *(01:33:46)*

- **Q:** If the mean and median are roughly the same, what does that suggest?
    - **A:** That you don't really have outliers. A difference between them suggests you do. *(01:35:11)*

- **Q:** What does IQR stand for, and what does it describe?
    - **A:** Interquartile range: where the middle 50% of the data lies. *(01:36:04)*

## 19. Asking the AI to interpret results, and overclaiming risks ([Interpretation](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda05-ai-audit-categories.html#interpretation))

*01:36:35–01:46:44*

- **Q:** Which prompt did the instructor call probably a terrible way to ask an LLM to interpret results?
    - **A:** "Tell me what you see." *(01:26:47)*

- **Q:** What should you paste into the prompt when asking a model to interpret results?
    - **A:** The actual results, such as the table you are looking at. Messy formatting is fine. *(01:37:33)*

- **Q:** What did the instructor warn the model may do if you ask without pasting the results?
    - **A:** Write and run its own code, which you have not reviewed, and base its conclusions on that. *(01:36:35)*

- **Q:** Quote the two-part question the instructor asked about the summary table.
    - **A:** "What can this table honestly claim? List three overclaiming risks it invites." *(01:37:33)*

- **Q:** What placeholder appeared in the answer when the model had no access to the numbers?
    - **A:** "X percentage". It gave only general statements. *(01:38:28)*

- **Q:** What rough eyeball check did the instructor give for a difference between groups?
    - **A:** Add and subtract the SD from each mean. If the ranges overlap, the difference probably isn't enough to claim. *(01:44:05)*

- **Q:** What detail about the dataset did the instructor say we don't know, which could discredit claims?
    - **A:** The year the data was collected. It may be 10 to 15 years old. *(01:45:50)*

- **Q:** Which US change did the instructor give as an example of how things have changed since the data was collected?
    - **A:** The nutritional pyramid, which has been redefined in the last couple of years. *(01:45:50)*

## 20. Silent errors: labels, `na.rm`, and the wrong data frame ([Three common beginner mistakes](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda04-descriptive-statistics-claims.html#three-common-beginner-mistakes))

*01:46:44–01:52:29*

- **Q:** What can go wrong when you copy-paste a row or swap age and BMI in a table?
    - **A:** The column names may no longer label correctly what is being calculated. *(01:46:44)*

- **Q:** If you report that there are 19,000 people in a table, what will the next question be?
    - **A:** How many people did you start with? *(01:47:37)*

- **Q:** Which data frame should `mean_sd()` be working on in the Table 1 code?
    - **A:** `analysis_df`, not the full dataset. *(01:48:34)*

- **Q:** When the instructor ran the Table 1 on the full dataset instead of `analysis_df`, what happened to low-income mean BMI?
    - **A:** It went from about 29 to about 25. The code ran without any error. *(01:49:26)*

- **Q:** What did the instructor compare asking the model to check its own code to?
    - **A:** Having the examiner check its own exam. *(01:50:24)*

- **Q:** What did the instructor say is the question about code these days, since it usually runs?
    - **A:** Whether it is doing the right thing. *(01:51:21)*

## 21. Reproducibility and writing interpretations ([Reproducibility](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda05-ai-audit-categories.html#reproducibility))

*01:52:29–01:59:36*

- **Q:** Besides whether the code is correct, what second property should you check?
    - **A:** Whether it is reproducible. *(01:52:29)*

- **Q:** List the three Git steps that make your code available for marking.
    - **A:** Adding to the staging area, committing, and pushing. *(01:54:17)*

- **Q:** How does the instructor turn off R before rerunning everything?
    - **A:** By trash-canning all of the sessions. *(01:54:17)*

- **Q:** Which commands, on the last cell, run all the code from top to bottom?
    - **A:** Run Above, then Run Cell. *(01:54:17)*

- **Q:** What does rendering a document start from?
    - **A:** A clean slate, running all the code cells from top to bottom. *(01:55:14)*

- **Q:** After rendering, what should you spot-check?
    - **A:** That the rendered numbers are correct and match what you ran by hand. A mismatch means something is out of sync. *(01:55:14)*

- **Q:** Which claim about income groups did the instructor say you can make, and which can you not?
    - **A:** You can say most of your data comes from the middle-income group. You cannot say most of America is middle income. *(01:58:06)*

## 22. Stewardship: agents can leak your data ([Stewardship](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda05-ai-audit-categories.html#stewardship))

*01:59:36–02:03:35*

- **Q:** What did the agent's code do with the dataset during class?
    - **A:** It ran code that read the raw dataset. *(02:00:19)*

- **Q:** What is pretty much the only safeguard against your data leaking to a model?
    - **A:** The prompt asking permission to run the code. *(02:00:19)*

- **Q:** Which providers' models do hospitals often not allow staff to work with directly?
    - **A:** OpenAI and Anthropic models. *(02:00:19)*

- **Q:** What arrangements do companies working with internal data typically use instead?
    - **A:** A closed or locally hosted version of the model, or an agreement that the provider won't use the data for training. *(02:01:06)*

- **Q:** According to the instructor, why do security teams set up these arrangements?
    - **A:** They assume staff will just allow everything. *(02:02:01)*

- **Q:** Which piece of personal information did the instructor say might be in your own grades data?
    - **A:** Your student ID number. *(02:02:31)*

## 23. Prettier tables: `kable()`, Great Tables and `tableone`

*02:04:34–02:08:47*

- **Q:** Which software, used by Quarto to turn documents into other formats, provides `kable()`?
    - **A:** knitr. *(02:06:20)*

- **Q:** What does `kable()` do with a data frame?
    - **A:** It formats it as a nicer-looking table instead of raw R output. *(02:05:27)*

- **Q:** Which package did the instructor name for making tables very pretty?
    - **A:** Great Tables. *(02:06:20)*

- **Q:** What does the Table One R package do?
    - **A:** It formats demographic tables in the standard style that health research papers publish. *(01:00:58)*

- **Q:** Which variables appeared in the Table One package's example table?
    - **A:** Sex, age, ulcer status and ulcer thickness. *(02:07:47)*

## 24. Starting a fresh chat: turns, context and cost

*02:08:47–02:12:43*

- **Q:** What can happen to the model in a very long chat conversation?
    - **A:** It drifts. *(02:08:47)*

- **Q:** List two ways to start a new chat.
    - **A:** Run `/clear`, or click the plus button. *(02:08:47)*

- **Q:** What is the technical term for one back-and-forth with a model?
    - **A:** A turn. *(02:09:39)*

- **Q:** What does a model do on every turn of the conversation?
    - **A:** It rereads the conversation from top to bottom. It doesn't actually remember anything. *(02:09:39)*

- **Q:** If you pay per token, what are you paying for on every turn of a long conversation?
    - **A:** The model rereading the whole conversation again. *(02:10:35)*

- **Q:** Where should you typically do a final review of your work with the model?
    - **A:** In a new chat, so it isn't rereading all the side conversations. *(02:12:00)*

## 25. Using AI as a reviewer with the four audit categories ([The four categories](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda05-ai-audit-categories.html#the-four-categories))

*02:12:43–02:23:45*

- **Q:** What is a context window?
    - **A:** How much information the model can store in its current working memory. *(02:12:43)*

- **Q:** List the four categories the review prompt asked the model to check separately.
    - **A:** Correctness, interpretation, stewardship and reproducibility. *(02:13:40)*

- **Q:** What mismatch did the review find between a table label and the code?
    - **A:** The table labelled the values in parentheses as SD, but the code calculated `var`, the variance. *(02:15:31)*

- **Q:** Which function call at the start of the flawed document dropped all missing values?
    - **A:** `na.omit`. Any later missing-value counts would all be zero. *(02:16:27)*

- **Q:** What discrepancy about data loading did the review flag?
    - **A:** The code read a local CSV, but a comment said it would download a fresh copy of the dataset. *(02:17:49)*

- **Q:** Quote the causal claim about BMI and income in the flawed document.
    - **A:** "The differences between BMI and income groups are statistically significant, which shows that income determines BMI." *(02:18:44)*

- **Q:** What did the flawed document claim about its results that the model said was not true?
    - **A:** That the results are complete and publication ready. *(02:18:44)*

- **Q:** What did the generic "what do you think of this analysis?" review miss?
    - **A:** The unsupported "statistically significant" claim. *(02:21:10)*

- **Q:** How does the instructor ask his email-summarising model to structure its output?
    - **A:** Broken up by the inbox each email is in. *(02:22:07)*

## 26. In-class activity: review the planted-error starter ([In-Class Studio: Planted-Error Audit](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda06-studio-planted-errors.html))

*02:23:45–02:25:11*

- **Q:** What should you do with your Codespace if you haven't replaced it in the last week?
    - **A:** Delete it and start a new one, because many changes were made. *(02:23:45)*

- **Q:** Which file, already in your repository, were students asked to open at the end of class?
    - **A:** The planted-error starter `.qmd` file. *(02:24:36)*

- **Q:** How should you run all the code in the planted-error starter?
    - **A:** Click Run Above, then run the cell. *(02:24:36)*

- **Q:** What role does the LLM play in this end-of-class test?
    - **A:** A review buddy. *(02:25:11)*

- **Q:** How long did students have for the activity?
    - **A:** About fifteen minutes. They could also leave. *(02:25:11)*

---

- prompt: prompt-recall-1-remember.md @ a4a33f4
- prompt-hash: 01819167624a
- model: claude-opus-5-5 (requested: opus)
- backend: claude
- inputs: transcript-plaud.md, materials.md
- notes-input: notes-class-main--claude-opus-5-5.md @ 14cf7182623d
- generated: 2026-12-02
