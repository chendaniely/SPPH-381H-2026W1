# Re-reading R in Python: R pipeline, function and pandas translation: review questions, tier 4 — Analyze

Date: 2026-10-13

Instructor: Daniel Chen

*Tier 4 of 5: Analyze. Take each one apart yourself before you read the answer; tiers 1 to 3 cover the facts, reasons and steps it relies on.*

## 1. Git review: sync `main`, then create a branch

*00:05:38–00:12:58*

- **Q:** Break down the steps the instructor followed, from sitting on `main` to having one new commit on the add-name branch. What does each step contribute?
    - **A:** First he switched to `main` and ran `git pull`, so his new branch would start from what the team had already agreed works, including anything teammates had merged. Next he created the add-name branch, which moves forward with new commits while `main` stays where it was. Creating `Daniel.txt` made the Git tab mark it **U**, a brand-new file Git hadn't seen. Clicking **+** staged it, and writing a message and committing made a commit on his computer only. The branch was then one commit ahead of `main`. *(00:12:01)*

## 2. Pull requests: sending work to the right repository

*00:12:58–00:19:35*

- **Q:** Set the group-project repository and the individual-homework repository side by side when you create a pull request. Distinguish how each was made, where the base points by default, and what goes wrong if you don't check.
    - **A:** The group project came from a *template*, so it has no source repository and the base should already read `base: main` in your own repository. The individual homework repository was *forked* from a co-instructor's repository, so by default its base points back to that original repository. If you leave it that way, your pull request becomes an attempt to change the course's repository rather than a submission. Many students had already done this. The tell-tale sign is that the PR doesn't appear under your own repository's pull requests even after a refresh. You should be able to fix it with the pencil icon next to the base. *(00:15:42)*

- **Q:** Examine the file list a pull request shows before merging. Separate the files you want committed from the ones the instructor said you may not want, and say why each unwanted kind appears.
    - **A:** You want the code you actually changed. Jupyter notebooks can leave temporary checkpoint files. A Quarto render that stops partway can leave a `.quarto` folder or a `<name>_files` folder. Images can be overwritten or deleted as you work. While practising, he advised not committing images at all, because the graders should be able to render your document and get the images from that. *(00:16:43)*

## 3. When teammates change `main`: pulling their work down

*00:19:35–00:23:33*

- **Q:** Trace how a change made directly on GitHub's `main` ends up in the file on your own computer, step by step, as the instructor demonstrated.
    - **A:** After the merge, the local `main` was missing `Daniel.txt`, which showed that the local copy and the remote can differ. He then edited the file on GitHub's `main`, standing in for teammates who worked on a Friday night without you knowing. Coming back, he switched to `main` and ran `git pull`, which brings the remote's changes down to where you type. The commit graph then showed two new commits: the merged pull request and the edit. The file contained both his original line and the other change. *(00:22:03)*

## 4. Asking a coding agent to create a Quarto document

*00:27:21–00:34:08*

- **Q:** Trace the Quarto-slides example from the instructor's master's class. How did a prompt with no documentation lead to a problem later, and where would pasting the documentation have changed the outcome?
    - **A:** The student asked how to make text smaller on Quarto HTML slides without giving any documentation. The AI suggested HTML/CSS modifications, when Quarto has a built-in one-line option to make the font smaller. The result could look correct while being "wonky" inside. That causes trouble later, when you share the work, are asked to make a change, or find that the Quarto documentation no longer matches your code. If the student had pasted the Quarto slides documentation link, the AI would have got the answer right. *(00:31:45)*

- **Q:** Break down the checks the instructor made on the agent-created `.qmd` file before trusting it. Point out what each check confirmed.
    - **A:** He checked that the file was in the submission folder, where homework goes. He checked that it was a `.qmd` file, so the agent knew what Quarto is. He checked the YAML header for title, author, date and `format: html`. He checked that code chunks had cell highlighting, meaning the editor could tell prose from code. Finally he ran the cell and saw a `glimpse()` of a data frame, which confirmed that the code actually ran, because a created file doesn't mean working code. *(00:34:08)*

## 5. Loading NHANES and fixing the agent's path

*00:34:08–00:43:34*

- **Q:** Trace the failed data-loading chunk back to its cause. Relate `getwd()`, the agent's assumption, and the fix.
    - **A:** `getwd()` showed the working directory was the root of the repository, so the root-relative path to the NHANES CSV was right. The agent assumed an older model, where the working directory is the file's own folder, and wrote a path with `../`. When the chunk ran it failed. A precise prompt, "don't use the relative path from the file, use it from the project root", fixed it in few turns. "It didn't work" would give the model nothing to go on. *(00:38:28)*

- **Q:** Break down how the instructor confirmed the agent's explanation for the path. What did each step add?
    - **A:** First the agent investigated its own failure and found the project's Quarto YAML config, which the class had already set up. That file showed the root-relative path was correct all along. He then asked the agent for the actual link that proves it, to check it hadn't made the setting up. Following that link to the official Quarto documentation for the execution directory confirmed the claim. It also taught him something new about the tool. *(00:42:36)*

## 6. Reading the Part A pipeline before running it ([Part A: R Pipeline](https://ehsanx.github.io/HDSx/weeks/week05-polyglot-r-deepening/r-deepening-parity.html#part-a-r-pipeline))

*00:43:34–00:52:45*

- **Q:** Break the `r_summary` pipeline into its main verbs. Relate each to the shape of the output the instructor predicted before running it.
    - **A:** `filter(!is.na(...))` removes rows missing BMI, income group or gender, so fewer rows than the full roughly 105,000 survive. `group_by(IncomeGroup, Gender)` combines three income groups with two genders, so 3 × 2 gives six rows. `summarise()` makes three calculations per group: `n()`, `mean_bmi` rounded to two decimals, and `sd_bmi`. `.groups = "drop"` removes the grouping. `arrange()` sorts the result. Because the filter already dropped missing values, `mean(BMI)` doesn't need `na.rm = TRUE`. *(00:46:50)*

## 7. Checking results, and the alphabetical sort

*00:52:45–00:59:27*

- **Q:** Trace why `r_summary` listed income groups as high, low, middle. Point out where the same order reappeared later in the session and where the fix belongs.
    - **A:** `arrange(IncomeGroup, Gender)` sorts by income group first, and on a text column that means alphabetical order, so high, low, middle. The agent confirmed this when asked why the data weren't arranged by income group. The pandas translation's `sort_values()` produced the same high, low, middle order, because the underlying problem hadn't been dealt with. The fix is to treat `IncomeGroup` as an *ordinal* variable (low, middle, high). That is data cleaning, which happens right after the data load rather than in the summary calculation. *(02:13:04)*

## 8. Following up on missing values

*00:59:27–01:05:19*

- **Q:** Relate the `filter()` step in the BMI pipeline to the `n` column it produced. What did the follow-up missing-value table reveal, and why did the instructor warn against one kind of follow-up prompt?
    - **A:** The group `n` values don't add up to the full dataset's roughly 105,000 rows, because the filter dropped rows with missing values. Prompting "can we count the number of missing in each group?" gave code that counted `is.na()` without the `!`, so it counted missing rather than non-missing values. The table showed groups with a gender but no income group. That might mean people not working, which is different from an income of zero, so keeping or dropping missing rows becomes an analytic decision. Asking the model *why* data are missing will make it make something up, unless the reason is documented in the repository. *(01:04:11)*

## 9. Refactoring into a function with `{{ }}` ([Part B: R Function](https://ehsanx.github.io/HDSx/weeks/week05-polyglot-r-deepening/r-deepening-parity.html#part-b-r-function))

*01:05:19–01:14:00*

- **Q:** Correlate each hard-coded name in the `r_summary` pipeline with its placeholder in `summarise_mean_sd()`. Point out what `{{ }}` does and what stayed the same.
    - **A:** `nhanes` became `data`, `BMI` became `value`, and `IncomeGroup` and `Gender` became `group1` and `group2`. The filter, grouping, summarising and arranging steps are otherwise unchanged. Curly-curly `{{ }}` tells the code not to look for a column literally called `value`, but to swap in the column the caller passed, such as `BMI`. Because the BMI name is no longer written into the body, the outputs are called `mean_value` and `sd_value`. Run as `summarise_mean_sd(nhanes, BMI, IncomeGroup, Gender)`, it gave the same six rows. *(01:10:59)*

## 10. Checking the function against the pipeline ([R Pipeline and R Function](https://ehsanx.github.io/HDSx/weeks/week05-polyglot-r-deepening/#r-pipeline-and-r-function))

*01:14:00–01:23:28*

- **Q:** The instructor's checks comparing the pipeline with `summarise_mean_sd()` returned `FALSE`. Separate the two reasons, and distinguish which was a real mistake and which was harmless.
    - **A:** The real mistake was his own: he had swapped the grouping variables to gender first and forgotten to change them back. Comparing a single column showed the numbers in a different order. The harmless reason is that the pipeline names its columns `mean_bmi`/`sd_bmi` while the function uses `mean_value`/`sd_value`. That made `all.equal()` report "2 string mismatches" in the names. His warning: now that you aren't writing the code, checking code is your main safeguard, because running chunks out of order or edits you've forgotten will silently change results. *(01:21:30)*

## 11. Reusing the function on new variables and datasets ([More R Mastery Exercises](https://ehsanx.github.io/HDSx/weeks/week05-polyglot-r-deepening/r-deepening-parity.html#more-r-mastery-exercises))

*01:23:28–01:29:45*

- **Q:** Examine the calls the instructor made to `summarise_mean_sd()` after building it. What does each show about which inputs the function needs?
    - **A:** On `nhanes` grouped by education and gender, it gave count, mean and standard deviation per group, by changing only the call. On tidyverse's `diamonds`, summarising `price` by `cut` and `color` gave 35 rows, which showed that it works on any dataset. Passing `clarity`, which is not a number, as the value made it error about rounding. Together these show it needs a data set, one continuous variable that makes sense to average, and two categorical grouping variables. *(01:28:52)*

## 12. Switching to Python: Jupyter notebooks and kernels ([Create A Notebook](https://ehsanx.github.io/HDSx/weeks/week05-polyglot-r-deepening/python02-environment.html#create-a-notebook))

*01:29:45–01:36:04*

- **Q:** Set a Quarto `.qmd` file and a Jupyter notebook side by side on several points: how code and prose are separated, how prose displays, and what must be chosen before the first run.
    - **A:** In a `.qmd`, prose and code live in one Markdown file, with code chunks marked by backticks. A notebook instead has separate code cells and Markdown cells, and you can switch a cell between the two. A Markdown cell renders into prettier text when run, and double-clicking it brings back the editable version. Before the first run, the notebook asks you to select a kernel, because a computer can have Python installed in several places. In the Codespace that kernel had pandas preinstalled. *(01:35:07)*

## 13. Loading data with pandas; `import` and aliases ([R `library()` vs. Python `import`](https://ehsanx.github.io/HDSx/weeks/week05-polyglot-r-deepening/python03-packages-reproducibility.html#r-library-vs.-python-import))

*01:36:04–01:39:25*

- **Q:** Set the R and Python code for loading the NHANES CSV side by side. Distinguish how each loads the package, names the reading function, and shortens long names.
    - **A:** R loads the package with `library(tidyverse)` and Python with `import pandas`. Reading the file is almost the same name in both: `read_csv()` in R and `pandas.read_csv()` in Python. After `library()`, R lets you skip saying where a function comes from, unless you write `readr::read_csv()`. Python, like most languages, always requires you to name the source. Because that gets tedious, Python offers aliases: `import pandas as pd` lets you write `pd.read_csv()`, and `pd` is the convention. *(01:38:28)*

## 14. Letting the agent load data in a notebook ([Load The NHANES Snapshot](https://ehsanx.github.io/HDSx/weeks/week05-polyglot-r-deepening/python05-load-inspect-data.html#load-the-nhanes-snapshot))

*01:39:25–01:45:54*

- **Q:** Trace why the agent's code for importing NHANES into the notebook looked like code the instructor had already written. What does that chain imply for your results and your data?
    - **A:** The agent scanned the folder and found a leftover test notebook (`Python class test.ipynb`) that the instructor had made before class. It read that file and reused the working code as its context. So a student without that file may get a different answer from the same prompt. The same ability to read and run things on your computer has security and privacy consequences. As he warned, don't start working at a hospital and throw all your data into an LLM. *(01:43:51)*

## 15. Rows and columns: `.shape`, f-strings and `len()` ([Inspect Before Summarising](https://ehsanx.github.io/HDSx/weeks/week05-polyglot-r-deepening/python05-load-inspect-data.html#inspect-before-summarising))

*01:45:54–01:52:35*

- **Q:** Break down the agent's code that assigns `nhanes.shape` to `n_rows` and `n_cols` and prints them with an f-string. What does each part contribute, and how do its curly braces differ from R's `{{ }}`?
    - **A:** `=` is Python's assignment, like R's `<-`. `nhanes.shape` does the actual calculation, returning rows and columns as a two-number tuple. Multiple assignment then distributes those two numbers into `n_rows` and `n_cols`. The `print()` uses an f-string, where anything inside single `{ }` is replaced by that Python value, giving output like "rows: …, columns: …". This is very different from R's curly-curly, which swaps a column name into a tidyverse function. *(01:50:34)*

## 16. Mean BMI in both languages ([Trap 4: Missing Values](https://ehsanx.github.io/HDSx/weeks/week05-polyglot-r-deepening/python04-translation-traps.html#trap-4-missing-values))

*01:52:35–01:59:49*

- **Q:** Trace the path from asking for mean BMI in R and in Python to the two languages agreeing. At which step does missing-value handling differ, and how was the Python number produced?
    - **A:** In R, `mean()` on the BMI column returned `NA`. The two possible reasons are that every value is missing, which wasn't true, or that at least one value is missing. The agent answered the Python request with a tool call: it wrote the code, ran Python itself, saw that it didn't error, and reported the value. So the number wasn't made up, and it matched when he ran the code himself (25.65). pandas skips missing values by default, while R needs `na.rm = TRUE`, which then gave the same 25.648. He warned that an agent running code on its own can do dangerous things if you aren't careful with your prompts. *(01:56:56)*

## 17. Translating the R pipeline to pandas ([Part C: Python Translation](https://ehsanx.github.io/HDSx/weeks/week05-polyglot-r-deepening/r-deepening-parity.html#part-c-python-translation))

*02:04:43–02:15:01*

- **Q:** Correlate each step of the R BMI pipeline with its equivalent in the agent's pandas translation. Point out which differences changed the result and which did not.
    - **A:** `filter(!is.na(...))` became `dropna()`, and after a follow-up prompt it became `.query()` with "not NA" conditions. `group_by()` became `groupby()` with the variables in a square-bracket list, roughly like R's `c()`. `summarise()` became `agg()`, and `arrange()` became `sort_values()`. `reset_index()` was a pandas-only step that flattens the result into a normal table. None of these changed the numbers: the tables matched, apart from R dropping a trailing zero. Both kept the alphabetical high, low, middle order. *(02:13:04)*

- **Q:** Set plain ChatGPT and the coding agent side by side on the "translate this R code into Python" task. Distinguish what each did, and what neither did.
    - **A:** ChatGPT translated line by line (filter, group by, summarise, round, sort) but gave no result table, because it couldn't see the dataset. The agent wrote the Python code, ran it itself, saw that it didn't error, and showed the actual table, because it has access to the files on the computer. Neither ran the R code and compared the two tables. The instructor did that himself by running the R cell and checking that the numbers matched. *(02:08:25)*

## 18. Reusable helpers in `helpers.py` ([Create `helpers.py`](https://ehsanx.github.io/HDSx/weeks/week05-polyglot-r-deepening/python09-reusable-scripts.html#create-helpers.py))

*02:15:01–02:24:33*

- **Q:** Break `load_and_preview()` into its parts and relate each to the output it produced in the notebook. Include the warning that appeared and what an edit would need.
    - **A:** Everything indented four spaces after `def load_and_preview(path, n_rows=5):` is the function body. It first checks that the path exists, and if not raises a `FileNotFoundError`. It then reads the CSV and prints the row and column counts, which is the shape line in the output. It returns the first `n_rows` rows, five by default. The dtype warning appeared because this `read_csv()` lacked the `low_memory=False` used earlier. Python won't re-import an already-loaded module, so after editing `helpers.py` you restart the kernel and rerun your cells. *(02:23:34)*

- **Q:** Trace why `import helpers` failed until the instructor moved `helpers.py` to the repository root. Point out what he discovered at the end of the session that explained it.
    - **A:** The import failed with `helpers.py` in the submission folder, even though the homework says to put it there. He reasoned that the notebook's environment treated the repository root as the working directory. So he moved `helpers.py` to the root and gave the data path from the root, and the import worked. While tidying up at the end, he found his untitled notebook had been saved at the root rather than in the submission folder. That was why all the working directories had seemed wrong. *(02:34:40)*

## 19. Translating the R function into Python ([Notebook or Script?](https://ehsanx.github.io/HDSx/weeks/week05-polyglot-r-deepening/python09-reusable-scripts.html#notebook-or-script))

*02:24:33–02:31:15*

- **Q:** Break down what the agent did after the prompt asking it to put the translation of `summarise_mean_sd()` into `helpers.py`. Point out which of its actions the instructor flagged as a risk.
    - **A:** Naming the target file meant the agent wrote into `helpers.py` rather than a new file, unlike its earlier refusal to edit the notebook. It generated Python code, ran it, and checked the results. It kept the R function's placeholder arguments and used `query`, `groupby`, `agg`, rounding, `reset_index` and `sort_values`. It also reported that it had tested the function on the NHANES data, which nobody had asked it to do. He warned that agents sometimes ask before doing this and here it just did it, so where you run these tools matters for data privacy. *(02:27:25)*

## 20. Clear notebook outputs before committing ([Notebook Output Hygiene](https://ehsanx.github.io/HDSx/weeks/week05-polyglot-r-deepening/python10-git-progress.html#notebook-output-hygiene))

*02:34:40–02:37:49*

- **Q:** Examine what an `.ipynb` file stores under the hood. Separate the parts worth version-controlling from the parts that cause trouble, and say why.
    - **A:** For each cell, the file stores its type, its source code, printed outputs such as whole data frames, and an execution count. That count rises across the whole notebook every time any cell runs. The source code is what you version-control. Outputs and counts can always be regenerated by rerunning the code. When several people commit notebooks with different outputs and counts, version control struggles and merge conflicts follow. That is why you **Clear All Outputs**, save, and only then commit. *(02:36:39)*

---

- prompt: prompt-recall-4-analyze.md @ a4a33f4
- prompt-hash: 1fe17cd65a6c
- model: claude-opus-5-5 (requested: opus)
- backend: claude
- inputs: transcript-plaud.md, materials.md
- notes-input: notes-class-main--claude-opus-5-5.md @ 680e91795138
- generated: 2026-12-02
