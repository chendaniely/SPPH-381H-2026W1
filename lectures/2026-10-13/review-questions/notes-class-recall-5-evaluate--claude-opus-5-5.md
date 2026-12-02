# Re-reading R in Python with a coding agent: review questions, tier 5 — Evaluate

Date: 2026-10-13

Instructor: Daniel Chen

*Tier 5 of 5: Evaluate. Decide and justify your verdict before you read the answer; the criteria are the ones given in class.*

## 1. Git review: sync `main`, then create a branch

*00:05:38–00:12:58*

- **Q:** A teammate goes straight back to the group repository after a weekend, creates a new branch from their local `main` without running `git pull`, and starts working. Judge this plan.
    - **A:** It is a poor plan. You run `git pull` on `main` first so the new branch starts from what the team has already agreed works. Without it, changes teammates merged on GitHub, such as a cleaned data set, are not on your computer, and you still won't see them. *(00:10:28)*

## 2. Pull requests: sending work to the right repository

*00:12:58–00:19:35*

- **Q:** For an individual homework assignment in your forked HDSx workspace, you click **Create pull request** and accept the default base repository without looking at it. Is that an acceptable way to submit?
    - **A:** No. Because the workspace is a fork, the base defaults to the original instructor repository. Accepting it tries to change the course's repository rather than submitting to your own, which many students had already done. Check that the base points to your own repository. If the PR doesn't appear under your own Pull requests tab after refreshing, it went to the wrong place. *(00:14:46)*

- **Q:** While practising, a student stages and commits every file in the pull request, including rendered images and a leftover `.quarto` folder from an interrupted render. Defend or critique this.
    - **A:** Critique it. Review the file list before merging, because temporary render folders and checkpoint files are things you might want to ignore. The instructor advised not adding images while practising, because images can be overwritten and he should be able to render your document and see the images from it. *(00:16:43–00:17:41)*

## 3. Starting Assignment 4: absolute vs relative paths

*00:23:33–00:27:21*

- **Q:** On your own laptop, you use **Copy Path** to paste the full path to the NHANES CSV into code you will share with your group. Is that acceptable?
    - **A:** No. A full path starts from the top of the computer and contains your own username and folder layout. That stops others from running your code without changing the path. Use the relative path from the project folder, the habit the class was told to build. *(00:25:34–00:26:26)*

## 4. Asking a coding agent to create a Quarto document

*00:27:21–00:34:08*

- **Q:** The coding agent reports "I created `assignment04.qmd` in your submission folder." Can you treat the task as done?
    - **A:** No. Just because it created a file doesn't mean the file works, so a human stays in the loop. Open the file, check it is a proper Quarto document in the right folder, and run its chunks. The agent may also not know the exact file name the assignment specifies unless you give it the assignment. *(00:28:50–00:29:50)*

- **Q:** An AI assistant answers "how do I make the text smaller on Quarto HTML slides?" with a block of custom HTML/CSS changes, and the slides do look right afterwards. Would you keep that solution?
    - **A:** It is a poor solution. Quarto has a built-in one-line option, and pasting the Quarto slides documentation as a reference would have produced it. A result that looks correct but is "wonky" inside becomes a problem when you share the work or someone asks for a change. That is why you give the agent documentation and learn the tool yourself. *(00:30:47–00:32:42)*

## 5. Loading NHANES and fixing the agent's path

*00:34:08–00:43:34*

- **Q:** The agent's data-loading chunk fails, and you reply only "that didn't work." Assess that prompt against an alternative: "Don't use the relative path from the file; use it from the project root."
    - **A:** The second prompt is better. "That didn't work" gives the model no idea what went wrong. Using the technical terms from class tells it exactly what to fix, so it gets there in fewer back-and-forths. *(00:37:30–00:38:28)*

- **Q:** The agent says a Quarto option sets the execution directory to the project root. You have never heard of the option. Should you accept the claim as it stands?
    - **A:** Not without checking. Ask it whether it made this up and to give you the actual link that proves it. Then open the official Quarto documentation for the option and confirm it yourself. Doing this also teaches you how the tool works. *(00:42:36–00:43:34)*

## 6. Reading the Part A pipeline before running it ([Part A: R Pipeline](https://ehsanx.github.io/HDSx/weeks/week05-polyglot-r-deepening/r-deepening-parity.html#part-a-r-pipeline))

*00:43:34–00:52:45*

- **Q:** A reviewer flags `mean_bmi = round(mean(BMI), 2)` in the Part A pipeline as a bug because it has no `na.rm = TRUE`. Is the flag justified?
    - **A:** No. The earlier `filter(!is.na(BMI), !is.na(IncomeGroup), !is.na(Gender))` step has already dropped the missing values, so `na.rm = TRUE` isn't needed there. *(00:46:50)*

## 7. Checking results, and the alphabetical sort

*00:52:45–00:59:27*

- **Q:** The pipeline returns the six rows you predicted, with income groups ordered high, low, middle. Is the table ready to present as it is?
    - **A:** Not yet. Six rows match the prediction of three income groups × two genders. But the order is alphabetical, which forces a "weird mental jump" on whoever reads it. Treat `IncomeGroup` as an ordinal variable (low, middle, high) so it sorts in its natural order. *(00:53:41–00:57:32)*

- **Q:** A classmate insists that sorting the summary by `Gender` first, rather than `IncomeGroup` first, is wrong. Judge the claim.
    - **A:** The claim doesn't hold. Which to sort by depends on your main goal: looking within gender or within income group. There is no right answer, and that decision is yours to make from your question. *(00:58:29)*

## 8. Following up on missing values

*00:59:27–01:05:19*

- **Q:** A teammate prompts the agent, "Why is there missing data in `IncomeGroup`?", and pastes its explanation into the report. Is that acceptable?
    - **A:** No. The model is likely to make something up, because it has no way of knowing why values are missing unless that is documented in the repository. Investigate the missingness yourself: count the missing values per group and think about what missing could mean. For example, someone not working differs from someone with an income of zero. *(01:03:18–01:04:11)*

- **Q:** A variable in your project is 90% missing, and the plan is to silently drop the missing rows and carry on. Judge the plan.
    - **A:** It falls short. A column that is 90% missing calls for deciding whether you really need it, or for doing a sub-analysis of just the respondents who answered. Keeping or dropping missing values in the filtering step is a research decision you have to make deliberately and justify. *(01:01:22)*

## 9. Refactoring into a function with `{{ }}` ([Part B: R Function](https://ehsanx.github.io/HDSx/weeks/week05-polyglot-r-deepening/r-deepening-parity.html#part-b-r-function))

*01:05:19–01:14:00*

- **Q:** To get the same summary for weight, then waist, then another variable, you plan to have the agent copy and paste the Part A pipeline three more times with the column names changed. Recommend for or against.
    - **A:** Recommend against. Copying leaves you with a lot of repeated code, and once you are pasting more than about twice you should turn the code into a function. `summarise_mean_sd()` takes the value and grouping columns as inputs, so you change only the call. *(01:09:06–01:10:03)*

## 10. Checking the function against the pipeline ([R Pipeline and R Function](https://ehsanx.github.io/HDSx/weeks/week05-polyglot-r-deepening/#r-pipeline-and-r-function))

*01:14:00–01:23:28*

- **Q:** You ask an agent to write a complete 500-line analysis in one go, and it runs. Assess this way of working.
    - **A:** It is a poor way to work. A giant block is extremely hard to follow and check. You should be directing the analysis in small pieces, one chunk at a time, so you can defend every decision, such as why it used weight instead of BMI. *(01:14:47–01:15:45)*

- **Q:** `all.equal()` comparing `r_summary` with `r_function_summary` returns a mismatch reporting "2 string mismatches." Should you conclude the function is wrong?
    - **A:** Not from that alone. The mismatch comes from the column names: the pipeline uses `mean_bmi`/`sd_bmi` and the function uses `mean_value`/`sd_value`. Compare the specific columns you care about instead. Still treat a `FALSE` as a real signal: in class, it revealed swapped grouping variables. *(01:21:30–01:22:27)*

- **Q:** The agent writes all your code, so you decide checking code is unnecessary as long as each chunk runs. Defend or reject.
    - **A:** Reject it. When you aren't writing the code, checking code is essentially your only safeguard: calculate the same thing another way and confirm it matches. Running chunks out of order or edits you have forgotten can quietly change results. That happened live in class. *(01:19:46–01:20:36)*

## 11. Reusing the function on new variables and datasets ([More R Mastery Exercises](https://ehsanx.github.io/HDSx/weeks/week05-polyglot-r-deepening/r-deepening-parity.html#more-r-mastery-exercises))

*01:23:28–01:29:45*

- **Q:** Someone calls `summarise_mean_sd(diamonds, clarity, cut, color)` to get a "mean clarity." Is that a sensible use of the function?
    - **A:** No. The function only makes sense with a continuous value whose mean and standard deviation mean something, plus two categorical grouping variables. `clarity` is not a number, so you should expect something wonky, and the function errored at the rounding step. *(01:27:53–01:28:52)*

## 12. Letting the agent load data in a notebook ([Load The NHANES Snapshot](https://ehsanx.github.io/HDSx/weeks/week05-polyglot-r-deepening/python05-load-inspect-data.html#load-the-nhanes-snapshot))

*01:39:25–01:45:54*

- **Q:** A new hire at a hospital plans to open patient data in a coding agent and let it explore freely. Judge the plan.
    - **A:** Reject it. A coding agent can read files on your computer and run code, which has real security and privacy consequences. The instructor warned against starting at a hospital and throwing all your data into an LLM. *(01:43:51)*

- **Q:** With Copilot's model setting on auto, the agent switches models mid-session. Is that a reason to stop and distrust the work?
    - **A:** Not in this workflow. You are making small steps and checking the data at each step, rather than letting the model run a full analysis on its own. So which model is running matters less than your checks. *(01:44:50)*

## 13. Rows and columns: `.shape`, f-strings and `len()` ([Inspect Before Summarising](https://ehsanx.github.io/HDSx/weeks/week05-polyglot-r-deepening/python05-load-inspect-data.html#inspect-before-summarising))

*01:45:54–01:52:35*

- **Q:** The agent's row-and-column code uses tuple unpacking and an f-string you don't understand. You keep it anyway because the numbers print. Is that the right call?
    - **A:** Not the best call. Understanding what that part of the code does is your entry point into the language. Ask "I don't know what that is, can you make it simpler?" In class that produced `len(nhanes)` and `len(nhanes.columns)`. *(01:50:34–01:51:33)*

## 14. Mean BMI in both languages ([Trap 4: Missing Values](https://ehsanx.github.io/HDSx/weeks/week05-polyglot-r-deepening/python04-translation-traps.html#trap-4-missing-values))

*01:52:35–01:59:49*

- **Q:** The agent reports a mean BMI of about 25.65. Should you trust the number without running anything yourself?
    - **A:** Trust it more than a chat answer, but still verify. The agent made a tool call: it actually ran Python and reported the result, rather than making up a number as older tools did. The instructor still ran the code himself, and R's `mean(nhanes$BMI, na.rm = TRUE)` gave the same 25.648. *(01:55:56–01:57:54)*

- **Q:** R's `mean(nhanes$BMI)` returns `NA` while pandas returns a number, and a classmate concludes R's result is broken. Judge the conclusion.
    - **A:** The conclusion is wrong. `NA` means either everything is missing, which isn't the case here, or at least one value is missing. pandas drops missing values automatically while R doesn't, which is a quirk of each language. With `na.rm = TRUE`, R gives the same answer. *(01:53:32, 01:56:56)*

## 15. Recording prompts

*01:59:49–02:04:42*

- **Q:** For Assignment 4, a student leaves their prompts out of the notebook because "no data scientist job would ask for them." Is that acceptable for this class?
    - **A:** No. In this class you keep the prompts you used, in Markdown or as a code comment next to the code. Prompts sometimes give unexpected or wrong answers, so the record matters, and it also helps you learn the language. *(02:00:19–02:00:41)*

## 16. Translating the R pipeline to pandas ([Part C: Python Translation](https://ehsanx.github.io/HDSx/weeks/week05-polyglot-r-deepening/r-deepening-parity.html#part-c-python-translation))

*02:04:43–02:15:01*

- **Q:** The agent translates your R pipeline to pandas, runs it without error and shows a plausible table. Is the translation finished?
    - **A:** No. The agent did not also run the R code and check that the two tables were the same. You have to run `r_summary` and compare. In class the values matched; R only drops a trailing zero. *(02:07:29–02:08:25)*

- **Q:** The pandas translation uses `dropna()` where the R code used `filter(!is.na(...))`. Is that acceptable?
    - **A:** Acceptable here. The R filter's purpose was to drop missing values in those columns, and the agent captured that intent in a different way. If you want one-to-one parity, or plan to filter on more conditions later, prompt for a filter step, which gave `.query()`. *(02:10:17–02:11:13)*

## 17. Reusable helpers in `helpers.py` ([Create `helpers.py`](https://ehsanx.github.io/HDSx/weeks/week05-polyglot-r-deepening/python09-reusable-scripts.html#create-helpers.py))

*02:15:01–02:24:33*

- **Q:** After adding `low_memory=False` to `load_and_preview()` in `helpers.py`, you simply rerun the `from helpers import load_and_preview` cell. Is that enough to pick up the change?
    - **A:** No. Python won't re-import a module that is already loaded. Click **Restart** on the kernel and rerun your cells so the update is imported cleanly. *(02:23:34)*

## 18. Translating the R function into Python ([Notebook or Script?](https://ehsanx.github.io/HDSx/weeks/week05-polyglot-r-deepening/python09-reusable-scripts.html#notebook-or-script))

*02:24:33–02:31:15*

- **Q:** The agent tells you it "tested" its new `helpers.py` function on the NHANES data, though you never asked it to. Was that fine?
    - **A:** It is a data-privacy concern. Nobody told it to run code on the original data; sometimes agents ask first, and here it just went ahead. Where you run these coding tools matters a great deal when real data are involved. *(02:26:30–02:27:25)*

## 19. Assignment 4 files and `requirements.txt` ([Why `requirements.txt` Matters](https://ehsanx.github.io/HDSx/weeks/week05-polyglot-r-deepening/python03-packages-reproducibility.html#why-requirements.txt-matters))

*02:31:15–02:34:40*

- **Q:** You want Seaborn plots in your notebook and plan to use the package without touching `.devcontainer/requirements.txt`. Judge the plan.
    - **A:** It falls short. `requirements.txt` is where the Codespace's Python packages are listed so they get installed. A plotting library such as Seaborn would have to be added there. *(02:33:41)*

## 20. Clear notebook outputs before committing ([Notebook Output Hygiene](https://ehsanx.github.io/HDSx/weeks/week05-polyglot-r-deepening/python10-git-progress.html#notebook-output-hygiene))

*02:34:40–02:37:49*

- **Q:** A group commits `translation.ipynb` with all its printed data frames and execution counts left in. Is that good practice?
    - **A:** No. When several people commit notebooks with different outputs and counts, it causes a whole bunch of version-control problems, including merge conflicts. Run **Clear All Outputs**, save, and commit only the source code, because the output can always be regenerated by rerunning it. *(02:36:39–02:37:37)*

## 21. Dependency note and wrap-up

*02:37:49–02:39:36*

- **Q:** An agent added a package while you were "vibe coding," and you write nothing about it in your dependency note because you didn't install it yourself. Is that acceptable?
    - **A:** No. Even if the agent added it, it is still your responsibility to know what is being installed. Write down which packages were added and what they do. *(02:38:05)*

---

- prompt: prompt-recall-5-evaluate.md @ a4a33f4
- prompt-hash: 2db01fac3469
- model: claude-opus-5-5 (requested: opus)
- backend: claude
- inputs: transcript-plaud.md, materials.md
- notes-input: notes-class-main--claude-opus-5-5.md @ 680e91795138
- generated: 2026-12-02
