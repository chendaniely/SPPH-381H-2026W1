# Course introduction, reading R code and loading the NHANES data: review questions, tier 5 — Evaluate

Date: 2026-09-15

Instructor: Daniel Chen

*Tier 5 of 5: Evaluate. Decide and justify your verdict before you read the answer; the criteria are the ones given in class.*

## 1. Welcome and the course philosophy

*00:00:00–00:04:41*

- **Q:** An AI assistant writes R code for your analysis, and the code runs from top to bottom without a single error. Judge whether that is enough to call the code correct.
    - **A:** No. Running without errors is not the standard. The course's main thesis is that just because code runs doesn't mean the code is correct, so you still have to read and check what it does. *(00:04:41)*

- **Q:** A classmate's whole prompt to an AI assistant is "Analyze this dataset." Assess whether this is a good way to work with the model.
    - **A:** It is a weak prompt. The model can produce some kind of analysis, but you get much better results when you guide it toward what you specifically want to see. You also have to tell it what you do not want it to do. Giving that guidance takes subject knowledge, and that knowledge is what this course builds. *(00:03:46)*

## 2. Protecting data when you work with AI

*00:13:00–00:15:43*

- **Q:** You work at a hospital and your code is failing. You plan to paste one real row of the patient dataset into an AI assistant so it can see what the data look like. Judge this plan.
    - **A:** Don't do it. In a hospital dataset a single row can represent a real person with individual identifiers, so you must not put an actual row of data into the model. Describe the data instead: give the variable names and some example values. *(00:13:42)*

- **Q:** You ask an AI assistant to generate a fake dataset with the same column names as your real data. Then you paste rows of that fake data into your prompts while you ask for help. Defend or critique this approach.
    - **A:** This approach is sound and is what the instructor recommended. The fake data don't need to match your real distributions, because they only need to let you run code. Since the rows are not real, you don't have to worry about pasting actual information. *(00:14:38)*

## 3. R, the tidyverse, and loading packages with `library()`

*00:24:17–00:32:30*

- **Q:** A teammate finds a useful function and copy-pastes it into each of the five scripts that need it, instead of loading it from a shared package. Critique this choice.
    - **A:** It is a poor choice. If the function ever has to change, you must remember to make that change in five or six different places. Loading shared code with `library()` means one change applies everywhere the code is used. *(00:31:45)*

## 4. Data file formats: CSV, TSV and fixed-width

*00:37:15–00:42:28*

- **Q:** You need to share a dataset with collaborators who use different software. Decide between sending an `.xlsx` Excel file and a `.csv` file, and justify your choice.
    - **A:** Send the CSV. It is a plain-text file that any computer can open without installing anything, which makes it very portable. An Excel file assumes the reader has a special tool that can read Excel files. *(00:38:08)*

## 5. Looking at a CSV by hand, and why to stop using Excel for analysis

*00:45:48–00:51:30*

- **Q:** Your data spreadsheet has rows coloured green and red to mark good and bad values, and a quick `=` average typed off to the side of the data. You plan to load this file into R as it is. Assess the plan.
    - **A:** The file is not ready to load. The colour coding is not encoded when the data are loaded, so that information is lost. The side calculation will be loaded as part of a row, which contaminates the dataset with missing values and a mystery number. *(00:50:08)*

- **Q:** Your data come as one Excel workbook with several sheets. A classmate suggests saving each sheet as its own CSV file before you work with the data in code. Judge the suggestion.
    - **A:** It is a good suggestion. Loading an Excel file in code means naming both the file and the sheet, and typing the sheet name correctly. With one CSV per sheet you know what to load right away, and the data stay flat, transparent and easy to find. *(00:49:12)*

## 6. Running `library(tidyverse)` live: typos, red text and conflicts

*00:58:47–01:08:37*

- **Q:** After running `library(tidyverse)`, a student sees red text with ✖ symbols listing `dplyr::filter() masks stats::filter()`. They decide their setup is broken. Judge their conclusion.
    - **A:** The conclusion is wrong. Not all red text in R means something went wrong, and the ✖ lines are a routine message. That message lists the tidyverse conflicts so you know that `dplyr`'s `filter()` now takes precedence over the built-in one. *(01:01:05)*

- **Q:** An AI assistant returns R code to subset a dataset in a notation you have never seen in class. Decide whether to use it unchanged or to re-prompt the assistant.
    - **A:** Re-prompt it. The assistant may have written base R, which looks very different from what the class teaches. Ask it to write the code in tidyverse syntax, so you get code in the style you have learned to read. *(01:01:59)*

## 7. Assignment and printing the data

*01:08:37–01:12:46*

- **Q:** A classmate writes `nhanes_spine = read_csv(nhanes_path, show_col_types = FALSE)` instead of using `<-`. Judge whether this is an error.
    - **A:** It is not an error. The instructor said that if `=` makes more sense to you, you can type it, because it does the same assignment as `<-`. He ran this exact line in class. *(01:11:24)*

## 8. `glimpse()` and data types

*01:12:46–01:18:32*

- **Q:** `glimpse()` on a newly loaded dataset shows the BMI column as `<chr>`, although most of the values look like numbers. A teammate wants to go ahead and average BMI. Assess whether the column is ready for that.
    - **A:** It is not ready. A column you expect to be numeric showing up as `<chr>` means that somewhere a value is not a number. One example is someone typing "missing" instead of leaving the cell blank, which turns the whole column into text. Find what is throwing the column off before you analyse it. *(01:17:34)*

- **Q:** To fix a numeric column that loaded as text, a teammate plans to use a setting that treats every non-number as missing, without looking at what those values are. Critique the plan.
    - **A:** The plan is risky. Settings like that exist, and sometimes they are what you want. But sometimes the word in the cell actually means something else, so you have to look at it before turning it into missing. *(01:17:34)*

## 9. File and folder names for coding

*01:18:32–01:20:53*

- **Q:** A student stores their project data in a folder named `My Health Data` and keeps the capital letters because they look nicer. Critique this naming for coding work.
    - **A:** It is a poor naming choice for code. Once you type paths, capitalisation matters: `Data` and `data` are different folders, so one wrong letter means the file isn't found. Spaces are also problematic. Coders use all-lowercase names with dashes or underscores, because being able to load data easily matters more than looking pretty. *(01:19:28)*

## 10. Missing-value codes and the NHANES dataset

*01:23:50–01:28:06*

- **Q:** In a survey dataset, some BMI values are exactly 99. A teammate wants to keep them in the average because they are valid numbers. Judge this decision.
    - **A:** Don't keep them. A BMI of 99 does not make sense, which is a cue that something is odd about the number. In survey data, values like 99, 98 and 88 are often codes for kinds of missingness, so check the codebook first. *(01:25:13)*

- **Q:** A teammate proposes recoding every missing-value code (99, 98, 88) to `NA` straight away, for every study you do. Assess the proposal.
    - **A:** It is not always right. Surveys keep these codes so that the information about why a value is missing is not lost, for example 98 meaning the person refused. Whether you collapse them all to `NA` depends on your study, since you might care why something is missing. *(01:25:13)*

## 11. AI-style path finding: `file.exists()`, vectors and subsetting

*01:34:24–01:46:38*

- **Q:** AI-written loading code ends with `candidate_paths[file.exists(candidate_paths)][1]`, even though only one path exists. A classmate says the final `[1]` is pointless and should be deleted. Judge their argument.
    - **A:** The `[1]` is worth keeping. There is a chance the check returns two files, and `read_csv()` only knows how to load one CSV at a time. Taking item one guarantees a single path. The `[1]` is extra, but it is not doing anything harmful. *(01:43:44)*

- **Q:** A student does most of their analysis in Excel and uses R for only one step, saving to CSV between the two tools. Judge whether this is an acceptable way to work.
    - **A:** It is acceptable. The instructor worked exactly this way when he started, using R for a single pivoting step and Excel for the rest. The part done in R tends to grow over time. *(01:45:40)*

## 12. Conditional checks with `if` and `stop()`

*01:46:38–01:50:50*

- **Q:** AI-written code wraps `stop("Could not find examples/nhanes-equity/data/nhanes_equity_v6.csv")` in `if (is.na(nhanes_path))`. A teammate says to strip out this check because R's own "file not found" error is enough. Judge their recommendation.
    - **A:** Keep the check. A custom message that names exactly which file could not be found, and where, is much clearer than a generic "file not found". The instructor called writing tests like this a good habit for you, not only for the LLM. *(01:39:56)*

- **Q:** A student submits code that an AI assistant filled with checking code, and the student cannot explain why any of the checks are there. Assess whether this meets the course's standard.
    - **A:** It does not meet the standard. The instructor said that student code like this makes him think the student didn't learn anything. Using an LLM to write code doesn't excuse not understanding why the code is there. *(01:49:28)*

## 13. Provenance, versions, and RDS files

*01:50:50–01:56:55*

- **Q:** A student's analysis script records only the local path, `examples/nhanes-equity/data/nhanes_equity_v6.csv`, and nothing about where the data came from. Is that enough documentation?
    - **A:** It is not enough. You should document the provenance of your dataset: the source you got it from, not just where it sits on your computer. You can do this with `download.file()` in your code, or with a code comment starting with `#` or a separate text file. *(01:52:19)*

- **Q:** A report says only "data from wave one of the survey", with no download date or version tag. Assess whether a reader could reproduce its numbers.
    - **A:** Probably not. Publishers fix mistakes and recode variables, so the same wave can exist in several versions. Summary statistics from January may differ in March. You need the download date or a version tag to work out why a number changed. *(01:53:19)*

- **Q:** You want to send a cleaned dataset to a collaborator who doesn't use R, and you plan to save it as an `.rds` file. Then, separately, you want to share a fitted linear regression model so others can make predictions without refitting it. Judge the RDS format for each case.
    - **A:** RDS is a poor fit for the collaborator without R, but a good fit for the model. An RDS file can't be read in a text editor or easily viewed online; only R can load it. However, RDS can store any R object, so a fitted model with its coefficients can be shared without the data or any retraining. *(01:56:02)*

## 14. Survey weights, sampling and the limits of your data

*01:56:55–02:05:16*

- **Q:** A teammate computes average BMI by group from `nhanes_spine` and ignores the `WeightMEC` survey weight column. They present the result as a statement about the US population. Is that acceptable?
    - **A:** It is not acceptable. Survey data can't be taken as-is for population claims, because the weights scale under-sampled and over-sampled groups so the results represent the population. Without the survey weights, models won't predict properly and claims about the population won't be accurate. *(01:58:46)*

- **Q:** A student uses NHANES averages for an age group to draw conclusions about the health of incarcerated people in that age group. Judge this claim.
    - **A:** The claim is invalid. NHANES samples civilian, non-institutionalised people in the United States, so there is no information about incarcerated people or people living on military bases. A claim about incarcerated people needs a different survey that actually sampled them. *(02:00:38)*

- **Q:** In one class section, 68% of students say they own an iPhone. Assess reporting this as the iPhone ownership rate for all of UBC or all of Canada.
    - **A:** That would be overclaiming. The figure is safe for the section that was surveyed, but it becomes harder to defend the further you generalise beyond the people sampled. When your data don't generalise, report them that way and don't overclaim. *(02:02:29)*

- **Q:** A student wants to study a rare disease using a general-population health survey, because that survey is free and public. Critique this choice.
    - **A:** It is a weak choice. A dataset on the health of the general population won't generalise for a rare disease, so look for a dataset that specifically targets people with the disease. Also, free and public doesn't mean good. It is your responsibility to find a dataset's limitations, and it is better to find them yourself than to have someone else show your claim is invalid. *(02:05:16)*

## 15. `summary()` and communicating results

*02:05:16–02:10:30*

- **Q:** A group pastes the raw output of `summary(nhanes_spine)` into their final report as their main result. Judge whether this meets the course's standard.
    - **A:** It does not meet the standard. Raw `summary()` output is fine for exploratory work or for quickly answering a group-mate, but it is not a result. Findings must be presented so that people outside the room can understand them and see what question is being answered. If your audience can't make sense of your numbers, you've wasted your time. *(02:08:14)*

- **Q:** `summary(nhanes_spine)` shows a maximum BMI of 130.21. A teammate accepts it as a real value without looking further. Assess this.
    - **A:** It is premature. The instructor called this maximum really terrifying. It could be true, but someone could also have typed something wrong, so it is a value to check before you trust it. *(02:07:14)*

## 16. The activity card: choosing and documenting a dataset

*02:10:30–02:17:40*

- **Q:** An analyst at an insurance company finds a free, publicly downloadable health dataset with a non-commercial (NC) licence and plans to use it at work. Judge the plan.
    - **A:** The plan is not acceptable as it stands. Use inside an insurance company is commercial use, so a non-commercial licence means paying a commercial licensing fee or finding a different dataset. Free to access does not mean free to use, and ignoring the licence risks being sued. *(02:11:01)*

- **Q:** A dataset you find online has no licence at all, so a colleague argues it is free to use anywhere. Assess their argument.
    - **A:** The argument is wrong. A missing licence doesn't mean the dataset is fair game. Classroom use is fine, but in a company you would be rolling the dice on whether you are allowed to use it. *(02:11:56)*

- **Q:** A teammate proposes feeding all of a survey's hundreds of columns into a machine-learning model instead of choosing variables from a research question. Critique the proposal.
    - **A:** The proposal skips the essential step. Your research question doesn't need all of those columns, so start from the question and use the codebook to pick relevant variables. In academic work, also check which variables published papers on the question used. Feeding everything to a model doesn't mean you know what the output means. *(02:15:38)*

---

- prompt: prompt-recall-5-evaluate.md @ a4a33f4
- prompt-hash: 2db01fac3469
- model: claude-opus-5-5 (requested: opus)
- backend: claude
- inputs: transcript-plaud.md, history.R, R-console.txt
- notes-input: notes-class-main--claude-opus-5-5.md @ 89658ca3959e
- generated: 2026-12-02
