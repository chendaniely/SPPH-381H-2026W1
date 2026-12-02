# Building and auditing a cohort, missingness table and Table 1: review questions, tier 4 — Analyze

Date: 2026-10-27

Instructor: Daniel Chen

*Tier 4 of 5: Analyze. Take each one apart yourself before you read the answer; tiers 1 to 3 cover the facts, reasons and steps it relies on.*

## 1. Resetting the Codespace and why it broke last week

*00:00:30–00:04:38*

- **Q:** Break down the chain of events behind last week's broken Codespaces. Which step caused the breakage, why did only some students see it, and which step of the fix stops it from happening again?
    - **A:** An extension received an update. Every *new* Codespace then installed the newest versions of everything when its container started, and those new versions broke the environment. Students still working in an older Codespace kept the older, working versions, so not everyone had the problem. The fix had Claude pin the extension versions in the dev container configuration, so each new workspace reinstalls the known-good versions instead of downloading the latest ones. The instructor's own part was to describe the problem and the outcome he wanted; the model supplied the dev container syntax. *(00:02:42)*

## 2. First look with `glimpse()` and disguised missing values

*00:12:54–00:19:24*

- **Q:** Follow a value that means "missing" but is not a real R `NA` (for example the string `"NA"`, an empty string, or a BMI coded `99`) from the loaded NHANES data into a count, table or figure. At which points does it change the result, and what cue reveals it?
    - **A:** When the file is read, a real missing value shows up as a red capital `NA`. A string `"NA"` or an empty string does not, so R does not treat it as missing. In later calculations and missingness counts it is counted as an ordinary value. A table or figure can then show two "NA" columns, one real and one fake, and that is the visual cue that a cleaning step was missed. A code such as `99` is worse: it looks like a valid BMI, so the dataset can appear to have no missing values at all until you read the codebook. An AI told to "deal with missingness" may not catch any of these forms. *(00:14:47)*

## 3. Writing the cohort prompt ([Define the Analysis Cohort](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda03-worked-example.html#define-the-analysis-cohort))

*00:19:24–00:25:39*

- **Q:** Break down the cohort prompt the instructor gave the Copilot agent into its parts, and point out what each part contributes to getting reproducible, checkable code.
    - **A:** Naming the data frame points the agent at the right data. Describing the dataset as NHANES lets the agent draw on what it knows about a public dataset, though the "flipped data" example showed that a model may answer from its training rather than from your data. Stating the exact condition, `Age` greater than or equal to 20 and less than or equal to 80 inclusive, gives you something to check the code against. Naming the outputs `analysis_df` and `cohort_counts` stops the agent overwriting `nhanes` or inventing names. Requiring exactly two rows and named columns stops it making up columns. A closing line asking for tidyverse style keeps the code readable, instead of square brackets and `$`. *(00:23:55)*

## 4. Causation, survey weights and why missingness comes first ([What "descriptive, unweighted, non-causal" means](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda01-overview-and-goals.html#what-descriptive-unweighted-non-causal-means))

*00:25:39–00:31:19*

- **Q:** Break down the reasons the instructor gave for why the class's NHANES analysis cannot support a claim that one variable causes another. What does each reason take away?
    - **A:** First, statistics alone cannot show causation: neither a correlation, a fitted model nor a significant result establishes cause, because causal claims depend mostly on experimental design. Second, the analysis is unweighted, which moves it further from what the NHANES survey design was built to estimate. Third, statistical conclusions rely on randomness in how data were collected. If there is a pattern in who is missing, any claim about that variable carries a caveat, or the variable may have to be dropped. Together these are why the word "cause" in an interpretation is a red flag. *(00:27:33)*

## 5. Reading the agent's code ([Counting missingness](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda02-cohort-and-missingness.html#counting-missingness))

*00:31:19–00:39:43*

- **Q:** Break down the agent's missingness code into its stages, and say what each stage contributes to the final count table.
    - **A:** It first selects a subset of columns. That decides which variables appear at all, so check it against the variables you actually need. It then goes across each remaining column and tests whether each value is missing, which gives `TRUE` or `FALSE`. Summing those logicals counts the missing values, because `TRUE` counts as 1 and `FALSE` as 0. The rest of the code is cleanup that reshapes the result so it looks like a proper table. *(00:35:56)*

- **Q:** Set the Copilot agent working inside the editor side by side with the Claude desktop chat app for the same cohort prompt. Where do they differ, and which difference matters most for a private dataset?
    - **A:** The agent reads the open file and the project, so it can work from your actual code and data. The desktop chat has no access to your files, so you must describe the columns more fully. Even so, it guessed `Age` with a capital A and picked plausible variables, likely because NHANES is common enough that it may be "hallucinating the right answer". With the chat app you must also copy and paste the code back yourself. The difference that matters most is the guessing: on a company-specific dataset, a model without file access would make up column names. *(00:38:46)*

## 6. Verifying the agent's claims, and your own

*00:39:43–00:43:30*

- **Q:** The agent said rows with missing age "are dropped by this filter, since filter discards NA conditions." Separate what that statement covers in `analysis_df` from what it does not, and say how the instructor checked it.
    - **A:** The claim is true for `Age`: rows where the condition cannot be evaluated because age is missing are not kept. It does not mean `analysis_df` has no missing values, because the filter only looked at age, and missingness remained in other columns. The instructor spot-checked the `Age` values by hand to confirm there were no `NA`s. He noted you could instead prompt the agent to write a check. The ambiguity, missing in `Age` or missing anywhere in the data frame, is the kind of statement to ask a follow-up question about. *(00:39:43)*

## 7. Cohort counts and flow diagrams ([Documenting the cohort in code](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda02-cohort-and-missingness.html#documenting-the-cohort-in-code))

*00:43:30–00:47:21*

- **Q:** Break down the cohort-count record the instructor described for a health analysis, using the class's age 20–80 step as the example. What must each step report, and what should a large change at one step prompt?
    - **A:** Each step records how many people were present, how many left after the filter, why they left, and how many remain. In class, the prepared CSV had about 105,000 rows, and about 57,000 remained after the age 20–80 restriction, so almost half were removed. The restriction needs a stated reason, for example that this is the age group you study or that it matches earlier research. A large drop at one criterion, such as 60% excluded, is worth exploring. If the criteria exclude almost everyone, that should trigger a review. These counts assume one row per person; otherwise count unique IDs. *(00:44:26)*

## 8. Reading the missingness table and checking denominators

*00:52:04–01:00:14*

- **Q:** Follow the percent-missing calculation from the cohort filter to the missingness table. Which part of the formula can silently change the result, by how much, and why?
    - **A:** A percentage is a numerator over a denominator, times 100. Here the numerator is the missing count and the denominator should be the number of rows in `analysis_df`. If the generated code used the full `nhanes` data frame as the denominator, every percentage would come out roughly half as large, because the age filter removed about half the rows. That is a one-word difference buried in a large block of generated code, and it produces no error. Different models make this mistake at different rates, so the check is always yours. *(00:55:07)*

- **Q:** Separate what the missingness table (about 2% missing for `BMI`, about 10% for `IncomeGroup`, 0 for `Age`) can tell you from what it cannot.
    - **A:** Each row counts missing values in one column on its own, so it shows how much each variable is missing. The zero confirms that `Age` has no missing values after the filter. It cannot tell you how many rows are missing both `BMI` and `IncomeGroup`. You cannot get that by adding the two columns together. Whether 2% or 10% is a problem is a separate question the table does not answer. *(00:53:02)*

- **Q:** Examine the hand-edit the instructor demonstrated, where values in a small table were reordered. Which part changed, which did not, and what does that do later?
    - **A:** He flipped the order of the numbers without flipping their labels. The code ran without an error, but every label now sat against the wrong number. If no one notices, a later statement can be made that is completely backwards. This happens most often when you hand-edit or correct code yourself, whereas a decent model usually moves numbers and labels together. *(00:59:29)*

## 9. What a Table 1 is, and prompting for one ([Table 1-Style Summary](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda03-worked-example.html#table-1-style-summary))

*01:00:14–01:07:55*

- **Q:** Break down the Table 1 prompt into its parts. For each one, point out what goes wrong, or what you lose, without it.
    - **A:** Naming `analysis_df` (adults 20–80) stops the agent using the full `nhanes`, which you might only notice from odd minimum, maximum or mean ages. Saying "Table 1-style summary" states the final goal in field jargon, and "demographic summary" works if you forget the term. Saying "unweighted" is mostly a reminder to yourself, since there is no weight column. Asking for mean (SD) with `na.rm = TRUE` avoids a table full of `NA`s. Asking for a breakdown by `IncomeGroup` sets an expectation you can check in the code: a `group_by()` and `summarise()` somewhere. *(01:06:16)*

## 10. Where the agent edits, the `mean_sd()` helper, and `.by` versus `group_by()`

*01:07:55–01:16:46*

- **Q:** Suppose the agent adds a "drop any row with a missing value" step at the very top of the document. Follow its effects down through the missingness table and the cohort documentation. What does it break?

    > [!WARNING]
    > The instructor flagged this as a mistake to watch for: it produces no error, only a missingness table that silently reads zero.

    - **A:** Every row with any missing value disappears before anything is counted, so the missingness table further down reports all zeros. You can no longer document how many rows were dropped, or where. You also cannot say which columns were excluded because of missingness rather than some other problem. You lose checks that depend on seeing missing values, such as asking whether a half-empty pregnancy column contains pregnant men, which tells you whether you have a coding problem or real data. The instructor keeps missing values visible until a section that explicitly drops them. *(01:09:46)*

- **Q:** Set the agent's first Table 1 code (grouping with a `.by` argument inside `summarise()`) side by side with its revision after the prompt "Can you use group by for income?". Where do they differ, and does the difference change the result?
    - **A:** Both produce one summary per income group, so the result is the same. The first version put the grouping in a `.by` argument, a style the instructor had never written and did not expect when he looked for `group_by()`. The revision moved that argument into a separate `group_by()` followed by `summarise()`. The difference is readability and familiarity: you can ask for the style you have learned, ask why the agent chose its version, or edit it by hand. *(01:12:38)*

- **Q:** Break down what the `mean_sd()` helper returns. Distinguish when that output is useful from when you should keep the numbers separate.
    - **A:** It uses a format where each `.1f` means one decimal place, putting the mean first and the standard deviation in parentheses. The result is a character string, not a number. That suits a publication-style summary table. For plotting, for example the mean with error bars, you want the mean and SD in separate numeric columns. The instructor calculates those separately first and builds the formatted summary table afterwards. *(01:15:51)*

## 11. Write down what you expect, and use `na.rm` deliberately

*01:16:46–01:21:01*

- **Q:** Break down the expectation comment the instructor described for the Table 1 by `IncomeGroup`. Relate each expectation to the line of code that produces it.
    - **A:** He expects three rows, one for each income group (low, middle, high). Missing income has already been filtered out, so there should be no fourth row. If that filter were absent, a fourth row would appear, and if it still did not, some parameter in the grouping or summary is handling missing values. He also expects no summary value to come back `NA`, because `na.rm = TRUE` was written in explicitly. *(01:18:24)*

- **Q:** Examine why the instructor sometimes leaves `na.rm = TRUE` out of a mean calculation on purpose. Which earlier step in the document is this guarding against, and how does it surface?
    - **A:** When a table is built from data he believes is already clean, he omits `na.rm = TRUE` so that an unexpected missing value produces `NA` in the output. That `NA` acts as a tripwire: it signals that something earlier changed, for example an upstream step that removed missing values was undone. The aim is code that visibly fails or looks wrong when results go against what you expect. He does this because he doesn't trust himself, let alone an AI, to keep every step in sync. *(01:19:13)*

## 12. Reading Table 1: N, mean and SD ([When to prefer mean(SD) vs median(IQR)](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda04-descriptive-statistics-claims.html#when-to-prefer-meansd-vs-medianiqr))

*01:21:01–01:26:41*

- **Q:** Break down the instructor's workflow for deciding whether to report a mean or a median for a continuous variable. What does each step contribute, and what does the final choice signal to a reader?
    - **A:** First, plot the variable, for example as a `ggplot` box plot, to see whether there are outliers. With large outliers, as in Vancouver house prices, report the median, because a mean would be distorted. Reporting a median itself tells readers there are outliers. Because a reviewer is likely to ask for the mean as well, an analyst calculates both and keeps the unreported one ready. For BMI and age, health papers conventionally report N plus mean (SD) by the group in the research question. *(01:26:02)*

## 13. Reordering income groups with a factor

*01:26:47–01:31:09*

- **Q:** Break down the steps the agent took when asked to "sort the income group by the actual values". What did each step contribute, and which code cue confirms the fix?
    - **A:** It asked to run R code that loaded the tidyverse, read the dataset into a variable `d`, and printed the counts of `IncomeGroup`. Agents cannot see values in your session, so they print data to the screen to read it. From that output it found the values high, low and middle, plus missing. It then used `mutate()` to make `IncomeGroup` a factor with levels in the order low, middle, high. The cues to look for are the word `factor` (or levels) and `mutate()`, which modifies an existing column. *(01:30:12)*

## 14. What each statistic claims ([The five common statistics](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda04-descriptive-statistics-claims.html#the-five-common-statistics))

*01:31:09–01:36:35*

- **Q:** Separate what the N and the mean (SD) columns of the class's Table 1 can say from what they cannot, and point out what else you would need to fill each gap.
    - **A:** N only says how many people in this dataset have, say, low income. It cannot say whether they represent the low-income population. That would need survey weights, an understanding of how the data were collected, and analysis of who is missing. Even then, NHANES is a US survey, so it would not describe Canada. The mean and SD give a centre and a rough plus-or-minus spread, but not skew. To see skew you plot the distribution, and comparing the mean with the median tells you whether outliers are a problem. *(01:31:59)*

## 15. Asking the AI to interpret results, and overclaiming risks ([Interpretation](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda05-ai-audit-categories.html#interpretation))

*01:36:35–01:46:44*

- **Q:** Set side by side the two ways the instructor asked "What can this table honestly claim? List three overclaiming risks", once without the table and once with the table pasted in. How do the outputs differ, and why?

    > [!WARNING]
    > The instructor warned that without pasted results the model may write and run its own code that you never reviewed, and base its conclusions on that.

    - **A:** Without the table, the model had no access to the numbers. It gave general guidance with placeholders such as "X percentage", and it could also have written its own code to recompute results. With the table pasted in, along with the note that the results are unweighted and descriptive, its claims used the actual values. They stuck to describing what the dataset contains rather than inferring anything about a population. The difference comes entirely from what the model was given: it cannot see the console output. *(01:40:22)*

- **Q:** Break down the overclaiming risks discussed for the class's Table 1 by income group. What does each one rule out?
    - **A:** Generalising: the data cannot be claimed to represent US adults, and certainly not Canadians, since NHANES contains no Canadian data. Small gaps: the BMI means across income groups are close, and a rough eyeball check is that if one group's mean ± SD overlaps the others, you should not claim a difference. Time: the survey year is not in the dataset, the data may be 10–15 years old, and things such as US dietary guidance have changed since. Each limits who, what and when the numbers can describe. *(01:44:53)*

## 16. Silent errors: labels, `na.rm`, and the wrong data frame ([Three common beginner mistakes](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda04-descriptive-statistics-claims.html#three-common-beginner-mistakes))

*01:46:44–01:52:29*

- **Q:** The instructor switched the Table 1 code from `analysis_df` to `nhanes`. Trace that one-word change through to the low-income BMI result. Then break down the backwards checks that would catch it.

    > [!WARNING]
    > The instructor stressed that this produced no red error text, just a table with different numbers.

    - **A:** Using `nhanes` brought younger people back into every group, and they weigh less on average. Low-income mean BMI dropped from about 29 to about 25, which changes the interpretation. A model can make this substitution when a long chat confuses it. To catch it, work backwards: is the label right, is the right function applied to the right variable, is the grouping the correct variable, and is the starting data frame the right one? *(01:49:26)*

## 17. Reproducibility and writing interpretations ([Reproducibility](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda05-ai-audit-categories.html#reproducibility))

*01:52:29–01:59:36*

- **Q:** Set running chunks by hand side by side with rendering the document. Where do they differ, and how do you use the difference to find problems?
    - **A:** Hand-running reflects whatever state your session is in. That may include an edit you did not save, an undo after running, or code from a tangent that lives only in the chat. Rendering runs every chunk from top to bottom from a clean slate, which is how graders run your committed and pushed repository. Restarting R and using Run Above then Run Cell is another top-to-bottom check. Spot-check the rendered numbers against what you saw interactively: a mismatch means something is out of sync, whether expected or not. *(01:56:12)*

## 18. Stewardship: agents can leak your data ([Stewardship](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda05-ai-audit-categories.html#stewardship))

*01:59:36–02:03:35*

- **Q:** Follow the path by which your data could reach a model provider during the class's agent session. Point out the single safeguard on that path and why organisations add more.

    > [!WARNING]
    > The instructor warned that agents will run code that reads everything and dumps your data as text into the chat.

    - **A:** While working, the agent ran code that read the raw dataset and printed its contents so it could read them. That output becomes part of what is sent to the model. The only safeguard is the permission prompt asking whether it may run the code, and nothing stops you from clicking allow. Hospitals and companies therefore forbid using these models directly, or use privately hosted deployments and agreements not to train on the data. Security teams set this up because they assume staff will allow everything, and even then it comes down to how much you trust the provider. *(02:00:19)*

## 19. Starting a fresh chat: turns, context and cost

*02:08:47–02:12:43*

- **Q:** Relate how a model handles each turn of a conversation to three consequences the instructor described: drift, the limit of "disregard everything above", and cost.
    - **A:** On every turn, the model re-reads the whole conversation from the top, because it remembers nothing. In a long chat on many topics, that accumulated text is why answers drift. Telling it to disregard earlier messages does not remove them: it still reads them and you must trust it to ignore them. If you pay per token, you pay for that full re-read on every turn. So start a new chat for a new topic, and especially for a review. *(02:10:35)*

## 20. Using AI as a reviewer with the four audit categories ([The four categories](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda05-ai-audit-categories.html#the-four-categories))

*02:12:43–02:23:45*

- **Q:** Break down the problems the structured review found in the deliberately flawed document, and relate each to one of the four audit categories.
    - **A:** Correctness: the prose said ages 20 to 80 were included but the final code did not match, and a column labelled SD actually computed `var()`, the variance. Correctness also covers `na.omit()` at the top, which would make any later missingness count zero. Reproducibility: a comment said the data would be freshly downloaded while the code read a local CSV. Interpretation: the claims that statistically significant differences show income determines BMI, and that results are "complete and publication ready", are unsupported. The model also suggested survey weights, which this dataset does not include. *(02:15:31)*

- **Q:** Set the structured four-category review prompt side by side with the generic "what do you think of this analysis?" prompt. Where do their results differ?
    - **A:** Both ran in a fresh chat, and both caught mismatches between comments and code and the dropped `NA`s. The generic prompt did an acceptable job, but it flagged only one of the causal claims and missed the unsupported "statistically significant" statement. The structured prompt tagged each issue with its category at the start, which made the review easier to read and act on. The improvement came from the prompt naming exactly what to check. *(02:21:10)*

---

- prompt: prompt-recall-4-analyze.md @ a4a33f4
- prompt-hash: 1fe17cd65a6c
- model: claude-opus-5-5 (requested: opus)
- backend: claude
- inputs: transcript-plaud.md, materials.md
- notes-input: notes-class-main--claude-opus-5-5.md @ 14cf7182623d
- generated: 2026-12-02
