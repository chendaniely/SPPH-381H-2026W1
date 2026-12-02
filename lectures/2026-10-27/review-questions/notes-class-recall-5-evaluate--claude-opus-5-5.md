# Cohort, missingness and Table 1 with an AI agent: review questions, tier 5 — Evaluate

Date: 2026-10-27

Instructor: Daniel Chen

*Tier 5 of 5: Evaluate. Decide and justify your verdict before you read the answer; the criteria are the ones given in class.*

## 1. First look with `glimpse()` and disguised missing values

*00:12:54–00:19:24*

- **Q:** You prompt an AI agent to "analyse BMI and deal with the missingness." It returns code that handles every red `NA`, and the results show no missing BMI values. Judge whether you can now say your BMI column has no missing data.
    - **A:** No. Telling the model to deal with missingness does not mean it will catch every form of missingness in your data. Health surveys often record missing as a code such as `99`, and only the codebook will tell you that. A dataset that seems to have no missing values may just be one where someone hard-coded a value for missing. *(00:15:42)*

- **Q:** A table of a categorical variable shows two separate "NA" categories, each with its own count. Your teammate decides to report both counts as they are. Critique that decision.
    - **A:** It is not acceptable. Two NA-looking columns are the visual cue that a cleaning step was missed: one is R's real `NA` and the other is probably the text string "NA" or an empty string. Convert these to a real `NA` first so that the missingness counts are correct. *(00:14:47)*

## 2. Writing the cohort prompt ([Define the Analysis Cohort](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda03-worked-example.html#define-the-analysis-cohort))

*00:19:24–00:25:39*

- **Q:** A classmate's whole prompt to the agent is "Hey, I have this dataset. Go and filter it and analyze it." Assess whether this prompt is good enough for building the cohort.
    - **A:** No. The instructor said you will never get a good result from a prompt like that. You need to say how to filter and what you are trying to analyse: the data frame, the exact condition (for example `Age >= 20` and `Age <= 80`, inclusive) and what the data contains. *(00:20:20)*

- **Q:** A cohort prompt asks for the age filter but does not say what to call the result, and does not say which columns the count table should have. Judge whether that is fine if you want reproducible results.
    - **A:** It is not good enough for reproducibility. Without a name such as `analysis_df`, the agent may overwrite `nhanes` or choose its own name. Without stated rows and columns for `cohort_counts`, it will make up its own columns. To get roughly the same results every time, the prompt has to be more verbose. *(00:24:46)*

- **Q:** A teammate argues there is no need to describe NHANES in the prompt, because the model already knows the dataset well. Critique that argument.
    - **A:** The argument is weak. Describing the data is always better than letting the model guess, and the model can answer from its training instead of from your data. In the example from a talk, the relationship between horsepower and miles per gallon was deliberately flipped in a well-known dataset, and the LLM still reported the original, unflipped relationship. *(00:22:07)*

## 3. Causation, survey weights and why missingness comes first ([What "descriptive, unweighted, non-causal" means](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda01-overview-and-goals.html#what-descriptive-unweighted-non-causal-means))

*00:25:39–00:31:19*

- **Q:** An AI assistant's interpretation of today's results says that low income "causes" higher BMI. Judge whether you should keep anything else from that interpretation.
    - **A:** Treat the whole interpretation with deep suspicion. The instructor called the word "cause" a big red flag that makes him disbelieve the rest. Neither statistics nor model fitting on their own show causation; that depends mostly on experimental design. Today's analysis also cannot show it because it is unweighted. *(00:26:37)*

- **Q:** A teammate presents today's unweighted NHANES numbers as describing the population. Assess that claim.
    - **A:** It is not acceptable. Weighting is part of the survey design, so leaving out the survey weights moves the numbers further from what the survey was built to measure accurately. Whatever you find comes from unweighted results, and your interpretation must say so. *(00:27:33)*

- **Q:** While spot-checking rows with missing income, you notice a clear pattern in who is missing. A teammate wants to report findings about income group with no comment. Judge that plan.
    - **A:** It is not acceptable. The statistics rely on randomness, so you should not be able to find a pattern in what is missing. If you do, the missingness is not random. You may decide not to use that variable, or any claim about it must carry a big caveat about the group that is missing. *(00:30:24)*

## 4. Reading the agent's code ([Counting missingness](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda02-cohort-and-missingness.html#counting-missingness))

*00:31:19–00:39:43*

- **Q:** You dictated "keep adults age greater than 20 and less than 80", and the agent wrote `filter(Age > 20, Age < 80)`. The code runs. Judge whether it meets the cohort definition of adults 20 to 80 inclusive.
    - **A:** No. `Age > 20` is very different from `Age >= 20`: it silently drops every 20-year-old, and the same problem applies at the upper bound. With numeric filters you have to check that the code captures exactly what you meant, not just that it runs. *(00:34:04)*

- **Q:** The agent's code filters rows correctly, but it uses square brackets and `$` instead of `filter()`. Should you save it to your report as it is? Justify your answer.
    - **A:** It is better to have it rewritten in tidyverse style. The code is probably doing the right thing, but saved work should be maintainable and understandable to someone else, not only correct. The unfamiliar style is your cue to tell the model which packages and style to use. *(00:32:17)*

- **Q:** A chat app with no access to your files writes NHANES code that guesses the column `Age` correctly. Would you trust the same approach on a private company dataset? Justify your answer.
    - **A:** No. It got NHANES right only because NHANES is a common public dataset, so it may have been "hallucinating the right answer." On a dataset specific to your work, it has no way of knowing the variables and may just make up column names. *(00:38:46)*

## 5. Verifying the agent's claims, and your own

*00:39:43–00:43:30*

- **Q:** The agent says "rows with missing age are dropped by this filter, since filter discards NA conditions." A teammate concludes that `analysis_df` has no missing values at all. Assess that conclusion.
    - **A:** It is wrong. The filter on `Age` only drops rows where age cannot be evaluated. Missing values in other columns are still in the data. When a statement like this is ambiguous, ask a follow-up question or write a check to confirm what it means. *(00:39:43)*

- **Q:** You wrote the age filter yourself instead of using AI, so you decide it doesn't need checking. Defend or critique that decision.
    - **A:** Critique it. The instructor is skeptical of his own thinking as well as the AI's. His old analysis code is full of checks, such as "I shouldn't see a 19 here, and I shouldn't see an NA here." Ask yourself how you would convince yourself, or someone else, that the code worked. *(00:42:32)*

## 6. Cohort counts and flow diagrams ([Documenting the cohort in code](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda02-cohort-and-missingness.html#documenting-the-cohort-in-code))

*00:43:30–00:47:21*

- **Q:** A report gives only the final N of about 57,000. It says neither that the prepared CSV had about 105,000 rows nor why rows were removed. Judge whether this meets the standard for health research.
    - **A:** It does not. Health analyses must document every step: how many people were in the group, how many left at each filter, why they left, and how many remain. This is what a flow diagram shows. Readers need these counts, and a large drop at one step may itself call for a review. *(00:44:26)*

## 7. Planning documents are context for the AI

*00:49:40–00:52:04*

- **Q:** Your group's question has changed direction, but the old planning documents stay in the repository unchanged while you keep prompting the agent. Assess this plan.
    - **A:** It is a poor plan. Planning documents are context the agent reads, and you don't want it reading outdated information. Tell the model you are going in a new direction and ask it to update the planning documents, then review what it changed. *(00:50:10)*

## 8. Reading the missingness table and checking denominators ([Counting missingness](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda02-cohort-and-missingness.html#counting-missingness))

*00:52:04–01:00:14*

- **Q:** AI-generated missingness code computes the percent missing for the cohort with `nrow(nhanes)` as the denominator. It runs without error. Is it acceptable? Justify your answer.
    - **A:** No. The denominator should be the analysis data frame, `analysis_df`. Using `nhanes` makes every percentage about half as large, because the age filter removed about half the rows. A one-word mistake like this is easy to miss in a large block of generated code, so check the numerator and denominator of every percentage yourself. *(00:55:07)*

- **Q:** The missingness table shows about 2% missing for `BMI` and about 10% for `IncomeGroup`. A teammate adds them and reports about 12% of rows missing BMI or income. Critique this.
    - **A:** It is not valid. The table counts missing values in each column on its own. Some rows may be missing both BMI and income, so the number is not the sum of the two columns. This table cannot give you that figure. *(00:53:02)*

- **Q:** After hand-editing code to flip the order of the values, the table runs and looks fine. Judge whether "no error" means the table is right.
    - **A:** No. A small hand edit can flip the numbers without flipping the labels. The code doesn't error, but the table is wrong, and you may later make a claim that is completely backwards. Check that labels and numbers moved together. *(00:59:29)*

## 9. What a Table 1 is, and prompting for one ([Table 1-Style Summary](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda03-worked-example.html#table-1-style-summary))

*01:00:14–01:07:55*

- **Q:** A Table 1 prompt asks for mean (SD) of age and BMI by income group but never names the data frame to start from. Assess this prompt.
    - **A:** It is incomplete. If you don't give the starting data frame, the agent may use the full NHANES dataset instead of `analysis_df`. You might notice only from odd minimum, maximum or average ages. Put the actual variable it should work with directly in the prompt. *(01:01:58)*

## 10. Where the agent edits, the `mean_sd()` helper, and `.by` versus `group_by()`

*01:07:55–01:16:46*

- **Q:** While writing your Table 1, the agent adds a step at the very top of the document that drops every row with a missing value. Should you accept it? Justify your answer.
    - **A:** No, not while you are still describing how the data is processed. Dropping everything at the top makes the missingness table show all zeros. You can then no longer document how many rows were dropped, or which columns were left out because of missingness. *(01:09:46)*

- **Q:** You want to plot mean BMI with error bars, and you plan to use the `mean_sd()` output column, such as `"29.4 (6.1)"`, as the data. Judge this plan.
    - **A:** It is a poor plan. `mean_sd()` returns a character string, not a number, so it suits the summary table but not a plot. Calculate the mean and SD in separate columns for the plot, and build the formatted summary table separately afterwards. *(01:15:51)*

## 11. Write down what you expect, and use `na.rm` deliberately

*01:16:46–01:21:01*

- **Q:** For a final table built from data you have already fully cleaned, a teammate adds `na.rm = TRUE` to every `mean()` call "to be safe." Assess this choice.
    - **A:** It defeats the purpose. If you don't expect missing values, leave out `na.rm = TRUE`. Then an `NA` in the output becomes a signal that something earlier in the code changed. You want code that shows you when things don't go as you expect. *(01:20:10)*

- **Q:** A Table 1 lists the income groups in alphabetical order. Judge whether that ordering is acceptable to report.
    - **A:** It is not. Alphabetical order doesn't make sense for income. The groups should be sorted by their actual values, low to high or high to low, and you can prompt the agent to do this. *(01:16:46)*

## 12. Reading Table 1: N, mean and SD ([When to prefer mean(SD) vs median(IQR)](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda04-descriptive-statistics-claims.html#when-to-prefer-meansd-vs-medianiqr))

*01:21:01–01:26:41*

- **Q:** An analyst summarises Vancouver home prices, which range from under a million dollars to many millions, using only the mean. Judge this choice.
    - **A:** The median would be the better summary. When there are large outliers, report the median, and readers will understand that outliers drove the choice. Check for outliers with a plot such as a box plot. Calculate the mean too, because someone may ask for it. *(01:25:08)*

## 13. Reordering income groups with a factor

*01:26:47–01:31:09*

- **Q:** A classmate asks the agent for the whole analysis in one prompt and gets one very long block of code. Recommend whether to work this way.
    - **A:** Don't. Long blocks of generated code are harder to review, especially if you're new to code. Make changes in small, specific steps, so the agent writes fewer lines that you can run, explore and understand. *(01:30:12)*

## 14. What each statistic claims ([The five common statistics](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda04-descriptive-statistics-claims.html#the-five-common-statistics))

*01:31:09–01:36:35*

- **Q:** A slide says the N of the low-income row shows how many low-income people the population has. Assess that claim.
    - **A:** It overclaims. N only says how many people in this dataset have the value low income. It cannot tell you whether they are representative of the population. That would need survey weights, knowledge of how the data was collected, and an analysis of who is missing. *(01:31:09)*

- **Q:** A teammate argues that this NHANES table, even if it were properly weighted, could describe Canadian adults. Critique this argument.
    - **A:** It doesn't hold. NHANES is a survey conducted in the United States, so even a representative result would not tell you what is happening in Canada. The data contains no Canadian values. *(01:31:59)*

- **Q:** A report uses the mean and SD to conclude that a variable's distribution is symmetric. Judge whether those statistics support that conclusion.
    - **A:** They don't. The mean and standard deviation cannot tell you anything about skew. To see whether data is skewed left or right, plot the distribution and look at it. *(01:33:46)*

## 15. Asking the AI to interpret results, and overclaiming risks ([Interpretation](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda05-ai-audit-categories.html#interpretation))

*01:36:35–01:46:44*

- **Q:** You have already reviewed your Table 1. You then ask the agent "tell me what you see" without pasting the table in. Judge this approach.
    - **A:** It is a poor approach. The model may write and run its own code that you have not reviewed and base its conclusions on that, or it may give generic statements with placeholders like "X percent". Paste in the actual results you have checked; messy formatting is fine. *(01:37:33)*

- **Q:** The BMI means for the income groups are close together, and each group's mean ± SD overlaps the others. A draft says the high-income group definitely has lower BMI. Assess the claim.
    - **A:** It overclaims. Small gaps are not something you can claim. As a quick eyeball check, if adding and subtracting the SD from a group's mean overlaps the other groups, the difference is probably not enough to claim. That check is not a formal statistical test. *(01:44:05)*

- **Q:** A presentation uses this NHANES classroom table to describe adults today. Critique that use.
    - **A:** It is a serious weakness that could discredit the claim. The dataset may not record the year it was collected, and the data could be 10 to 15 years old. Big changes since then, such as the recent redefinition of US dietary guidance, mean the results describe that time, not today. *(01:45:50)*

## 16. Silent errors: labels, `na.rm`, and the wrong data frame ([Three common beginner mistakes](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda04-descriptive-statistics-claims.html#three-common-beginner-mistakes))

*01:46:44–01:52:29*

- **Q:** Your Table 1 code ran with no red text and produced a clean table. Is it ready for your report? Justify your answer.
    - **A:** Not yet. In class, changing `analysis_df` to `nhanes` gave no error, but low-income mean BMI changed from about 29 to about 25. Check backwards: the label, the function and variable, the grouping variable, and the starting data frame. *(01:49:26)*

- **Q:** Your Table 1 uses `na.rm = TRUE` and reports about 19,000 people, but you never calculated how many you started with. Judge whether that is ready for a supervisor.
    - **A:** It isn't. `na.rm = TRUE` drops missing values, so you need to know how much was missing first. The next question will definitely be "how many people did you start with?", and you should have that calculation ready to show. *(01:47:37)*

- **Q:** You plan to ask the agent to confirm that its own Table 1 code is correct, and then submit. Assess this plan.
    - **A:** On its own it is not enough. It is like having the examinee mark their own exam, which is sometimes fine. You are responsible for whatever you submit, so you must understand everything in it, and you should prompt in small chunks you can review. *(01:51:21)*

## 17. Reproducibility and writing interpretations ([Reproducibility](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda05-ai-audit-categories.html#reproducibility))

*01:52:29–01:59:36*

- **Q:** All your chunks ran fine one at a time during exploration, so you commit and push without restarting R or rendering. Judge whether the work is ready to submit.
    - **A:** It is not proven ready. The graders run your code from your repository, so it must run from top to bottom. Restart R and run everything, or render the document, which starts from a clean slate. Then spot-check that the rendered numbers match what you saw, because a mismatch means something is out of sync. *(01:56:12)*

- **Q:** Because most rows in your Table 1 are middle income, a draft says "most of America is middle income." Assess that statement.
    - **A:** It overclaims. All you can say is that most of your data comes from the middle-income group. Describe only what the descriptive table shows. *(01:58:06)*

## 18. Stewardship: agents can leak your data ([Stewardship](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda05-ai-audit-categories.html#stewardship))

*01:59:36–02:03:35*

- **Q:** You are using the agent on a dataset of your own grades, which may include your student number. It asks permission to run code that reads the whole file. Should you click "allow" by habit, as you can with the classroom data? Justify your answer.
    - **A:** No. The permission prompt is essentially the only safeguard against your data being sent to the model. Agents will run code that reads everything and dumps it as text into the chat. Clicking "allow" is fine for the classroom data, but on your own data you must think about what is being passed in. *(02:00:19)*

- **Q:** A hospital analyst wants to use a public OpenAI or Anthropic model directly on patient data, and plans to just be careful with the "allow" button. Critique this plan.
    - **A:** It is not acceptable. Many hospitals forbid it because data leakage is so easy, and nothing stops you from clicking "allow" anyway. Organisations instead use privately hosted models or agreements with the provider, which security teams set up on the assumption that staff will allow everything. *(02:01:06)*

## 19. Starting a fresh chat: turns, context and cost

*02:08:47–02:12:43*

- **Q:** After a long chat full of side conversations, you type "disregard everything above" and ask the same chat to review your finished analysis. Judge whether this is a sound way to get a review.
    - **A:** It isn't. On every turn the model rereads the whole conversation from the top, so the earlier text is still there, and you have to trust that it really disregards it. Long conversations drift, so do the review in a new chat where side conversations and code it ran on its own can't influence it. *(02:10:35)*

## 20. Using AI as a reviewer with the four audit categories ([The four categories](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda05-ai-audit-categories.html#the-four-categories))

*02:12:43–02:23:45*

- **Q:** To review your analysis, you plan to open a new chat and ask only "what do you think about this analysis?" Recommend whether to use this prompt or a structured one.
    - **A:** Use the structured prompt. Ask for a separate check of correctness, reproducibility, interpretation and stewardship. In class, the generic prompt did an okay job but missed the unsupported "statistically significant" claim. The structured prompt tagged each issue by category, which made the review easier to read. *(02:21:10)*

- **Q:** The AI reviewer flags that a comment says the data is downloaded fresh, but the code reads a local CSV. Must this be counted as an error? Justify your answer.
    - **A:** Not necessarily. The comment and the code disagree, so you have to decide whether that is expected. For example, you may already have a fresh copy and be skipping a slow download while you iterate. The flag is still useful, because comments leave breadcrumbs that let mismatches like this be found. *(02:17:49)*

- **Q:** A document says "differences in BMI across income groups are statistically significant, which shows that income determines BMI," and also says the results are "complete and publication ready." Assess these statements.
    - **A:** Both should be rejected. Statistical significance was never established, and "income determines BMI" is a causal claim that a descriptive, unweighted table cannot support. The results are not publication ready either. *(02:18:44)*

---

- prompt: prompt-recall-5-evaluate.md @ a4a33f4
- prompt-hash: 2db01fac3469
- model: claude-opus-5-5 (requested: opus)
- backend: claude
- inputs: transcript-plaud.md, materials.md
- notes-input: notes-class-main--claude-opus-5-5.md @ 14cf7182623d
- generated: 2026-12-02
