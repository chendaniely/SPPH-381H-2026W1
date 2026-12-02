# Building a cohort, missingness table and Table 1 with an AI agent, then auditing it: review questions, tier 2 — Understand

Date: 2026-10-27

Instructor: Daniel Chen

*Tier 2 of 5: Understand. Explain each answer in your own words before you read it; tier 1 (Remember) covers the facts, tiers 3 to 5 put them to use.*

## 1. Resetting the Codespace and why it broke last week

*00:00:30–00:04:38*

- **Q:** Explain why you must click **Trust Folder and Continue** when a new Codespace loads, and what it means if files stop being colour-coded.
    - **A:** If you click cancel or the X, VS Code enters restricted mode and essentially doesn't trust itself to do anything. Files then don't colour-code properly even when they have the right file type. That missing colour-coding is your sign that the workspace was never trusted. *(00:01:45)*

- **Q:** Why did the Codespace suddenly stop working last week, and why did some students not see the problem?
    - **A:** An extension was updated. Each new container installed the newest versions of everything, and those new versions broke. Students who kept working in an older Codespace were still on the older versions, so they didn't hit the problem. *(00:02:42)*

- **Q:** How does pinning versions in the dev container fix the breakage?
    - **A:** The instructor told the system that builds the dev container to hard-pin the versions that worked on the day he fixed it. A new workspace then reloads those same versions instead of downloading the latest ones every time. *(00:02:42)*

- **Q:** Why was the instructor comfortable letting Claude write the dev container fix even though he didn't know the exact syntax?
    - **A:** The course's point is to think about what needs to be done and then let the LLM do the work. He knew the problem and the outcome he wanted, so he could trust the model to handle the dev container spec without reading its documentation himself. That works only if you can give it the right instructions. *(00:03:41)*

## 2. Rendering with Quarto in the new environment

*00:04:38–00:07:15*

- **Q:** Why did the instructor recommend Typst over LaTeX when rendering to PDF?
    - **A:** LaTeX still works. From the instructor's own experiments, though, Typst supports extras such as emojis and other features in the generated PDF. *(00:05:09)*

- **Q:** Compare how a rendered PDF behaved before the Codespace update with how it behaves now.
    - **A:** Before, clicking the PDF opened it as raw HTML. Now it renders as a normal PDF. A PDF-viewing extension was also installed, so you can view it inside VS Code. *(00:05:09)*

- **Q:** The environment now behaves much as it would on your own computer. Why does the course still use Codespaces?
    - **A:** The main reason is the built-in chat window. It gives you access to an LLM without paying for a subscription to one of the providers. *(00:06:06)*

## 3. The setup chunk and the course's approach to code ([Case Study Data Analysis](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/#case-study-data-analysis))

*00:09:31–00:12:54*

- **Q:** Explain why the setup chunk lists several `candidate_paths` to the NHANES CSV and then keeps only the one that exists.
    - **A:** Different people have things installed in different ways, so the file can sit in different places. Listing all the possible locations and keeping the one that exists is a trick that lets the same code run on differently set-up computers. *(00:09:31)*

- **Q:** Why is it fine to ask the LLM to strip the extra candidate paths out of your own homework copy?
    - **A:** If you work only in Codespaces, you don't need all the alternatives. What matters is the line that loads the NHANES dataset. *(00:10:28)*

- **Q:** In this course, what is the skill being trained, if it isn't typing code?
    - **A:** Knowing what to say: the words for what you're asking for. After that, it is reading the code you get back and spotting where it doesn't match your request or could be improved. *(00:11:04)*

- **Q:** Compare fixing AI-written code by hand with asking the agent to fix it.
    - **A:** Either works. You can edit the code yourself, or give the agent a follow-up statement and let it make the correction. As you get more used to coding, you may write more by hand rather than prompting the LLM constantly. *(00:11:58)*

## 4. First look with `glimpse()` and disguised missing values

*00:12:54–00:19:24*

- **Q:** What does the output of `glimpse(nhanes)` tell you about the dataset?
    - **A:** It is a quick look at basic facts: about 105,000 rows and 18 columns, each column's data type, and the first few values in each column. It also shows what was read in as missing. *(00:12:54)*

- **Q:** Explain the difference between a red `NA` in the R console and an `NA` that isn't shown in red.
    - **A:** A red capital `NA` is a value R has tagged as truly missing. An `NA` that isn't red may be the text string `"NA"`. That means you need to go back to how the file was read, or add a cleaning step that converts `"NA"` strings and empty strings into real missing values. *(00:13:53)*

- **Q:** Why does it matter that missing values are tagged as real `NA` and not as the string `"NA"`?
    - **A:** R's calculations and missingness checks only count real missing values, so mis-tagged ones give wrong counts. You can end up with a table or figure that has two "NA" categories, one real and one fake. Seeing that is your visual cue that a cleaning step was missed. *(00:14:47)*

- **Q:** Why can a value of `99` in a health survey column such as BMI be a missing value and not a real number?
    - **A:** Many health surveys record missingness as a hard-coded number, and a BMI of 99 makes no sense. The codebook from the original source may say that 99 in that column means missing. Without checking it, you might wrongly conclude your dataset has no missing values. *(00:15:42)*

- **Q:** Why doesn't telling an AI to "deal with the missingness" guarantee that all the missing data is handled?
    - **A:** The LLM may not know how missingness is coded in your particular data. It can miss forms such as string `"NA"`s or special codes. You have to look for these yourself. *(00:14:47)*

- **Q:** Why is `glimpse()` not a reliable way to check for missing values?
    - **A:** It just happened to show some missing values in this dataset. `IncomeGroup` has missing values the class knew about from last week, but they don't necessarily show up in the glimpse. *(00:18:21)*

- **Q:** Why does the class bother to tabulate and count what is missing in columns like `IncomeGroup`, `BMI`, education and marital status?
    - **A:** These columns all have missingness, and that missingness has ramifications for how you end up interpreting the data. *(00:18:21)*

## 5. Writing the cohort prompt ([Define the Analysis Cohort](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda03-worked-example.html#define-the-analysis-cohort))

*00:19:24–00:25:39*

- **Q:** Why does a prompt like "Here's my dataset, go filter and analyse it" give poor results?
    - **A:** You'll never really get a good result without guiding the model. You need to say how you want the data filtered and what you are trying to analyse. That is why prompts now contain so many words. *(00:20:20)*

- **Q:** Why describe the dataset in the prompt even though the agent might work it out from file names?
    - **A:** It's always better to describe what you're working with. For a public dataset like NHANES, the model may then give useful feedback, such as commonly used variables or common cohorts, from what others have done. *(00:21:14)*

- **Q:** Explain what the "flipped car dataset" story shows about relying on an LLM's knowledge of a well-known dataset.
    - **A:** Researchers reversed a well-known dataset so that miles per gallon rose with horsepower. The LLM still reported the original relationship. A model may answer from its own training knowledge and not from your data, so be skeptical: code that works isn't necessarily doing things the right way. *(00:22:07)*

- **Q:** Why did the prompt spell out "age is greater or equal to twenty and age is less than eighty inclusive" so carefully?
    - **A:** The detailed wording is there so that you can check whether the data is being filtered correctly. These boundaries are exactly what you'll want to verify in the code that comes back. *(00:23:02)*

- **Q:** Why tell the agent to save the filtered data to a variable called `analysis_df`?
    - **A:** If you don't, it may overwrite the original data frame or choose its own name. Giving it the exact variable name you need keeps the work at least somewhat reproducible. *(00:23:55)*

- **Q:** Why specify that `cohort_counts` should have exactly two rows and name the columns you want?
    - **A:** Otherwise the model starts making up columns. If you want roughly the same results every time, you have to be more verbose in your prompts. *(00:24:46)*

## 6. Causation, survey weights and why missingness comes first ([What "descriptive, unweighted, non-causal" means](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda01-overview-and-goals.html#what-descriptive-unweighted-non-causal-means))

*00:25:39–00:31:19*

- **Q:** Why doesn't a significant result from a fitted statistical model, such as a linear regression, show that one thing causes another?
    - **A:** Statistics, the model or a figure on its own says nothing about causation. Showing causation depends mostly on setting up, developing and executing the experimental design. The model is only the end of that process. *(00:26:37)*

- **Q:** Why does the instructor treat the word "cause" in an interpretation as a big red flag?
    - **A:** Model fitting alone can't establish causality. When an interpretation, from a model or a person, uses "cause", he pretty much stops believing anything else it says, because that claim is not true. *(00:26:37)*

- **Q:** Explain why today's unweighted analysis limits what you can claim.
    - **A:** Survey weights are part of the survey design, and the design is what lets the numbers be calculated accurately. Leaving out the weights moves the results further from what the survey was designed to measure. Even by the end of today's analysis, you can't say one thing causes another. *(00:27:33)*

- **Q:** Compare the order of work the textbook recommends with the instructor's own way of working.
    - **A:** The textbook says to do the missingness check first, which he calls a good rule of thumb. He often gets to a model or figure quickly just to make sure the code works, then goes back and checks each step. How he explores isn't the order he presents things in, and the missingness check still gets done. *(00:28:31)*

- **Q:** Why should you look for a pattern in which values are missing?
    - **A:** Statistics rely heavily on the data being collected randomly. When you spot-check the missing rows, you shouldn't be able to find a pattern in why a value is missing. If you can, something weird is happening. You might decide not to use that variable, or you must attach a big caveat to any finding about it. *(00:30:24)*

## 7. Reading the agent's code ([Counting missingness](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda02-cohort-and-missingness.html#counting-missingness))

*00:31:19–00:39:43*

- **Q:** Why add a line to the prompt asking the model to write tidyverse code?
    - **A:** Otherwise you may get code that does the right thing in a different style, full of square brackets and dollar signs, when you only know `filter()`. When you save your work, you want code that is maintainable and understandable to someone else, not just correct. *(00:32:17)*

- **Q:** Explain why `Age > 20` and `Age >= 20` give different cohorts, and why this is an easy mistake when dictating a prompt.
    - **A:** "Greater than 20" leaves out every 20-year-old, while "greater or equal" keeps them. The same applies to the upper bound. If you speak loosely, for example "age greater than twenty", the code can capture something different from what you meant. With numeric filters, check that the code captures exactly what you want. *(00:34:04)*

- **Q:** How does the agent's missingness code count the missing values in each column?
    - **A:** It goes across the columns and asks, for each value, whether it is missing. That gives `TRUE` or `FALSE`. Summing them counts each `TRUE` as 1 and each `FALSE` as 0, so the sum is the number of missing values. *(00:35:56)*

- **Q:** Why should a `select()` at the start of the agent's missingness code make you pause?
    - **A:** The first thing the code does is choose which columns to look at. If a column you care about isn't there, that's your visual cue to ask whether this is what you want. *(00:35:01)*

- **Q:** Compare pasting the same prompt into the Claude desktop app with using the agent inside the editor.
    - **A:** The desktop chat can't see your files or data, so it guessed names like `Age` only because NHANES is a common dataset. It was possibly hallucinating the right answer, and on a private company dataset it might just invent column names. You also have to copy and paste the code back yourself, which the agent avoids. *(00:38:46)*

## 8. Verifying the agent's claims, and your own

*00:39:43–00:43:30*

- **Q:** The agent said rows with missing age were dropped "since filter discards NA conditions". What does that claim actually mean for `analysis_df`?
    - **A:** Only rows where age couldn't be evaluated were dropped. Missing values in the other columns are still in the data. The filter on `Age` doesn't remove all missingness. *(00:39:43)*

- **Q:** Why does the instructor say he distrusts his own thinking as well as the AI's code?
    - **A:** The AI doesn't always write code the way he is thinking. His own reasoning or code could also be wrong in some way. So he confirms his own work, for example checking after an age filter that no 19s or `NA`s remain. *(00:41:37)*

- **Q:** Why ask the agent a follow-up when one of its statements is ambiguous?
    - **A:** A statement such as "no missing values" could mean none in `Age` or none in the whole data frame. It's totally okay to ask, and over time you'll be able to write your own code to prove the answer to yourself. *(00:41:37)*

- **Q:** How has the way the instructor writes checks changed now that agents write the code?
    - **A:** His old analysis code was full of hand-written checks, such as confirming an age filter left no 19s or `NA`s. Now he mostly writes the check into the prompt, has the agent generate the code, and then runs and checks that code too. *(00:43:30)*

- **Q:** Why is "how would you convince yourself, or me, that this worked?" an important question now?
    - **A:** The code gets written for you, so the work is assessing whether it did exactly what you expected. You should never just assume it did. *(00:42:32)*

## 9. Cohort counts and flow diagrams ([Documenting the cohort in code](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda02-cohort-and-missingness.html#documenting-the-cohort-in-code))

*00:43:30–00:47:21*

- **Q:** Why must you document how many rows remain after each step, such as the drop from about 105,000 to about 57,000 after the age filter?
    - **A:** Every step up to "here's the data I'm actually analysing" must be documented, especially in health research. This is what flow diagrams show: how many were in the group, how many left at each filter, why, and how many remain. *(00:44:26)*

- **Q:** Why do you report a count for each inclusion and exclusion criterion in a clinical study?
    - **A:** People need to know, for example, how many people in the study had a comorbid condition. Reporting counts at each criterion shows what you started with and what came out at each step. *(00:46:21)*

- **Q:** How should you interpret a very large drop at one exclusion step?
    - **A:** If, say, 60% are excluded at one step, that may be expected or may be a path to investigate. If the criteria leave almost nobody to analyse, that should trigger a review of why it happened. *(00:46:21)*

- **Q:** Explain the difference between counting rows and counting unique IDs when you count people.
    - **A:** Counting rows assumes each row is one person. If it isn't, you may need to process the data so rows can be counted that way, or count the number of unique IDs instead. *(00:47:21)*

- **Q:** Why should you write down the reason for a restriction like ages 20 to 80?
    - **A:** There may be a rationale, for example it's the group you care about, or you're building on research that used that range. Whatever the reason, you need to document it, especially in health research. *(00:44:26)*

## 10. Planning documents are context for the AI

*00:49:40–00:52:04*

- **Q:** Why does the course ask you to write so many planning documents?
    - **A:** When the agent reads them, they give it background on what you're doing, why, and your research question. The technical term is context: what the model knows about what you're trying to do. *(00:51:07)*

- **Q:** Why should you update your planning documents when your project changes direction?
    - **A:** Otherwise the model keeps reading old, outdated information during later conversations and analysis. You can tell it "that was a dead end, I'm going this direction now, please update my planning document", then review what it changed. *(00:50:10)*

- **Q:** Why has the instructor sometimes deleted an out-of-date planning document, even though the course doesn't suggest doing so?
    - **A:** Deleting it means the model can't read it in and act on something out of date. *(00:51:07)*

- **Q:** How does good context help when you ask the model for ideas?
    - **A:** With enough context, it can give better suggestions when you ask about other directions to look into or other variables that might be of interest. *(00:52:04)*

## 11. Reading the missingness table and checking denominators ([Missingness Check](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda03-worked-example.html#missingness-check))

*00:52:04–01:00:14*

- **Q:** How do you read the zeros and percentages in the missingness table, such as about 2% for `BMI`, about 10% for `IncomeGroup` and 0 for `Age`?
    - **A:** Each value is the share missing in that column, which may or may not be a problem. A zero says there are no missing values in that column. That confirmed what the instructor had only checked by eye for `Age`. *(00:52:04)*

- **Q:** Why can't you add the missing counts for `BMI` and `IncomeGroup` to find how many rows are missing either one?
    - **A:** The table counts missing values in each column on its own. A row can be missing in both BMI and income group, so the total isn't the sum of the two columns. That joint information doesn't come from this table. *(00:53:02)*

- **Q:** Explain why using `nhanes` instead of `analysis_df` as the denominator would make the missing percentages roughly half as large.
    - **A:** A percentage is a numerator over a denominator times 100. The age filter removed about half the rows, so dividing the cohort's missing count by the full `nhanes` row count roughly halves every percentage. The code wouldn't error. *(00:55:07)*

- **Q:** Why is a one-word mistake like a wrong denominator easy to miss in AI-generated code?
    - **A:** Prompts can return code in very large blocks, and a one-word difference gets lost in all that generated code. Your responsibility is to know how the percentage should be calculated and check that the numerator and denominator are right. *(00:55:07)*

- **Q:** Why check denominators even if a strong model like Sonnet rarely gets them wrong?
    - **A:** Not everyone has access to Claude models. A model running on your local computer is probably not as smart and might make the mistake. Different models behave differently, so you still have to review what's happening. *(00:56:03)*

- **Q:** Why might an agent add a `select()` step you never asked for?
    - **A:** So many examples in its training data filter on certain columns that it may add a placeholder `select()` in case you need other variables. In this class it selected columns because the prompt asked for them, but you should notice when it does this unasked. *(00:57:00)*

- **Q:** Explain how flipped labels can appear in a table without any error.
    - **A:** When you hand-edit something small, such as swapping the order, it's easy to flip the numbers but not the labels. The code doesn't error, but the labels are now wrong. Much later you might make a completely backwards statement. *(00:59:29)*

## 12. What a Table 1 is, and prompting for one ([Table 1-Style Summary](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda03-worked-example.html#table-1-style-summary))

*01:00:14–01:07:55*

- **Q:** What is someone asking for when they ask for a "Table 1" in health research?
    - **A:** They want to know who is actually in your study. In other words, they want the demographic breakdowns for the group you care about. *(01:00:14)*

- **Q:** Explain what a package like `tableone` adds beyond your own Table 1 calculation.
    - **A:** It formats the table to look nicer, in the standard demographics layout used in many health research papers. You can do the calculation first, then give the model the package's documentation and ask it to make the table prettier. *(01:00:58)*

- **Q:** Why name the starting data frame, `analysis_df`, in the Table 1 prompt, and how might you notice if the agent used the wrong one?
    - **A:** Otherwise it might use the full original NHANES dataset. You might notice because the minimum, maximum or average ages look odd or differ from what you expect. *(01:02:29)*

- **Q:** Why include "unweighted" in the prompt when experienced analysts would assume it anyway?
    - **A:** Experienced analysts would assume it because there's no weight column and nothing is being weighted. It's included so that you, the student, understand and are reminded that the analysis is unweighted. *(01:05:17)*

- **Q:** Why does the prompt ask for `na.rm = TRUE` in the summary statistics?
    - **A:** Summary statistics should count only the people who have values. People often add it only after the first table comes back full of `NA` values. *(01:06:16)*

- **Q:** If you ask for a breakdown by income group, why should you expect to see `group_by()` in the generated code?
    - **A:** You want the summary calculated for each unique value of income group, which is what `group_by()` with `summarise()` does. Guessing what the code should contain gets easier as you grow more familiar with code. *(01:06:16)*

- **Q:** Why does the instructor compare writing a prompt to an instructor writing homework instructions?
    - **A:** It's always a good idea to tell the model your final goal and then give as much detail as you can on how to reach it. That is what an instructor tells a student about what to do and how to get the points. *(01:04:22)*

## 13. Where the agent edits, the `mean_sd()` helper, and `.by` versus `group_by()`

*01:07:55–01:16:46*

- **Q:** Why pay attention to where in the document the agent inserts its changes?
    - **A:** One request can make several changes across the document. For example, it might add a "drop any row with a missing value" line up at the top, near the age filter, and not just where you're working. *(01:08:49)*

- **Q:** Why is it dangerous to drop all rows with missing values at the very top of the document?
    - **A:** Every later missingness table then shows zeros. You can no longer document where rows were lost or which columns were problems because of missingness. When you are describing how your data was processed, you need to record how many rows are dropped as you go. *(01:09:46)*

- **Q:** Explain how the pregnancy example shows that some missingness is expected and worth checking.
    - **A:** About half of a pregnancy column may be missing because the data is roughly half male, so that missingness makes sense. Checking whether there are any pregnant men tells you whether you have a coding problem or a real case. *(01:09:46)*

- **Q:** How does `sprintf("%.1f (%.1f)", ...)` in the `mean_sd()` helper produce its output?
    - **A:** `%.1f` formats a number with one decimal place. The format string puts the mean first and the standard deviation in parentheses after it. *(01:14:03)*

- **Q:** Why is the output of `mean_sd()` a character string and not a number, and why might you calculate the mean and SD separately first?
    - **A:** It joins two numbers in a specific text format. Keeping the mean and SD in separate columns lets you look at them first, or plot the mean with error bars. You can then build the formatted summary table afterwards. *(01:15:51)*

- **Q:** Compare grouping with a `.by` argument inside `summarise()` with using `group_by()` followed by `summarise()`.
    - **A:** Both do the grouping. The instructor had never written it the `.by` way. When he asked "Can you use group by for income?", the agent moved the `.by` into a `group_by()` statement. You can ask for the style you've learned, because code that works isn't necessarily written the way you want it. *(01:12:38)*

## 14. Write down what you expect, and use `na.rm` deliberately

*01:16:46–01:21:01*

- **Q:** Why is alphabetical order wrong for `IncomeGroup` in the Table 1?
    - **A:** Alphabetical order doesn't make sense for income groups. They should be sorted by their actual values, low to high or high to low. *(01:16:46)*

- **Q:** Why write a comment saying what result you expect, such as "three income groups, so three rows"?
    - **A:** Writing the expected result lets a surprise tell you something is wrong. Missing income was already filtered out, so three rows are expected. A fourth row suggests something in `group_by()` or `summarise()` is still counting missing values. *(01:18:24)*

- **Q:** Why should none of the Table 1 summary values come back as `NA`?
    - **A:** The code explicitly sets `na.rm = TRUE`. That line has consequences for what the results look like. *(01:18:24)*

- **Q:** Explain why the instructor sometimes leaves out `na.rm = TRUE` on purpose when the data is supposed to be clean.
    - **A:** If he doesn't expect missing values, an `NA` in the output is a deliberate trigger telling him that something changed earlier in the code, such as a removed cleaning step. He wants code that signals when results go against what he's thinking. He doesn't even trust himself, let alone an AI. *(01:20:10)*

## 15. Reading Table 1: N, mean and SD ([When to prefer mean(SD) vs median(IQR)](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda04-descriptive-statistics-claims.html#when-to-prefer-meansd-vs-medianiqr))

*01:21:01–01:26:41*

- **Q:** Interpret the low-income row of the Table 1: mean BMI 29.4, mean age 47.4 and age SD 18.1.
    - **A:** Low-income has the highest mean BMI. Its average age is 47.4, the centre, and the SD of 18.1 describes how spread out the ages are around that centre. That spread is higher than in the high-income group. *(01:21:44)*

- **Q:** Explain standard deviation using the instructor's comparison of undergraduates with master's students.
    - **A:** Undergraduates in this class probably average around 20 with a narrow spread. His master's students are older on average with a much bigger spread, because some have just graduated and others have been out of school for many years. SD measures that spread of possible values. *(01:22:42)*

- **Q:** Why does the Table 1 report N plus mean (SD) for BMI and age, broken down by income group?
    - **A:** This is the standard reporting people expect in health analytics papers: N and mean (SD) for continuous variables, by the group of interest. Income group is the breakdown because the final research question cares about income group. *(01:24:38)*

- **Q:** Why might you report the median instead of the mean, and what does that choice signal to a reader?
    - **A:** With massive outliers, such as Vancouver house prices ranging from under a million to many millions, the median is the better summary. Reporting a median hints to the reader that outliers are present, which is why you made that choice. *(01:25:08)*

- **Q:** Why should an analyst calculate both the mean and the median even if only one goes in the report?
    - **A:** Someone will often ask for the other one, for example "can you also report the mean?" As an analyst you should have that calculation ready even if it isn't in the final report. *(01:26:02)*

## 16. Reordering income groups with a factor

*01:26:47–01:31:09*

- **Q:** When asked to sort the income groups, why did the agent run code that printed the counts of `IncomeGroup`?
    - **A:** The agent can read the code, but it doesn't know the actual values in your data. It has to print them to the screen and read them back. *(01:28:19)*

- **Q:** How did the agent put the income groups in a meaningful order, and what in its code tells you it's on the right track?
    - **A:** It used `mutate()` to set `IncomeGroup` as a factor with levels low, middle, high. A factor is how R defines a categorical variable with an ordering. Seeing `factor` and `mutate()`, which modifies an existing column, is your visual cue that it's doing the right thing. *(01:29:16)*

- **Q:** Why make changes in small, specific steps and not in one big prompt?
    - **A:** Long blocks of code are harder to review, especially if you aren't used to reading code. Specific prompts give you fewer lines to run, explore and understand. *(01:30:12)*

## 17. What each statistic claims ([The five common statistics](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda04-descriptive-statistics-claims.html#the-five-common-statistics))

*01:31:09–01:36:35*

- **Q:** Explain what the N in a Table 1 row can claim and what it cannot.
    - **A:** It only says how many people in this dataset have, for example, the value low income. It cannot say whether they represent the actual low-income population. That needs survey weights, an understanding of how the data was collected, and analysis of who is missing. *(01:31:09)*

- **Q:** Why couldn't these NHANES results describe Canada even if they were properly weighted?
    - **A:** NHANES is a national survey conducted in the United States. Even a representative result would not tell you what is happening in Canada. *(01:31:59)*

- **Q:** Why can't the mean and standard deviation tell you whether a variable is skewed?
    - **A:** The mean gives the average and the SD gives roughly the plus-or-minus width. Neither shows whether values pile up on one side. The instructor expects class ages to have a slight skew because most students are juniors or seniors, and you can't see that from these two numbers. *(01:32:53)*

- **Q:** How do you check for skew, and why does it matter for later analysis?
    - **A:** Plot the distribution of the variable, as in last week, and see whether it's skewed left or right. Depending on what you find, some statistical methods you might use later could be ruled out. *(01:33:46)*

- **Q:** What does comparing the mean with the median tell you?
    - **A:** If they are roughly the same, you probably don't have outliers. If the mean differs from the median, that's a visual cue that there are outliers in the data. *(01:35:11)*

- **Q:** Explain what the IQR describes.
    - **A:** The interquartile range shows where the bulk, the middle 50%, of your data lies. It gives a range for the general bulk of the values. *(01:36:04)*

## 18. Asking the AI to interpret results, and overclaiming risks ([Interpretation](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda05-ai-audit-categories.html#interpretation))

*01:36:35–01:46:44*

- **Q:** Why paste the actual results into the prompt when you ask a model to interpret them?
    - **A:** Otherwise the model writes its own code to recompute the numbers, code you haven't reviewed, and bases its conclusions on that. If you already have the table you're looking at, paste it in. Messy formatting doesn't matter. *(01:37:33)*

- **Q:** Interpret what happened when the instructor asked what the table could honestly claim without pasting the table in.
    - **A:** The model only gave general guidance with placeholders like "X percentage". It had no access to the actual numbers, so it couldn't make any claims about this data. *(01:38:28)*

- **Q:** After the table was pasted in, how did the model's answer change, and why?
    - **A:** It used the actual values in its statements, because it was given them directly. Its claims only described what the dataset contains and did not infer anything about the general population. *(01:41:18)*

- **Q:** Why be careful when a model generates its own code to see results you have already checked?
    - **A:** It can't see your console output, so it has to run code and print the results for itself. That code may not be exactly the code you just reviewed. *(01:41:18)*

- **Q:** Why ask the model what common mistakes or misstatements people make about this kind of data?
    - **A:** It stops you from making those claims yourself. It also prepares you to spot them when others present, so you can ask why they believe they can make a population-level claim. *(01:43:07)*

- **Q:** Why can't you claim that the high-income group has a lower BMI from the Table 1 means?
    - **A:** The BMI means are close together relative to their spread. The instructor's quick eyeball check of adding and subtracting the SD from each mean suggests the gap isn't enough to claim a difference. That is only quick stats in your head, not an actual statistical test. *(01:44:53)*

- **Q:** Explain how the number of people in a study affects whether small differences between groups can be detected.
    - **A:** With enough people, say five million, you can detect really small differences between groups. Even then, the spread across the population is usually big enough that it won't really happen. Small differences are not something you can claim. *(01:44:53)*

- **Q:** Why does not knowing when the data was collected undermine claims about the population?
    - **A:** The data might be 10 to 15 years old. Even a population claim would only apply to that year, and much has changed since. For example, the United States recently redefined its nutritional guidance. *(01:46:44)*

## 19. Silent errors: labels, `na.rm`, and the wrong data frame ([Three common beginner mistakes](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda04-descriptive-statistics-claims.html#three-common-beginner-mistakes))

*01:46:44–01:52:29*

- **Q:** Why can copy-pasting rows in a summary table produce wrong labels?
    - **A:** When you move things around, such as swapping age and BMI or adding a row, the column names may no longer match. Check that each label matches the variable or function actually being calculated. *(01:46:44)*

- **Q:** Why must you know your missing counts if your summary uses `na.rm = TRUE`?
    - **A:** `na.rm = TRUE` drops missing values. If you report "19,000 people", the next question will be how many you started with. You should have that calculation ready to present. *(01:47:37)*

- **Q:** Interpret the change when the Table 1 code used `nhanes` instead of `analysis_df`: low-income mean BMI fell from about 29 to about 25.
    - **A:** The full dataset includes younger people, who probably weigh less, so the means dropped. One small word change completely changed the results and their interpretation. No error appeared. *(01:49:26)*

- **Q:** Why might a model put the wrong data frame into code, especially late in a session?
    - **A:** If a chat window stays open a long time and covers many topics, the model can get confused about what you're asking for. It may slip in the wrong variable. *(01:50:24)*

- **Q:** How do you work backwards to confirm a Table 1 number is calculated correctly?
    - **A:** Check that the label is right and that the right function is applied to the right variable. Then check the grouping variable and the starting data frame. A wrong starting data frame is an easy mistake that won't error. *(01:49:26)*

- **Q:** Why isn't asking the model to confirm its own code enough?
    - **A:** It's like having the examinee check their own exam. That is sometimes okay, but you are responsible for whatever you output. So you should understand everything, which is why you prompt in small chunks you can review. *(01:51:21)*

## 20. Reproducibility and writing interpretations ([Reproducibility](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda05-ai-audit-categories.html#reproducibility))

*01:52:29–01:59:36*

- **Q:** Compare the two things the instructor says to track: correctness and reproducibility.
    - **A:** Correctness asks whether the code does what you expect: counting or dropping missing values, using the right dataset and grouping variable, and reporting the right thing in the right place. Reproducibility asks whether the code you've generated runs on its own. *(01:52:29)*

- **Q:** Why does quick, AI-assisted exploration create a reproducibility problem?
    - **A:** You go off on tangents. Some code ends up only in the chat, some in the report, and some is code you don't want to keep. *(01:53:18)*

- **Q:** Why must your code run from top to bottom for this course?
    - **A:** After you stage, commit and push, the graders run your code from your repository. The model in the chat can't check that for you. *(01:54:17)*

- **Q:** Why does rendering the document prove that the code runs top to bottom?
    - **A:** Rendering runs all the code cells from top to bottom starting from a clean slate. Code you ran by hand might not be in sync. *(01:55:14)*

- **Q:** Why spot-check that the numbers in the rendered report match what you saw interactively?
    - **A:** Hand-run code can drift out of sync, for example through unsaved edits, an undo, or code run while rendering. A mismatch hints that something is out of sync, which may or may not be expected. *(01:56:12)*

- **Q:** Explain the difference between saying "most of our data comes from the middle income group" and "most of America is middle income".
    - **A:** The first describes where your data comes from, which is all a descriptive table can support. The second is a population claim you cannot make. Don't overclaim from basic summary statistics. *(01:58:06)*

## 21. Stewardship: agents can leak your data ([Stewardship](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda05-ai-audit-categories.html#stewardship))

*01:59:36–02:03:35*

- **Q:** Why is the agent's "can I run this code?" prompt so important?
    - **A:** In class the agent ran code that read the raw dataset. That permission prompt is pretty much the only safeguard against your data leaking to the model. Nothing stops you from clicking "allow" anyway. *(02:00:19)*

- **Q:** Why do hospitals often not let staff work directly with OpenAI or Anthropic models?
    - **A:** It's very easy for data to be sent to the model. Organisations instead use closed or locally hosted versions, or agreements that the provider won't train on their data. Even then, it comes down to how much you trust the provider. *(02:01:06)*

- **Q:** Why are workplace AI setups usually configured by a security team, not left to individual staff?
    - **A:** The security team doesn't trust staff to say no. They assume people will just allow everything. *(02:02:01)*

- **Q:** Why think carefully before letting an agent analyse your own data, such as your school grades?
    - **A:** The data may contain your student ID. These models will run code that reads everything or dumps the data as text so it can do the analysis. You have to keep in mind what is actually being passed in. *(02:02:31)*

## 22. Prettier tables: `kable()`, Great Tables and `tableone`

*02:04:34–02:08:47*

- **Q:** Why use `kable()` from knitr on a summary table in a Quarto document?
    - **A:** The final output is a PDF or HTML document. `kable()` takes a data frame and makes a formatted table, so you aren't looking at raw R output. *(02:06:20)*

- **Q:** Compare `kable()` with the Great Tables package.
    - **A:** `kable()` is a very simple function. It tries its best with many columns, but your mileage will vary. Great Tables is for when you want a table to look very pretty. *(02:06:20)*

- **Q:** Why might you need to reshape your data before using the `tableone` package, and how can an LLM help?
    - **A:** Its function assumes your dataset has a particular format. You can give the model the package's documentation and ask it to generate a Table 1 from your results, which is a good starting prompt. *(02:07:47)*

## 23. Starting a fresh chat: turns, context and cost

*02:08:47–02:12:43*

- **Q:** How does a model handle each turn of a conversation, and why does that make long chats drift?
    - **A:** On every turn, any model re-reads the whole conversation from top to bottom. It doesn't actually remember anything. A long conversation that mixes unrelated questions feeds all of that back in each time, so the answers drift. *(02:10:35)*

- **Q:** Why doesn't typing "disregard everything above" reset a conversation?
    - **A:** The model still re-reads the earlier text and then has to disregard it. Whether it actually follows that instruction is a question of trust. *(02:10:35)*

- **Q:** If you pay per token, why should you start a new chat for each new topic?
    - **A:** Every turn, you pay for the model to re-read the whole conversation again. A long conversation therefore costs more on every turn. *(02:10:35)*

- **Q:** Why do a review of your finished analysis in a new chat?
    - **A:** You don't want the model re-reading all your side conversations, or code output it ran on its own, while it judges what you've actually written. *(02:12:00)*

## 24. Using AI as a reviewer with the four audit categories ([The four categories](https://ehsanx.github.io/HDSx/weeks/week07-eda-ai-audit/eda05-ai-audit-categories.html#the-four-categories))

*02:12:43–02:23:45*

- **Q:** What is a context window, and why does it matter when you start a review?
    - **A:** It is how much information the model can hold in its current working memory. For a review, you don't want all the earlier history taking up that context, so you start a new chat. *(02:12:43)*

- **Q:** Why is an AI review useful even after you've checked your own work?
    - **A:** It reads everything and checks consistency. For example, it can see that your prose claims ages 20 to 80 while the final code, after all the changes, doesn't meet that. It works well as another sequence of checks after your own pass. *(02:14:36)*

- **Q:** Interpret the review finding that a column labelled SD was calculated with `var()`.
    - **A:** The label and the computation disagree. The code computes the variance with the wrong function, while the table claims to show a standard deviation. *(02:15:31)*

- **Q:** Why was `na.omit()` at the top of the flawed document flagged, and how does it relate to the instructor's habit?
    - **A:** It dropped all missing values at the start, so any later missingness calculation would show zeros. He expects missing values and wants code that shows them until a specific, explicit section says they are being dropped. *(02:17:19)*

- **Q:** The review found a comment saying the data would be downloaded fresh while the code read a local CSV. Why are such comments useful even when the mismatch is fine?
    - **A:** You decide whether the mismatch is expected. Perhaps you already have a fresh copy, or downloading takes too long while iterating. Comments act as breadcrumbs that remind you why something was done, or that you forgot to do it. *(02:17:49)*

- **Q:** Why was the sentence "differences are statistically significant, which shows that income determines BMI" flagged?
    - **A:** It makes a causal claim ("income determines BMI") that a descriptive table can't support. Statistical significance was never established. *(02:18:44)*

- **Q:** Compare the structured four-category review prompt with a generic "what do you think of this analysis?"
    - **A:** The generic prompt did an okay job, but it missed the unsupported "statistically significant" claim. Asking for correctness, reproducibility, interpretation and stewardship separately points the model at specific things. The more specific your prompt, the better the review. *(02:21:10)*

- **Q:** Why does structuring your request produce a more useful review?
    - **A:** More structure in gives more structured output. The review tagged each comment by category, which made it easier to read and to put its results in context. The instructor asks his email model to group summaries by inbox for the same reason. *(02:22:07)*

---

- prompt: prompt-recall-2-understand.md @ a4a33f4
- prompt-hash: 11fa82d241b9
- model: claude-opus-5-5 (requested: opus)
- backend: claude
- inputs: transcript-plaud.md, materials.md
- notes-input: notes-class-main--claude-opus-5-5.md @ 14cf7182623d
- generated: 2026-12-02
