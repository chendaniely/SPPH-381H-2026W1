# Starting R in Codespaces, missing values and the core dplyr verbs: review questions, tier 4 — Analyze

Date: 2026-09-29

Instructor: Daniel Chen

*Tier 4 of 5: Analyze. Take each one apart yourself before you read the answer; tiers 1 to 3 cover the facts, reasons and steps it relies on.*

## 1. Housekeeping: rebuilding the codespace and syncing the fork

*00:00:07–00:07:33*

- **Q:** Break down the sequence the class followed to get the instructor's fix into a fresh codespace. What does each step contribute, and at which step does the instructor's warning about lost work apply?
    - **A:** First, open the old codespace and make sure everything you want is committed and pushed to GitHub. The next step deletes the codespace with the trash-can icon, and anything not pushed "you're never going to see that again". Next, **Sync fork** followed by **Update branch** brings the instructor's changes into your homework project. Finally, **Code → Create codespace on main** builds a new instance that includes those changes. The order matters: the safety step has to come before the deletion. *(00:02:45)*

- **Q:** A student who had edited the practice report `.qmd` asked whether pressing **Sync fork** would revert their commits. Relate the parts of the class setup that protect a student's own edits during a sync.
    - **A:** Syncing only throws away your work if you click the discard-commits button. On the instructor's side, the files students edit are never changed. Homework is also copied into the student's own folder, so instructor updates and student edits live in different files. Any instructor changes would normally be to future material, so syncing brings in updates without overwriting your work. *(00:06:21)*

## 2. Today's plan, Copilot credits, and stopping a codespace

*00:07:33–00:11:34*

- **Q:** Set the three ways of ending a codespace session discussed in class side by side: deleting it, leaving it for auto-shutdown, and stopping it. How do they differ in load time next session and in monthly usage?
    - **A:** Deleting and recreating means another five to ten minutes of setup the next time. Leaving it alone works in theory, but it keeps using the monthly codespace credits until it shuts down. Stopping it is "essentially turning off the computer". It starts again much faster and does not keep using workspace time. That is why the instructor revised last week's advice and asked students to stop the codespace themselves. *(00:09:40)*

## 4. Previewing Quarto reports through port 8000

*00:15:56–00:19:30*

- **Q:** Break down the workflow for viewing a rendered Quarto report inside Codespaces. What does each step add, and which step makes the download cycle unnecessary?
    - **A:** **Quarto: Preview** live-renders the document into an HTML file. In the **Ports** tab, port 8000 is the one that serves the project's files. Making that port public and opening it with the open-in-editor button gives a small browser in the editor. You click continue through the warning, which appears because the port is public. That browser lists the same files as the left-hand Explorer. Clicking the HTML file shows the rendered report beside the code, so the right-click, download and open cycle is no longer needed. *(00:16:51)*

## 6. Vectors with `c()` and the bracketed position numbers

*00:24:20–00:29:27*

- **Q:** In R's printed output, such as `[1] 55` or a long vector whose second line starts with `[26]`, separate the part that is your result from the part that is only a reading aid. What is each part good for?
    - **A:** The values themselves, such as `55`, are the result. The bracketed number at the start of each line gives the position of the first element on that line. `[1]` appears even for a single value, because R treats it as a vector. On a long vector, a second line starting at `[26]` lets you eyeball roughly how many items there are, for example about fifty over two lines. It does not change the values, and "if I want the first item of something, it's still that number". *(00:28:32)*

## 7. Functions and missing values: spreadsheet `AVERAGE` vs R `mean()`

*00:29:27–00:39:38*

- **Q:** Set the Google Sheets `AVERAGE` over a range with blank cells beside R's `mean()` on a vector with `NA`, both with and without `na.rm = TRUE`. How does each handle a gap, and what would zeros have done instead?
    - **A:** The spreadsheet silently ignored the blank cells and returned 20. It ignores anything that isn't a number, which the instructor called "kind of terrifying". Filling the blanks with zeros would add them to the denominator and change the answer to 10, so missing is not zero. R's `mean()` returns `NA` by default when it meets a missing value. It cannot tell whether you want the gap skipped, counted, or treated as a sign of unclean data. Adding `na.rm = TRUE` drops missing values from the calculation and reproduces the spreadsheet's 20, but only because you asked for it explicitly. *(00:34:48)*

## 8. `NA` vs `"NA"` vs empty text

*00:39:38–00:41:20*

- **Q:** Using the class example of a form asking for a homework URL, distinguish the different responses that can arrive on the analysis side. Which of them is actually a missing value?
    - **A:** Not submitting anything at all ends up as missing, a true `NA`. Hitting submit with nothing in the box gives empty text, and typing a space gives a string with a space in it. Typing "na" deliberately gives the literal text N-A. None of these last three is `NA` without quotes. Each is a different situation for the analyst, and only the first is treated as missing unless you handle the others. *(00:40:36)*

## 9. Strings vs variables, and opening Copilot chat

*00:41:20–00:48:58*

- **Q:** Trace how private data could leave your control when you use Copilot chat in Codespaces. Follow it from the file open in the editor to the model's provider, and point out where you can stop it.
    - **A:** A file open in the editor is added to the chat's context by default. When you send a message, the agent reads that file from top to bottom and sends its contents to the model. On the free tier there is no legal agreement stopping the provider from storing the data or using it for training. Hospitals have such agreements, but "if you're not paying for it, you're the actual product". The places to stop it are before sending: close the file, or click the **X** to remove it from the context. That is why the course uses only public data sets. *(00:44:00)*

- **Q:** Set a browser chatbot (such as UBC's Copilot or ChatGPT) beside the coding agent integrated into Codespaces. How do they differ in what they can see and do when you ask about an error?
    - **A:** With a chatbot, you copy and paste the error yourself, and it answers from only what you pasted. It does not have access to your computer. The integrated agent can also notice which file you are working on and read it as well, without being asked. Fully integrated agents can even write code and act on your computer, which the instructor called "really scary". These are "two very different behaviors". The extra access is both what makes the agent useful and what creates the data-leak risk. *(00:47:32)*

## 10. Using chat to explain errors

*00:48:58–00:51:18*

- **Q:** Break down the error from adding `"Apple"` to 5, and relate each part to the one-sentence explanation Copilot gave.
    - **A:** `"Apple"` in quotes is literal text, while `Apple` without quotes would make R look for a variable and give "object not found". The error "non-numeric argument to binary operator" names the problem: an arithmetic operator was given something that is not a number. Copilot's one-sentence answer lines up with these parts. R's `+` operator needs numeric operands, but Apple is text, so R cannot add it to 5. Asking for "one sentence" cut the usually verbose reply down to just those parts. *(00:50:26)*

## 12. Copying the assignment into the submissions folder

*01:01:24–01:06:46*

- **Q:** Break down the `cp` command from the Canvas announcement, and relate its parts to right-click copy and paste in the file explorer.
    - **A:** `cp` is the computer's copy command, not an R command, so it runs in a plain bash terminal opened with **+**. Its first part is the path to the source file: from the project root into the assignments folder, the assignment 2 folder, and the starter analysis `.qmd`. Its second part is the destination: the same structure with an extra submissions folder, ending in the new file name, the analysis note `.qmd`. Right-click copy supplies the first part, and paste works out the second, so the mouse is "essentially generating these commands for you under the hood". *(01:04:47)*

## 13. Running chunks, loading the tidyverse, and reading the NHANES CSV

*01:06:46–01:13:42*

- **Q:** Follow a missing value from `nhanes_equity.csv` into R after `read_csv()`, and compare it with a value someone typed as N-A in a spreadsheet. At which point can you tell whether R is treating it as missing?
    - **A:** In this file, missing values are written as the letters `NA` between commas. `read_csv()` reads them as missing, and R would also read an empty field between two commas as missing by default. If someone typed N-A into Excel or Google Sheets, it may arrive in R as the text "NA" rather than a missing value. The check comes when you print the data frame: a real missing value shows as `NA` in red. Anything not shown that way is not being read as missing. This is why the instructor says the first thing to do after loading is check whether missing is actually missing. *(01:12:51)*

## 15. Exploring a data frame: `dim()`, brackets, `names()`, `glimpse()`

*01:18:06–01:26:33*

- **Q:** Break down the output of `glimpse(nhanes)` and relate each part to the other ways of exploring the data shown in class. Why does it show more than printing `nhanes`?
    - **A:** The number of rows and columns at the top is what `dim()` gives. The column names down the left are what `names()` gives. The right side adds each column's data type and its first few values. Printing `nhanes` truncates to what fits on screen, showing only the top-left corner and the first ten rows. `glimpse()` turns the data sideways, so you can see every column, for example that the race variable is character and what it contains. *(01:24:45)*

## 16. Counting missing values: nested functions, `is.na()`, `colSums()`

*01:26:33–01:39:20*

- **Q:** Break down `colSums(is.na(nhanes))` into the steps R runs. What does each produce, and how do they combine into a count of missing values per column?
    - **A:** R runs the innermost part first, like *f(g(x))*. `is.na(nhanes)` asks every cell "are you missing?" and returns a data set of only `TRUE`/`FALSE` values. Because `TRUE` counts as 1 and `FALSE` as 0, adding those values counts the missing cells. `colSums()` does that sum separately for each column. The result is the number of missing values in each column. *(01:34:17)*

- **Q:** When `colSums(is.na(nhanes))` shows a column that is mostly missing, separate the possible explanations discussed in class. How does each one change what you should conclude?
    - **A:** A column that is almost entirely missing may simply not be useful for analysis. It may also signal a problem: "I thought we collected this data. Why is this all missing?" In surveys like NHANES, missingness can be built in. People skip optional questions, and skip logic means some questions are never asked, such as pregnancy for non-females or drinks per week for non-drinkers. Missingness can also reflect the population, as in an alcohol question for people who don't drink for religious reasons. The code is easy to get. The analysis is working out which explanation applies. *(01:37:31)*

## 17. The pipe: reading code left to right

*01:39:20–01:42:17*

- **Q:** Set `colSums(is.na(nhanes))` beside `nhanes |> is.na() |> colSums()`. Where do they agree, and where do they differ for the person who has to check the code?
    - **A:** They do exactly the same thing and share about ninety-nine percent of their characters. The nested version is read inside out: find the innermost call and work outwards. The piped version reads left to right: take `nhanes`, then check for missing, then sum the columns, with `|>` pronounced "then". The difference is readability. You are still responsible for the result, so you can tell the agent to write code this way and actually check what it did. *(01:40:19)*

## 18. `filter()`: keeping rows

*01:42:17–01:50:26*

- **Q:** Set the tidyverse `filter()` code for people aged 65 and over beside the non-tidyverse version the instructor typed. Where do they agree, and why did he still ask the LLM to rewrite it?
    - **A:** Both return the same rows: "it does give me the same thing". The tidyverse version pipes `nhanes` into `filter()` with the condition that `Age` is at least 65. It matches the style of the rest of the codebase. The other version is technically correct, but it is not how the instructor wants code in this project to look. To keep the style consistent, you steer the LLM with "use tidyverse", "use dplyr" or "please rewrite this in tidyverse syntax". *(01:47:35)*

- **Q:** Trace the failure of filtering on `age` with a lowercase a back to its cause, through the steps that would find and fix it.
    - **A:** R is case sensitive, and `names(nhanes)` shows the column is `Age` with a capital A. So `age` does not exist, and R says it has no idea what `age` is. The instructor warned this is "a very subtle mistake" and that typos are the number-one problem for first-time coders. To fix it, paste both the code and the error message into the chat. The LLM pointed out that there is no lowercase `age`. Because it remembered the earlier request, it gave the fix in tidyverse style. *(01:48:32)*

## 20. `mutate()` and `case_when()`: creating and changing columns

*01:54:40–02:01:21*

- **Q:** Set `filter()`, `select()` and `mutate()` side by side. What can each do to the number of rows and to the columns of `nhanes`?
    - **A:** `filter()` keeps the same columns and returns the same number of rows or fewer. `select()` keeps every row but only the columns you name, in the order you list them. `mutate()` always returns the same number of rows, because it applies its calculation to every row. With `mutate()` you get either the same number of columns, as when `Age = Age * 10` overwrites `Age`, or one more column, as when the result is saved as a new `age_10`. *(01:55:38)*

- **Q:** Follow a BMI of 18 and a BMI of 22 through the `case_when()` recode used in class. Which part of how `case_when()` works decides each label, and how would the explicit rewrite change the code but not the result?
    - **A:** The conditions are checked in order, and the first match wins. A BMI of 18 meets the "below 18.5" condition first and is labelled underweight. It is not relabelled normal, even though 18 is also under 25. A BMI of 22 fails the first condition and is caught by the "below 25" condition as normal. The explicit version writes each range in full, for example at least 18.5 and below 25 for normal. It gives the same labels, but you don't have to rely on the cascade, which is why the instructor sometimes writes it that way. *(02:00:24)*

## 21. `summarize()` and `group_by()`

*02:01:21–02:08:35*

- **Q:** Break down the class pipeline that took `nhanes`, filtered out missing BMI and missing income group, grouped by income group, and summarised `n()` and `mean(BMI)`. What does each step contribute, and what would an `NA` in the result tell you?
    - **A:** The `filter()` step uses `!is.na()` ("not missing") to keep only rows where both BMI and income group are present. `group_by()` splits those rows by the income group's three values. `summarize()` then gives one row per group, with the count from `n()` and the average BMI. The result comes back as a data frame. Because missing BMI was already filtered out, an `NA` mean would be a red flag that something is going wrong, and you would need to go back through the steps to find it. *(02:05:34)*

- **Q:** Set `group_by()` followed by `summarize()` beside doing the same income-group analysis by hand. How do the steps line up?
    - **A:** By hand, you would filter to one income group (for example the text for low income below 1.3) and pass that into `summarize()`. You would then repeat this for each unique income group, three separate times. `group_by()` replaces the repeated filtering: it splits the data by each unique value. `summarize()` then runs once and returns the count and mean for every group together. The results are the same, but the grouped version gives them "almost free" in one pipeline. *(02:07:25)*

## 22. Writing custom functions by prompting the LLM

*02:08:35–02:16:11*

- **Q:** Break down the summary function the LLM wrote from the textbook prompt. Relate each part of the code to the part of the prompt it answers.
    - **A:** The prompt asked for a function taking a data frame and a column name as a string, so the function is created with those two inputs. The double square brackets pull out that column's values by name. The prompt asked for a data frame back, so it returns a tibble with count, missing, mean and standard deviation. The count and the number missing use the trick that `TRUE` is 1: summing the not-missing and the missing checks. `mean()` and `sd()` both include `na.rm = TRUE`, which the instructor admits he often forgets, and without which the results come back `NA`. *(02:13:50)*

- **Q:** Relate the inputs of the custom summary function to the ways it can and cannot be reused. Trace what happened when the class switched from BMI to age.
    - **A:** The function was built for a data frame plus one column name given as a string. Calling it with `nhanes` and `"BMI"`, then with the age column, ran the same calculation and gave the same output layout for a different variable. That reuse is the reason to wrap a calculation in a function instead of rewriting it many times. The function only works for the inputs it was prompted for. You can't hand it something else, such as a whole data frame in place of a column, and expect it to work. *(02:14:41)*

---

- prompt: prompt-recall-4-analyze.md @ a4a33f4
- prompt-hash: 1fe17cd65a6c
- model: claude-opus-5-5 (requested: opus)
- backend: claude
- inputs: transcript-plaud.md, history.txt
- notes-input: notes-class-main--claude-opus-5-5.md @ 3c0a34dad5f4
- generated: 2026-12-02
