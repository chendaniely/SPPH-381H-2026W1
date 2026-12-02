# Starting R in Codespaces: missing values and the core dplyr verbs: review questions, tier 5 — Evaluate

Date: 2026-09-29

Instructor: Daniel Chen

*Tier 5 of 5: Evaluate. Decide and justify your verdict before you read the answer; the criteria are the ones given in class.*

## 1. Housekeeping: rebuilding the codespace and syncing the fork

*00:00:07–00:07:33*

- **Q:** A classmate wants the new browser-preview fix. They plan to click the trash can and delete their codespace right away, without first checking whether their homework edits have been committed and pushed to GitHub. Judge this plan.
    - **A:** It is not acceptable. Deleting a codespace throws away anything in it that has not been committed and pushed, and the instructor warned that you will never see that work again. First open the codespace, make sure everything is committed and pushed, and only then delete it. *(00:02:45)*

- **Q:** While syncing the fork to get the instructor's updates, a student isn't sure which button to press and considers clicking **Discard commits**. Assess whether that is a safe choice.
    - **A:** It is not safe. The class was told to click **Sync fork** and then **Update branch**. Discard commits is the one action that would revert your commits and throw away your changes. Update branch is safe because the instructor does not change the files students edit. *(00:06:21)*

## 2. Today's plan, Copilot credits, and stopping a codespace

*00:07:33–00:11:34*

- **Q:** When a student finishes homework for the day, they either delete their codespace or leave it running until it shuts down on its own. Recommend which habit is better, or a third option, and justify it.
    - **A:** Neither. Stop the codespace instead, by clicking on the running instance and choosing stop. Stopping is like turning the computer off, so it restarts quickly. Deleting means another 5–10 minute load, and leaving it running uses up your monthly workspace time. *(00:09:40)*

## 3. Review, the Dev Container, and checking that everything has loaded

*00:11:34–00:15:56*

- **Q:** A student opens a new codespace and immediately starts running commands, even though their `.qmd` file has no bold headers and no grey code-block backgrounds yet. Judge whether they should carry on.
    - **A:** They should wait. Missing colour coding is a visual cue that the container hasn't finished loading. The instructor found that running commands too eagerly, before everything had turned on, caused problems. Wait another minute, or check that "Quarto" shows up in the command palette, before running anything. *(00:13:58)*

## 4. Running R in the terminal: assignment, printing, and case sensitivity

*00:19:30–00:24:20*

- **Q:** A student writes their assignments without spaces around the arrow, as `patient_age<-55`, to save typing. Assess this habit.
    - **A:** It is a poor habit. The class was told to put spaces on both sides of `<-` so that R knows it is the assignment operator. Without spaces, R may read it as "less than" followed by a negative number, which is not what you mean. *(00:21:23)*

## 5. Vectors with `c()` and the bracketed position numbers

*00:24:20–00:29:27*

- **Q:** A student builds `c(44, 55, 66, "hello")` and plans to compute an average from it. Judge whether this vector is fit for a calculation.
    - **A:** It is not. A vector holds one data type, so adding the text `"hello"` turned every element into a string. Anything that does computation expects all the values to be the same type. The instructor compared it to an Excel column that mixes numbers and text, which formulas can't handle. *(00:25:43)*

## 6. Functions and missing values: spreadsheet `AVERAGE` vs R `mean()`

*00:29:27–00:39:38*

- **Q:** To avoid an `NA` result, a student fills the blank cells of a score column with zeros before averaging. Judge this fix.
    - **A:** It is wrong. Missing is not the same as zero. Zeros are added to the total and also count towards the denominator, so the average changes: in the class example it went from 20 to 10. *(00:33:51)*

- **Q:** A teammate argues that a spreadsheet's `AVERAGE`, which silently skips blank cells, is friendlier and safer than R's `mean()`, which returns `NA`. Critique this claim.
    - **A:** The claim doesn't hold up. R returns `NA` on purpose, because a missing value is ambiguous: should it be skipped, counted as zero, or treated as a sign the data should have been clean? R makes you decide, for example by adding `na.rm = TRUE`. The instructor called the spreadsheet habit of ignoring anything that isn't a number "kind of terrifying". *(00:38:40)*

- **Q:** A student runs `mean()` on a patient age column, gets `NA`, and concludes the column is empty. Assess that conclusion.
    - **A:** It is wrong. If you can clearly see numbers in the column, an `NA` result is a visual cue that the column contains some missing values. R returns a missing value whenever it meets one. It does not mean everything is missing. *(00:35:47)*

## 7. `NA` vs `"NA"` vs empty text

*00:39:38–00:41:20*

- **Q:** When cleaning a form where people submitted homework URLs, an analyst plans to treat a blank answer, a single space and the typed text `"na"` as the same thing as a missing value. Judge this plan.
    - **A:** It is flawed. An empty string, a space and the quoted letters `"NA"` are all different from a real `NA`, which has no quotes. Not submitting, submitting something empty and typing "na" on purpose are different responses that the analyst sees on the other end. With human-entered data you have to recognise each of these, not assume they are the same. *(00:40:36)*

## 8. Strings vs variables, and opening Copilot chat

*00:41:20–00:48:58*

- **Q:** A student opens a data file containing classmates' student ID numbers and addresses, then asks the free Copilot chat in Codespaces a question about their code. Judge this.
    - **A:** It is not acceptable. A file that is open is read into the chat's context by default, and its contents are sent to the model. On the free tier there is no legal agreement, so what you send may become training data: "if you're not paying for it, you're the actual product." Close the file or remove it with the X before chatting. *(00:45:46)*

- **Q:** A student reasons that because hospitals use AI tools with patient data, it must be fine to use the free Copilot on private health data too. Critique this reasoning.
    - **A:** The reasoning fails. Hospitals can do this because they have a legal agreement with the provider that conversations and data won't be stored or used as training data. The class's free version has no such agreement, which is why the course uses only public data sets. *(00:44:54)*

## 9. Using chat to explain errors

*00:48:58–00:51:18*

- **Q:** A beginner gets an R error they don't understand. They decide not to paste it into Copilot chat, believing they should work out every message alone. Assess this decision.
    - **A:** It isn't the habit the class recommended. Pasting an error with "Explain this R error message" is something the instructor said you should be doing regularly, and nothing stops a first-time coder from doing so. If the answer is too long, ask for it "in one sentence". *(00:49:55)*

## 10. Checklist before the break

*00:51:18–01:01:24*

- **Q:** A student opens a new terminal, types `3 + 3`, gets an error, and concludes R is broken in their codespace. Judge this conclusion.
    - **A:** It is wrong. Without first running the command capital `R`, the terminal is not in the R environment, so it doesn't know what `3` is. Start R with `R` and try again. *(00:52:15)*

## 11. Copying the assignment into the submissions folder

*01:01:24–01:06:46*

- **Q:** A student does all of this week's work directly in the starter analysis `.qmd` inside the assignments folder and never copies it into the submissions folder. Assess this approach.
    - **A:** It doesn't meet the course's process. Copying the file into the submissions folder is how you tell staff which assignment to grade. Keeping your work in your own copy also lets the instructor update the original assignment files without touching your edits. *(01:02:53)*

## 12. Running chunks, loading the tidyverse, and reading the NHANES CSV

*01:06:46–01:13:42*

- **Q:** After loading `nhanes_equity.csv` with `read_csv()`, a student sees `NA` in a column, but it isn't in the red missing-value styling. They move straight on to analysis. Judge this.
    - **A:** It is premature. If a value doesn't show up as `NA` in the red colour, R is not reading it as missing. It may be the text `"NA"`, for example from typing NA into a spreadsheet. The instructor said the first thing to do when you load a data set is check whether missing values are really being read as missing. *(01:12:51)*

## 13. Asking Copilot about selected code, and usage limits

*01:13:42–01:18:06*

- **Q:** A student on the free Copilot tier collects a list of questions about the starter file and sends them all in one message rather than one at a time. Assess this strategy.
    - **A:** It is sensible. The allowance is counted by messages sent, so batching uses less of the free tier. The instructor said this is probably a good way to work while you are learning, because you aren't relying on the tool to be fully automatic. *(01:17:08)*

## 14. Exploring a data frame: `dim()`, brackets, `names()`, `glimpse()`

*01:18:06–01:26:33*

- **Q:** A student counts down the printed output, finds that the value they need is item 17, and writes code that always takes position 17. Critique this approach.
    - **A:** It is fragile. Positions change when you get new data, when rows are added or sorted, or when a column is inserted, just as cell B7 in a spreadsheet won't always hold the same value. Write code that pulls out the particular value you need, rather than hardcoding a position. *(01:21:57)*

- **Q:** A student argues that because an LLM can write any command, they don't need to know that functions like `names()` exist. Judge this argument.
    - **A:** It is only half right. LLMs mean you no longer have to remember or type these commands. But you still have to know the feature exists, such as being able to check that all your columns were read in, so that you know what to ask for. *(01:23:47)*

- **Q:** A student wants to see what values the race variable holds, and relies on printing `nhanes`. Judge whether printing is the better tool here than `glimpse()`.
    - **A:** It isn't. Plain printing is truncated to what fits on screen and shows only the top-left corner of the data. `glimpse()` lists every column with its type and a sample of its values. It suits the question of what is happening in a particular column. *(01:25:42)*

## 15. Counting missing values: nested functions, `is.na()`, `colSums()`

*01:26:33–01:39:20*

- **Q:** `colSums(is.na(nhanes))` shows that a pregnancy question is missing for many respondents. A teammate calls this a data-collection failure and wants to report it as an error. Assess this judgment.
    - **A:** It is probably mistaken. Surveys like NHANES use skip logic to reduce survey fatigue, so a pregnancy question isn't asked of people who aren't biologically female. The analyst still receives every column, so many values are legitimately missing. Think about why the data are missing before treating it as an error. *(01:37:31)*

- **Q:** One column turns out to be missing for the vast majority of its rows, and a student still plans to build their analysis on it. Judge this plan.
    - **A:** It is risky. A column where most of the values are missing is probably not very useful for analysis. Its missingness may also point to a problem in how the data were collected. Counting missing values per column is meant to catch exactly this before you go further. *(01:36:11)*

## 16. The pipe: reading code left to right

*01:39:20–01:42:17*

- **Q:** An AI assistant returns `colSums(is.na(nhanes))`. A student accepts it as-is, even though they find nested code hard to read. Recommend whether to keep it or ask for something else, and justify it.
    - **A:** Ask the assistant for the piped version, `nhanes |> is.na() |> colSums()`. It does exactly the same thing but reads left to right, like English. You are still responsible for the result, so ask the agent to write code you can actually read and check. *(01:41:16)*

## 17. `filter()`: keeping rows

*01:42:17–01:50:26*

- **Q:** Asked to keep NHANES respondents aged 65 or older, an LLM returns a base-R bracket version that gives the same rows as `nhanes |> filter(Age >= 65)`. Since it is correct, should it go into the codebase as is?
    - **A:** No. It is technically correct, but it doesn't match the course's tidyverse style, and you want your coding style to be consistent. Prompt the LLM with something like "Please rewrite this in tidyverse syntax", or hint it towards dplyr. *(01:47:35)*

- **Q:** `nhanes |> filter(age >= 65)` fails, and a student concludes that the data set has no age variable. Judge this conclusion.
    - **A:** It is wrong. R is case sensitive, and the column is `Age` with a capital A, which `names(nhanes)` would show. This kind of subtle typo is the number-one problem when coding for the first time. When asking an LLM for help, paste both the code and the error message. *(01:48:32)*

## 18. `select()`: keeping columns

*01:50:26–01:54:40*

- **Q:** A hospital team proposes emailing a CSV of patient data to everyone who needs it, rather than keeping it in a database. Critique this proposal.
    - **A:** It is a poor plan. Every laptop ends up with its own copy, so there is no central, true, up-to-date version. CSV and Excel files are not good sources when many people read and edit at once, which is what databases are built for. dplyr code can talk to a database too. *(01:50:54)*

## 19. `mutate()` and `case_when()`: creating and changing columns

*01:54:40–02:01:21*

- **Q:** A student wants to describe the spread of BMI across the population. They first recode BMI into underweight, normal, overweight and obese with `case_when()`. Judge whether this suits their question.
    - **A:** It doesn't. Whether to bin depends on the research question. Categories suit counting how many people are underweight. To describe the spread of the values, you probably want the raw numbers. *(01:57:32)*

- **Q:** A student doesn't trust the cascading `case_when()` BMI recode, worried that 18.5 might get caught by the "less than 25" condition. They ask the LLM to rewrite it with explicit ranges. Defend or reject this request.
    - **A:** Defend it. `case_when()` takes the first match, so the original is fine. But the instructor called asking for explicit ranges, such as `>= 18.5` and `< 25`, totally valid. He sometimes writes his own code that way so he can read what is actually happening. *(02:01:21)*

- **Q:** A teammate reasons that because the LLM's recode code ran without errors, their recoded BMI results must be correct. Assess this reasoning.
    - **A:** It is incomplete. The instructor said you can usually assume the generated code itself is written properly, but there might still be errors in your data. Code that runs says nothing about whether the data feeding it is right. *(01:58:30)*

## 20. `summarize()` and `group_by()`

*02:01:21–02:08:35*

- **Q:** After `filter(!is.na(BMI))`, a `summarize()` step still returns `NA` for the mean BMI. A student puts that table in their report anyway. Judge this.
    - **A:** It shouldn't go in. Missing BMI has already been filtered out, so an `NA` here is even more surprising. It is a red flag that something is going wrong, and you need to go back and find out what. *(02:05:34)*

## 21. Writing custom functions by prompting the LLM

*02:08:35–02:16:11*

- **Q:** An LLM-written summary function returns `NA` for the mean of the BMI column of `nhanes`. A student decides the function is fine and reports the `NA`. Critique this.
    - **A:** It isn't fine. The data have missing values, so `mean()` and `sd()` need `na.rm = TRUE`. The instructor said even he often forgets this. Tell the LLM that your data set has missing values and that the mean is coming back as `NA`, so it can fix the function. *(02:13:50)*

- **Q:** A function was prompted to take a data frame and a column name as a string. A student plans to call it on an entire data frame alone. Judge whether this will work.
    - **A:** It won't work as intended. A function only works with the inputs it was designed and prompted for. Giving it something else isn't what the function does. *(02:09:32)*

- **Q:** A student needs the same count, missing, mean and SD summary for many NHANES variables. They plan to copy and paste the calculation code for each one rather than wrap it in a function. Assess this plan.
    - **A:** A custom function is the better choice. The reason to write one is a calculation you need repeatedly that isn't built in, so you don't have to rewrite the code 50 times. In class, calling the same function with `"Age"` instead of `"BMI"` gave the same summary for age. *(02:15:38)*

---

- prompt: prompt-recall-5-evaluate.md @ a4a33f4
- prompt-hash: 2db01fac3469
- model: claude-opus-5-5 (requested: opus)
- backend: claude
- inputs: transcript-plaud.md, history.txt
- notes-input: notes-class-main--claude-opus-5-5.md @ 3c0a34dad5f4
- generated: 2026-12-02
