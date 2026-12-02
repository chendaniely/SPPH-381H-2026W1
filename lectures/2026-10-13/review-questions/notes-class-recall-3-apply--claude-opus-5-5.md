# Re-reading R in Python: Git, R functions and a pandas translation: review questions, tier 3 — Apply

Date: 2026-10-13

Instructor: Daniel Chen

*Tier 3 of 5: Apply. Work each situation through before you read the answer; tiers 1 (Remember) and 2 (Understand) cover the facts and reasons it relies on.*

## 2. Git review: sync `main`, then create a branch

*00:05:38–00:12:58*

- **Q:** You are about to start a new branch for your group project. A teammate merged cleaned data into `main` on GitHub yesterday. What do you do first, and why?
    - **A:** In the branch tab, switch to `main` and run `git pull` (the Pull button). This copies the remote's changes down to your Codespace. Otherwise the teammate's merged work exists on GitHub but not in your copy, and your new branch starts from an outdated version instead of the one the team has agreed works. *(00:09:29)*

- **Q:** Put these steps in order, from a fresh start to having a new file saved as a commit on its own branch: create the file, click Commit, switch to `main`, type a commit message, create a new branch, click **+** in the Git tab, run `git pull`.
    - **A:** Switch to `main`, run `git pull`, create the new branch (for example `add-name`), create the file, click **+** to stage it, type the message, then click Commit. Pulling before you branch means the branch starts from the team's latest `main`. *(00:12:01)*

- **Q:** You create a brand-new file `Daniel.txt` and also edit the `README` that Git already tracks. Which letter does the Git tab show next to each?
    - **A:** `Daniel.txt` shows **U**, because Git has not seen that file before. The `README` shows **M**, for modified, because it is an existing tracked file. You can mostly ignore these letters, but they tell you which files are new. *(00:12:01)*

- **Q:** You commit `Daniel.txt` on your `add-name` branch. Where does that leave `main` on your computer?
    - **A:** The `add-name` branch moves forward one commit, and `main` stays where it was. The branch is now one commit ahead of `main`, so your work stays separate from your teammates' until it is merged. *(00:12:01)*

## 3. Pull requests: sending work to the right repository

*00:12:58–00:19:35*

- **Q:** You publish a branch in your individual homework workspace, which you forked at the start of the course, and open a pull request. The base repository reads as a co-instructor's repository. What do you change before you click create?
    - **A:** Use the base-repository dropdown and choose your own repository. A forked repo's pull requests point back to the original by default, so leaving the base unchanged means you are asking to change the course's original repository instead of submitting your work. Many students have already sent work there by mistake. *(00:14:46)*

- **Q:** You open a pull request in your group project repository and it already reads `base: main` in your own repository. Do you change anything?
    - **A:** No, leave it alone. The group project was created from a template, not a fork, so there is no source repository for it to point back to. Only a base showing another username or an instructor's repository needs changing. *(00:15:42)*

- **Q:** You created a pull request for your homework, but even after refreshing it does not appear under your own repository's Pull requests tab. What happened, and how do you fix it?
    - **A:** You sent it to the wrong place, most likely the original repository you forked from. Open the pull request and use the pencil icon to change the base so it points to your own repository's `main`. *(00:18:37)*

- **Q:** While reviewing the file list of your pull request, you see a `.quarto` folder, a `<name>_files` folder left by an interrupted render, notebook checkpoint files and some rendered images. What do you do?
    - **A:** Keep those files out of your commits. Checkpoint files and leftover render folders are temporary. While you are practising, don't add rendered images either, because whoever marks your work should be able to render your document and see the images from that. *(00:17:41)*

- **Q:** Your pull request has been reviewed in the Files changed tab. In order, how do you finish, and what is optional?
    - **A:** Click **Merge pull request** to merge the branch into `main`. You may then delete the branch. Deleting is not required; if you keep the branch, it keeps appearing in the branch tab. *(00:18:37)*

## 4. When teammates change `main`: pulling their work down

*00:19:35–00:23:33*

- **Q:** You merged your pull request on GitHub, then switched your Codespace back to `main`. `Daniel.txt` is not there. Why not, and what fixes it?
    - **A:** The merge happened on the remote (GitHub), and your local `main` hasn't been updated yet. Run `git pull` on `main` to bring the merge down. A local branch and the remote can differ until you synchronise them. *(00:22:03)*

- **Q:** You return to the project on Monday. Over the weekend, teammates made changes to `main` on GitHub that you didn't know about. In order, what do you do before starting your next task?
    - **A:** Switch to the `main` branch, then run `git pull`, either from the Git tab or with the sync button in the status bar. Then create the branch for the new task. Push and pull are the two commands that move work between where you type and GitHub. *(00:21:03)*

- **Q:** Your pull request added one line to a file, and a teammate then added another line to the same file directly on GitHub's `main`. After you run `git pull` on `main`, what do you expect to see?
    - **A:** The commit graph updates to show both commits: the merged pull request and the teammate's edit. The file now contains your original line and the teammate's addition, because pulling brought both changes into your local copy. *(00:22:03)*

## 5. Starting Assignment 4: absolute vs relative paths ([Where To Write Your R Code](https://ehsanx.github.io/HDSx/weeks/week05-polyglot-r-deepening/#where-to-write-your-r-code))

*00:23:33–00:27:21*

- **Q:** You right-click the NHANES CSV in VS Code and see **Copy Path** and **Copy Relative Path**. You want to paste the path into `read_csv()` in code your teammates will run. Which do you choose?
    - **A:** **Copy Relative Path**. It starts from the project folder, for example `examples/nhanes-equity/data/nhanes_equity_v6.csv`, so it works for anyone with the project. Get into the habit of not using full paths. *(00:26:26)*

- **Q:** A path in your code begins with `/`. What kind of path is it, and what happens when a teammate runs it on their own laptop?
    - **A:** It is an absolute (full) path, starting from the top of the computer. On your own machine it includes your username and your personal folder layout, which nobody else has. Their computer won't have that location, so the code breaks unless they edit the path. *(00:25:34)*

- **Q:** In Codespaces, the full path looks the same for everyone. Do you still use relative paths?
    - **A:** Yes. Codespaces only simulates the same computer for everyone. On your own computer, or anyone else's, the full path would differ. Only the project folder matters, so use relative paths every time. *(00:26:26)*

## 6. Asking a coding agent to create a Quarto document

*00:27:21–00:34:08*

- **Q:** A coding agent reports that it has created an assignment 4 `.qmd` in your submission folder. What do you do before you build on it?
    - **A:** Open it and check it. Is it in the right folder, is it a `.qmd`, does it have a title, author and `format: html`? Then run its code cells, for example the `glimpse()` chunk. The fact that the agent created a file doesn't mean the file works, so you stay the human in the loop. *(00:34:08)*

- **Q:** You ask an AI how to make the text smaller on a Quarto HTML slide, and it suggests a long set of CSS changes. What do you do instead?
    - **A:** Find the official Quarto documentation page for HTML slides and paste its link into the prompt. Say "use this as a reference; don't make up workarounds." Quarto has a built-in one-line option for smaller text. The CSS route might look correct but is "wonky" inside and hard to share or change later. *(00:31:45)*

- **Q:** The agent named your new file `assignment04.qmd`, but you aren't sure that's the name the assignment asks for. How do you get it to match?
    - **A:** Give the agent the homework assignment page, for example by pasting its link, so it can read the required file names and structure. On its own the agent only guesses. *(00:28:50)*

## 7. Loading NHANES and fixing the agent's path

*00:34:08–00:43:34*

- **Q:** `getwd()` in your Quarto document shows the repository root. The agent's chunk reads the NHANES CSV with a path starting `../`, and the chunk fails. What went wrong, and what is the right path?
    - **A:** The agent assumed the working directory is the folder the `.qmd` sits in, and wrote a path relative to the file. In this project, code runs from the repository root. The path should therefore start from the root: `examples/nhanes-equity/data/nhanes_equity_v6.csv`. *(00:36:36)*

- **Q:** The agent's data chunk failed because of the path. Write a follow-up prompt that will get it fixed quickly.
    - **A:** Something like: "Don't use the relative path from the file; use the path from the project root." Naming the actual problem with the path vocabulary gets a fix in far fewer back-and-forths. "It didn't work" gives the model nothing to go on. *(00:38:28)*

- **Q:** You paste a file path into a prompt and want the model to read the whole path as one item. How do you write it?
    - **A:** Wrap the path in quotes, or in Markdown backticks. Otherwise the model can get confused about where the file name ends, especially if it contains a space. File names without spaces help too. *(00:35:39)*

- **Q:** The agent says your project's `_quarto.yml` already sets the execution directory to the project root. You've never heard of that option. How do you check the claim?
    - **A:** Ask it directly, for example "did you make this up? Give me the actual link that proves this." Then open the link and read the official Quarto documentation for the execution-directory option. Confirming the claim this way also teaches you how the tool works. *(00:42:36)*

## 8. Reading the Part A pipeline before running it ([Part A: R Pipeline](https://ehsanx.github.io/HDSx/weeks/week05-polyglot-r-deepening/r-deepening-parity.html#part-a-r-pipeline))

*00:43:34–00:52:45*

- **Q:** Before you run the `r_summary` pipeline (`filter()` → `group_by(IncomeGroup, Gender)` → `summarise()` → `arrange()`), how many rows do you predict, and why?
    - **A:** Six rows. `IncomeGroup` has three levels and `Gender` has two in this data (male and female). `group_by()` followed by `summarise()` gives one row for each combination, and 3 × 2 = 6. *(00:45:00)*

- **Q:** You meet an unfamiliar tidyverse pipeline. How do you work out what it will do to the data?
    - **A:** Read only the main verbs, in order: `filter()` cuts rows down, `group_by()` sets the groups, `summarise()` calculates per group, and `arrange()` sorts the result. From those you can predict the shape of the output before you run it, for example a short table with fewer rows than the original data. *(00:45:55)*

- **Q:** Inside `summarise()` the pipeline uses `mean(BMI)` with no `na.rm = TRUE`. Will that return `NA` here?
    - **A:** No. The earlier `filter(!is.na(BMI), !is.na(IncomeGroup), !is.na(Gender))` has already dropped the rows with missing BMI, so `na.rm = TRUE` isn't needed. The mean is then rounded to 2 decimals. *(00:46:50)*

- **Q:** You want an LLM to produce the Part A pipeline instead of typing it yourself. How do you go about prompting?
    - **A:** Describe the steps you want (drop missing values, group by income group and gender, count, mean and SD of BMI, sort). You can split this over several prompts instead of one giant one. Knowing the steps is what lets you guide the model and recognise the code it gives back. *(00:46:50)*

## 9. Checking results, and the alphabetical sort

*00:52:45–00:59:27*

- **Q:** `r_summary` ends with `arrange(IncomeGroup, Gender)`. In what order do you predict the income groups will appear?
    - **A:** High, Low, Middle. `arrange()` on a text column sorts alphabetically, not by the natural order of the categories. *(00:56:38)*

- **Q:** You want the table to run Low, Middle, High. What do you ask the agent for, and where in the analysis does that change belong?
    - **A:** Ask it to treat `IncomeGroup` as an ordinal variable, a categorical variable whose levels have an order, going low → middle → high. It is a fundamental data-cleaning step, so it belongs right after the data are loaded, not in the summary calculation. *(00:57:32)*

- **Q:** Your question is about how income groups compare *within* each gender. How do you change the sort?
    - **A:** Sort by gender first, then income group, so each gender's low, middle and high rows sit together. There is no single right order: you choose it from the question you are trying to answer. *(00:58:29)*

## 10. Following up on missing values

*00:59:27–01:05:19*

- **Q:** You add up the `n` column across the six groups of `r_summary`, and the total is far below the number of rows in `nhanes`. Why, and what follow-up do you ask for?
    - **A:** The `filter()` step dropped every row missing BMI, income group or gender, so those rows never reached the counts. A useful follow-up prompt is: "As a follow-up, can we count the number of missing in each group?" *(01:00:24)*

- **Q:** The agent's missingness code groups by income group and gender and counts with `is.na()`, with no `!` in front. What does each count represent?
    - **A:** The number of *missing* values in each group. `is.na()` is TRUE for missing values, so counting it counts the missing ones. Adding `!` (as in `!is.na()`) would count the non-missing ones instead. *(01:02:19)*

- **Q:** Your missingness table shows rows that have a gender but no income group. How do you interpret those rows before deciding what to do with them?
    - **A:** Treat "missing" as something to investigate, not as a value. For example, people who aren't working may have no income category, and that is not the same as an income of zero. What the gap means depends on how the data were collected, so explore it before you decide whether to keep or drop those rows. *(01:03:18)*

- **Q:** You find a column that is 90% missing. What do you do?
    - **A:** Decide whether you really need that column. If you do, consider a sub-analysis of only the respondents who gave an answer. Keeping or dropping missing values at the filtering step is an analytic decision you have to be able to justify. *(01:01:22)*

- **Q:** You are tempted to prompt the agent with "Why is there missing data?" What do you expect, and what should you do instead?
    - **A:** It will probably make something up, because the model can't know why values are missing unless that is documented in your repository. Ask for checks it can actually run, such as missing counts per group, and look in the data's documentation for the reason. *(01:04:11)*

## 11. Refactoring into a function with `{{ }}` ([Part B: R Function](https://ehsanx.github.io/HDSx/weeks/week05-polyglot-r-deepening/r-deepening-parity.html#part-b-r-function))

*01:05:19–01:14:00*

- **Q:** You run `summarise_mean_sd(nhanes, BMI, IncomeGroup, Gender)`. Predict the number of rows and the column names.
    - **A:** The same six rows as the hand-written pipeline, with columns `IncomeGroup`, `Gender`, `n`, `mean_value` and `sd_value`. The function runs the same filter, group, summarise and arrange steps, but its summary columns have generic names. *(01:08:12)*

- **Q:** You have copied the BMI pipeline and pasted it a third time, each time changing the variables by hand. What do you do instead?
    - **A:** Turn the code into a function whose inputs are the data, the value column and the two grouping columns, as `summarise_mean_sd()` does. Once you're pasting the same code more than about twice, repeated copies start to multiply, whether you or the LLM made them. *(01:10:03)*

- **Q:** You want the same summary for weight instead of BMI, still by income group and gender. How do you get it from `summarise_mean_sd()`?
    - **A:** Check the exact column name with `names(nhanes)`. Then call the function with the weight column as the second argument, keeping `IncomeGroup` and `Gender` as the grouping arguments. You change only the call, not the body of the function. *(01:12:55)*

- **Q:** Inside `summarise_mean_sd()`, the code says `mean({{ value }})`. When you call the function with `BMI`, which column gets averaged?
    - **A:** `BMI`. The curly-curly `{{ }}` tells the tidyverse not to look for a column literally called `value`, and to use the column you passed in instead. That swap is what lets one function work with any value column. *(01:10:59)*

## 12. Checking the function against the pipeline ([R Pipeline and R Function](https://ehsanx.github.io/HDSx/weeks/week05-polyglot-r-deepening/#r-pipeline-and-r-function))

*01:14:00–01:23:28*

- **Q:** You have `r_summary` from the pipeline and `r_function_summary` from the function. How do you confirm they agree, given that you didn't write either by hand?
    - **A:** Ask the agent to run both and write code that checks they give the same values, for example with `all.equal()` or column-by-column comparisons. When you aren't writing the code yourself, checking code is your main safeguard. *(01:14:47)*

- **Q:** `all.equal(r_summary, r_function_summary)` fails with a message about "2 string mismatches" in the names. What is different, and how do you check what matters?
    - **A:** The column names differ: the pipeline uses `mean_bmi` and `sd_bmi`, while the function uses `mean_value` and `sd_value`. Compare the specific columns you care about, for example the means against each other, and check that those numbers line up. *(01:22:27)*

- **Q:** Your column-by-column checks between the pipeline and the function return `FALSE`. The numbers look the same but sit in a different order. Earlier you had swapped the grouping variables in the function call to gender first. What fixes it?
    - **A:** Change the call back to `IncomeGroup` then `Gender`, so both results are grouped and sorted the same way, and rerun. Edits you've forgotten about, or chunks run out of order, silently change results, and a failing check is how you catch that. *(01:19:02)*

- **Q:** An agent offers to write your whole analysis in one long go. How do you have it work instead?
    - **A:** One small piece at a time, about one code chunk each, with you directing the next step. Five hundred lines at once are very hard to follow or check. Small steps also let you defend each decision, such as why it used weight instead of BMI. *(01:14:47)*

- **Q:** You load a dataset in which you expect no missing values in the columns you picked. What do you do next?
    - **A:** Ask for code that tabulates or checks for missing values in those columns, and confirm the data match your expectation. Any missing value that shows up is something to investigate before you summarise. *(01:16:41)*

## 13. Reusing the function on new variables and datasets ([More R Mastery Exercises](https://ehsanx.github.io/HDSx/weeks/week05-polyglot-r-deepening/r-deepening-parity.html#more-r-mastery-exercises))

*01:23:28–01:29:45*

- **Q:** Your homework asks you to apply `summarise_mean_sd()` to different variables. Which part of the code do you edit?
    - **A:** Only the function call. Check the column names first, then pass different value and grouping columns as arguments, and leave the function definition alone. *(01:23:28)*

- **Q:** Predict what `summarise_mean_sd(diamonds, price, cut, color)` returns.
    - **A:** A table with one row for each combination of `cut` and `color`, 35 rows in total. Each row gives the count, mean and standard deviation of `price`. `diamonds` comes with the tidyverse, so the function works on it without changes. *(01:26:55)*

- **Q:** You pass `clarity` as the value argument of `summarise_mean_sd()`. What do you expect?
    - **A:** An error about rounding. `clarity` is not a number, so its mean and SD can't be rounded. The value argument must be a continuous variable. *(01:27:53)*

- **Q:** You try `carat` as one of the grouping variables in `summarise_mean_sd(diamonds, price, ...)`. Why is that a poor choice, and what do you pick instead?
    - **A:** `carat` is a continuous variable, so grouping by it doesn't give meaningful categories. Use categorical columns such as `cut` and `color` for the two groups. The function expects one continuous value and two categorical groupings. *(01:26:55)*

## 14. Switching to Python: Jupyter notebooks and kernels ([Create A Notebook](https://ehsanx.github.io/HDSx/weeks/week05-polyglot-r-deepening/python02-environment.html#create-a-notebook))

*01:29:45–01:36:04*

- **Q:** You right-click your submission folder, choose New File, and see no Jupyter Notebook option. How else do you create one?
    - **A:** Use **File → New File** from the menu, then select **Jupyter Notebook**. *(01:31:12)*

- **Q:** You run `import pandas` in a new notebook with `Shift+Enter`, and VS Code asks you to select a kernel. Why, and what do you do?
    - **A:** The kernel is the Python installation that runs the code. A computer can have Python installed in several places, so the notebook needs to know which one to use. Click **Select Kernel** and choose the Python in the Codespace, which already has pandas installed. *(01:35:07)*

- **Q:** You want to write a sentence of explanation between two code cells in your notebook. How do you do it, and how do you edit it later?
    - **A:** Switch the cell type from Python to Markdown and type the prose. Running the cell renders it as formatted text, and double-clicking it brings back the editable version. *(01:34:12)*

- **Q:** The first `import pandas` took about five seconds. What do you expect when you run that cell a second time?
    - **A:** It runs much faster, because pandas is already loaded in the running kernel. The slow first run is only the initial load. *(01:36:04)*

## 15. Loading data with pandas; `import` and aliases ([R `library()` vs. Python `import`](https://ehsanx.github.io/HDSx/weeks/week05-polyglot-r-deepening/python03-packages-reproducibility.html#r-library-vs.-python-import))

*01:36:04–01:39:25*

- **Q:** Your notebook starts with `import pandas` (no alias). Complete the line that reads the NHANES CSV into `nhanes`.
    - **A:** `nhanes = pandas.read_csv("...")`, with the path inside the quotes. Python always names the package a function comes from, so `read_csv` has to be written as `pandas.read_csv`. *(01:36:04)*

- **Q:** You change the import to `import pandas as pd`. How do you now call `read_csv`, and what if someone wrote `import pandas as pizza`?
    - **A:** With `pd`, the call becomes `pd.read_csv(...)`. With `pizza`, it would be `pizza.read_csv(...)`, because `as` just creates an alias. `pd` is the convention for pandas, so use that. *(01:38:28)*

- **Q:** You want your R code to say explicitly which package `read_csv()` comes from, the way Python does. How do you write it?
    - **A:** Use the double-colon notation: `readr::read_csv(...)`. In R you can skip the package name after `library(tidyverse)`. In Python and most other languages, naming the package is the default. *(01:37:33)*

## 16. Letting the agent load data in a notebook ([Load The NHANES Snapshot](https://ehsanx.github.io/HDSx/weeks/week05-polyglot-r-deepening/python05-load-inspect-data.html#load-the-nhanes-snapshot))

*01:39:25–01:45:54*

- **Q:** You ask the agent to import the NHANES data in your new notebook. It replies that it couldn't edit an unsaved, empty notebook and gives you code instead. What do you do?
    - **A:** Paste the code into the first cell yourself and run it, selecting the Python kernel when asked. The agent can't write into an unsaved, empty notebook, so you place the code by hand. *(01:40:25)*

- **Q:** A data path in your notebook fails. You suspect the notebook isn't running from the folder you assumed. How do you check, and what is the usual mismatch?
    - **A:** Check the working directory with Python's `getcwd()` ("current working directory"), the Python version of R's `getwd()`. Notebooks often assume the working directory is the notebook's own folder, but in this project the starting point is the repository root. Write the path to match whatever `getcwd()` reports. *(01:44:50)*

- **Q:** You and a classmate give the agent the same prompt, but your agent's code copies from an old test notebook in your workspace. Why do your answers differ?
    - **A:** A coding agent reads the files in your workspace and uses them as context. Yours found your leftover test file and reused its code, while a workspace without that file gets a different answer. *(01:43:51)*

- **Q:** You start a job at a hospital and are thinking of pointing a coding agent at the folders that hold patient data. What risk do you weigh first?
    - **A:** The agent can read your files and run code on them, which has real security and privacy consequences. Don't throw all your data into an LLM. Use these tools only where the data are allowed to go. *(01:43:51)*

## 17. Rows and columns: `.shape`, f-strings and `len()` ([Inspect Before Summarising](https://ehsanx.github.io/HDSx/weeks/week05-polyglot-r-deepening/python05-load-inspect-data.html#inspect-before-summarising))

*01:45:54–01:52:35*

- **Q:** Predict what `n_rows, n_cols = nhanes.shape` does.
    - **A:** `nhanes.shape` returns two numbers, rows then columns, as a tuple. Multiple assignment unpacks them, so `n_rows` holds the row count and `n_cols` the column count. The `=` here is Python's assignment, like R's `<-`. *(01:48:38)*

- **Q:** The agent's code then prints an f-string, a string starting with `f`, containing `{n_rows}` and `{n_cols}`. What appears on screen?
    - **A:** The text with the actual numbers filled in, showing "rows" with the row count and "columns" with the column count. Anything inside a single pair of curly braces in an f-string is replaced by that Python value. This has nothing to do with R's `{{ }}`. *(01:49:35)*

- **Q:** You don't understand the agent's `print` line for rows and columns. What do you ask, and what kind of alternative might you get?
    - **A:** Ask something like "I don't know what that is, can you make it simpler / find a different way?" One version used `len(nhanes)` for the number of rows and `len(nhanes.columns)` for the number of columns. Each version you ask for teaches you a bit more of the language. *(01:51:33)*

- **Q:** The agent shows you code but won't write it into your `.ipynb` file. Why might it hold back, and how do you get the code into a cell?
    - **A:** An `.ipynb` file is JSON underneath, and one missing comma can stop the whole file from opening, so editing it directly is risky. Click the **Insert at cursor** button to put the code into a cell, or copy and paste it. *(01:47:44)*

## 18. Mean BMI in both languages: missing values and tool calls ([Trap 4: Missing Values](https://ehsanx.github.io/HDSx/weeks/week05-polyglot-r-deepening/python04-translation-traps.html#trap-4-missing-values))

*01:52:35–01:59:49*

- **Q:** `mean(nhanes$BMI)` returns `NA`, although you can see BMI values in the data. What is the cause, and what fixes it?
    - **A:** If the column isn't entirely missing, at least one value is `NA`, and R's `mean()` then returns `NA`. Use `mean(nhanes$BMI, na.rm = TRUE)`, which drops the missing values and gives 25.648. *(01:53:32)*

- **Q:** You run `nhanes["BMI"].mean()` in Python on the same data. Do you expect `NA` or a number?
    - **A:** A number, about 25.65. pandas drops missing values automatically when it takes a mean, while R doesn't unless you add `na.rm = TRUE`. *(01:56:56)*

- **Q:** The agent tells you the mean BMI is 25.65. How do you check that the number is real?
    - **A:** Run the Python code yourself and see that it gives the same value. Then compute it in R with `mean(nhanes$BMI, na.rm = TRUE)`, which gives 25.648. When the two languages agree, the agent's figure came from code it actually ran (a tool call) and was not made up. *(01:56:56)*

- **Q:** You meet `nhanes["BMI"]` in Python code. What would you write for the same thing in R?
    - **A:** `nhanes$BMI`. In Python, square brackets and quotes pull a column out of a data frame; in R, the dollar sign does. *(01:58:50)*

## 19. Recording prompts, and a Git check during the break

*01:59:49–02:04:42*

- **Q:** An agent prompt gave you a working Python cell for your assignment notebook. What else goes into the notebook, and where?
    - **A:** The prompt you used, written as a Markdown cell or a code comment just above or below the code it produced. This course asks you to keep your prompts, partly because recording them helps you learn the language. *(02:00:41)*

- **Q:** One prompt gave you a wrong answer, so you rephrased it and got working code. Do you record only the prompt that worked?
    - **A:** No, keep track of both. Prompts sometimes give unexpected or wrong answers, and the record of how you got to working code is what this class cares about. *(02:00:41)*

- **Q:** Your homework branch exists and your working directory looks right, but there is no pull request on GitHub. What steps remain?
    - **A:** Push (publish) the branch to GitHub, then create the pull request from it. Until both are done, your work hasn't been submitted. *(02:02:21)*

## 20. Translating the R pipeline to pandas ([Part C: Python Translation](https://ehsanx.github.io/HDSx/weeks/week05-polyglot-r-deepening/r-deepening-parity.html#part-c-python-translation))

*02:04:43–02:15:01*

- **Q:** You ask the agent to translate your R pipeline into Python. It runs the Python and shows you a results table. What check remains for you to do?
    - **A:** Run the R code yourself and compare the two tables row by row: the counts, the means and the SDs. The agent translated and ran only the Python. It didn't run the R or confirm the two results match. *(02:08:25)*

- **Q:** You compare the R and Python tables. One shows a value with a trailing zero and the other shows it without. Is that a mismatch?
    - **A:** No. R drops trailing zeros when it prints, and the values themselves are the same. A real mismatch is a different number, count or group label. *(02:08:25)*

- **Q:** You paste the same R pipeline into ChatGPT in a browser and ask for a Python translation. What do you expect to get back, compared with the coding agent?
    - **A:** A line-by-line translation (filter, group, summarise, round, sort) with no table of results. Browser ChatGPT has no access to your dataset and can't run the code. The coding agent can read your files and run the code, so it can show actual output. *(02:06:36)*

- **Q:** The agent's pandas code uses `dropna()` where your R code used `filter(!is.na(...))`. You want a true filter step, to keep parity with R and to allow other filters later. What do you do?
    - **A:** Prompt it to do that step as a filter instead of `dropna()`. It then used `.query()` with "not NA" conditions on `BMI` and `IncomeGroup`. Both versions drop the missing rows, but the filter form mirrors the R code. *(02:11:13)*

- **Q:** Translate R's `group_by(IncomeGroup, Gender)` into pandas. What changes about how you pass the two variables?
    - **A:** It becomes `groupby(["IncomeGroup", "Gender"])`. pandas needs the variables as a list in square brackets, roughly like R's `c()`, while R's `group_by()` just takes them separated by commas. *(02:12:10)*

- **Q:** The pandas version replaces `arrange()` with `sort_values()` on the same columns. Predict the order of the income groups.
    - **A:** High, Low, Middle, the same alphabetical order as the R output. `sort_values()` sorts text alphabetically too. To get Low, Middle, High, prompt for `IncomeGroup` to be treated as an ordinal variable (low = 1, middle = 2, high = 3). *(02:14:02)*

## 21. Reusable helpers in `helpers.py` ([Create `helpers.py`](https://ehsanx.github.io/HDSx/weeks/week05-polyglot-r-deepening/python09-reusable-scripts.html#create-helpers.py))

*02:15:01–02:24:33*

- **Q:** Rewrite the first line of the Python function `def load_and_preview(path, n_rows=5):` in R.
    - **A:** `load_and_preview <- function(path, n_rows = 5) {`. R assigns the word `function` with the parameters to the name. Python uses `def` with the name, followed by the parameters and a colon. *(02:16:25)*

- **Q:** In `helpers.py`, you move one line of `load_and_preview()`'s body back to the left margin. What happens?
    - **A:** Red squiggles and errors appear. Python takes the function to end at the un-indented line, so the lines after it make no sense, for example `csv_path` isn't defined and later lines have an unexpected indent. Everything in the function body must be indented, conventionally by four spaces. *(02:17:21)*

- **Q:** You call `load_and_preview()` with a path to a file that doesn't exist. Predict the result.
    - **A:** It stops with a `FileNotFoundError`, saying it could not find the file. The function checks whether the path exists before it tries to read anything. *(02:18:18)*

- **Q:** You call `load_and_preview()` on the NHANES CSV without giving `n_rows`. What do you see?
    - **A:** A printed line with the number of rows and columns, then the first five rows with all the columns. The function prints the data's shape and returns the head, and `n_rows` defaults to 5. *(02:23:34)*

- **Q:** `load_and_preview()` prints a dtype warning that your earlier `pd.read_csv(..., low_memory=False)` cell didn't. You add `low_memory=False` to the helper's `read_csv()` and rerun the import cell, but the warning is still there. Why, and what fixes it?
    - **A:** Python doesn't re-import a module that is already loaded, so the notebook is still using the old version of `helpers.py`. Restart the kernel, then rerun your cells so the updated file is imported cleanly. *(02:23:34)*

- **Q:** `from helpers import load_and_preview` fails, even though `helpers.py` exists in your submission folder. What do you check?
    - **A:** Where the notebook is saved and what its working directory is. Python looks for `helpers.py` relative to where the notebook runs from. A notebook saved outside the submission folder (for example at the repository root) won't find a helper sitting in the submission folder. Paths and working directories are almost always the cause. *(02:34:40)*

- **Q:** You don't understand what each line of `load_and_preview()` does. How do you use the agent?
    - **A:** Ask it, for example: "What is happening in this Python function?" It gives a section-by-section breakdown: load the CSV, print its size, return the first few rows. *(02:19:16)*

## 22. Translating the R function into Python ([Notebook or Script?](https://ehsanx.github.io/HDSx/weeks/week05-polyglot-r-deepening/python09-reusable-scripts.html#notebook-or-script))

*02:24:33–02:31:15*

- **Q:** You want the agent's Python translation of `summarise_mean_sd()` to go into your existing `helpers.py`, not a new file. How do you phrase the prompt?
    - **A:** Name the target file in the prompt, for example "In our `helpers.py` file, can you define the translation for this code?", and paste the R function. Telling it which file to use keeps it from creating a new one. *(02:25:31)*

- **Q:** The agent reports that it "tested it on the NHANES data", though you never asked it to run anything on your data. What does that mean for real health data?
    - **A:** The agent can run code on your data without asking. Sometimes it asks first, and here it just did it. So where you run these tools matters: only use them in environments where the data are permitted to be read and processed. *(02:27:25)*

- **Q:** The agent's Python version of `summarise_mean_sd()` keeps the R function's placeholder arguments. How do you call it from your notebook for BMI by income group and gender?
    - **A:** Import it from `helpers.py`, then pass the data frame, the value column and the two grouping columns in the same order as in R. It runs the same steps in pandas (`.query()` for not-NA, `groupby`, `agg`, rounding, `reset_index`, `sort_values`), so it should give the same six rows. *(02:27:56)*

## 23. Assignment 4 files and `requirements.txt` ([Assignment 4](https://ehsanx.github.io/HDSx/weeks/week05-polyglot-r-deepening/#assignment-4))

*02:31:15–02:34:40*

- **Q:** You want to make plots in your notebook with Seaborn, which isn't installed in the Codespace. Where do you record it so that it gets installed?
    - **A:** Add it to `requirements.txt` in the `.devcontainer` folder, which lists the Python packages the Codespace installs (currently pandas). Packages listed there get installed when the environment is built. *(02:33:41)*

- **Q:** You delete your Codespace and create a new one. How long do you expect it to take, and why?
    - **A:** About 10 minutes. It re-downloads the container, reinstalls the R and Python packages, and does other set-up steps before everything is loaded. *(02:32:46)*

- **Q:** You are setting up your Assignment 4 files. Where do they go, and which ones do you create?
    - **A:** Everything goes in the submission folder: `polyglot-parity.qmd` for the R work and the changes to the function calls, a new notebook `translation.ipynb`, and the `helpers.py` file. You print out the two tables from R and Python and write a comparison of them. *(02:31:15)*

## 24. Clear notebook outputs before committing ([Notebook Output Hygiene](https://ehsanx.github.io/HDSx/weeks/week05-polyglot-r-deepening/python10-git-progress.html#notebook-output-hygiene))

*02:34:40–02:37:49*

- **Q:** You have finished `translation.ipynb` and are about to commit it. In order, what do you do?
    - **A:** Click **Clear All Outputs**, save the notebook, then stage and commit it. You only version-control the source code. The outputs can always be regenerated by rerunning the code. *(02:36:39)*

- **Q:** You rerun all your notebook cells without changing any code, then look at the file's changes in Git. Predict what has changed.
    - **A:** The stored outputs and the execution counts. The counter rises across the whole notebook every time you run a cell, so the file changes even though your code didn't. Clearing outputs before committing removes this noise. *(02:35:42)*

- **Q:** Two teammates both commit the same notebook with their outputs and execution counts left in. What do you expect when the work is combined?
    - **A:** Problems with version control, such as merge conflicts, because each copy has different outputs and counts. Clearing all outputs before every commit is how you guard against that. *(02:36:39)*

---

- prompt: prompt-recall-3-apply.md @ a4a33f4
- prompt-hash: c587751add14
- model: claude-opus-5-5 (requested: opus)
- backend: claude
- inputs: transcript-plaud.md, materials.md
- notes-input: notes-class-main--claude-opus-5-5.md @ 680e91795138
- generated: 2026-12-02
