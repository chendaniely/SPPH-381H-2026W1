# Re-reading R in Python: Git review, R functions and a pandas translation: review questions, tier 2 — Understand

Date: 2026-10-13

Instructor: Daniel Chen

*Tier 2 of 5: Understand. Explain each answer in your own words before you read it; tier 1 (Remember) covers the facts, tiers 3 to 5 put them to use.*

## 1. Git review: sync `main`, then create a branch

*00:05:38–00:12:58*

- **Q:** Why does a team use branches when several people work in the same repository?
    - **A:** Branches let you collaborate with others while still doing your own work independently. Once your work is committed and pushed to a branch, it is saved somewhere. If you run into problems, an instructor or TA can see your work and help you. *(00:05:38)*

- **Q:** Why should you switch to `main` and run `git pull` before you create a new branch?
    - **A:** A teammate may have made and merged edits that exist on GitHub but not on your computer. For example, someone may say "the clean data set is there," and you still won't see it until you pull. Pulling first means your new branch starts from what the team has already agreed is the working starting point. *(00:09:29)*

- **Q:** Explain the difference between the "remote" and the place where you type your code, and how `git pull` connects them.
    - **A:** The remote is the repository on GitHub. The place where you type is your laptop, which in this course is a Codespace in the cloud. `git pull` is one of the two commands that synchronise work between the two: it brings what is on the remote's `main` branch down to your copy. *(00:08:32)*

- **Q:** VS Code offered to run `git pull` for you automatically. What would clicking yes do, and why did the instructor say no?
    - **A:** Clicking yes makes VS Code run a version of `git pull` every few seconds or minutes. He said no so that every step stays manual and visible during the demo. *(00:09:29)*

- **Q:** What is the difference between a **U** and an **M** next to a file in the Git tab?
    - **A:** **U** marks a brand-new file that Git hasn't seen before, such as the new `Daniel.txt`. **M** means modified: it marks an existing file Git already tracks, such as an edited README. He said you can mostly ignore these letters. *(00:12:01)*

- **Q:** After the commit on the `add-name` branch, why is that branch "one ahead" of `main`?
    - **A:** The commit was made on the new branch, so that branch moves forward. The `main` branch you started from stays where it was and "gets sort of left behind." The graph shows the new commit on the branch, one step past `main`. *(00:11:07)*

## 2. Pull requests: sending work to the right repository

*00:12:58–00:19:35*

- **Q:** Why does the instructor call the pull request a "line of defence"?
    - **A:** The pull request page is a chance to review your own work before it is merged into `main`. You can see everything you contributed, and code review and conversation happen on its **Files changed** tab. *(00:12:58)*

- **Q:** Why must you check the base repository of a pull request for individual homework, and why is this a common mistake?
    - **A:** Your homework repository was forked from a co-instructor's repository, so by default its pull request points back to that original repository. Many students have already sent their work there by mistake. That is an attempt to change the course's original repository, not a submission. Before you create the pull request, use the dropdown to point the base at your own repository. *(00:14:46)*

- **Q:** Compare a repository made from a template (the group project) with a forked repository (the individual homework) when you open a pull request.
    - **A:** A template copy has no source repository, so its pull request should just say `base: main` and you leave that alone. A fork does have a source repository, the instructor's, and that is where its pull requests point unless you change it. That is why the class has two different places to check. *(00:15:42)*

- **Q:** Why should you look through the list of changed files before you merge a pull request?
    - **A:** You may have files in it that you don't want. Examples are Jupyter checkpoint files, or a `.quarto` folder or `<name>_files` folder left behind when a Quarto render stopped partway. Those are files you would ignore rather than commit. *(00:16:43)*

- **Q:** Why did the instructor advise not committing rendered images while you are practising?
    - **A:** You can end up deleting and overwriting images. Also, the instructor should be able to render your document and see your images from that, so you don't need to commit them by hand. *(00:17:41)*

- **Q:** How can you tell that a homework pull request went to the wrong place?
    - **A:** Go to your own repository and open its Pull requests tab. If the pull request you just made isn't there, even after refreshing, you probably sent it to the wrong place. He believed you can fix it with the pencil icon next to the base. *(00:17:41)*

- **Q:** Explain the trade-off of deleting a branch after its pull request is merged.
    - **A:** If you don't delete it, the branch keeps showing up under the branch tab. He deletes merged branches to keep things lean. Deleting is not required, and you can keep the branch if you are more comfortable with that. *(00:18:37)*

## 3. When teammates change `main`: pulling their work down

*00:19:35–00:23:33*

- **Q:** Right after the pull request was merged, why was `Daniel.txt` missing when the instructor switched to `main` in his Codespace?
    - **A:** The merge happened on GitHub, but the local `main` had not been synchronised. Until you pull, the changes exist only in the GitHub repository, not on your computer. *(00:19:35)*

- **Q:** How can the `main` branch change without you knowing?
    - **A:** In a group of three or four people, others may work on the project together, say on a Friday night, and merge changes into `main`. You don't always know that something has happened in the repository. In the demo, the instructor stood in for those teammates by editing the file directly on GitHub's `main`. *(00:20:08)*

- **Q:** Explain what the commit graph and the file showed after the instructor ran `git pull` on `main`.
    - **A:** The graph updated with the two commits made on GitHub: the merged pull request and the direct edit. The file then contained the line from his pull request plus the other person's change. Pulling brought work done on GitHub down to the local computer. *(00:22:03)*

## 4. Starting Assignment 4: absolute vs relative paths ([Where To Write Your R Code](https://ehsanx.github.io/HDSx/weeks/week05-polyglot-r-deepening/#where-to-write-your-r-code))

*00:23:33–00:27:21*

- **Q:** What is the difference between the full (absolute) path and the relative path that VS Code lets you copy?
    - **A:** The full path begins with a slash, which shows it starts from the beginning of the computer. The relative path starts only from the folder or project you are working in. *(00:25:34)*

- **Q:** Why should you avoid full paths in code you share?
    - **A:** On your own computer, a full path contains your username and your personal folder layout. His username is "Dan", and his folders are organised differently from yours. That stops other people from running your code unless they change the path, and only the project folder matters to them. *(00:25:34)*

- **Q:** In GitHub Codespaces the choice of path type hardly matters. Why does the instructor still want you to use relative paths?
    - **A:** Everyone works in the same cloud environment, which nearly simulates the same computer, so full paths look alike for everyone. He still wants you to get into the habit of not using full paths, because on your own computer they would break for others. *(00:24:33)*

## 5. Asking a coding agent to create a Quarto document

*00:27:21–00:34:08*

- **Q:** How does a coding agent differ from ChatGPT in a web browser when you ask it to create a Quarto document?
    - **A:** ChatGPT can't modify anything on your computer. The best it can do is give you detailed instructions to follow and an example to copy and paste. A coding agent has access to the computer you work in, so it can follow its own instructions and create the file itself. *(00:28:50)*

- **Q:** The agent created `assignment04.qmd` in the right folder. Why should you still check it?
    - **A:** Just because the agent created a file doesn't mean it actually works, so there is still a human in the loop. He also wasn't sure the file name matched what the homework specified. You could give the agent the homework assignment link so it reads the instructions. *(00:28:50)*

- **Q:** Why does the instructor paste a link to official documentation into his prompts? Explain his Quarto slides example.
    - **A:** A student asked how to make text smaller on HTML slides. The AI suggested elaborate HTML and CSS changes, when Quarto has a built-in one-line option. Pasting the Quarto slides documentation would have got the answer right. Telling the agent to use the docs as a reference stops it from making things up or inventing its own workarounds. *(00:31:45)*

- **Q:** Why does it matter to learn the tool you're working with, even if the LLM's result looks correct?
    - **A:** The final result might look correct while the agent is "doing something really wonky" inside. That becomes a problem when you share your work or someone asks you to make a change. When you later read the real documentation, nothing matches, and you end up making changes to work around something you should have caught early. *(00:32:42)*

- **Q:** Why does the instructor write verbose, detailed prompts, even for tasks he could do faster by hand?
    - **A:** Being detailed gives him a higher chance that the agent creates something that actually works. *(00:33:38)*

## 6. Loading NHANES and fixing the agent's path

*00:34:08–00:43:34*

- **Q:** What did `getwd()` show in the Quarto document, and why does that matter for the data path?
    - **A:** It showed that the working directory was the root of the repository, not the assignment folder. So the path to `examples/nhanes-equity/...` had to be relative to the project root. *(00:35:07)*

- **Q:** Why is it helpful to wrap a file path in quotes or Markdown backticks when you give it to the agent?
    - **A:** If a file name contains spaces, the model can get confused about where the path ends. Quotes or backticks remove that confusion. Not having spaces in file names also helps. *(00:35:39)*

- **Q:** Why did the agent's first data path fail when the chunk was run?
    - **A:** The agent assumed the working directory is wherever the file sits, so it built a path relative to the document using `../`. In this project the working directory is the project root, so the path was wrong when cells were run one at a time. *(00:36:36)*

- **Q:** Why does a prompt like "use the path from the project root, not from the file" work better than "that didn't work"?
    - **A:** If you just say it didn't work, the model has no idea what you mean. Using the technical terms from class guides the model to the actual problem in fewer back-and-forths. Writing that sentence takes some knowledge of paths. *(00:38:28)*

- **Q:** How did the agent work out why its own solution failed?
    - **A:** Once it was told exactly what the problem was, it looked through the project and found the Quarto project's YAML metadata file. That file already sets up how code runs. It didn't know the file existed before, because nobody had told it to look there. *(00:40:45)*

- **Q:** Why does the instructor sometimes ask the agent "did you just make this up? Give me the actual link"?
    - **A:** It makes the agent prove its claim with official documentation, which he can then open and confirm, here the page on the execution directory option. Doing this also teaches him how the tools work, so the conversation guides his own learning. *(00:42:36)*

## 7. Reading the Part A pipeline before running it ([Part A: R Pipeline](https://ehsanx.github.io/HDSx/weeks/week05-polyglot-r-deepening/r-deepening-parity.html#part-a-r-pipeline))

*00:43:34–00:52:45*

- **Q:** How does the instructor read a tidyverse pipeline he hasn't run yet?
    - **A:** He looks only at the main functions being called: `filter()`, `group_by()`, `summarise()` and `arrange()`. From those he can tell that rows are filtered, calculations are made per group, and the result is sorted. *(00:45:00)*

- **Q:** Why did the instructor expect the BMI pipeline grouped by `IncomeGroup` and `Gender` to return six rows?
    - **A:** He knew from the data that there are three income groups and two genders (only male and female are listed). `group_by()` plus `summarise()` gives one row per combination of groups, so two times three is six. *(00:45:00)*

- **Q:** Why should the summary describe fewer people than the full NHANES data?
    - **A:** NHANES has about 105,000 rows. The `filter()` step keeps only rows where the variables being grouped and summarised are not missing, so some rows are dropped before the calculations. *(00:45:55)*

- **Q:** Why doesn't `mean(BMI)` in this pipeline need `na.rm = TRUE`?
    - **A:** The `filter(!is.na(...))` step earlier in the pipeline has already dropped the missing values. No `NA` is left to break the mean. *(00:46:50)*

## 8. Checking results, and the alphabetical sort

*00:52:45–00:59:27*

- **Q:** Why does the instructor suggest treating the LLM like a teammate who submitted code for review?
    - **A:** You have to work out whether the code works properly, just as you would for a teammate's submission. He did this by comparing the result with what he expected before running it: six rows were expected, and six came out. *(00:52:45)*

- **Q:** Why did the results come out in the order high, low, middle?
    - **A:** `arrange()` sorts by income group first, and the text values are sorted alphabetically. When he asked the agent why the data weren't arranged by income group, it confirmed the alphabetical sort. *(00:56:38)*

- **Q:** Why is it worth fixing the high, low, middle order even though the numbers are correct?
    - **A:** That order forces a "weird mental jump" on whoever reads the table. Sorting high, middle, low or low, middle, high makes the data easier for you, or for anyone you present it to, to understand. *(00:54:37)*

- **Q:** What is an ordinal variable, and how does it help with `IncomeGroup`?
    - **A:** An ordinal variable is a categorical variable whose categories follow a particular order. You can prompt the LLM to process `IncomeGroup` as an order going low, middle, high. Then it sorts in that order instead of alphabetically. *(00:57:32)*

- **Q:** Why is there no right answer to whether the table should sort by income group first or by gender first?
    - **A:** It depends on your main goal: whether you want to look within each gender or within each income group. That is a question you decide as the analyst. The same open-endedness is why the group project is open-ended. *(00:58:29)*

- **Q:** According to the instructor, why is your thinking about data now more important than writing code?
    - **A:** With agents, the code is easier to get because the LLM writes it, so code is no longer the bottleneck. What matters is how you think through the problem and use data terminology to guide the tool. This is why he flipped the class's emphasis toward critical thinking about data. *(00:59:27)*

## 9. Following up on missing values

*00:59:27–01:05:19*

- **Q:** Why don't the group counts (`n`) in the summary add up to the full NHANES row count?
    - **A:** The pipeline drops rows with missing values before counting. So the group totals are far less than the roughly 105,000 rows in the full data. That gap led to the follow-up question of how many values are missing in each group. *(01:00:24)*

- **Q:** Why is it important to count missing values in each group?
    - **A:** A group with a high proportion of missing values is worth exploring further. If 90% of a column is missing, you should ask whether you really need that column, or analyse just the respondents who answered. Keeping or dropping the missing rows at the filtering step is a decision tied to your research question. *(01:01:22)*

- **Q:** How did the agent's code count missing values rather than non-missing ones?
    - **A:** It grouped by income and gender and counted with `is.na()`. It left out the exclamation mark that the filter uses for non-missing values. So it counted the missing values instead of dropping them. *(01:02:19)*

- **Q:** The missing-value table showed people with a gender but no income group. Why might a missing income differ from an income of zero?
    - **A:** These might be people who aren't working, who could have a different kind of income category. An income of zero means someone earns zero dollars, which is not the same as not working. Missing can mean different things, and working out which is up to you. *(01:03:18)*

- **Q:** Why shouldn't you prompt the model with "Why is there missing data?"
    - **A:** The model has no way to know why something is missing unless it is documented in your repository. It is likely to make something up. *(01:04:11)*

## 10. Refactoring into a function with `{{ }}` ([Part B: R Function](https://ehsanx.github.io/HDSx/weeks/week05-polyglot-r-deepening/r-deepening-parity.html#part-b-r-function))

*01:05:19–01:14:00*

- **Q:** Why did the instructor say that fixing the alphabetical order of `IncomeGroup` belongs right after the data are loaded, not in the summary?
    - **A:** Setting the order of categories is fundamental data cleaning that happens right after loading. The summary is a calculation that comes out of the data, which is a separate step. *(01:05:19)*

- **Q:** Why turn the BMI pipeline into a function like `summarise_mean_sd()` instead of copying and changing it?
    - **A:** You might want the same calculation for other grouping variables or another continuous variable. Copying and editing the code, by hand or by the LLM, leaves you with a lot of repeated code. If you are pasting code more than about two times, think about making it a function whose inputs you can change. *(01:10:03)*

- **Q:** How does `summarise_mean_sd()` make the original pipeline generic?
    - **A:** `nhanes` becomes `data`, `BMI` becomes `value`, and `IncomeGroup` and `Gender` become `group1` and `group2` as placeholders. Everything else is pretty much the same as the pipeline. *(01:10:03)*

- **Q:** What does curly-curly (`{{ value }}`) do inside `summarise_mean_sd()`?
    - **A:** It tells the function not to look for a column literally named `value`. Instead it uses the column you passed in, such as `BMI`, and does the swapping for you. Whatever is inside the curly-curly is a variable passed into the function, and that is all you need to know about it. *(01:11:57)*

- **Q:** Why doesn't the function simply type `BMI` into its body?
    - **A:** Typing `BMI` in permanently would defeat the purpose of a function whose inputs you can change. The function uses parameters as placeholders throughout its body instead. *(01:10:59)*

- **Q:** Why might you run the summary function on weight instead of BMI?
    - **A:** BMI combines weight and height. In some populations, such as athletes, BMI values would all be really high, so it might not make sense. Weight could be the more useful value there. *(01:12:55)*

## 11. Checking the function against the pipeline ([R Pipeline and R Function](https://ehsanx.github.io/HDSx/weeks/week05-polyglot-r-deepening/#r-pipeline-and-r-function))

*01:14:00–01:23:28*

- **Q:** Why work through an analysis with an agent one small piece or code chunk at a time?
    - **A:** If the model writes 500 lines in one go, it is extremely hard to follow its thinking and check the work. Small pieces let you direct the analysis yourself, so the model doesn't start interpreting things the wrong way. *(01:14:47)*

- **Q:** Why should you be the one directing the analysis, rather than letting the model do everything?
    - **A:** You should be able to defend every decision. For example, someone might ask why the analysis used weight instead of BMI, which may be the better standardised metric for national data. That is much easier when the analysis comes to you in smaller pieces. *(01:15:45)*

- **Q:** Give an example of writing a check based on what you expect the data to look like.
    - **A:** When the instructor downloads grades from Canvas or Gradescope and picks the columns, he expects no missing values. So he checks for them. You can likewise prompt the agent to look for missing values that shouldn't exist, to confirm the data are doing what you expect. *(01:16:41)*

- **Q:** Why did the instructor's live checks comparing the pipeline with the function return `FALSE`?
    - **A:** Earlier he had swapped the grouping variables, so one result was grouped by gender first and then income group, and he forgot to change it back. The numbers came out in a different order, so they no longer matched. *(01:19:02)*

- **Q:** Why is checking code your main safeguard now that an agent writes your code?
    - **A:** You are no longer writing the code, so you need the code to tell you that what you think is happening is actually correct. Running chunks out of order, or making changes you forget about, can make results silently wrong. Writing the same calculation a second way and confirming it matches catches this. *(01:20:36)*

- **Q:** Why could `all.equal()` fail when the summary numbers are the same, and what did the "2 string mismatches" message mean?
    - **A:** The hand-written pipeline names its columns `mean_bmi` and `sd_bmi`, but the function uses generic names because it has no variable coded in. The message meant two column names differed, which hints at where the difference is. So you may compare only the columns you care about instead of every part of the data frame. *(01:22:27)*

## 12. Reusing the function on new variables and datasets ([More R Mastery Exercises](https://ehsanx.github.io/HDSx/weeks/week05-polyglot-r-deepening/r-deepening-parity.html#more-r-mastery-exercises))

*01:23:28–01:29:45*

- **Q:** In the exercise, what is the difference between changing the function call and changing `summarise_mean_sd()` itself?
    - **A:** You leave the function body as it is and change only the arguments in the call: the dataset, the value variable and the two grouping variables. The function is reused as is. *(01:23:28)*

- **Q:** Why does `summarise_mean_sd()` work on the `diamonds` data, and what do its 35 rows represent?
    - **A:** The function is generic. It needs a data set, a continuous variable and two categorical variables, so it isn't tied to NHANES. Summarising `price` by `cut` and `color` gave one row for each combination of cut and colour, with the count, mean and standard deviation of price. *(01:26:55)*

- **Q:** Why did passing `clarity` as the value variable give an error?
    - **A:** The function only makes sense for a value you can take a mean and standard deviation of. `clarity` is not a number, so something "really wonky" came out, and R complained that it didn't know how to round `clarity`. *(01:27:53)*

## 13. Switching to Python: Jupyter notebooks and kernels ([Create A Notebook](https://ehsanx.github.io/HDSx/weeks/week05-polyglot-r-deepening/python02-environment.html#create-a-notebook))

*01:29:45–01:36:04*

- **Q:** Why repeat an analysis you already did in R when learning Python?
    - **A:** You already know the general steps, so the Python code mostly makes sense on visual inspection. You also already have the correct answer from R, so you can check that Python gives the same numbers. *(01:31:12)*

- **Q:** Why did the class use a Jupyter notebook for Python, even though Quarto can also run Python?
    - **A:** A lot of the Python data science community works in notebooks. So the class looked at that format, which works much like what they already know. *(01:32:11)*

- **Q:** Compare how code and prose are laid out in a Jupyter notebook and in a Quarto (`.qmd`) document.
    - **A:** In a Quarto document, code chunks sit inside the Markdown prose between backticks. A notebook has separate cells instead: each cell is either a code cell or a Markdown cell, and you can switch a cell from one type to the other. *(01:33:13)*

- **Q:** Why does a notebook ask you to select a kernel the first time you run a cell?
    - **A:** A computer can have Python installed in several places. The notebook needs to be sure which Python installation should run your code. *(01:35:07)*

- **Q:** Why did `import pandas` take about five seconds the first time but run faster afterwards?
    - **A:** The first run includes the initial load of the library. Once it has been loaded, running it again is much faster. *(01:35:07)*

## 14. Loading data with pandas; `import` and aliases ([R `library()` vs. Python `import`](https://ehsanx.github.io/HDSx/weeks/week05-polyglot-r-deepening/python03-packages-reproducibility.html#r-library-vs.-python-import))

*01:36:04–01:39:25*

- **Q:** Why does Python code write `pandas.read_csv()` when R code just writes `read_csv()`?
    - **A:** In Python you always have to say which library each function comes from. In R, after `library(tidyverse)`, you can use `read_csv()` directly. *(01:37:03)*

- **Q:** How would you write R code with the same explicit style as Python, and how common is that style?
    - **A:** In R you use the double-colon notation to name the package a function comes from. In Python and almost every other programming language, naming the library is the default behaviour. *(01:37:33)*

- **Q:** Why does Python let you write `import pandas as pd`?
    - **A:** Python makes you name the source of every function, and package names can get long. Typing the full name every time would be tedious. `as` gives the package an alias, any name you like (even `pizza`), and `pd` is the convention for pandas. *(01:38:28)*

## 15. Letting the agent load data in a notebook ([Load The NHANES Snapshot](https://ehsanx.github.io/HDSx/weeks/week05-polyglot-r-deepening/python05-load-inspect-data.html#load-the-nhanes-snapshot))

*01:39:25–01:45:54*

- **Q:** Why might an agent's code for loading NHANES into a notebook use the wrong path in this project?
    - **A:** By default, many notebooks assume the working directory is where the notebook file is. In this project the starting point is the root of the repository. The agent even suggested an alternative path in case the first one didn't work, because of how notebooks behave. *(01:41:24)*

- **Q:** Why might your agent give different code from the instructor's agent for the same prompt?
    - **A:** The agent reads the files on your computer and uses them as context. His agent found a test notebook he had made before class and reused that working code. If that file isn't on your computer, you may get a different answer. *(01:42:55)*

- **Q:** Why did the instructor warn about using coding agents at a hospital?
    - **A:** An agent can run code and read your files, which has a lot of security and privacy consequences. Don't start working at a hospital and throw all of your data into an LLM. *(01:43:51)*

- **Q:** Copilot switched between models mid-session. Why wasn't the instructor concerned?
    - **A:** The class was making small steps and checking the data at each step. The model was not doing a full analysis on its own, so which model ran mattered less. *(01:44:50)*

- **Q:** Why does the working directory still matter in Python, and how do you check it?
    - **A:** It matters because the working directory is how the file you are trying to load is found. The idea from the first day of class applies in any language. In Python you check it with `getcwd` ("current working directory") instead of R's `getwd()`. *(01:44:50)*

## 16. Rows and columns: `.shape`, f-strings and `len()` ([Inspect Before Summarising](https://ehsanx.github.io/HDSx/weeks/week05-polyglot-r-deepening/python05-load-inspect-data.html#inspect-before-summarising))

*01:45:54–01:52:35*

- **Q:** Why might the agent avoid writing directly into an `.ipynb` file? Give the instructor's guess.
    - **A:** Underneath, a notebook file is JSON. If one small comma is wrong, the whole file won't load at all. He guessed that is why the agent gave code to copy and paste, or to insert with **Insert at cursor**, rather than editing the file. *(01:47:44)*

- **Q:** How does the code `n_rows, n_cols = nhanes.shape` work?
    - **A:** `=` assigns a value, like R's `<-`. `nhanes.shape` returns two numbers, rows and columns, as a tuple. Python's multiple assignment hands one number to each of the two variables. *(01:48:38)*

- **Q:** Compare the single curly braces in a Python f-string with R's curly-curly `{{ }}`.
    - **A:** They are very different. In an f-string, anything inside one set of curly braces is replaced by that Python value, so a variable such as the row count can be printed inside a string. R's curly-curly instead swaps in the column passed to a function. *(01:49:35)*

- **Q:** Why ask the agent "I don't know what that is, can you make it simpler?" when you don't understand its code?
    - **A:** Understanding each part of the code is your entry point into learning the language. Asking for another way gave a version using `len()`: `len()` of the data frame gives the number of rows, and `len()` of its columns gives the number of columns. Each version teaches you a bit more of the language. *(01:51:33)*

## 17. Mean BMI in both languages: missing values and tool calls ([Trap 4: Missing Values](https://ehsanx.github.io/HDSx/weeks/week05-polyglot-r-deepening/python04-translation-traps.html#trap-4-missing-values))

*01:52:35–01:59:49*

- **Q:** Why did `mean(nhanes$BMI)` return `NA` in R?
    - **A:** An `NA` from a summary statistic means either every value is missing, which wasn't the case here, or at least one value in the column is missing. One missing value makes the mean `NA` unless you tell R to drop missing values. *(01:53:32)*

- **Q:** Explain what a "tool call" is, and why the agent's mean BMI could be trusted.
    - **A:** A tool call is the agent running something itself, here Python from its own command line. It wrote the code, ran it, saw the number, and wrote its answer around that number. Older AI tools would just make up a number. When the instructor ran the code himself, he got the same value. *(01:55:56)*

- **Q:** Why did the instructor warn that an agent running code on its own needs care?
    - **A:** The agent generated Python code and ran it without being asked to run anything. That could do dangerous things if you are not careful with your prompting. *(01:54:10)*

- **Q:** Python returned a number for mean BMI and R returned `NA`. Explain the difference.
    - **A:** Python automatically drops missing values when taking the mean. R doesn't. With `na.rm = TRUE`, R gives 25.648, the same as Python's 25.65. These are language quirks that you can check by comparing the two. *(01:56:56)*

- **Q:** How can you read the mean-BMI code in both languages even though the notation differs?
    - **A:** Look for words you recognise: something meaning mean or average, something like BMI, and something saying where BMI comes from. R pulls out the column with a dollar sign. Python uses square brackets and quotes. *(01:58:50)*

## 18. Recording prompts, and a Git check during the break

*01:59:49–02:04:42*

- **Q:** Why does this class ask you to keep the prompts you used in your submission?
    - **A:** The course isn't teaching coding from scratch; it is mostly teaching prompting. Prompts sometimes give answers you don't expect or that are wrong, so keeping them records how you got there. It also helps you learn the language. *(02:00:41)*

- **Q:** How does recording prompts in this class differ from what would be expected in a real data science job?
    - **A:** In a real job, nobody needs you to track prompts this basic. He would wonder why you needed to prompt for that at all. In this class, recording them is part of the exercise. *(01:59:49)*

- **Q:** During the break, a student's GitHub showed their name and the working directory looked right. Why weren't they finished?
    - **A:** The directory was fine, but they hadn't pushed their branch yet and had no pull request. They needed to push the branch and then create the pull request. *(02:02:21)*

## 19. Translating the R pipeline to pandas ([Part C: Python Translation](https://ehsanx.github.io/HDSx/weeks/week05-polyglot-r-deepening/r-deepening-parity.html#part-c-python-translation))

*02:04:43–02:15:01*

- **Q:** Why did the coding agent show a table of results for its pandas translation, while ChatGPT gave only code?
    - **A:** The agent translated the code, ran it itself, saw that it didn't error, and showed the actual output. It can do that because it has access to the files on your computer. ChatGPT doesn't know your dataset, so it could only translate the code one line at a time. *(02:07:29)*

- **Q:** What check did the agent not do, and how did the instructor do it instead?
    - **A:** The agent never ran the R code to see whether the R and Python tables matched. The instructor ran the Python code and then the R cell, and compared the two tables. They matched. *(02:08:25)*

- **Q:** The R and Python tables differed in how some numbers were printed. Why was that acceptable?
    - **A:** R drops a trailing zero that Python shows. The values themselves came back exactly the same, so the difference is only in how they are displayed. *(02:08:25)*

- **Q:** Why did the instructor ask the agent to use a filter step instead of `dropna()`?
    - **A:** He wanted one-to-one parity between the Python and R code, and you might want to filter on more than missingness later. The agent switched to `.query()` with "not NA" conditions. He still thought `dropna()` captured the spirit of the R filter, which was dropping missing values. *(02:11:13)*

- **Q:** Why does pandas' `groupby()` take its variables in square brackets when R's `group_by()` doesn't?
    - **A:** In Python, square brackets create a list, and a list is needed because there are several grouping variables. That is close to how R uses `c()`, although R's `group_by()` just takes the variables separated by commas. *(02:12:10)*

- **Q:** What does `reset_index()` do in the agent's pandas translation?
    - **A:** It makes the result look like a normal flat data frame. It is specific to Python and relates to multi-indexes, which the class did not cover. *(02:09:23)*

- **Q:** Why did the pandas result still come out high, low, middle?
    - **A:** `sort_values()` plays the role of `arrange()` and sorts the text alphabetically, just as R did. The ordering problem hadn't been dealt with yet. You could fix it by prompting for an ordinal variable with low, middle and high in order. *(02:14:02)*

## 20. Reusable helpers in `helpers.py` ([Create `helpers.py`](https://ehsanx.github.io/HDSx/weeks/week05-polyglot-r-deepening/python09-reusable-scripts.html#create-helpers.py))

*02:15:01–02:24:33*

- **Q:** Compare how R and Python use a function saved in a separate file.
    - **A:** In R, `source()` runs the file from top to bottom, after which the function is available. In Python, you save the function in a `.py` file and import it. *(02:15:30)*

- **Q:** How does defining `load_and_preview` in Python differ from defining a function in R?
    - **A:** In R you write the function name, the assignment operator, the word `function` and the parameters, for example `load_and_preview <- function(path, rows = 5)`. Python doesn't need that. You write `def`, for "define", followed by the function name and its parameters. *(02:17:21)*

- **Q:** Why does indentation matter in a Python function such as `load_and_preview`?
    - **A:** Everything indented four spaces is part of the function body. When the instructor moved a line out, Python treated the function as ending there. Errors appeared because names such as the CSV path were no longer defined, and an indentation was left where it made no sense. *(02:17:21)*

- **Q:** Why did the instructor like that `load_and_preview` raises a `FileNotFoundError`?
    - **A:** If the path doesn't exist, the function returns a clear "file not found" error. R doesn't have a nice way to raise error messages like this; you need some trickery. *(02:18:18)*

- **Q:** Why did calling `load_and_preview()` print a dtype warning that hadn't appeared before?
    - **A:** The earlier loading code included the `low_memory=False` parameter, and the helper's `read_csv()` call does not. To get the original behaviour back, you would modify the function and restart. *(02:23:34)*

- **Q:** After editing `helpers.py`, why do you need to restart the kernel?
    - **A:** If something has already been imported, Python won't re-import it when you run that cell again. Restarting turns everything off and on, so rerunning your cells cleanly imports your updates. *(02:23:34)*

## 21. Translating the R function into Python ([Notebook or Script?](https://ehsanx.github.io/HDSx/weeks/week05-polyglot-r-deepening/python09-reusable-scripts.html#notebook-or-script))

*02:24:33–02:31:15*

- **Q:** Why did the instructor name `helpers.py` in his prompt to translate `summarise_mean_sd()`?
    - **A:** Naming the file tells the agent where to put the translated function. The function went into that file rather than into some new file the agent created. *(02:25:31)*

- **Q:** The agent reported testing the translated function on the NHANES data. Why did this worry the instructor?
    - **A:** Nobody told the agent to test the function on the original data; it just did it. Sometimes agents ask first, and here it didn't. That is why data privacy and where you run these coding tools matter so much. *(02:27:25)*

- **Q:** Why put the Python translation in a module (`helpers.py`) rather than defining it in the notebook?
    - **A:** Defining it in the notebook would also have worked. The course materials show the module approach because it sets you up for working outside Jupyter notebooks. *(02:29:22)*

- **Q:** Why is it useful to have both R and Python in the same repository?
    - **A:** You know what the analysis should produce, so you can review the code in either language and ask the LLM what a line means. Running both gives you your own checking mechanism, because each language's result can be checked against the other's. *(02:30:21)*

## 22. Assignment 4 files and `requirements.txt` ([Why `requirements.txt` Matters](https://ehsanx.github.io/HDSx/weeks/week05-polyglot-r-deepening/python03-packages-reproducibility.html#why-requirements.txt-matters))

*02:31:15–02:34:40*

- **Q:** What does `requirements.txt` in the dev container record, and why does it list pandas?
    - **A:** It lists the Python packages installed in the Codespace environment. The class has been using pandas, so pandas is what was installed. *(02:32:12)*

- **Q:** Why does a fresh Codespace take about ten minutes to start?
    - **A:** It re-downloads the container, reinstalls the R and Python packages, and does other set-up steps to get everything loaded. *(02:32:46)*

- **Q:** Why does the assignment ask you to look at `requirements.txt` even though everything is already set up?
    - **A:** You might later need another package, such as Matplotlib, Seaborn, Plotnine or Altair for plots in Python. That package would have to be added to the file to be installed. The course has kept the package list minimal, but nothing stops you from adding more. *(02:33:41)*

## 23. Clear notebook outputs before committing ([Notebook Output Hygiene](https://ehsanx.github.io/HDSx/weeks/week05-polyglot-r-deepening/python10-git-progress.html#notebook-output-hygiene))

*02:34:40–02:37:49*

- **Q:** What explained the confusing working-directory behaviour the instructor ran into earlier with his notebook?
    - **A:** While tidying up, he found that his untitled notebook had been saved outside the submission folder, where it was supposed to be. That is why the working directories had behaved oddly. *(02:34:40)*

- **Q:** What is the execution count stored in a notebook, and why does it keep changing?
    - **A:** Every time you run code, a counter goes up. The count is for the whole notebook, not for each cell, so running cells out of order changes the numbers. *(02:35:42)*

- **Q:** Why should you clear all outputs in a Jupyter notebook before committing it?
    - **A:** When several people work on a notebook, they have different outputs and different counts. That causes a whole bunch of problems in version control, including merge conflicts, which you especially don't want in a notebook. Clearing all outputs and saving guards you against this. *(02:36:39)*

- **Q:** Why is it safe to throw away a notebook's output when you version-control it?
    - **A:** You only version-control the source code. The output can always be regenerated by rerunning the code. *(02:37:37)*

---

- prompt: prompt-recall-2-understand.md @ a4a33f4
- prompt-hash: 11fa82d241b9
- model: claude-opus-5-5 (requested: opus)
- backend: claude
- inputs: transcript-plaud.md, materials.md
- notes-input: notes-class-main--claude-opus-5-5.md @ 680e91795138
- generated: 2026-12-02
