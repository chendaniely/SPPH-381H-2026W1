# Re-reading R in Python: Git Review, R Functions and a pandas Translation

Date: 2026-10-13

Instructor: Daniel Chen

## Summary

This session had two parts. It opened with course logistics and a full review of the Git branch → pull request → merge → `git pull` loop. The review went over one point many students had got wrong: for individual homework in a forked repository, the pull request must target your own repository, not the instructor's original one. The rest of the session was Assignment 4 (Polyglot Parity). The class worked in R first, using a coding agent (GitHub Copilot in Codespaces) to build a Quarto document. They loaded the NHANES equity CSV, ran the textbook's BMI-by-income-and-gender pipeline, and turned it into a reusable function with `{{ }}` ("curly-curly").

Throughout, the instructor treated the agent as a teammate whose code you review. He predicted the output before running it (six rows: three income groups × two genders). He noticed that `arrange()` sorts text alphabetically (high, low, middle), which led to the idea of an *ordinal* variable. He asked follow-up questions about missing values, and wrote checks to show that the function gave the same answer as the hand-written pipeline. One of those checks caught a mistake he had made himself live.

The second half switched to Python in a Jupyter notebook: kernels, `import pandas as pd`, `.shape`, f-strings, `len()`, and how R and pandas differ on missing values when taking a mean. The agent translated the R pipeline into pandas, and the instructor checked that the two tables matched. He then built a `helpers.py` module, imported it into the notebook, and covered `requirements.txt`, clearing notebook outputs before committing, and the dependency note.

The main lesson: once you know the *steps* of an analysis (filter, group, summarise, arrange), a new language is mostly new words for the same steps. Your job is now thinking about the data and checking results, not typing code. He also warned repeatedly that an agent can read your files and run code on your data without asking.

## Key takeaways

- Before starting a new branch, switch to `main` and run `git pull` so you begin from the team's latest version.
- For individual homework in a forked repo, check that the pull request's base points to your own repository, or your work goes to the instructor's repository instead.
- Predict what a pipeline should return (for example, six rows for 3 income groups × 2 genders) before you run it, then check the result against that prediction.
- Prompts that use precise technical terms ("use the path from the project root, not from the file") fix agent mistakes in far fewer turns than "it didn't work."
- Write checking code, such as comparing a function's output with the original pipeline or comparing R with Python, because code that runs can still be wrong.
- R's `mean()` returns `NA` if any value is missing unless you add `na.rm = TRUE`, while pandas skips missing values by default.
- Coding agents can read your files and run code on your data without asking, so be careful where you use them with real health data.

## Knowledge Points

### 1. Where the course is, and what's due

*00:00:46–00:05:38*

- **Where the course is**: this is close to the last of the coding-specific lectures. Two or three lectures covered R/tidyverse data processing, and last week covered Git and GitHub. Next week is data visualization. After that, students will have seen all the analysis pieces they need for the group project.
- **Today's plan**: the same data-processing steps done in R are repeated in **Python**, another popular data science language. The point is that an LLM (large language model, the AI behind tools like Copilot or ChatGPT), plus already knowing the steps from R, makes unfamiliar code readable.
- **Assignment schedule**: the textbook has an assignment schedule page. The "marked for completion" check assignments are now finished. From here on, assignments are graded, and the **best four of six** grades count.
- **Group project**: the repository setup was due just before this session. In two weeks, on the 26th, two things are due, one of which is the group project proposal (part one of the group assignment).
- **Codespace start-up**: a Codespace left idle shuts itself down. A deleted one takes a while to rebuild, so open it at the start of class.

### 2. Git review: sync `main`, then create a branch

*00:05:38–00:12:58*

- **Branch**: a separate line of work. You can commit your own changes on it without affecting your teammates' work. Once work is committed and pushed to a branch, it is saved on GitHub, and an instructor or TA can see it and help.
- **Remote**: the copy of the repository on GitHub. The "local" copy is where you type, which in this course is the Codespace.
- **`git pull`**: copies the remote's changes down to your local copy. Before creating a branch, switch to `main` and pull. That way you start from what the team has already agreed works, and you get, for example, a teammate's cleaned data that was already merged.
  - VS Code offers to pull automatically every few minutes. The instructor said no, to keep the steps manual and visible.
- **Demo**: he created a branch called `add-name`, added a file `Daniel.txt`, and watched the Git tab.
  - **U** = untracked (a brand-new file). **M** = modified (a file Git already tracks). You can mostly ignore these letters.
- **Stage and commit**: click **+** to stage the file, write a message, and click **Commit**. The new branch is now one commit ahead of `main`, which stays where it was.

### 3. Pull requests: sending work to the right repository

*00:12:58–00:19:35*

- **Publish branch** pushes the branch to GitHub. Then either click VS Code's create-pull-request button or GitHub's green **Compare & pull request** button.
- **Pull request (PR)**: a request to merge your branch into `main`. It is your first or second line of defence for reviewing your own work. Fill in a title and description, since more detail is better practice.
- **Templates vs forks**:
  - The **group project** repo was created from a *template*, so there is no "source" repository. The base should already read `base: main` in your own repo.
  - The **individual homework** repo (HDSx workspace) was *forked* from a co-instructor's repository. By default, its PRs point back to that original repository.
- **Review the file list before merging**: watch for files you don't want committed. Examples are Jupyter checkpoint files, a `.quarto` folder or `<name>_files` folder left behind by an interrupted render, and images. He advised not committing rendered images while practising, because the graders can re-render your document.
- **Finishing**: the **Files changed** tab is where code review and discussion happen. **Merge pull request** merges into `main`. Deleting the branch afterwards is optional. He does it to keep the branch list short.

> [!WARNING]
>
> For your individual homework (a fork), the PR's base repository defaults to the instructor's original repository. Many students have already sent their work there by mistake: it is an attempt to change the course's repository, not a submission. Before creating the PR, use the dropdown to make the base your own repository. If the PR doesn't appear under your own repository's Pull requests tab after refreshing, it went to the wrong place. You should be able to fix it with the pencil icon next to the base.

### 4. When teammates change `main`: pulling their work down

*00:19:35–00:23:33*

- After merging, he switched back to `main` locally. `Daniel.txt` was not there yet, which shows that a local branch and the remote can differ.
- He then edited the file directly on GitHub's `main`. This stood in for teammates who worked on the project on a Friday night without you knowing.
- **The loop**: when you come back, switch to `main` and run `git pull`. The commit graph updates with the merged PR and the teammate's edit, and the file now contains both changes. The **sync** button in the status bar does the same job.
- **Push and pull** are the two commands that move work between where you type and GitHub. This completes the Git/GitHub loop you'll use constantly in the group project.

### 5. Starting Assignment 4: absolute vs relative paths ([Where To Write Your R Code](https://ehsanx.github.io/HDSx/weeks/week05-polyglot-r-deepening/#where-to-write-your-r-code))

*00:23:33–00:27:21*

- The goal for the session was to finish class with a starting point for the homework due the following week. That homework is [Assignment 4: Polyglot Parity](https://ehsanx.github.io/HDSx/assignments/assignment04-polyglot/README.html).
- Right-clicking a file in VS Code offers **Copy Path** (full) and **Copy Relative Path**.
- **Absolute (full) path**: starts with `/`, from the top of the computer. On your own laptop it would include your username and personal folders (his machine username is "Dan", and his folders are organised differently from yours). That makes the code break for anyone else.
- **Relative path**: starts from the project folder, for example `examples/nhanes-equity/data/nhanes_equity_v6.csv`. In Codespaces everyone has much the same machine, but get into the habit of relative paths anyway.

> [!WARNING]
>
> Don't use full paths in code you share. They contain your own username and folder layout, so the code won't run on anyone else's computer.

### 6. Asking a coding agent to create a Quarto document

*00:27:21–00:34:08*

- **Prompt used**: create a Quarto document for assignment 4 with a title, an author placeholder and a simple R code chunk, and place it in the submission folder.
- **Coding agent vs chat**: ChatGPT in a browser can't touch your computer, so it gives you instructions to follow. A coding agent (Copilot in Codespaces) can read and modify your files, so it creates the file itself.
- **Human in the loop**: the file it created looked right. It was a `.qmd` in the submission folder, with title, author, date, `format: html` and code-cell highlighting, and its `glimpse()` cell ran. Even so, you still check. He also noted the agent may not know the exact file name the assignment specifies, so give it the assignment page.
- **Give the agent documentation**: paste a link to the official docs and say "use this as a reference; don't make up workarounds."
  - His example, from a master's class: a student asked how to shrink text on Quarto HTML slides. The AI suggested elaborate CSS changes when Quarto has a built-in one-line option. Pasting the Quarto slides documentation would have given the right answer.
  - Learn the tool itself. Otherwise you get results that look correct but are "wonky" inside and hard to share or change later.
- He writes detailed, verbose prompts even when doing it by hand would be faster, because detail raises the chance of getting something that works.

> [!WARNING]
>
> Just because the agent created a file doesn't mean it works. Open it and run it.

### 7. Loading NHANES and fixing the agent's path

*00:34:08–00:43:34*

- `getwd()` in the Quarto document showed the working directory was the **root of the repository**. So the data path should be `examples/nhanes-equity/data/nhanes_equity_v6.csv`.
- He gave the agent the relative path. Wrap paths in quotes or Markdown backticks so the model can't confuse where a file name ends (file names without spaces help too).
- **The agent's mistake**: it wrote a path relative to the *document's own folder*, using `../` (go up one folder). It assumed the working directory is wherever the file sits. The chunk failed when run.
- **The fix by prompt**: "Don't use the relative path from the file; use the path from the project root." Writing that sentence needs the path vocabulary from class. "It didn't work" gives the model nothing to go on. Precise terms get a fix in fewer back-and-forths.
- The agent then inspected the project and found the project's Quarto config file (`_quarto.yml`). That file already sets the execution directory to the project root, so the root-relative path was right all along.
- **Verify the agent's claims**: ask "did you make this up? give me the link that proves it." He followed the link to the official Quarto documentation for the execution-directory option, and learned something new in the process.

### 8. Reading the Part A pipeline before running it ([Part A: R Pipeline](https://ehsanx.github.io/HDSx/weeks/week05-polyglot-r-deepening/r-deepening-parity.html#part-a-r-pipeline))

*00:43:34–00:52:45*

- He pasted the textbook pipeline into a chunk labelled "pipeline one". He first renamed the agent-created data frame to `nhanes` so it matched the textbook code.
- **How to read a pipeline**: look only at the main verbs (`filter()`, `group_by()`, `summarise()`, `arrange()`).
- **Predict the output first**: `IncomeGroup` has three levels and `Gender` two (only male and female in this data), so `group_by()` + `summarise()` should give **6 rows**, fewer than the full data.
- **Line by line**:
  - `filter(!is.na(...))` drops rows missing BMI, income group or gender.
  - `n()` counts rows per group.
  - `mean(BMI)` doesn't need `na.rm = TRUE`, because missing values were already filtered out. It is rounded to 2 decimals.
  - `sd()` gives the standard deviation.
  - `.groups = "drop"` removes the grouping afterwards.
  - `arrange()` sorts the result.
- **Exercise during the break**: work out how you'd prompt the LLM to produce this code instead of typing it. You can use several prompts; it doesn't have to be one giant one.

### 9. Checking results, and the alphabetical sort

*00:52:45–00:59:27*

- Treat the LLM like a teammate who submitted code for review. The output had 6 rows, matching the prediction.
- **`arrange()` on text sorts alphabetically**, so income groups came out high, low, middle. This was the first time `arrange()` was shown in class. He asked the agent why, and it confirmed alphabetical order.
- **Ordinal variable**: a categorical variable whose categories have a natural order (low < middle < high). You can prompt the agent to treat `IncomeGroup` as ordered, low to high. This belongs with data cleaning right after loading. Try it yourself.
- **Analytic choices are yours**: whether to sort by income first or by gender first depends on your question. There is no single right answer, which is why the group project is open-ended.
- With agents writing code, the bottleneck is your thinking about the data, not the code. That holds in the job market too.

### 10. Following up on missing values

*00:59:27–01:05:19*

- The group `n` values add up to far less than the full dataset's row count, because the filter dropped missing values.
- **Follow-up prompt**: "As a follow-up, can we count the number of missing in each group?" The agent grouped by income and gender and counted with `is.na()` (no `!`, so it counted missing rather than non-missing).
- **What the table showed**: some rows have a gender but no income group. Missing can mean different things. For example, people not working may have no income category, which differs from an income of zero.
- **Why it matters**: a group or column with a high share of missing values deserves investigation. If 90% of a column is missing, question whether you need it, or analyse only the respondents who answered. Keeping or dropping missing rows is an analytic decision.
- Use data vocabulary in prompts to get better results.

> [!WARNING]
>
> Don't ask the model *why* data are missing. Unless the reason is documented in your repository, it will make something up.

### 11. Refactoring into a function with `{{ }}` ([Part B: R Function](https://ehsanx.github.io/HDSx/weeks/week05-polyglot-r-deepening/r-deepening-parity.html#part-b-r-function))

*01:05:19–01:14:00*

- He pasted the textbook's `summarise_mean_sd()` and gave students a minute to read it and guess whether it would work. Running it gave the same 6 rows, with columns `IncomeGroup`, `Gender`, `n`, `mean_value`, `sd_value`.
- **Function**: reusable code whose inputs you can change. Rule of thumb: if you've pasted the same code more than about twice, make it a function. Otherwise copies multiply, whether you or the LLM made them.
- **Generic inputs**: `nhanes` becomes `data`, `BMI` becomes `value`, and `IncomeGroup`/`Gender` become `group1`/`group2`. Everything else is the same as the pipeline.
- **Curly-curly `{{ }}`**: tells tidyverse functions "don't look for a column literally called `value`; use the column the caller passed in (e.g. `BMI`)." That's all you need to know about it. People who know other languages often find it the most unusual part of R, but it is a useful feature most languages lack.
- `names(nhanes)` lists the available variables. He gave the example of using weight instead of BMI, say for a population of athletes whose BMI would be misleadingly high, since BMI combines weight and height.

### 12. Checking the function against the pipeline ([R Pipeline and R Function](https://ehsanx.github.io/HDSx/weeks/week05-polyglot-r-deepening/#r-pipeline-and-r-function))

*01:14:00–01:23:28*

- **Write checking code**: ask the agent "can you run those two commands and tell me I get the same value back?" Working in small pieces, one chunk at a time, keeps the agent's work checkable. 500 lines at once is impossible to audit.
- **Guide the analysis yourself**: you should be able to defend every decision. For example, if the agent switched to weight, why not BMI, which is better standardised for a national dataset? That is easier when results arrive in small steps.
- **Expectation checks in practice**: when he downloads Canvas/Gradescope grades, he checks that there are no missing values where none should exist.
- **Live, his checks returned `FALSE`**: he had swapped the grouping variables in an earlier experiment and forgotten. Comparing a single column showed the numbers in a different order.
- **`all.equal()` can fail for harmless reasons**: the pipeline names its columns `mean_bmi`/`sd_bmi` but the function uses `mean_value`/`sd_value`. The message reported "2 string mismatches" in the names, which is a hint about where the difference lies. Compare the specific columns you care about instead.

> [!WARNING]
>
> Now that you aren't writing the code yourself, checking code is your main safeguard. Calculate the same thing a second way and confirm it matches. Running chunks out of order, or edits you've forgotten about, will silently change results.

### 13. Reusing the function on new variables and datasets ([More R Mastery Exercises](https://ehsanx.github.io/HDSx/weeks/week05-polyglot-r-deepening/r-deepening-parity.html#more-r-mastery-exercises))

*01:23:28–01:29:45*

- **Exercise**: copy the function from the textbook, check the column names, and change only the *function call*, not the function itself. Part of the homework asks for this.
- His example grouped by education and gender, using a value variable whose meaning he admitted he had forgotten to note.
- **Any dataset works**: `diamonds` comes with tidyverse. Summarising `price` by `cut` and `color` gave 35 rows of count, mean and SD.
- **Inputs must make sense**: the function expects one continuous variable and two categorical ones. Passing `clarity` (not a number) as the value made it error about rounding, which is the "wonky" result you should expect.
- Next week these summaries feed into plotting.

### 14. Switching to Python: Jupyter notebooks and kernels ([Create A Notebook](https://ehsanx.github.io/HDSx/weeks/week05-polyglot-r-deepening/python02-environment.html#create-a-notebook))

*01:29:45–01:36:04*

- **Why**: to repeat a known analysis in a new language. You already have the right answer from R, so you can check the Python result against it. R stays the course's core language ([The Course Position](https://ehsanx.github.io/HDSx/weeks/week05-polyglot-r-deepening/python01-when-and-why.html#the-course-position)).
- **Creating a notebook**: right-click **New File** didn't offer it on his screen. Use **File → New File → Jupyter Notebook**. Python data scientists commonly work in notebooks (`.ipynb`), though Quarto can also run Python.
- **Cells**: a notebook has separate **code cells** and **Markdown cells** (prose), and you can switch a cell between the two. This differs from a `.qmd`, where code chunks sit inside the Markdown between backticks. Markdown cells render when run; double-click to edit them again.
- **Running**: click the play button or press `Shift+Enter`.
- **Kernel**: the Python installation that runs the code. A computer can have several, so the first run asks you to **Select Kernel**. The Codespace has pandas preinstalled and uses Python 3.11. The first `import` took about five seconds; later runs are quicker.

### 15. Loading data with pandas; `import` and aliases ([R `library()` vs. Python `import`](https://ehsanx.github.io/HDSx/weeks/week05-polyglot-r-deepening/python03-packages-reproducibility.html#r-library-vs.-python-import))

*01:36:04–01:39:25*

- `import pandas` corresponds to R's `library(tidyverse)`. Reading data is `pandas.read_csv(...)`, almost the same name as R's `read_csv()`.
- **Python always names where a function comes from** (`pandas.read_csv`). R lets you skip that after `library()`. To be explicit in R you use the double colon, `readr::read_csv()`. In Python and most other languages, the explicit form is the default.
- **Aliases**: `import pandas as pd` lets you write `pd.read_csv()`. You could write `import pandas as pizza`, but `pd` is the convention. Aliases exist because typing long package names on every call gets tedious.
- Seen side by side with the R version, the Python loading code should already make sense.

### 16. Letting the agent load data in a notebook ([Load The NHANES Snapshot](https://ehsanx.github.io/HDSx/weeks/week05-polyglot-r-deepening/python05-load-inspect-data.html#load-the-nhanes-snapshot))

*01:39:25–01:45:54*

- **Prompt**: "Can you import the NHANES data set in my Jupyter notebook using Python?" The agent couldn't edit an *unsaved, empty* notebook, so it gave code to paste in by hand.
- **Working directory again**: notebooks usually assume the working directory is the notebook's folder. In this project it was the repository root. The agent suggested an alternative path in case the first failed, and added a parameter (`low_memory=False`) with its reasoning.
- **The agent reads your files**: it copied code from a leftover test notebook the instructor had made before class. Your answers may differ because your files differ.
- **Model switching**: with Copilot's model setting on auto, it switched between models from different providers mid-session. He wasn't concerned, because small checked steps matter more than which model runs.
- **Python's `getwd()`** is `os.getcwd()` ("current working directory"). The working-directory idea from the first day of class applies in every language.

> [!WARNING]
>
> An agent can run code and read your files, which has real security and privacy consequences. Don't start a job at a hospital and throw all your data into an LLM.

### 17. Rows and columns: `.shape`, f-strings and `len()` ([Inspect Before Summarising](https://ehsanx.github.io/HDSx/weeks/week05-polyglot-r-deepening/python05-load-inspect-data.html#inspect-before-summarising))

*01:45:54–01:52:35*

- **Exercise**: prompt the agent to find how many rows and columns NHANES has.
- **Why the agent wouldn't write into the notebook**: an `.ipynb` file is JSON underneath. One missing comma and the file won't open at all. Use the **Insert at cursor** button to put its code into a cell.
- **Reading the answer**:
  - `=` is Python's assignment, like R's `<-`.
  - `nhanes.shape` returns two numbers (rows, columns) as a *tuple*.
  - **Multiple assignment** (`n_rows, n_cols = nhanes.shape`) unpacks the two numbers into two variables.
  - **f-string** (formatted string, `f"..."`): anything inside single `{ }` is replaced by that Python value. This is unrelated to R's `{{ }}`.
- **Ask for simpler code**: "I don't know what that is, can you make it simpler / another way?" The second version used `len(nhanes)` for rows and `len(nhanes.columns)` for columns. Each version teaches you a bit more of the language.

### 18. Mean BMI in both languages: missing values and tool calls ([Trap 4: Missing Values](https://ehsanx.github.io/HDSx/weeks/week05-polyglot-r-deepening/python04-translation-traps.html#trap-4-missing-values))

*01:52:35–01:59:49*

- In R, `mean(nhanes$BMI)` returned `NA`. That means either everything is missing (not the case here) or at least one value is missing. Fix it with `na.rm = TRUE`.
- **Tool call**: asked to calculate mean BMI in Python, the agent wrote the code, ran Python itself from the command line, checked it didn't error, and reported the number (about 25.65). It was not made up, which earlier AI tools often did. Running the code yourself gave the same value.
- **Language quirk**: pandas `.mean()` drops missing values automatically. R's `mean(nhanes$BMI, na.rm = TRUE)` gave 25.648, the same answer.
- **Pulling out a column**: R uses `nhanes$BMI`; Python uses `nhanes["BMI"]`. Look for recognisable words (mean, BMI, the data frame) and the steps become readable.
- The agent also knew about the R files in the project, because it had scanned the folder.

> [!WARNING]
>
> When an agent runs code on its own, it can do dangerous things if you aren't careful with your prompts.

### 19. Recording prompts, and a Git check during the break

*01:59:49–02:04:42*

- **In this class**, keep the prompts you used in your submission, as Markdown or a code comment next to the code.
- Prompts sometimes give unexpected or wrong answers, so keeping them is a record of how you got there. It also helps you learn the language.
- In a real data science job, nobody needs a log of prompts this basic. Here, the course is teaching prompting rather than coding from scratch.
- During the break the instructor worked through a student's Git setup (see Questions).

### 20. Translating the R pipeline to pandas ([Part C: Python Translation](https://ehsanx.github.io/HDSx/weeks/week05-polyglot-r-deepening/r-deepening-parity.html#part-c-python-translation))

*02:04:43–02:15:01*

- **Prompt**: "Can you translate this R code into Python?" with the pipeline pasted in. The agent translated it, ran it, saw that it didn't error, and showed the actual result table.
- **Compared with plain ChatGPT**: ChatGPT translated line by line but couldn't show results, because it has no access to your dataset.
- **What the agent didn't do**: it never ran the R code to compare. You do that. The R and Python tables matched, except R drops trailing zeros, which is fine.
- **Reading the pandas code** (the agent kept the R lines as comments):
  - The whole chain is wrapped in parentheses, which looks like a tidyverse pipe.
  - `dropna()` plays the role of `filter(!is.na(...))`.
  - `groupby([...])` needs a *list* in square brackets, roughly like R's `c()`. R's `group_by()` just takes commas.
  - `agg()`/`aggregate()` corresponds to `summarise()`.
  - `reset_index()` flattens the result into a normal table (multi-indexes weren't covered).
  - `sort_values()` corresponds to `arrange()`.
  - A comment claiming `.groups = "drop"` maps directly to Python wasn't strictly accurate, but was close enough.
- **Asking for parity**: he asked for a filter step instead of `dropna()`, and the agent switched to `.query()` with "not NA" conditions. The sort is still alphabetical (high, low, middle). The homework asks you to fix this by treating income as ordinal (low = 1, middle = 2, high = 3).

### 21. Reusable helpers in `helpers.py` ([Create `helpers.py`](https://ehsanx.github.io/HDSx/weeks/week05-polyglot-r-deepening/python09-reusable-scripts.html#create-helpers.py))

*02:15:01–02:24:33*

- **Functions in separate files**: R reads one with `source()`. Python saves it in a `.py` file and `import`s it.
- **`def`**: Python's way to define a function. In R, `load_and_preview` would be written `load_and_preview <- function(path, n_rows = 5) {...}`.
- **Indentation matters** ([Trap 2: Indentation](https://ehsanx.github.io/HDSx/weeks/week05-polyglot-r-deepening/python04-translation-traps.html#trap-2-indentation)): the function body is everything indented by four spaces. Moving one line out produced red squiggles and errors.
- **What the function does**:
  - It checks that the file exists, and if not raises a `FileNotFoundError`. He said this is nicer than R, which needs trickery to raise errors.
  - It reads the CSV and prints the row and column counts.
  - It returns the first `n_rows` rows (5 by default).
  - Asking the agent "what is happening in this Python function?" gave a section-by-section explanation.
- **Importing**: `from helpers import load_and_preview` printed the shape and showed 5 rows. It also printed a dtype warning, because this helper's `read_csv()` lacks the `low_memory=False` the earlier cell used.
- **Re-importing**: Python won't re-import a module that's already loaded. After editing `helpers.py`, click **Restart** on the kernel and rerun your cells.

### 22. Translating the R function into Python ([Notebook or Script?](https://ehsanx.github.io/HDSx/weeks/week05-polyglot-r-deepening/python09-reusable-scripts.html#notebook-or-script))

*02:24:33–02:31:15*

- **Prompt**: "In our `helpers.py` file, can you define the translation for this code?" with `summarise_mean_sd()` pasted in. Naming the target file kept it from creating a new file.
- This time the agent wrote directly into `helpers.py`, though it hadn't written into the notebook earlier. It used `.query()`, `groupby`, `agg`, rounding, `reset_index` and `sort_values`, and kept the same placeholder arguments as the R function.
- After a kernel restart, importing and calling it worked.
- **Module vs notebook**: he could have defined the function in the notebook, but a module is the pattern used outside notebooks.
- **Recap**: in one three-hour block the class reviewed R and applied it to a new language. With R and Python in the same repository, each can check the other.

> [!WARNING]
>
> The agent reported that it had tested the function *on the NHANES data*. Nobody asked it to run code on the data. Sometimes agents ask first; here it just did it. Where you run these tools matters for data privacy.

### 23. Assignment 4 files and `requirements.txt` ([Assignment 4](https://ehsanx.github.io/HDSx/weeks/week05-polyglot-r-deepening/#assignment-4))

*02:31:15–02:34:40*

- Everything goes in `assignments/assignment04-polyglot/submission/`:
  - `polyglot-parity.qmd` for the R work and changes to the function calls;
  - a new notebook `translation.ipynb`;
  - `helpers.py`;
  - the two printed tables and a written comparison of them.
- **`requirements.txt`** (in `.devcontainer/`) lists the Python packages installed in the Codespace. Currently that's pandas ([Why `requirements.txt` Matters](https://ehsanx.github.io/HDSx/weeks/week05-polyglot-r-deepening/python03-packages-reproducibility.html#why-requirements.txt-matters)).
- **Why a fresh Codespace takes about 10 minutes**: it re-downloads the container and reinstalls the R and Python packages, among other set-up steps.
- **Adding packages**: if you want Python plots (Matplotlib, Seaborn, Plotnine, Altair), they'd need adding to this file. The course has kept the package list minimal.

### 24. Clear notebook outputs before committing ([Notebook Output Hygiene](https://ehsanx.github.io/HDSx/weeks/week05-polyglot-r-deepening/python10-git-progress.html#notebook-output-hygiene))

*02:34:40–02:37:49*

- While tidying up, he found that his untitled notebook had been saved outside the submission folder. That explained the confusing working-directory and import behaviour earlier.
- **Under the hood** an `.ipynb` stores each cell's type, its code, printed outputs (whole data frames) and an **execution count**. The count goes up across the whole notebook every time you run a cell.
- **Best practice**: **Clear All Outputs**, save, then commit. You only version-control the source code, because output can always be regenerated by rerunning it.
- **Why**: when several people commit notebooks with different outputs and counts, version control struggles and you get *merge conflicts*. Those weren't covered in class, and you don't want them in a notebook.

> [!WARNING]
>
> Committing notebooks with their outputs left in causes a whole bunch of version-control problems when collaborating. Clear all outputs before you commit.

### 25. Dependency note and wrap-up

*02:37:49–02:39:36*

- The assignment asks for a dependency note (`dependency-note.md`) describing the packages being used and what they do.
- You're responsible for knowing what is installed, even if an agent added it.
- Office hours were after class, in front of the third-floor elevator.
- The last five minutes of class were for help getting Assignment 4 started, especially the R code.

## Code from class

### R pipeline: BMI by income group and gender

Textbook: [Part A: R Pipeline](https://ehsanx.github.io/HDSx/weeks/week05-polyglot-r-deepening/r-deepening-parity.html#part-a-r-pipeline)

```r
library(tidyverse)

nhanes <- read_csv("examples/nhanes-equity/data/nhanes_equity_v6.csv")  # path from the project root

r_summary <- nhanes |>
  filter(!is.na(BMI), !is.na(IncomeGroup), !is.na(Gender)) |>  # drop missing first
  group_by(IncomeGroup, Gender) |>                               # 3 x 2 = 6 groups expected
  summarise(
    n = n(),
    mean_bmi = round(mean(BMI), 2),
    sd_bmi = round(sd(BMI), 2),
    .groups = "drop"
  ) |>
  arrange(IncomeGroup, Gender)                                   # text sorts alphabetically: High, Low, Middle

r_summary
```

In class, the data were first loaded by the agent-written chunk and renamed to `nhanes` so the textbook pipeline would run. The agent's first path used `../` and failed; the root-relative path above is what works in this project.

### R function and reusing it

Textbook: [Part B: R Function](https://ehsanx.github.io/HDSx/weeks/week05-polyglot-r-deepening/r-deepening-parity.html#part-b-r-function)

```r
summarise_mean_sd <- function(data, value, group1, group2) {
  data |>
    filter(!is.na({{ value }}), !is.na({{ group1 }}), !is.na({{ group2 }})) |>  # {{ }} = "use the column passed in"
    group_by({{ group1 }}, {{ group2 }}) |>
    summarise(
      n = n(),
      mean_value = round(mean({{ value }}), 2),
      sd_value = round(sd({{ value }}), 2),
      .groups = "drop"
    ) |>
    arrange({{ group1 }}, {{ group2 }})
}

r_function_summary <- summarise_mean_sd(nhanes, BMI, IncomeGroup, Gender)
r_function_summary

summarise_mean_sd(diamonds, price, cut, color)  # works on tidyverse's diamonds data: 35 rows
```

The instructor then compared `r_summary` with `r_function_summary` using `all.equal()` and column-by-column comparisons. Passing a non-numeric column (`clarity`) as the value makes the function error at the rounding step.

### Mean BMI, R vs Python

```r
mean(nhanes$BMI)                # NA: at least one BMI is missing
mean(nhanes$BMI, na.rm = TRUE)  # 25.648
```

```python
nhanes["BMI"].mean()            # about 25.65: pandas skips missing values by default
```

### Setting up Python and loading NHANES

Textbook: [Load The NHANES Snapshot](https://ehsanx.github.io/HDSx/weeks/week05-polyglot-r-deepening/python05-load-inspect-data.html#load-the-nhanes-snapshot)

```python
import pandas as pd   # pd is the conventional alias

nhanes = pd.read_csv("../../../examples/nhanes-equity/data/nhanes_equity_v6.csv")
```

The textbook's path starts from the notebook's folder. In class the notebook's working directory turned out to be the repository root, so the instructor loaded the file with a root-relative path. The agent's version also added `low_memory=False`. Check yours with `os.getcwd()`.

### Rows and columns

```python
nhanes.shape          # (rows, columns) as a tuple
len(nhanes)           # number of rows
len(nhanes.columns)   # number of columns
```

### Translating the pipeline to pandas

Textbook: [Part C: Python Translation](https://ehsanx.github.io/HDSx/weeks/week05-polyglot-r-deepening/r-deepening-parity.html#part-c-python-translation)

```python
py_summary = (
    nhanes
    .dropna(subset=["BMI", "IncomeGroup", "Gender"])        # like filter(!is.na(...))
    .groupby(["IncomeGroup", "Gender"], as_index=False)     # a list, not c()
    .agg(
        n=("BMI", "size"),
        mean_bmi=("BMI", "mean"),
        sd_bmi=("BMI", "std")
    )
    .sort_values(["IncomeGroup", "Gender"])                 # like arrange()
)

py_summary["mean_bmi"] = py_summary["mean_bmi"].round(2)
py_summary["sd_bmi"] = py_summary["sd_bmi"].round(2)

py_summary
```

The class ran the agent's own translation rather than this exact block. It had the same steps plus `reset_index()`, and after a follow-up prompt it used `.query()` with "not NA" conditions in place of `dropna()`. Its table matched `r_summary`.

### A reusable helper in `helpers.py`

Textbook: [Create `helpers.py`](https://ehsanx.github.io/HDSx/weeks/week05-polyglot-r-deepening/python09-reusable-scripts.html#create-helpers.py)

```python
from pathlib import Path
import pandas as pd

def load_and_preview(path, n_rows=5):
    """Load a CSV, print its shape, and return the first rows."""
    csv_path = Path(path)                   # body indented four spaces
    if not csv_path.exists():
        raise FileNotFoundError(f"Could not find file: {csv_path}")

    data = pd.read_csv(csv_path)
    print(f"Loaded {data.shape[0]} rows and {data.shape[1]} columns")
    return data.head(n_rows)
```

Textbook: [Import It In A Notebook](https://ehsanx.github.io/HDSx/weeks/week05-polyglot-r-deepening/python09-reusable-scripts.html#import-it-in-a-notebook)

```python
from helpers import load_and_preview

preview = load_and_preview("../../../examples/nhanes-equity/data/nhanes_equity_v6.csv")
preview
```

In class the instructor put `helpers.py` at the repository root and passed a root-relative data path, because his notebook was running from the root (see below). The assignment wants `helpers.py` in the submission folder beside `translation.ipynb`. Later, the agent added a Python translation of `summarise_mean_sd()` to the same file.

### What went wrong live

- **Agent's data path failed**: the agent wrote a path relative to the `.qmd` file (`../...`), but the project runs code from the repository root. Prompting "use the path from the project root, not from the file" fixed it, and the agent confirmed the setting in the project's Quarto config.
- **Results sorted high, low, middle**: `arrange()` sorts text alphabetically. This was not an error but an analysis issue. The fix is to treat `IncomeGroup` as an ordinal variable.
- **Parity checks returned `FALSE`**: the instructor had swapped the grouping variables (gender first) and forgotten. Switching them back made the checks pass. `all.equal()` also flagged "2 string mismatches" because the column names differ (`mean_bmi` vs `mean_value`).
- **Agent couldn't write into the notebook**: it won't edit an unsaved or empty `.ipynb`, which is fragile JSON. The fix was pasting by hand or using **Insert at cursor**.
- **`import helpers` failed**: his untitled notebook had been saved outside the submission folder, so its working directory was the root. He moved `helpers.py` to the root to get it working.
- **Edited helper not picked up / failed to import again**: Python doesn't re-import a loaded module. Restarting the kernel and rerunning the cells fixed it.
- **Dtype warning from `load_and_preview()`**: the helper's `read_csv()` lacks the `low_memory=False` used earlier. You can add it and restart the kernel.

## Questions

- **Q:** Do we have to include the prompts we used in our submission, and where do they go? (question partly inaudible)
  **A:** Yes, for this class. Put them in Markdown or as a code comment, above or below the code they produced. Prompts sometimes give unexpected or wrong answers, so keeping them is part of the record and helps you learn. In a real data science job nobody would ask for this.
- **Q:** A student's GitHub page showed their name and the working directory looked right. Were they done?
  **A:** The directory was fine, but they hadn't pushed their branch yet and there was no pull request. They needed to push the branch, then create the pull request.
- **Q:** The assignment mentions a dependency note (`dependency-note.md`). What goes in it?
  **A:** Describe the packages that are installed or added and what they do. Students didn't do the installs themselves, but if you add something, even entirely through an agent ("vibe coded"), you're still responsible for knowing what was added.

## Assignments

- [ ] [Assignment 4: Polyglot Parity](https://ehsanx.github.io/HDSx/assignments/assignment04-polyglot/README.html): due next week. In `assignments/assignment04-polyglot/submission/`, create:
  - `polyglot-parity.qmd` (R pipeline, R function, changes to the function call);
  - `translation.ipynb` (pandas translation);
  - `helpers.py`, called from the notebook;
  - a comparison of the R and Python tables;
  - a dependency note.

  Clear notebook outputs, commit, and submit the repository link on Canvas. It counts toward the best four of six graded assignments.
- [ ] Group project proposal (part one of the group assignment): due the 26th, two weeks after this session, along with a second assignment due the same day.

## Textbook

- [Polyglot Awareness & R Deepening: Where To Write Your R Code](https://ehsanx.github.io/HDSx/weeks/week05-polyglot-r-deepening/#where-to-write-your-r-code): where the agent-created Quarto document for Assignment 4 goes.
- [R Deepening and Parity Check: Part A: R Pipeline](https://ehsanx.github.io/HDSx/weeks/week05-polyglot-r-deepening/r-deepening-parity.html#part-a-r-pipeline): the BMI-by-income-and-gender pipeline read and run in class.
- [R Deepening and Parity Check: Part B: R Function](https://ehsanx.github.io/HDSx/weeks/week05-polyglot-r-deepening/r-deepening-parity.html#part-b-r-function): `summarise_mean_sd()` and `{{ }}`.
- [Polyglot Awareness & R Deepening: R Pipeline and R Function](https://ehsanx.github.io/HDSx/weeks/week05-polyglot-r-deepening/#r-pipeline-and-r-function): checking that the function reproduces the pipeline.
- [R Deepening and Parity Check: More R Mastery Exercises](https://ehsanx.github.io/HDSx/weeks/week05-polyglot-r-deepening/r-deepening-parity.html#more-r-mastery-exercises): changing the function call to new variables.
- [Python vs. R: The Course Position](https://ehsanx.github.io/HDSx/weeks/week05-polyglot-r-deepening/python01-when-and-why.html#the-course-position): R stays the core language; Python is for comparison.
- [Python Environment: Create A Notebook](https://ehsanx.github.io/HDSx/weeks/week05-polyglot-r-deepening/python02-environment.html#create-a-notebook): creating a notebook and selecting a kernel.
- [Packages and Reproducibility: R `library()` vs. Python `import`](https://ehsanx.github.io/HDSx/weeks/week05-polyglot-r-deepening/python03-packages-reproducibility.html#r-library-vs.-python-import): `import pandas as pd`.
- [Load and Inspect Data: Load The NHANES Snapshot](https://ehsanx.github.io/HDSx/weeks/week05-polyglot-r-deepening/python05-load-inspect-data.html#load-the-nhanes-snapshot): loading the CSV with pandas.
- [Load and Inspect Data: Inspect Before Summarising](https://ehsanx.github.io/HDSx/weeks/week05-polyglot-r-deepening/python05-load-inspect-data.html#inspect-before-summarising): `.shape` and row/column counts.
- [Translation Traps: Trap 4: Missing Values](https://ehsanx.github.io/HDSx/weeks/week05-polyglot-r-deepening/python04-translation-traps.html#trap-4-missing-values): R's `NA` mean vs pandas skipping missing values.
- [R Deepening and Parity Check: Part C: Python Translation](https://ehsanx.github.io/HDSx/weeks/week05-polyglot-r-deepening/r-deepening-parity.html#part-c-python-translation): the pandas version of the pipeline.
- [Translation Traps: Trap 2: Indentation](https://ehsanx.github.io/HDSx/weeks/week05-polyglot-r-deepening/python04-translation-traps.html#trap-2-indentation): why the function body must be indented.
- [Reusable Python Scripts: Create `helpers.py`](https://ehsanx.github.io/HDSx/weeks/week05-polyglot-r-deepening/python09-reusable-scripts.html#create-helpers.py): the `load_and_preview()` helper.
- [Reusable Python Scripts: Import It In A Notebook](https://ehsanx.github.io/HDSx/weeks/week05-polyglot-r-deepening/python09-reusable-scripts.html#import-it-in-a-notebook): importing the helper into the notebook.
- [Reusable Python Scripts: Notebook or Script?](https://ehsanx.github.io/HDSx/weeks/week05-polyglot-r-deepening/python09-reusable-scripts.html#notebook-or-script): putting the translated function in a module.
- [Polyglot Awareness & R Deepening: Assignment 4](https://ehsanx.github.io/HDSx/weeks/week05-polyglot-r-deepening/#assignment-4): files to submit.
- [Packages and Reproducibility: Why `requirements.txt` Matters](https://ehsanx.github.io/HDSx/weeks/week05-polyglot-r-deepening/python03-packages-reproducibility.html#why-requirements.txt-matters): the Codespace's Python package list.
- [Git Progress: Notebook Output Hygiene](https://ehsanx.github.io/HDSx/weeks/week05-polyglot-r-deepening/python10-git-progress.html#notebook-output-hygiene): clearing outputs before committing.

---

- prompt: prompt-notes.md @ 47ff9ea
- prompt-hash: d3f96f95a529
- model: claude-opus-5-5 (requested: opus)
- backend: claude
- inputs: transcript-plaud.md, materials.md
- generated: 2026-12-02
