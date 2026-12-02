# Week 7: Building a Cohort, Missingness Table and Table 1 with an AI Agent, then Auditing It

Date: 2026-10-27

Instructor: Daniel Chen

## Summary

This session worked through the first stage of a descriptive health analysis on the NHANES Health Equity classroom dataset, the material for Assignment 6 and Milestone 2. The goal was a cohort table, a missingness table and a "Table 1" demographic summary. The instructor did not write the code by hand. He wrote detailed prompts for the GitHub Copilot agent, then read the code it returned line by line. He checked filter boundaries (`>=` versus `>`), the denominators of percentages, the use of `na.rm = TRUE`, which data frame each calculation used, and whether table labels matched the statistic actually computed. The message he repeated all session was that the code is now nearly free, so the student's job is the thinking: knowing what to ask for, what result to expect, and how to prove the result is right.

He also spent a long time on what a descriptive table can and cannot claim. The analysis is unweighted, so it ignores the NHANES survey design and cannot describe the US population, let alone Canada's. It is descriptive, so the word "cause" is a red flag. Missingness has to be counted and reported before rows are dropped, and its pattern matters. He covered how to read N, mean, SD, median and IQR, and why a small gap between group means is not evidence of a difference.

The last part of the session moved from writing code to reviewing it. He showed that the agent can quietly read raw data, which is a data-leakage risk with real health data. He explained why long chats drift and why a fresh chat is better for review. He then had Claude audit a deliberately flawed document against the four audit categories: correctness, reproducibility, interpretation and stewardship. A specific, structured review prompt found far more problems than a generic "what do you think?". Students ended the session running the same review on the planted-error starter in their own Codespace.

## Key takeaways

- Code that runs without red error text can still be wrong, so check every filter boundary, denominator, data frame and label yourself.
- Count and report missingness, including disguised codes like `99` or the string `"NA"`, before you drop any rows, and never drop all missing values at the top of the document.
- This week's Table 1 is descriptive, unweighted and non-causal: it describes the classroom dataset, not US (or Canadian) adults, and nothing in it shows that income causes BMI.
- Write prompts the way an instructor writes homework instructions: name the data frame, the exact condition, the output variable names and the final goal.
- Before running code, write down what you expect to see (how many rows, whether any `NA` should appear) so that a surprise tells you something is wrong.
- Start a fresh chat for a review, and give it specific criteria, because long conversations drift and generic prompts produce generic reviews.
- Agents may read and print your raw data to the chat, so never let row-level sensitive data reach an external model.

## Knowledge Points

### 1. Resetting the Codespace and why it broke last week

*00:00:30–00:04:38*

- **Group check**: students in groups two or five were asked to tell the instructor, because groups were being rearranged.
- **Fresh Codespace**: students should have deleted their old GitHub Codespace and started a new one. When it loads, click **Trust Folder and Continue**.
  - If you click cancel or the X instead, VS Code opens in **restricted mode**. A sign of this is that files are not colour-coded even though they have the right file type. To fix it, go to **Manage** and trust the workspace. The textbook now has screenshots of this.
- **What broke last week**: an extension update broke the environment. Each new Codespace installed the newest versions of everything, and those versions did not work together. Students still on an older Codespace may not have seen the problem.
- **The fix**: the instructor had Claude **pin** the extension versions in the dev container configuration, so that every new workspace installs the same known-good versions instead of the latest ones.
  - He did not know the dev container spec himself. He described the problem and the outcome he wanted, and let the model handle the syntax. That skill, knowing what to ask for, is what the course is training.

### 2. Rendering with Quarto in the new environment

*00:04:38–00:07:15*

- **Use `quarto render`, not `quarto preview`**. You still get a prompt asking whether you want HTML or PDF.
- **PDF engine**: choose **Typst** (the first option). LaTeX still works, but Typst supports extras such as emojis.
- **Viewing output**: rendered PDFs now open as normal PDFs instead of raw HTML. A PDF-viewer extension was added so PDFs also display inside VS Code. Rendered figures should now appear too.
- **Why the course uses Codespaces**: the environment now behaves much as a local install would. The main reason for staying in Codespaces is the built-in chat window, so students do not have to pay for a subscription to an LLM provider.

### 3. Assignment 6 and Milestone 2 ([Links](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/#links))

*00:07:15–00:09:31*

- **This week's work** is [Assignment 6 — EDA and AI Audit](https://ehsanx.github.io/HDSx/assignments/assignment06-eda-ai-audit/README.html). It is listed in the Week 7 links on Canvas. You submit it the same way as before, as a URL.
- **Earlier assignments**: they were ungraded, but they showed as zeros in the gradebook, so the instructor could not tell who had submitted. The TA is changing them to one point each, and grades should appear soon.
- **Graded from now on**: Assignment 6 is the start of the graded assignments.
- **Milestone 2** ([M2 — Preliminary Analysis](https://ehsanx.github.io/HDSx/milestones/m2-preliminary-analysis/README.html)) is due next week. Milestone 1 was mostly preparation. In M2, groups start filtering their own proposed data and making tables, which is the work demonstrated today.
- **Where to find things**: the left-hand side of the textbook has an assignment schedule and the individual assignment pages.

### 4. The setup chunk and the course's approach to code ([Case Study Data Analysis](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/#case-study-data-analysis))

*00:09:31–00:12:54*

- **Work from a copy**: copy the assignment into your submission folder and work there.
- **The setup chunk** lists several candidate paths to the data file, then keeps the one that exists (`candidate_paths[file.exists(candidate_paths)][1]`). This trick lets the same code run on machines set up in different ways.
  - In your own Codespace you can ask the LLM to remove the extra paths. What matters is the line that loads the NHANES dataset.
- **This week's goal**: walk through NHANES to define a **cohort** (the group of records included in the analysis after stated restrictions) and build a first demographics table.
- **The course's emphasis**: the skill is not typing code. It is knowing what to ask for, reading the code you get back, and spotting where it does not match what you asked or could be improved.
  - You can fix the code by hand, or tell the agent to fix it. As you gain experience you may find yourself editing by hand more often.

### 5. First look with `glimpse()` and disguised missing values

*00:12:54–00:19:24*

- **`library(tidyverse)`** prints a message listing which packages were loaded.
- **`glimpse(nhanes)`** gives a quick overview: about 105,000 rows and 18 columns, each column's data type, and its first few values.
- **What a real missing value looks like**: R marks a truly missing value as `NA`, shown in red in the console.
  - If you see `NA` that is not a red, capitalised `NA`, it is probably the text string `"NA"`. You then need to fix how the file is read, or add a cleaning step that converts `"NA"` strings and empty strings into real `NA` values.
  - Mis-tagged missing values cause wrong counts. A table or figure can end up with two "NA" categories, one real and one fake. When you see that, a cleaning step was missed.
- **Special codes such as `99`**: in many health surveys, missing is recorded as a number. A BMI of 99 makes no sense. Go back to the **codebook** (the document that defines each variable and its codes), which may say "99 = missing". Otherwise you may wrongly conclude your data has no missing values.
- **Columns with missingness used today**: income group (`IncomeGroup`), `BMI`, education and marital status. `glimpse()` happened to show some of the gaps, but it is not a reliable way to check for missing values.

> [!WARNING]
>
> Telling an AI to "deal with missingness" does not mean it will catch every form of missingness in your data. It cannot know that your dataset codes missing as `99` or as the string `"NA"`. Read the codebook yourself.

### 6. Writing the cohort prompt ([Define the Analysis Cohort](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda03-worked-example.html#define-the-analysis-cohort))

*00:19:24–00:25:39*

- **New practice file**: the instructor started a fresh Quarto document with a simplified setup and pasted in a prompt based on the textbook.
- **Prompts are now mostly words**: he dictates prompts with a microphone shortcut. Vague prompts such as "filter and analyse this" give poor results, so say *how* to filter and *what* to analyse.
- **Describe the dataset** in the prompt, even if the agent might work it out from file names. A description can also let it suggest commonly used variables or cohorts for a well-known public dataset.
  - **The "flipped data" example**: in a talk the instructor attended, someone took a well-known car dataset and reversed the relationship so that miles per gallon *rose* with horsepower. The LLM still reported the original, real-world relationship. A model may answer from its training rather than from your data.
- **Be exact about the filter**: adults where `Age >= 20` and `Age <= 80`, inclusive.
- **Name the outputs**: save the result as `analysis_df`. If you don't, the agent may overwrite `nhanes` or invent a name, which hurts reproducibility. Also ask for a `cohort_counts` table with exactly two rows and named columns, and a separate missingness table. If you don't specify the columns, the model makes them up.

### 7. Causation, survey weights and why missingness comes first ([What "descriptive, unweighted, non-causal" means](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda01-overview-and-goals.html#what-descriptive-unweighted-non-causal-means))

*00:25:39–00:31:19*

- **Correlation is not causation.** A significant regression coefficient does not show causation either. Showing that one thing causes another depends mostly on experimental design, not on the statistical model.
- **"Cause" is a red flag**: if an interpretation, from a model or a person, uses the word "cause", the instructor stops trusting the rest of it.
- **Today's analysis is unweighted**: **survey weights** are part of the NHANES survey design and are what make estimates represent the population. Leaving them out moves the results further from what the survey was designed to measure.
- **Order of work**: the textbook says to check missingness first. The instructor admits he often gets to a model or figure quickly just to make sure the code runs, then goes back and checks each step. Either way, the missingness check must be done.
- **Why missingness matters**: statistics rely on randomness in how the data was collected. When you inspect missing rows, you should not be able to find a pattern in *who* is missing. If you can, the missingness is not random. You may decide not to use that variable, or you must state that caveat with any finding.

> [!WARNING]
>
> Today's results are unweighted. Analysing survey data without its survey weights gives wrong answers about the population. Nothing from this analysis can be stated as true of the population, and nothing in it shows that one thing causes another.

### 8. Reading the agent's code ([Counting missingness](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda02-cohort-and-missingness.html#counting-missingness))

*00:31:19–00:39:43*

- **Ask for tidyverse style**: the instructor sometimes adds a line telling the model to write tidyverse code. Without it, the code may work but use square brackets and `$`, a style the class has not learned. Code should be maintainable and readable by others, not only correct.
- **The agent used Claude Sonnet** that day and read the open file. You can add a file to the agent's context so it is always read.
- **Check the filter boundary**: the code used `filter(Age >= 20, Age <= 80)`, which matches the prompt. If you dictate "age greater than 20", you get `> 20` and silently lose every 20-year-old. The same applies to the upper bound.
- **How the missingness code counts**: it goes across each column and tests whether each value is missing, which gives `TRUE`/`FALSE`. Summing logicals counts the `TRUE`s, because `TRUE` counts as 1 and `FALSE` as 0. That is a common trick for counting.
- **Watch for an unrequested `select()`**: the missingness code kept only a few columns. Ask whether those are the columns you want.
- **Comparison with a chat window**: the same prompt in the Claude desktop app produced plausible code, even guessing `Age` with a capital A. It has no access to your files, so it is guessing from NHANES being a common dataset, possibly "hallucinating the right answer". On a private company dataset it would invent column names. You would also have to copy and paste the code back yourself. An agent inside the editor avoids both problems.

> [!WARNING]
>
> `Age > 20` and `Age >= 20` are different filters. The wrong one leaves out every 20-year-old and gives no error. When filtering numeric columns, check that the code captures exactly the values you meant.

### 9. Verifying the agent's claims, and your own

*00:39:43–00:43:30*

- **The agent's claim**: "rows with missing age are dropped by this filter, since `filter()` discards NA conditions." That is true for `Age` only. Other columns in `analysis_df` still contain missing values.
- **A quick check**: the instructor looked at the `Age` values by hand to confirm there were no `NA`s and none outside 20–80. You can also ask the agent to write code that checks this.
- **Ask follow-up questions** when a statement is ambiguous. For example: does "no missing values" mean in `Age`, or in the whole data frame?
- **Be skeptical of yourself too**: his old analysis code is full of checks, for example after filtering on age, "I shouldn't see a 19 here, and I shouldn't see an NA". Now you can write those checks into the prompt and have the agent generate them.
- **Ask yourself** "how would I convince myself, or someone else, that this worked?"

### 10. Cohort counts and flow diagrams ([Documenting the cohort in code](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda02-cohort-and-missingness.html#documenting-the-cohort-in-code))

*00:43:30–00:47:21*

- **The result**: the "Prepared CSV rows" step was about 105,000 rows. After the age 20–80 restriction, about 57,000 remained, so nearly half were removed.
- **Document every step**: health analyses report how many people were present at each step, how many left, why, and how many remain. This is what a **flow diagram** shows. The `cohort_counts` table is a flow diagram in text form.
- **Inclusion and exclusion criteria**: in clinical trials, a study manual defines who may be included. You report counts at each criterion, because readers need to know, for example, how many people had a comorbidity.
  - A large drop at one step, say 60% excluded, is worth investigating. If the criteria exclude almost everyone, that should trigger a review.
- **Counting people**: this assumes one row per person. Otherwise, count unique IDs.
- **State the rationale** for each restriction, for example that the age range matches a study you are building on.

### 11. Planning documents are context for the AI

*00:49:40–00:52:04*

- **Even with an agent**, half an hour went on a handful of lines. Expect the same in milestone work.
- **Why the course asks for planning documents**: when the agent reads them, it gets background on your research question and your reasons. This is **context**, the information the model has when it answers.
- **Keep them current**: if your direction changes, tell the model "that was a dead end, I'm going this way now, please update my planning document", then review its changes. Otherwise it will keep reading outdated plans.
- **Deleting outdated files** is another option the instructor has used. The course does not recommend it.
- **Good context** helps the model suggest other directions or variables worth exploring.

### 12. Reading the missingness table and checking denominators

*00:52:04–01:00:14*

- **The results**: about 2% of `BMI` was missing and about 10% of `IncomeGroup`. Whether those are problems is a separate question. A zero means no missing values in that column, which confirmed that `Age` was complete.
- **Per column, not joint**: the table counts missing values in each column separately. It does not tell you how many rows are missing *both* BMI and income, and you cannot get that by adding the columns.
- **Check the denominator**: the percent missing is `100 * missing_n / nrow(analysis_df)`. If the code had used `nrow(nhanes)`, every percentage would be roughly half as large, because the age filter removed half the rows. A one-word difference like that is easy to miss in a large block of generated code.
  - A percentage is numerator ÷ denominator × 100. Know which two numbers should go there and check that they do.
- **Different models make different mistakes**: Sonnet rarely makes this one. A weaker model, such as one running on your own computer, might.
- **Flipped labels**: when you hand-edit code, for example swapping the order of values, it is easy to flip the numbers but not the labels. The code runs and the table looks fine, but it is wrong, and you may make a backwards claim later.

> [!WARNING]
>
> Check the numerator and denominator of every percentage, and check that each count uses `analysis_df` and not `nhanes`. These mistakes produce no error, only a wrong number.

### 13. What a Table 1 is, and prompting for one ([Table 1-Style Summary](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda03-worked-example.html#table-1-style-summary))

*01:00:14–01:07:55*

- **"Table 1"** is health-research jargon for the demographic summary of who is in your study, broken down by the groups you care about.
- **The `tableone` R package** formats these tables in the standard publication style. A later step could be to give the model the package's documentation URL and ask it to make the table prettier. The instructor suggests exploring such packages for the final report.
- **What to put in the prompt**:
  - Name the starting data frame (`analysis_df`, adults 20–80). Otherwise it may use the full `nhanes`, which you might only notice from odd minimum, maximum or mean ages.
  - Use the term "Table 1-style summary". If you forget the term, say "demographic summary". Always state your final goal and how to reach it, as if you were writing homework instructions for a student.
  - Say it is **unweighted**. Experienced analysts would assume that, since there is no weight column, but writing it reminds you what you are doing.
  - Ask for mean (SD) and `na.rm = TRUE`, so summaries ignore missing values. People often add this only after the first table comes back full of `NA`.
  - Group by `IncomeGroup`. In the assignment, income group is required and you choose one other grouping variable.
- **Predict the code**: if you ask for a breakdown by a variable, expect to see `group_by()` and `summarise()` somewhere in the code.

### 14. Where the agent edits, the `mean_sd()` helper, and `.by` versus `group_by()`

*01:07:55–01:16:46*

- **Watch where the agent puts changes**: one request can change several places in a document. Section headers help keep it working in the right place.
- **Don't drop all missing values at the top**: if the agent adds a "drop rows with any missing value" step near the top, your missingness table will then show all zeros, and you can no longer document where rows were lost.
  - Some missingness is expected. A pregnancy column will be about half empty if the data is half male. A useful check is "do I have pregnant men?", which tells you whether you have a coding problem or real data.
- **`mean_sd()` helper**: the agent wrote a function that returns a string like `29.4 (6.1)` using `sprintf("%.1f (%.1f)", mean(...), sd(...))`. Here `%.1f` means one decimal place. The first number is the mean and the one in parentheses is the SD.
  - The result is **text, not a number**. For plotting, keep the mean and SD in separate numeric columns, and build the formatted summary table separately afterwards.
- **`.by` versus `group_by()`**: the agent grouped with a `.by = IncomeGroup` argument inside `summarise()`. The instructor had never written it that way. He prompted "Can you use group by for income?", and the agent changed it to `group_by()` followed by `summarise()`.
  - Both work. You can ask for the style you have learned, ask why it chose its version, or edit it by hand.

> [!WARNING]
>
> Do not let the agent (or a teammate) drop every row with a missing value at the very top of the document. Your missingness table silently becomes all zeros, and you lose the record of which rows were removed and why.

### 15. Write down what you expect, and use `na.rm` deliberately

*01:16:46–01:21:01*

- **Unsorted groups**: `IncomeGroup` came out in alphabetical order, which is meaningless. It should be low → high or high → low.
- **Expectation comments**: for the homework, write a short comment saying what result you expect. For example: "three income groups, low/middle/high, so three rows". A fourth row means missing values are being grouped. None of the summaries should be `NA`, because `na.rm = TRUE` is set.
- **Leaving out `na.rm = TRUE` on purpose**: when a table is built from data you have already cleaned, the instructor omits `na.rm = TRUE`. If an `NA` appears, it tells him that something upstream changed. He doesn't trust himself, let alone the AI.
- **Design code to fail loudly** when something goes against your expectations.

### 16. Reading Table 1: N, mean and SD ([When to prefer mean(SD) vs median(IQR)](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda04-descriptive-statistics-claims.html#when-to-prefer-meansd-vs-medianiqr))

*01:21:01–01:26:41*

- **Answering questions from the table**: the highest mean BMI was 29.4, in the low-income group. That group's age SD was 18.1, higher than the high-income group's. Its mean age was 47.4.
- **Standard deviation** describes spread around the mean.
  - The instructor's analogy: undergraduates in this class probably average around 20 years old with a narrow spread. His master's students are older on average with a wider spread, because some came straight from undergrad and others have been out of school for years.
- **N** is the number of people in each row, for example about 16,500 in the high-income group.
- **The standard reporting**: health papers report N plus mean (SD) for continuous variables like BMI and age, broken down by the group in the research question.
- **The median for skewed data**: with big outliers, such as Vancouver house prices, report the **median** (the middle value). Reporting a median signals to readers that there are outliers. Look for outliers with a plot, such as a `ggplot` box plot, as in last week.
- **Have extra numbers ready**: reviewers often ask for both mean and median, so as an analyst, calculate both even if only one is reported.

### 17. Reordering income groups with a factor

*01:26:47–01:31:09*

- **Prompt**: "Can you sort the income group by the actual values?"
- **The agent asked to run R code**. It loaded the tidyverse, read the dataset into a variable `d`, and printed the counts of `IncomeGroup`. Agents cannot see the values in your session, so they print data to the screen and read it back.
- **The fix**: it found the values low, middle and high (plus missing), then used `mutate()` to make `IncomeGroup` a **factor** with levels in the order low, middle, high. A factor is R's type for categorical variables with an ordering.
  - Your visual cues: the word `factor` (or `levels`) and `mutate()`, which modifies an existing column.
- **Small steps make review easier**: long blocks of generated code are hard to review. Prompt specifically so you get fewer lines that you can run, explore and understand.

### 18. What each statistic claims ([The five common statistics](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda04-descriptive-statistics-claims.html#the-five-common-statistics))

*01:31:09–01:36:35*

- **N** only says how many people in this dataset are in the group. It says nothing about whether they represent all low-income people. That needs survey weights, knowledge of how the data was collected, and an analysis of who is missing.
- **Whose population**: NHANES is a US survey. Even a properly weighted result would not describe Canada.
- **The mean and SD cannot show skew.** The instructor expects ages in this class to have a slight **skew** (asymmetry), because most students are juniors and seniors. To check for skew, plot the distribution, as in last week. Skew can rule out some statistical methods later.
- **Median, and comparing it with the mean**: the median is the middle value when values are sorted. If the mean and median are close, outliers are probably not a problem. A large gap means they are.
- **IQR (interquartile range)**: the range covered by the middle 50% of the data. It is in the textbook and you can prompt for it.
- **Backup plots**: even when only presenting Table 1, keep distribution plots ready in case someone asks.

### 19. Asking the AI to interpret results, and overclaiming risks ([Interpretation](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda05-ai-audit-categories.html#interpretation))

*01:36:35–01:46:44*

- **Never just ask "tell me what you see."** That is a poor prompt.
- **Paste in the actual results**: without them, the model either writes and runs its own unreviewed code to recompute the numbers, or gives generic advice with placeholders like "X percent". Pasted output works even if the formatting is messy.
- **A better prompt**: paste the table, say it is unweighted and descriptive, then ask "What can this table honestly claim? List three overclaiming risks it invites." With the real numbers, the answer used them and stuck to describing the dataset.
- **Overclaiming risks discussed**:
  - generalising to the US population, and certainly not to Canada;
  - reading small gaps as differences. BMI means across income groups were close. A rough eyeball check: if one group's mean ± SD overlaps the other groups, don't claim a difference. Very large samples can detect tiny differences, but spread in the population usually swamps them;
  - **the age of the data**: the year isn't in the dataset, and the data may be 10–15 years old. Things have changed since, for example US dietary guidance was recently redefined.
- **Ask the model for common misstatements**. It protects you from making them, and it trains you to question others' presentations, including your future class presentation.

> [!WARNING]
>
> If you ask an AI to interpret results without pasting them in, it may write and run its own code that you have never reviewed, and base its conclusions on that. Paste in the results you have already checked.

### 20. Silent errors: labels, `na.rm`, and the wrong data frame ([Three common beginner mistakes](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda04-descriptive-statistics-claims.html#three-common-beginner-mistakes))

*01:46:44–01:52:29*

- **Copy-paste label errors**: when you add a row or swap age and BMI, the label may no longer match the variable or function being computed.
- **`na.rm = TRUE` drops values**: if you use it, you must already know how many values are missing. If you report "19,000 people", the next question will be "how many did you start with?". Have that calculation ready.
- **The wrong data frame demo**: the instructor changed the Table 1 code from `analysis_df` to `nhanes`. The code ran without an error, but low-income mean BMI fell from about 29 to about 25, because children and adolescents were now included.
- **Why it happens**: in a long chat the model can get confused and put in the wrong variable.
- **Checking backwards**: is the label right, is the right function applied to the right variable, is the grouping right, and is the starting data frame right?
- **Asking the model to check itself** is like having the examinee mark their own exam. It is sometimes fine, but you are responsible for what you submit, so prompt in small chunks you can review.

> [!WARNING]
>
> Running Table 1 on `nhanes` instead of `analysis_df` produced no red text, just a table with different numbers. Code nowadays usually runs; the question is whether it does the right thing.

### 21. Reproducibility and writing interpretations ([Reproducibility](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda05-ai-audit-categories.html#reproducibility))

*01:52:29–01:59:36*

- **Two things to track**: is the code *correct*, and is it *reproducible*?
- **Exploration creates tangents**: some code ends up only in the chat, some in the report, and some is code you don't want to keep. Graders clone your repository after you stage, commit and push, so the code must run from top to bottom.
- **Proving it runs top to bottom**:
  - Restart R (trash the session), then use **Run Above** / **Run Cell** on the last chunk.
  - Or render the document. Rendering always starts from a clean slate.
- **Spot-check the rendered numbers** against what you saw interactively. A mismatch means something is out of sync, for example an unsaved edit, an undo, or code run during the render.
- **Write about every table and figure**: point readers to trends, but describe only what the table shows. "Most of our data comes from the middle-income group" is a fair statement. "Most of America is middle income" is not. You may flag small groups, for example explaining why a tiny extreme group was removed.

### 22. Stewardship: agents can leak your data ([Stewardship](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda05-ai-audit-categories.html#stewardship))

*01:59:36–02:03:35*

- **What happened in class**: while reordering income groups, the agent ran code that read the raw dataset and printed it into the conversation.
- **The permission prompt** ("can I run this code?") is essentially the only safeguard against sending your data to the model provider. Nothing stops you from clicking "allow" anyway.
- **In workplaces**: hospitals often forbid using OpenAI or Anthropic models directly. Organisations use closed or privately hosted deployments, or agreements that data won't be used for training. Even so, ask how much you trust the provider. Security teams set these up because they assume staff will click "allow" on everything.
- **In this course** it is fine to click "allow" on the classroom data. On your own data, for example your grades, which may include your student number, think about what gets sent.

> [!WARNING]
>
> Agents will happily run code that reads everything and dumps your data as text into the chat. Never let row-level sensitive or health data reach an external model.

### 23. Prettier tables: `kable()`, Great Tables and `tableone`

*02:04:34–02:08:47*

- **Full run-through**: the instructor ran all the cells of a complete version of the analysis, similar to the textbook's worked example.
- **`kable()`** from the knitr package (the software Quarto uses to turn documents into other formats) takes a data frame and prints a neatly formatted table in HTML or PDF output instead of raw console text. It is simple, and wide tables may not look great.
- **Great Tables** is a package for very polished tables. Asking an AI "I'm working in R, what are ways to make tables look prettier?" is a good starting point.
- **The `tableone` package** produces the standard health-paper layout, with variables such as sex, age and ulcer status in its example. It expects your data in a particular format. A good prompt is to point the model at the package documentation and ask it to build a Table 1 from your results.

### 24. Starting a fresh chat: turns, context and cost

*02:08:47–02:12:43*

- **Drift**: in long chats the model's answers wander.
- **Start a new chat** with `/clear` or the **+** button, and say what context to use, for example "only look at the demo `.qmd`".
- **Turns**: each back-and-forth is a **turn**. On every turn, any model (Copilot, ChatGPT, Claude) re-reads the whole conversation from the top. It has no memory. Saying "disregard everything above" still leaves the earlier text in what it reads.
- **Cost**: if you pay per token, long conversations mean paying for it to re-read everything on every turn. Start a new chat for each new topic.
- **Review in a fresh chat**, so the model isn't influenced by side conversations or code it ran on its own.

### 25. Using AI as a reviewer with the four audit categories ([The four categories](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda05-ai-audit-categories.html#the-four-categories))

*02:12:43–02:23:45*

- **Context window**: how much information the model can hold in its working memory at once. Keep review sessions free of old history.
- **A structured review prompt**: after doing your own pass, ask the model to audit the document separately for **correctness**, **reproducibility**, **interpretation** and **stewardship**.
- **What it found in the deliberately flawed document**:
  - prose said ages 20 and 80 were included, but the code did not match;
  - a column was labelled SD, but the code computed `var()`, the variance;
  - `na.omit()` at the top dropped all missing values, so any later missingness count would be zero;
  - a comment said the data would be downloaded fresh, but the code read a local CSV. This may be fine, but the comment and code disagree. Comments act as breadcrumbs;
  - the claim "differences in BMI across income groups are statistically significant, which shows income determines BMI" is causal language, and significance was never tested;
  - the claim "results are complete and publication ready" is not true;
  - it suggested using survey weights, which this dataset doesn't include.
- **Specific versus generic prompts**: a generic "what do you think of this analysis?" did an acceptable job, but it missed the unsupported "statistically significant" claim and gave less organised output. The structured prompt tagged each issue by category, which made the review easier to read.
- **Structure in, structure out**: the instructor asks his email-summarising model to group results by inbox for the same reason. Knowing the right terms is what lets you get useful reviews.

### 26. In-class activity: review the planted-error starter ([In-Class Studio: Planted-Error Audit](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda06-studio-planted-errors.html))

*02:23:45–02:25:11*

- **Recreate your Codespace** if you haven't in the last week. Many changes were made, including the fix that makes HTML files open when clicked.
- **Open the planted-error starter** `.qmd` that is already in your repository, at `assignments/assignment06-eda-ai-audit/planted-error-starter.qmd`.
- **Run all of its code** with Run Above and Run Cell, then give the agent the structured review prompt and read what comes back.
- **The point** is an end-to-end test of the LLM as your "review buddy". Students had about 15 minutes, or could leave.

## Code from class

### Loading the data

Textbook: [Worked Example: EDA and Table 1 — Goal](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda03-worked-example.html#goal)

```r
library(tidyverse)
library(knitr)                                   # for kable()

candidate_paths <- c(                            # several possible locations of the file
  "examples/nhanes-equity/data/nhanes_equity_v6.csv",
  "../../examples/nhanes-equity/data/nhanes_equity_v6.csv"
)

data_path <- candidate_paths[file.exists(candidate_paths)][1]   # keep the first that exists
if (is.na(data_path)) {
  stop("Could not find examples/nhanes-equity/data/nhanes_equity_v6.csv")
}

nhanes <- read_csv(data_path, show_col_types = FALSE)

glimpse(nhanes)                                  # ~105,000 rows, 18 columns
```

In class, the instructor used a simplified setup chunk. In your own copy you can ask the agent to remove the extra candidate paths.

### Defining the cohort

Textbook: [Define the Analysis Cohort](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda03-worked-example.html#define-the-analysis-cohort)

```r
analysis_df <- nhanes |>
  filter(Age >= 20, Age <= 80)                   # inclusive on both ends; also drops NA ages

cohort_counts <- tibble(                         # flow diagram in text form
  step = c("Prepared CSV rows", "Rows after age 20-80 restriction"),
  n = c(nrow(nhanes), nrow(analysis_df))
)

kable(cohort_counts)
```

In class, the agent wrote this from the prompt rather than the class copying it. It used the same filter and the same two-row table. About 57,000 rows remained after the restriction.

### Counting missingness

Textbook: [Missingness Check](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda03-worked-example.html#missingness-check)

```r
key_vars <- c("BMI", "Age", "IncomeGroup", "Gender", "Race", "Cycle")

missingness <- tibble(variable = key_vars) |>
  mutate(
    missing_n = vapply(analysis_df[key_vars], function(x) sum(is.na(x)), numeric(1)),  # TRUEs summed as 1s
    missing_percent = round(100 * missing_n / nrow(analysis_df), 1)                    # denominator = cohort
  )

kable(missingness)
```

The agent's version in class looked different. It selected a few columns, then summarised across them, counting `is.na()` and summing the logicals, then reshaped the result into a table. The lesson was the same either way: the denominator must be `nrow(analysis_df)`, not `nrow(nhanes)`. In class, BMI was about 2% missing, `IncomeGroup` about 10%, and `Age` 0%.

### Table 1 by income group

Textbook: [Table 1-Style Summary](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda03-worked-example.html#table-1-style-summary)

```r
mean_sd <- function(x) {                         # returns text like "29.4 (6.1)"
  sprintf("%.1f (%.1f)", mean(x, na.rm = TRUE), sd(x, na.rm = TRUE))   # %.1f = one decimal place
}

table1 <- analysis_df |>
  filter(!is.na(IncomeGroup)) |>                 # no separate missing-income row
  group_by(IncomeGroup) |>
  summarise(
    N = n(),
    `BMI, mean (SD)` = mean_sd(BMI),
    `Age, mean (SD)` = mean_sd(Age),
    .groups = "drop"
  )

kable(table1)
```

The agent first wrote the grouping as a `.by` argument inside `summarise()`. After the prompt "Can you use group by for income?", it switched to `group_by()` followed by `summarise()` as above. It later reordered `IncomeGroup` with `mutate()` and a `factor()` with levels low, middle, high. The exact level labels were not shown clearly enough to reproduce here. To demonstrate a silent error, the instructor briefly replaced `analysis_df` with `nhanes` in this block, and low-income mean BMI changed from about 29 to about 25.

### What went wrong live

- **Income groups in alphabetical order**: the first Table 1 listed income groups alphabetically. A follow-up prompt had the agent convert `IncomeGroup` to an ordered factor (low, middle, high) with `mutate()`.
- **The agent read the raw data**: to find the income values, the agent asked permission to run code that loaded the dataset and printed counts into the chat. This was harmless with classroom data, but it shows how data can leak to a model.
- **Interpretation without results**: asking "what can this table honestly claim?" without pasting the table gave generic advice with placeholder percentages. Pasting the actual table into the prompt fixed it.
- **A lost code chunk**: while trying to show where the agent had read the raw data, the instructor could not find the chunk again and described it instead. A copy-paste into the review chat also came through garbled, though the review still ran.

## Assignments

- [ ] [Assignment 6 — EDA and AI Audit](https://ehsanx.github.io/HDSx/assignments/assignment06-eda-ai-audit/README.html): cohort, missingness table, Table 1 by `IncomeGroup`, and planted-error audit. Due Monday at 4 PM (the Monday after this Week 7 class). Submit your repository URL on Canvas. This is the first graded assignment.
- [ ] [M2 — Preliminary Analysis](https://ehsanx.github.io/HDSx/milestones/m2-preliminary-analysis/README.html) (group): filter your proposed data and build its tables. Due the same Monday.
- [ ] Delete and recreate your Codespace if you haven't in the last week, and choose **Trust Folder and Continue**.

## Textbook

- [Week 7: Links](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/#links): Assignment 6 and Milestone 2 announced.
- [Week 7: Case Study Data Analysis](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/#case-study-data-analysis): the candidate-paths setup chunk for the NHANES CSV.
- [eda03: Goal](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda03-worked-example.html#goal): loading the data.
- [eda03: Define the Analysis Cohort](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda03-worked-example.html#define-the-analysis-cohort): the age 20–80 filter and `cohort_counts`.
- [eda01: What "descriptive, unweighted, non-causal" means](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda01-overview-and-goals.html#what-descriptive-unweighted-non-causal-means): the discussion of causation and survey weights.
- [eda02: Counting missingness](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda02-cohort-and-missingness.html#counting-missingness): how the missingness code counts, and the cohort denominator.
- [eda02: Documenting the cohort in code](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda02-cohort-and-missingness.html#documenting-the-cohort-in-code): cohort counts as a flow diagram.
- [eda03: Missingness Check](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda03-worked-example.html#missingness-check): the missingness table code.
- [eda03: Table 1-Style Summary](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda03-worked-example.html#table-1-style-summary): the `mean_sd()` helper and Table 1 by `IncomeGroup`.
- [eda04: When to prefer mean(SD) vs median(IQR)](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda04-descriptive-statistics-claims.html#when-to-prefer-meansd-vs-medianiqr): reading SD, and using the median when there are outliers.
- [eda04: The five common statistics](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda04-descriptive-statistics-claims.html#the-five-common-statistics): what N, mean, SD, median and IQR do and do not claim.
- [eda05: Interpretation](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda05-ai-audit-categories.html#interpretation): overclaiming risks and causal language.
- [eda04: Three common beginner mistakes](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda04-descriptive-statistics-claims.html#three-common-beginner-mistakes): label mismatches, `na.rm`, and denominators.
- [eda05: Reproducibility](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda05-ai-audit-categories.html#reproducibility): running and rendering top to bottom.
- [eda05: Stewardship](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda05-ai-audit-categories.html#stewardship): agents sending row-level data to external models.
- [eda05: The four categories](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda05-ai-audit-categories.html#the-four-categories): the structured AI review prompt.
- [eda06: In-Class Studio: Planted-Error Audit](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda06-studio-planted-errors.html): the end-of-class review of the planted-error starter.

---

- prompt: prompt-notes.md @ 47ff9ea
- prompt-hash: d3f96f95a529
- model: claude-opus-5-5 (requested: opus)
- backend: claude
- inputs: transcript-plaud.md, materials.md
- generated: 2026-12-02
