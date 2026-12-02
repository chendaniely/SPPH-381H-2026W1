# R functions and a pandas translation: review questions, tier 1 — Remember

Date: 2026-10-13

Instructor: Daniel Chen

*Tier 1 of 5: Remember. Answer each question before you read its answer; tiers 2 to 5 build on these.*

## 1. Where the course is, and what's due

*00:00:46–00:05:38*

- **Q:** Which data science language did this session switch to, to show the same data-processing steps the class had done in R?
    - **A:** Python. The instructor said it is as popular as R, or more popular, depending on who you ask. *(00:01:42)*

- **Q:** Where in the course textbook can you find every assignment and its due date?
    - **A:** In the textbook's assignment schedule section. *(00:02:39)*

- **Q:** State how the graded assignments from this point of the course on are counted.
    - **A:** Each has a grade, and the best four of the six grades count. *(00:03:37)*

- **Q:** What part of the group assignment is due in two weeks, on the 26th?
    - **A:** Part one of the group assignment: putting together the proposal. Two assignments are due that day. *(00:03:37)*

- **Q:** What was due for the group project just before this session?
    - **A:** Getting the group repository set up. *(00:04:07)*

- **Q:** What topic did the instructor say next week's class would cover?
    - **A:** Data visualization. *(00:04:07)*

- **Q:** What happens to your Codespace workspace if you leave it alone for a while?
    - **A:** It closes itself. If you deleted it, it takes a while to start up again. *(00:05:08)*

## 2. Git review: sync `main`, then create a branch

*00:05:38–00:12:58*

- **Q:** What are branches for, as the instructor described them?
    - **A:** They let you collaborate with others while still doing your own work independently. Once your work is committed and pushed to a branch, it is saved somewhere others can see it and help you. *(00:05:38)*

- **Q:** In the Git diagram, what is the "remote"?
    - **A:** The copy of the repository in the cloud, for example GitHub, as opposed to the place where you actually type your code. *(00:08:32)*

- **Q:** Which Git command should you run on the `main` branch before creating a new branch?
    - **A:** `git pull`, so that your `main` matches the remote's `main`. *(00:08:32)*

- **Q:** What does running `git pull` on `main` first guarantee about a new branch?
    - **A:** You always start from what the team has already decided is the working starting point, including edits teammates have already merged. *(00:10:28)*

- **Q:** When VS Code offered to pull automatically every few minutes, what did the instructor choose?
    - **A:** He said no, so that everything stays manual. *(00:09:29)*

- **Q:** What were the branch and the file the instructor created in the Git demo?
    - **A:** A branch called "add name" and a file called `Daniel.txt`. *(00:11:07)*

- **Q:** What do the letters U and M mean next to files in the Git tab?
    - **A:** U means a brand-new file Git hasn't seen before. M means modified: an existing file that is already tracked. *(00:12:01)*

- **Q:** How do you stage a file in the Git tab before committing it?
    - **A:** Click the plus button, which moves the file into the staging area. *(00:12:01)*

- **Q:** After the commit on the "add name" branch, where was that branch relative to `main`?
    - **A:** One commit ahead of the `main` branch. *(00:12:01)*

## 3. Pull requests: sending work to the right repository

*00:12:58–00:19:35*

- **Q:** Which button pushes a new local branch up to GitHub in the demo?
    - **A:** Publish branch. *(00:12:58)*

- **Q:** What did the instructor call the pull request in terms of reviewing your own work?
    - **A:** Your first line of defence, or second, depending on how you count, for reviewing your own work. *(00:12:58)*

- **Q:** For the group project repository, what should the pull request's base read?
    - **A:** `base: main`, because the group project was a template copy. *(00:12:58)*

- **Q:** Where did the individual homework (workspace) repository come from?
    - **A:** It was forked from a co-instructor's repository, when every student clicked the fork button at the start of the course. *(00:13:56)*

- **Q:** What common mistake happens with pull requests for individual homework in the forked repository?
    - **A:** By default the base points back to the instructor's original repository. Many students submitted there, which is an attempt to change the course's repository, not something they were asked to do. *(00:14:46)*

- **Q:** How can you tell that a homework pull request went to the wrong place?
    - **A:** It doesn't appear under your own repository's pull requests, even after you refresh. *(00:17:41)*

- **Q:** How can you change a pull request's base after creating it?
    - **A:** Click the little pencil and change the `main` it points to. *(00:18:37)*

- **Q:** List the unwanted files the instructor said to watch for when reviewing a pull request's file list.
    - **A:** Jupyter checkpoint files, a `.quarto` folder left behind by an interrupted render, a `<file name>_files` folder, and images. *(00:16:43)*

- **Q:** What did the instructor advise about committing images while you are practising?
    - **A:** Don't add the images to your commits manually, because he should be able to render your document and see the images from that. *(00:17:41)*

- **Q:** Which tab of a pull request is where code review happens?
    - **A:** Files changed. *(00:18:37)*

- **Q:** What happens if you don't delete a branch after merging its pull request?
    - **A:** It keeps showing up under the branch tab. Deleting it is optional. *(00:18:37)*

## 4. When teammates change `main`: pulling their work down

*00:19:35–00:23:33*

- **Q:** After merging the pull request, what was missing when the instructor switched back to the local `main` branch?
    - **A:** The `Daniel.txt` file did not exist there. *(00:19:35)*

- **Q:** What did editing a file directly on GitHub's `main` branch stand in for in the demo?
    - **A:** A teammate changing the project without you knowing, for example on a Friday night. *(00:20:08)*

- **Q:** Which button in the status bar did the instructor say does the same job as his manual `git pull`?
    - **A:** The little sync button. *(00:21:03)*

- **Q:** Name the two Git commands that move work between the place you type and GitHub.
    - **A:** Push and pull. *(00:22:03)*

- **Q:** What appeared in the commit graph and in the file after running `git pull` on `main`?
    - **A:** Two new commits, one from the pull request and one from the GitHub edit. The file contained both the line from the pull request and the other change. *(00:22:03)*

## 5. Starting Assignment 4: absolute vs relative paths ([Where To Write Your R Code](https://ehsanx.github.io/HDSx/weeks/week05-polyglot-r-deepening/#where-to-write-your-r-code))

*00:23:33–00:27:21*

- **Q:** Which two path options appear when you right-click a file in VS Code?
    - **A:** Copy Path (the full path) and Copy Relative Path. *(00:24:33)*

- **Q:** How can you recognise a full (absolute) path?
    - **A:** It begins with a slash, meaning it starts from the beginning of the computer. *(00:25:34)*

- **Q:** What does a full path on your own computer contain that makes sharing code harder?
    - **A:** Your computer's username and your own folder layout, so others would have to change the path to run your code. *(00:25:34)*

- **Q:** Where does a relative path start from?
    - **A:** From the folder or project you're working in, here the HDSx workspace folder. *(00:26:26)*

## 6. Asking a coding agent to create a Quarto document

*00:27:21–00:34:08*

- **Q:** What did the instructor ask the agent to create for Assignment 4?
    - **A:** A Quarto document with an example A4 title, a placeholder for name and a simple R code chunk, placed in the submission folder. *(00:27:21)*

- **Q:** State the difference between a coding agent and ChatGPT's web interface, as the instructor described it.
    - **A:** ChatGPT can't modify anything on your computer, so it gives you instructions to follow. A coding agent has access to the computer you're working in and does it for you. *(00:28:50)*

- **Q:** Quote the instructor's caution about the file the agent created.
    - **A:** "Just because it created a file doesn't mean it actually works." There is still a human in the loop. *(00:28:50)*

- **Q:** What does the instructor do whenever the agent needs a bit of help?
    - **A:** He finds a documentation page and tells it to use that as a reference, and not to make things up or invent workarounds. *(00:32:42)*

- **Q:** In the Quarto slides example, what did the AI suggest instead of Quarto's built-in option to shrink text?
    - **A:** Web infrastructure (HTML/CSS) modifications, when Quarto had a one-line setting to make the font smaller. *(00:30:47)*

- **Q:** List the fields in the agent-created Quarto document's header.
    - **A:** A title, an author, a date, and the format set to HTML. *(00:33:38)*

- **Q:** What does `glimpse()` show about a data frame?
    - **A:** The column data types and values. *(00:34:08)*

## 7. Loading NHANES and fixing the agent's path ([Dataset](https://ehsanx.github.io/HDSx/weeks/week05-polyglot-r-deepening/r-deepening-parity.html#dataset))

*00:34:08–00:43:34*

- **Q:** What did `getwd()` show as the working directory in the Quarto document?
    - **A:** The root of the repository. *(00:35:07)*

- **Q:** How can you mark a file path in a prompt so the model knows where it ends?
    - **A:** Wrap it in quotes, or in Markdown backticks. *(00:35:39)*

- **Q:** What wrong assumption did the agent make when it first wrote the data path?
    - **A:** It assumed the working directory is where the file is, not the project root, so its relative path didn't run. *(00:36:36)*

- **Q:** What part of the agent's path could you remove by hand to fix it?
    - **A:** The dot-dot-slashes (`../`). *(00:37:30)*

- **Q:** Quote the prompt the instructor used to fix the agent's path.
    - **A:** "Don't use the relative path from the file. Use it from the project root." *(00:38:28)*

- **Q:** Which project file did the agent find that explained why the root-relative path was right?
    - **A:** The project's Quarto YAML metadata file, which showed this was a Quarto project already set up that way. *(00:39:50)*

- **Q:** What did the instructor ask the agent in order to check a claim it made?
    - **A:** Whether it had made it up, and to give him the actual link proving it. The link was real: the official Quarto documentation for the execution directory. *(00:42:36)*

## 8. Reading the Part A pipeline before running it ([Part A: R Pipeline](https://ehsanx.github.io/HDSx/weeks/week05-polyglot-r-deepening/r-deepening-parity.html#part-a-r-pipeline))

*00:43:34–00:52:45*

- **Q:** What did the instructor rename the agent-created data frame to before running the textbook pipeline?
    - **A:** `nhanes`, to match the textbook code. *(00:44:30)*

- **Q:** What does the instructor look at first when reading tidyverse pipeline code?
    - **A:** The main functions being called: `filter()`, `group_by()`, `summarise()` and `arrange()`. *(00:45:00)*

- **Q:** How many income groups and genders are in the NHANES data, and how many rows did that lead him to expect?
    - **A:** Three income groups and two genders (only male and female are listed), so six rows. *(00:45:00)*

- **Q:** About how many rows does the full NHANES dataset have?
    - **A:** About 105,000 rows. *(00:45:55)*

- **Q:** What does `.groups = "drop"` do at the end of `summarise()`, as described in class?
    - **A:** It drops the grouping automatically. *(00:45:55)*

- **Q:** Why doesn't `mean(BMI)` in the Part A pipeline need `na.rm = TRUE`?
    - **A:** Because the missing values were already dropped by `filter()`. *(00:46:50)*

- **Q:** To how many decimal places does the Part A pipeline round `mean_bmi`?
    - **A:** Two decimal places, using `round()`. *(00:46:50)*

- **Q:** What exercise did students get over the break?
    - **A:** Think about how they would prompt the LLM to produce this pipeline instead of typing it, using several prompts if they wanted. *(00:46:50)*

## 9. Checking results, and the alphabetical sort

*00:52:45–00:59:27*

- **Q:** How did the instructor suggest you think of an LLM that has written code for you?
    - **A:** As another teammate who wrote code and submitted it for review, so you have to figure out whether it works. *(00:52:45)*

- **Q:** How many rows did the Part A pipeline actually return?
    - **A:** Six, matching his prediction. *(00:53:41)*

- **Q:** Which function was being shown in class for the first time in this pipeline?
    - **A:** `arrange()`. *(00:53:41)*

- **Q:** In what order did the income groups appear in the result?
    - **A:** High, low, middle. *(00:53:41)*

- **Q:** Why were the income groups in that order?
    - **A:** They were sorted in alphabetical order. *(00:56:38)*

- **Q:** Define an ordinal variable.
    - **A:** A categorical variable whose categories follow a particular order, such as low, middle, high. *(00:56:38)*

- **Q:** What did the instructor say is no longer the big bottleneck in getting work done?
    - **A:** The code. The bottleneck is now how you think through the problem. *(00:57:32)*

## 10. Following up on missing values

*00:59:27–01:05:19*

- **Q:** What did the instructor notice when he added up the group counts `n`?
    - **A:** They don't add up to the full dataset's 105,000 rows. *(01:00:24)*

- **Q:** Quote the follow-up prompt he gave the agent about missing values.
    - **A:** "Can we count the number of missing in each group?" *(01:00:24)*

- **Q:** How did the agent's code count missing values rather than non-missing ones?
    - **A:** It used `is.na` without the exclamation mark. *(01:02:19)*

- **Q:** What did the missingness table show about some groups?
    - **A:** Some rows have a gender assigned but no income group. *(01:02:19)*

- **Q:** What example did the instructor give of missing income meaning something different from zero income?
    - **A:** People who aren't working may have no income category, which differs from earning zero dollars. *(01:03:18)*

- **Q:** If 90% of a column is missing, what did the instructor say you should do?
    - **A:** Work out whether you really need that column, or do a sub-analysis on just the respondents who answered. *(01:01:22)*

- **Q:** What did the instructor warn would happen if you ask the model why data are missing?
    - **A:** It will probably make something up, unless the reason is documented in the repository. *(01:04:11)*

## 11. Refactoring into a function with `{{ }}` ([Part B: R Function](https://ehsanx.github.io/HDSx/weeks/week05-polyglot-r-deepening/r-deepening-parity.html#part-b-r-function))

*01:05:19–01:14:00*

- **Q:** List the columns returned by `summarise_mean_sd(nhanes, BMI, IncomeGroup, Gender)`.
    - **A:** `IncomeGroup`, `Gender`, `n`, `mean_value` and `sd_value`, in the same six rows as the pipeline. *(01:08:12)*

- **Q:** Define a function, as the instructor did.
    - **A:** A way to reuse blocks of code while changing the inputs. *(01:08:12)*

- **Q:** What rule of thumb did the instructor give for when to turn code into a function?
    - **A:** When you've pasted the same code more than about two times. *(01:09:06)*

- **Q:** Name the four parameters of `summarise_mean_sd()`.
    - **A:** `data`, `value`, `group1` and `group2`. They replace `nhanes`, `BMI`, `IncomeGroup` and `Gender`. *(01:10:03)*

- **Q:** What do R users call the double curly brackets `{{ }}`?
    - **A:** "Curly-curly." *(01:10:03)*

- **Q:** What does `{{ value }}` tell the function to do?
    - **A:** Not to look for a column called `value`, but to use the column passed in, such as `BMI`. *(01:10:59)*

- **Q:** Which function did the instructor use to list all the variables in NHANES?
    - **A:** `names()`. *(01:12:55)*

- **Q:** What alternative to BMI did the instructor suggest, and for which example population?
    - **A:** Weight, for a population of athletes whose BMIs would all be high. *(01:12:55)*

## 12. Checking the function against the pipeline ([R Pipeline and R Function](https://ehsanx.github.io/HDSx/weeks/week05-polyglot-r-deepening/#r-pipeline-and-r-function))

*01:14:00–01:23:28*

- **Q:** What check did the instructor suggest asking the agent for after turning the pipeline into a function?
    - **A:** To run both commands and confirm they give the same value back. *(01:13:53)*

- **Q:** Why work through an analysis one code chunk at a time, according to the instructor?
    - **A:** If the model writes 500 lines at once, the thinking is extremely hard to follow and the work hard to check. *(01:14:47)*

- **Q:** What check does the instructor run when he downloads course grades from Canvas and Gradescope?
    - **A:** He checks that there are no missing values in columns where he shouldn't expect any. *(01:15:45)*

- **Q:** Why did his live parity checks return `FALSE`?
    - **A:** He had swapped the grouping variables (gender first, then income group) and forgotten to change them back. *(01:19:02)*

- **Q:** What warning did the instructor give about checking code, now that you aren't writing the code yourself?
    - **A:** Checking code is your only safeguard. Running things out of order or forgotten edits can make checks fail, so write the same calculation a different way and confirm you get the same result. *(01:20:36)*

- **Q:** Why does `all.equal()` fail when comparing the pipeline result with the function result even when the numbers match?
    - **A:** The pipeline names its columns `mean_bmi` and `sd_bmi`, but the function uses `mean_value` and `sd_value`. *(01:21:30)*

- **Q:** What did the `all.equal()` message report about the column names?
    - **A:** That there were two string mismatches, meaning two column names don't match. *(01:22:27)*

## 13. Reusing the function on new variables and datasets ([More R Mastery Exercises](https://ehsanx.github.io/HDSx/weeks/week05-polyglot-r-deepening/r-deepening-parity.html#more-r-mastery-exercises))

*01:23:28–01:29:45*

- **Q:** In the in-class exercise with `summarise_mean_sd()`, what were students told to modify, and what to leave alone?
    - **A:** Modify the function call, not the function itself. *(01:23:28)*

- **Q:** Which grouping variables did the instructor's NHANES example of a changed function call use?
    - **A:** Education and gender. *(01:25:00)*

- **Q:** Which dataset comes built into tidyverse and was used to reuse `summarise_mean_sd()`?
    - **A:** `diamonds`. *(01:25:58)*

- **Q:** What did `summarise_mean_sd()` return for `price` grouped by `cut` and `color`?
    - **A:** 35 rows, each with the count, mean and standard deviation of price. *(01:26:55)*

- **Q:** What happened when `clarity` was passed as the value variable?
    - **A:** It errored, complaining that it didn't know how to round `clarity`, because `clarity` isn't a number. *(01:27:53)*

- **Q:** List the inputs `summarise_mean_sd()` needs to work properly.
    - **A:** A dataset, one continuous variable and two categorical variables. *(01:28:52)*

## 14. Switching to Python: Jupyter notebooks and kernels ([Create A Notebook](https://ehsanx.github.io/HDSx/weeks/week05-polyglot-r-deepening/python02-environment.html#create-a-notebook))

*01:29:45–01:36:04*

- **Q:** What menu path did the instructor use to create a Jupyter notebook?
    - **A:** File, New File, then Jupyter Notebook. *(01:31:12)*

- **Q:** Why did the class use notebooks for Python rather than Quarto?
    - **A:** Much of the Python data science community works in notebooks, although Quarto can also run Python. *(01:32:11)*

- **Q:** Name the two kinds of cell in a Jupyter notebook.
    - **A:** Code cells (here Python) and Markdown cells. You can switch a cell between the two. *(01:33:13)*

- **Q:** How do you get a rendered Markdown cell back into its editable form?
    - **A:** Double-click it. *(01:33:13)*

- **Q:** Name two ways to run a notebook cell.
    - **A:** Click the little play button, or press Shift+Enter. *(01:34:12)*

- **Q:** What is the kernel that a notebook asks you to choose the first time you run a cell?
    - **A:** Where the Python you want to run is installed. Python can exist in several places on one computer. *(01:35:07)*

- **Q:** Which Python version did the course Codespace run, and how long did the first `import pandas` take?
    - **A:** Python 3.11.17, and the first import took about five seconds. Later runs are faster. *(01:35:07)*

## 15. Loading data with pandas; `import` and aliases ([R `library()` vs. Python `import`](https://ehsanx.github.io/HDSx/weeks/week05-polyglot-r-deepening/python03-packages-reproducibility.html#r-library-vs.-python-import))

*01:36:04–01:39:25*

- **Q:** What Python statement corresponds to R's `library(tidyverse)` in class?
    - **A:** `import pandas`. *(01:34:12)*

- **Q:** Which pandas function reads a CSV file?
    - **A:** `pandas.read_csv()`, almost the same name as R's `read_csv`. *(01:36:04)*

- **Q:** What must Python always be told when you call a function, unlike R after `library()`?
    - **A:** Which library the function comes from. *(01:37:03)*

- **Q:** What notation lets R name a function's package explicitly?
    - **A:** The double colon notation, `package::function`. *(01:37:33)*

- **Q:** What does the keyword `as` do in `import pandas as pd`?
    - **A:** It gives the library a shortcut name, an alias. You could even write `import pandas as pizza`. *(01:38:28)*

- **Q:** What is the conventional alias for pandas?
    - **A:** `pd`. *(01:39:25)*

## 16. Letting the agent load data in a notebook ([Load The NHANES Snapshot](https://ehsanx.github.io/HDSx/weeks/week05-polyglot-r-deepening/python05-load-inspect-data.html#load-the-nhanes-snapshot))

*01:39:25–01:45:54*

- **Q:** What did the agent say it couldn't do when asked to load NHANES in the new notebook?
    - **A:** It couldn't edit an unsaved, empty notebook, so it told the instructor to paste the code into the first cell himself. *(01:40:25)*

- **Q:** What do notebooks usually assume the working directory is, and what was it in this project?
    - **A:** They assume it is where the file is. In this project it was the root of the repository. *(01:41:24)*

- **Q:** Which file did the agent copy its loading code from?
    - **A:** A test notebook the instructor had made earlier for class, `Python class test.ipynb`. *(01:42:55)*

- **Q:** What warning did the instructor give about agents that can run code and read your files?
    - **A:** It has big security and privacy consequences: don't start working at a hospital and throw all your data into an LLM. *(01:43:51)*

- **Q:** What was the agent doing because its model setting was on auto?
    - **A:** Switching between different models during the session. *(01:43:51)*

- **Q:** What is Python's version of R's `getwd()`?
    - **A:** `getcwd`, for "current working directory". *(01:44:50)*

## 17. Rows and columns: `.shape`, f-strings and `len()` ([Inspect Before Summarising](https://ehsanx.github.io/HDSx/weeks/week05-polyglot-r-deepening/python05-load-inspect-data.html#inspect-before-summarising))

*01:45:54–01:52:35*

- **Q:** What were students asked to prompt the agent to find about the NHANES data in their notebook?
    - **A:** How many rows and columns the dataset has. *(01:45:54)*

- **Q:** What is an `.ipynb` file underneath, and what happens if one comma is missing?
    - **A:** It is a JSON file. If a comma is missing, the whole file won't load at all. *(01:47:44)*

- **Q:** Which button puts the agent's suggested code into a notebook cell?
    - **A:** Insert at cursor. *(01:47:44)*

- **Q:** What is Python's equals sign equivalent to in R?
    - **A:** R's assignment arrow, `<-`. *(01:47:44)*

- **Q:** What does `nhanes.shape` return?
    - **A:** Two numbers, the number of rows and the number of columns, as a tuple. *(01:48:38)*

- **Q:** What is the Python feature that assigns `nhanes.shape` to two variables at once?
    - **A:** Multiple assignment, for example `n_rows, n_cols = nhanes.shape`. *(01:48:38)*

- **Q:** What is an f-string, and what do its single curly braces do?
    - **A:** A formatted string. Anything inside `{ }` is replaced by that value from Python. *(01:49:35)*

- **Q:** Which Python function did the simpler version use to count rows and columns?
    - **A:** `len`, for length: the length of the data frame gives the rows, and the length of its columns gives the columns. *(01:51:33)*

## 18. Mean BMI in both languages: missing values and tool calls ([Trap 4: Missing Values](https://ehsanx.github.io/HDSx/weeks/week05-polyglot-r-deepening/python04-translation-traps.html#trap-4-missing-values))

*01:52:35–01:59:49*

- **Q:** What did R return for `mean(nhanes$BMI)`?
    - **A:** `NA`. *(01:52:37)*

- **Q:** State the two reasons a summary statistic in R can come back as `NA`.
    - **A:** Either every value is missing, or there is at least one `NA` somewhere in the column. *(01:52:37)*

- **Q:** What did the instructor warn about the agent running Python on its own?
    - **A:** It could do dangerous things if you're not careful with your prompting. *(01:54:10)*

- **Q:** What mean BMI did the Python code give?
    - **A:** 25.65 (25.64… before rounding), the same as the agent reported. *(01:55:02)*

- **Q:** Define a tool call.
    - **A:** The model executing other things on its own, here running Python from its own command line, and building its answer around the real result. *(01:55:56)*

- **Q:** How does pandas handle missing values when taking a mean, compared with R?
    - **A:** Python drops missing values automatically. R doesn't. *(01:56:56)*

- **Q:** What did R give for `mean(nhanes$BMI, na.rm = TRUE)`?
    - **A:** 25.648, the same number as Python. *(01:56:56)*

- **Q:** How do R and Python each pull out the BMI column?
    - **A:** R uses a dollar sign (`nhanes$BMI`). Python uses square brackets and quotes (`nhanes["BMI"]`). *(01:58:50)*

## 19. Recording prompts, and a Git check during the break

*01:59:49–02:04:42*

- **Q:** In this class, what are you asked to save alongside your code?
    - **A:** The prompts you used. *(02:00:19)*

- **Q:** In what two forms can you record your prompts, and where?
    - **A:** As Markdown or as a code comment, above or below the code. *(02:00:19)*

- **Q:** What did the instructor say about logging basic prompts in a real data science job?
    - **A:** Nobody needs it, and he would question why someone hired as a data scientist was prompting for that. *(01:59:49)*

- **Q:** A student's GitHub page showed their name and the right working directory. What steps were still missing?
    - **A:** Pushing the branch, and then creating the pull request. *(02:02:21)*

## 20. Translating the R pipeline to pandas ([Part C: Python Translation](https://ehsanx.github.io/HDSx/weeks/week05-polyglot-r-deepening/r-deepening-parity.html#part-c-python-translation))

*02:04:43–02:15:01*

- **Q:** What prompt did the instructor use to get a pandas version of the R pipeline?
    - **A:** "Can you translate this R code into Python?" with the R code pasted in. *(02:04:43)*

- **Q:** What did plain ChatGPT not give back when asked to translate the same R code?
    - **A:** A table of results. It doesn't know your dataset, so it only translated the code line by line. *(02:07:29)*

- **Q:** Which check did the agent not do after translating the code?
    - **A:** It did not run the R code as well and check that the two tables were the same. *(02:07:29)*

- **Q:** What small difference between the R and Python tables did the instructor point out?
    - **A:** R drops the trailing zero. The values were otherwise the same. *(02:08:25)*

- **Q:** Where did the agent put the original R code in its pandas translation?
    - **A:** As comments beside the Python code, for reference. *(02:09:23)*

- **Q:** What does `reset_index()` do in the pandas translation?
    - **A:** It makes the result look like a normal flat data frame. *(02:09:23)*

- **Q:** Which pandas method did the first translation use in place of `filter()`?
    - **A:** `dropna()`. *(02:10:17)*

- **Q:** When asked to use a filter step instead, which pandas method did the agent switch to?
    - **A:** `.query()`, with BMI not NA and income group not NA. *(02:11:13)*

- **Q:** How are lists written in Python, and what is the closest R equivalent?
    - **A:** With square brackets. R's `c()` function is a close enough proxy. *(02:12:10)*

- **Q:** Name the pandas equivalents of `summarise()` and `arrange()`.
    - **A:** `agg` (aggregate) for `summarise()`, and `sort_values` for `arrange()`. *(02:13:04)*

- **Q:** What ordering of income groups did the instructor suggest prompting for, to fix the alphabetical sort?
    - **A:** Treat income as an ordinal variable, with low as one, middle as two and high as three. *(02:14:02)*

## 21. Reusable helpers in `helpers.py` ([Create `helpers.py`](https://ehsanx.github.io/HDSx/weeks/week05-polyglot-r-deepening/python09-reusable-scripts.html#create-helpers.py))

*02:15:01–02:24:33*

- **Q:** Which R function reads and runs a separate file of R code, such as one holding a function?
    - **A:** `source()`. It runs the file from top to bottom so you can use its function. *(02:15:30)*

- **Q:** Which keyword defines a function in Python?
    - **A:** `def`, for define. *(02:16:25)*

- **Q:** Reproduce how the instructor said `load_and_preview` would start if written in R.
    - **A:** `load_and_preview <- function(path, rows = 5)`. *(02:16:25)*

- **Q:** How many spaces does Python's official guidance say to indent a function body?
    - **A:** Four spaces. *(02:17:21)*

- **Q:** What error does `load_and_preview` raise if the file path doesn't exist?
    - **A:** A `FileNotFoundError`, which he said is nicer than R, where raising errors takes trickery. *(02:18:18)*

- **Q:** What does `load_and_preview` return, and how many rows by default?
    - **A:** The first rows of the dataset, with all its columns. The default is five rows. *(02:18:18)*

- **Q:** Where do imports usually go in Python code?
    - **A:** At the very top. *(02:20:14)*

- **Q:** Why did `load_and_preview` print a dtype warning that the earlier loading cell didn't?
    - **A:** The earlier code had the `low_memory=False` parameter, which the helper's `read_csv` lacked. *(02:23:34)*

- **Q:** What must you do to re-import a Python module after editing it?
    - **A:** Click Restart on the kernel and rerun your code, because Python won't re-import something already loaded. *(02:23:34)*

## 22. Translating the R function into Python ([Notebook or Script?](https://ehsanx.github.io/HDSx/weeks/week05-polyglot-r-deepening/python09-reusable-scripts.html#notebook-or-script))

*02:24:33–02:31:15*

- **Q:** Where did the instructor tell the agent to put its Python translation of `summarise_mean_sd()`?
    - **A:** In the `helpers.py` file. *(02:24:33)*

- **Q:** What did the agent do with the helpers file that it hadn't done with the notebook?
    - **A:** It wrote back to the file directly. *(02:26:30)*

- **Q:** What did the agent report doing that nobody had asked for, and what warning did that prompt?
    - **A:** It tested the function on the NHANES data. The warning: be very mindful of data privacy and of where you run these tools, because sometimes they ask first and sometimes they just do it. *(02:26:30)*

- **Q:** What did the Python translation keep from the R function's signature?
    - **A:** The same placeholder arguments. *(02:27:56)*

- **Q:** What other way to define the function did the instructor say would also have worked?
    - **A:** Defining it directly in the notebook, as was done in R. The module way was used because it carries over to work outside notebooks. *(02:29:22)*

## 23. Assignment 4 files and `requirements.txt` ([Assignment 4](https://ehsanx.github.io/HDSx/weeks/week05-polyglot-r-deepening/#assignment-4))

*02:31:15–02:34:40*

- **Q:** Name the Quarto file and the Python notebook for Assignment 4's submission folder.
    - **A:** `polyglot-parity.qmd` for the R work and `translation.ipynb` for the Python translation, alongside `helpers.py`. *(02:31:15)*

- **Q:** Where is the Python package list for the Codespace, and what package does it list?
    - **A:** `requirements.txt` under the dev container folder. It lists pandas. *(02:32:12)*

- **Q:** Why does a deleted Codespace take about ten minutes to restart?
    - **A:** It re-downloads the container and reinstalls the R and Python packages, among other setup steps. *(02:32:46)*

- **Q:** List the Python plotting libraries the instructor named that would need adding to `requirements.txt`.
    - **A:** Matplotlib, Seaborn, Plotnine and Altair. *(02:33:41)*

## 24. Clear notebook outputs before committing ([Notebook Output Hygiene](https://ehsanx.github.io/HDSx/weeks/week05-polyglot-r-deepening/python10-git-progress.html#notebook-output-hygiene))

*02:34:40–02:37:49*

- **Q:** What explained the confusing working directories earlier in the Python demo?
    - **A:** The untitled notebook had been saved in the wrong place, not in the submission folder. *(02:34:40)*

- **Q:** What is a notebook's execution count?
    - **A:** A counter that goes up every time you run code, across the whole notebook, not per cell. *(02:35:42)*

- **Q:** What is the best practice before version-controlling a notebook?
    - **A:** Click Clear All Output, then save, and commit that file. *(02:35:42)*

- **Q:** What problem did the instructor warn about when several people commit notebooks with outputs left in?
    - **A:** Different outputs and counts cause a whole bunch of issues with version control, such as merge conflicts. *(02:36:39)*

- **Q:** Why don't you need to version-control a notebook's output?
    - **A:** You can always regenerate it by rerunning the code. *(02:37:37)*

## 25. Dependency note and wrap-up ([Reproducibility Requirements](https://ehsanx.github.io/HDSx/assignments/assignment04-polyglot/README.html#reproducibility-requirements))

*02:37:49–02:39:36*

- **Q:** What goes in the Assignment 4 dependency note?
    - **A:** The packages that have been installed or added, and what they do. *(02:38:05)*

- **Q:** Who is responsible for knowing what an agent installed, even if the work is entirely "vibe coded"?
    - **A:** You are. You still have to know what is being added. *(02:38:05)*

- **Q:** Where were the instructor's office hours after class?
    - **A:** In front of the third-floor elevator. *(02:39:03)*

- **Q:** What were the last five minutes of class for?
    - **A:** Getting started on Assignment 4, with help for anyone stuck getting things running, especially the R code. *(02:39:03)*

---

- prompt: prompt-recall-1-remember.md @ a4a33f4
- prompt-hash: 01819167624a
- model: claude-opus-5-5 (requested: opus)
- backend: claude
- inputs: transcript-plaud.md, materials.md
- notes-input: notes-class-main--claude-opus-5-5.md @ 680e91795138
- generated: 2026-12-02
