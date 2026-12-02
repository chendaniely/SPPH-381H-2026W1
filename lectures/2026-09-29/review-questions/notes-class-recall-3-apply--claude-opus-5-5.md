# Starting R in Codespaces: vectors, missing values and the core dplyr verbs: review questions, tier 3 — Apply

Date: 2026-09-29

Instructor: Daniel Chen

*Tier 3 of 5: Apply. Work each situation through before you read the answer; tiers 1 (Remember) and 2 (Understand) cover the facts and reasons it relies on.*

## 1. Rebuilding the codespace and syncing the fork

*00:00:07–00:07:33*

- **Q:** You need a fresh codespace so you can pick up the instructors' fix for previewing reports. You still have edits in your old codespace. In what order do you work through the steps?
    - **A:** First open the old codespace and commit and push everything you want to keep. Then delete that codespace with the trash-can icon, click **Sync fork** and then **Update branch**, and finally choose **Code → Create codespace on main**. The order matters because deleting a codespace destroys any work that has not been pushed to GitHub. You will never see that work again. *(00:02:45)*

- **Q:** You are about to click the trash-can icon next to your codespace, and you remember a file you edited but never committed. What do you do before deleting?
    - **A:** Stop and commit and push that file to GitHub first. Deleting the codespace removes everything in it that has not been pushed, and you cannot get it back. Only delete once everything you care about is saved on GitHub. *(00:02:45)*

- **Q:** You have edited the practice report `.qmd` in your project, and you open the **Sync fork** menu. Which button keeps your commits, and which one would throw them away?
    - **A:** Click **Update branch**. That brings the instructor's changes into your project. The discard-commits button is the one that throws your changes away, so don't click it. Your edits are also safe because the instructor avoids changing the files you edit, and you work on copies in your own folder. *(00:06:21)*

- **Q:** Your codespace is open and you want the latest changes the instructor made to the course repository. Which two buttons on your repository page bring them into your project?
    - **A:** Click **Sync fork**, just under the **Code** button, and then **Update branch**. Those two clicks copy the instructor's updates into your homework project. After that, create a new codespace on `main` so it is built with the updates. *(00:04:41)*

## 2. Checking that the Dev Container has finished loading

*00:11:34–00:15:56*

- **Q:** You open your new codespace and a `.qmd` file. The headers look plain and the code chunks have no grey background. What do you conclude, and what do you do?
    - **A:** The environment hasn't finished loading. Bold headers and a grey background on code blocks are the visual cue that everything is ready. Wait another minute before running anything. Running commands too early, before the container is fully on, causes problems. *(00:14:57)*

- **Q:** You open the command palette, type `>` and then "Quarto", and nothing Quarto-related appears. What does that tell you?
    - **A:** Quarto hasn't loaded yet. That also explains why the syntax colouring in your document is missing. Wait for loading to finish, which you can also watch in the **Extensions** tab, before you try to preview or run code. *(00:14:57)*

- **Q:** Your new workspace opens and asks whether you trust the folder. What do you choose, and what should you expect next?
    - **A:** Choose to trust the folder and continue. Trusting it starts more setup running in the background. Expect the container to take a while longer before everything is ready. *(00:12:59)*

## 3. Previewing Quarto reports through port 8000

*00:15:56–00:19:30*

- **Q:** You have run **Quarto: Preview** on your document and want to read the rendered report beside your code without downloading it. In order, what do you do?
    - **A:**
      1. Open the **Ports** tab and find port 8000, leaving the other ports alone.
      2. Make port 8000 public.
      3. Click the button that opens it in the editor, then click **Continue** at the warning.
      4. When the small browser has loaded and lists your project's files, click through to the `.html` report.

      *(00:15:56)*

- **Q:** You open port 8000 in the small browser and it stays blank or seems to hang. What is the likely cause, and what do you do?
    - **A:** It is probably still loading. Give it time. Once loading finishes, the browser lists the same files you see on the left, and you can click the HTML report. *(00:17:41)*

- **Q:** You check the **Ports** tab and port 8000 does not show up at all. What do you run, and where?
    - **A:** Open a new terminal with **+**, as an ordinary terminal and not in R, and run `python3 -m http.server 8000 --bind 127.0.0.1`. This starts the server that port 8000 shows. When it is working, the Ports tab lists port 8000, with Python 3 shown on that line, and you then set it to public. *(00:51:18)*

- **Q:** When you open port 8000 in the editor, a warning appears before the file list. What do you do?
    - **A:** Click **Continue**. The warning appears because the port has been made public. This is a quirk of the tool, not a problem with your R code. *(00:16:51)*

## 4. Running R in the terminal: assignment, printing and case sensitivity

*00:19:30–00:24:20*

- **Q:** You want to type R commands in the terminal. What do you do first?
    - **A:** Click **+** in the Terminal tab to open a new terminal, then type a capital `R` and press Enter. This starts the same R that runs your code chunks. Until you do this, you are not in R. *(00:20:26)*

- **Q:** You want to store a patient's age of 55 under the name `patient_age`. What do you type, and what appears on screen?
    - **A:** Type `patient_age <- 55`, with spaces on both sides of `<-`. Nothing prints when you assign. Without the spaces, R can read the symbols as "less than" followed by a negative number, which is not what you mean. *(00:21:23)*

- **Q:** After running `patient_age <- 55`, you type `patient_age`. What do you predict R prints, and which part is your value?
    - **A:** R prints `[1] 55`. The `[1]` only marks the position of the first item, because R treats even a single number as a vector. The value you stored is `55`. *(00:22:18)*

- **Q:** You stored a value in `patient_age`, but you type `Patient` with a capital P to see it. What happens, and why?
    - **A:** R returns an "object not found" error. R is case sensitive, so `Patient` and `patient` are different names, and nothing called `Patient` exists. *(00:23:17)*

## 5. Vectors with `c()` and bracketed positions

*00:24:20–00:29:27*

- **Q:** You run `c(44, 55, 66)` and then add `"hello"` as a fourth element. Predict what happens to the three numbers.
    - **A:** All the elements come back as text, so the numbers turn into strings. A vector holds only one data type, and adding a single string converts everything to text. It is like an Excel column that mixes numbers and text, which formulas can't add up. *(00:25:43)*

- **Q:** You print a vector of 50 numbers, and the second line of output starts with `[26]`. What does that number tell you?
    - **A:** The first value on that line is item number 26 in the vector. It is a reading aid, so you can roughly count how many items there are, for example about 50 across two lines. It doesn't change the values, so you can usually ignore it. *(00:27:38)*

- **Q:** You wonder what `c()` would do with a negative number in it. What is the quickest way to find out?
    - **A:** Type it into the console and look at the result. Trying "what if…?" cases yourself is the reason to experiment live. Nothing stops you from testing a variation and seeing the output straight away. *(00:26:39)*

## 6. Functions and missing values: `mean()` and `na.rm`

*00:29:27–00:39:38*

- **Q:** You run `mean(c(10, 20, 30))`. Predict the result.
    - **A:** `20`. In R the function is called `mean`. The same calculation in Google Sheets uses a function called `AVERAGE`, so each tool has its own vocabulary. *(00:32:52)*

- **Q:** A spreadsheet averages 10, 20 and 30 together with three blank cells and gives 20. If you replace the blanks with zeros, what does the average become, and why?
    - **A:** It becomes 10. Zeros are added to the total and also counted in the denominator, while blanks are skipped. Missing and zero are not the same thing, and treating missing values as zeros changes your result. *(00:34:48)*

- **Q:** You run `mean()` on a vector of 10, 20 and 30 that also contains some `NA` values. Do you predict 20, 10 or something else?
    - **A:** Something else: R returns `NA`. By default R won't guess whether you want missing values skipped, counted as zero, or treated as a sign of unclean data. When the choice is ambiguous, it gives you a missing value back. *(00:34:48)*

- **Q:** You compute the mean of a patient-age column and get `NA`, even though you can see plenty of ages in the data. What does that tell you, and how do you get the average of the ages that are present?
    - **A:** The column has at least one missing value. Add the argument `na.rm = TRUE` to `mean()`, which removes missing values before it calculates. You then get the same behaviour as a spreadsheet that skips blank cells. Treat the `NA` as a signal to check your data, not something to hide without thinking. *(00:35:47)*

- **Q:** You add `na.rm = TRUE` to `mean()`. What happens to the missing values in the calculation?
    - **A:** They are dropped completely. They count towards neither the total nor the denominator, so the mean is taken over the values that are present. In `na.rm`, the dot is just part of the name and `rm` means "remove". *(00:38:40)*

## 7. `NA` vs `"NA"` vs empty text

*00:39:38–00:41:20*

- **Q:** You print a column and see `NA` in capitals, shown in red, in some cells and `"NA"` in quotes in others. Which are missing values?
    - **A:** Only the unquoted `NA` is missing. `"NA"` in quotes is just the text of the letters N and A. The capital, unquoted, often red `NA` is your visual cue for a true missing value. *(00:39:38)*

- **Q:** A form asked people to submit a URL. Some entries are missing, some are empty text, some are a single space, and one is the text `na`. How do you treat these?
    - **A:** As four different situations:
      - Missing means the person didn't submit anything.
      - Empty text means they submitted a blank answer.
      - A single space is a character response, not a missing value.
      - The text `na` is a string, not missing.

      With human-entered data, check for each case rather than assuming every blank-looking entry is `NA`. *(00:40:36)*

- **Q:** A cell in your data contains an empty piece of text, `""`. Will `mean()` with `na.rm = TRUE` drop it as missing?
    - **A:** No. An empty string is text with nothing in it, which is not the same as `NA`. `na.rm = TRUE` only removes values R recognises as `NA`, so disguised missing values have to be found and handled separately. *(00:39:38)*

## 8. Strings vs variables, and what Copilot chat can see

*00:41:20–00:48:58*

- **Q:** You type `Apple` without quotes and press Enter. Predict the result.
    - **A:** An "object not found" error. Without quotes, R looks for a variable called `Apple`, and none exists. With quotes, `"Apple"` is just the literal text. *(00:41:33)*

- **Q:** You run `"Apple" + 5`. What happens, and what is the error telling you?
    - **A:** R stops with an error saying there is a non-numeric argument to a binary operator. You asked for arithmetic, but you gave `+` something that isn't a number: `"Apple"` is text, so R can't add 5 to it. *(00:42:30)*

- **Q:** You open Copilot chat while a data file with real patient details is open in your editor. What do you do before you type anything?
    - **A:** Make sure the file isn't attached to the chat. Close it before you start chatting, or click the **X** on the file in the chat panel. Any attached file is read from top to bottom and sent to the model. On the free tier there is no legal agreement protecting that data, and it may become training data. *(00:44:00)*

- **Q:** You want help from Copilot on a dataset that contains your student ID number and home address. What do you change first?
    - **A:** Take those identifying details out of the dataset or the project before chatting. With free tools, "if you're not paying for it, you're the actual product", so what you send can be used as training data. Information like your own grades matters less, but IDs and addresses should never be sent. *(00:45:46)*

- **Q:** You open the Copilot chat view in Codespaces for the first time. How do you get there?
    - **A:** Open the command palette with Ctrl+Shift+P, or by typing `>`, then type "chat". Choose the option to open or focus the chat view. That opens your AI coding agent inside Codespaces. *(00:43:01)*

- **Q:** You have an R error and are deciding between UBC's Microsoft Copilot and the Copilot chat inside Codespaces. What can the Codespaces chat do that the UBC chatbot can't?
    - **A:** The Codespaces chat is built into the editor and can read the file you are working on, as well as the error you paste. The UBC tool works like a chatbot. You can paste an error into it, but it isn't built into your coding environment and can't read your files. *(00:47:32)*

## 9. Using chat to explain errors

*00:48:58–00:51:18*

- **Q:** You get an R error you don't understand. What do you paste into the chat, and with what prompt?
    - **A:** Paste the code and the error message, with a prompt such as "Explain this R error message". Doing this regularly is a sensible habit while you are learning. Copilot can't rescue code you never show it. *(00:49:55)*

- **Q:** The chat gives you a long, wordy explanation of `"Apple" + 5`, and you just want the gist. How do you change your prompt?
    - **A:** Add an instruction such as "in one sentence". You get a short version: R's `+` operator needs numeric operands, but `"Apple"` is text, so R can't add it to 5. You can steer the format of the output with the prompt. *(00:50:26)*

- **Q:** You open the chat for the first time and it says Copilot isn't set up. What do you do?
    - **A:** Click the link it offers to enable Copilot, and accept when it says it will turn on. If there is no link to enable it, raise your hand and ask for help. *(00:48:28)*

## 10. Checklist that the setup works

*00:51:18–01:01:24*

- **Q:** You open a terminal, type `3 + 3`, and get a message saying the command `3` is not recognised. What did you forget?
    - **A:** You forgot to start R. Type a capital `R` and press Enter first. Without it you are in the ordinary terminal, not the R environment, so R code isn't understood. *(00:52:15)*

- **Q:** You want to confirm, during a break, that the browser preview will work. What do you look for in the **Ports** tab?
    - **A:** Look for port 8000, which may show Python 3 on its line, and check that its visibility says public. Then click to open it, and you should see the project directory where you can view your HTML reports. *(00:51:18)*

- **Q:** You want to confirm that Copilot chat is working. What do you do?
    - **A:** In the command palette, type `>chat` and choose the option to open or focus the chat view. Type something to it. If a reply comes back, the chat is working. *(00:53:13)*

## 11. Copying the assignment into the submissions folder

*01:01:24–01:06:46*

- **Q:** You have finished setting up and want your work on this week's assignment to be the version that gets graded. What do you do with the starter file?
    - **A:** Copy the starter analysis `.qmd` from the assignment's folder into the submissions folder as your analysis note `.qmd`. The easiest way is right-click, copy, then paste. Copying the file into submissions is how you tell the teaching team which file to grade. *(01:02:53)*

- **Q:** You copy the `cp` command from the Canvas announcement and want to run it. Which kind of terminal do you paste it into?
    - **A:** A regular bash terminal opened with **+**, not R. `cp` is the computer's copy command, not an R command. When it runs, the analysis note file appears straight away. *(01:05:44)*

- **Q:** You read the `cp` command and want to work out what it copies and where. How do you read the two paths?
    - **A:** The first path is the starter file, spelled folder by folder from the project's root: the assignments folder, the assignment 2 folder, then the starter analysis `.qmd`. The second path is the new copy, which adds the submissions folder and uses the file name analysis note `.qmd`. Typing a path is the same as double-clicking through those folders. *(01:04:47)*

## 12. Loading the tidyverse and reading the NHANES CSV

*01:06:46–01:13:42*

- **Q:** You run `library(tidyverse)` and see output that includes ✖ marks. Do you need to fix something?
    - **A:** No. The output just lists the tools in the tidyverse toolbox that are now loaded. The marks don't mean the load failed. *(01:07:38)*

- **Q:** You read `nhanes_equity.csv` with `read_csv()` and the console fills with a message describing every column's type. What argument quiets it, and what does it not change?
    - **A:** Add `show_col_types = FALSE`. It only stops the message about each column's detected type, so your code "talks less". The data are still read and saved the same way. *(01:09:32)*

- **Q:** You run an R code chunk in your `.qmd`. Where does the code actually run?
    - **A:** It runs in whichever open terminal is running R. The editor finds that terminal and sends the chunk's code into it. That is why you need R started in a terminal. *(01:06:46)*

- **Q:** You load a dataset and print it. Some cells show a red `NA`, and others show the letters NA with no red styling. What do you conclude about the second kind?
    - **A:** They are not being read as missing values. They are probably the text `"NA"`, for example typed by hand into a spreadsheet. Checking whether missing values really are read as missing is the first thing to do when you load a dataset. *(01:12:51)*

- **Q:** A CSV has a field with nothing between two commas, and another field containing a single space. How will `read_csv()` likely treat each one?
    - **A:** By default R will usually understand the empty field as a missing value. A field holding a space is a character response, not `NA`. Look for the red `NA` to confirm which values R actually treated as missing. *(01:11:53)*

## 13. Asking Copilot about selected code

*01:13:42–01:18:06*

- **Q:** You want Copilot to explain the `read_csv()` line in your analysis file without copying and pasting it. What do you do?
    - **A:** Highlight the line. The chat attaches the file and line number as context. Then ask something like "tell me what is happening with the code I have selected". The integrated chat reads the selected code itself. *(01:14:39)*

- **Q:** You wonder what happens if `show_col_types` is set to `TRUE` instead of `FALSE`. Besides asking the chat, how can you find out?
    - **A:** Change it to `TRUE` yourself and run the line. You will see the extra text describing each column's type printed. Trying small changes yourself is often quicker than asking. *(01:16:10)*

- **Q:** You have five questions about your code and want your free Copilot messages to last the month. How do you ask them?
    - **A:** Put them together in one message. Usage is counted by the number of messages you send, not by how big each message is, so batching uses less of your allowance. The number recalled was about 1,500 messages a month, though that figure may not be exact. *(01:17:08)*

## 14. Exploring a data frame: `dim()`, brackets, `names()`, `glimpse()`

*01:18:06–01:26:33*

- **Q:** You run `dim(nhanes)` and get two numbers, about 105,000 and 18. Which is rows and which is columns?
    - **A:** The first number is rows and the second is columns. So `nhanes` has about 105,000 rows and 18 columns. A very large number is usually the row count. *(01:20:04)*

- **Q:** You only want the number of rows from `dim(nhanes)`. What do you write?
    - **A:** Use square brackets to pull out the first item: `dim(nhanes)[1]`. For the number of columns, use `[2]`. Square brackets are how you take an item out of a vector by its position. *(01:21:02)*

- **Q:** You need a value from your data, and you notice it is always item 17 when you print it. Do you put position 17 into your code?
    - **A:** No. Write code that finds the value, rather than relying on its position. Like a spreadsheet cell reference such as B7, a position can change when you get new data, when rows are added or sorted, or when columns are inserted. *(01:21:57)*

- **Q:** You loaded a CSV and want to confirm that every column came through. Which function do you use?
    - **A:** `names(nhanes)`, which lists all the column names that were read in. In code you can't scroll to the last column the way you would in a spreadsheet. You don't have to memorise the function, since you can ask the AI, but you need to know the capability exists. *(01:23:47)*

- **Q:** You want the row and column counts, every column's name and type, and a few example values from each column, all at once. What do you run, and why not just print `nhanes`?
    - **A:** Run `glimpse(nhanes)`. It shows the dimensions, then each column name with its type and first few values, laid out sideways. Printing `nhanes` is cut down to what fits on screen and shows only the top-left corner, so a column such as race might not appear at all. *(01:25:42)*

## 15. Counting missing values with `is.na()` and `colSums()`

*01:26:33–01:39:20*

- **Q:** You run `is.na(nhanes)` on the whole dataset. Predict what you get.
    - **A:** You get a `TRUE` or `FALSE` for every single cell: `TRUE` where the value is missing and `FALSE` where it isn't. With about 105,000 rows, it prints far too much to read. *(01:28:07)*

- **Q:** You want the number of missing values in each column of `nhanes`. What do you run, and in what order does R evaluate it?
    - **A:** Run `colSums(is.na(nhanes))`. R runs the innermost function first: `is.na()` produces a true/false table. That result is passed outward to `colSums()`, which adds up each column. It works like *f(g(x))* in maths. *(01:34:17)*

- **Q:** You sum a column of `TRUE`/`FALSE` values. What number comes out?
    - **A:** The number of `TRUE` values. `TRUE` counts as 1 and `FALSE` as 0. Summing the output of `is.na()` therefore counts the missing values. *(01:35:13)*

- **Q:** Your missing-value counts show a column where most of the 105,000 values are missing. What does this suggest for your analysis?
    - **A:** That column probably isn't very useful for analysis, because most of its data are missing. It may also prompt you to ask whether something went wrong if you expected the data to be collected. *(01:36:11)*

- **Q:** In NHANES survey data, a question about current pregnancy has many missing values. How do you interpret that before calling it a data problem?
    - **A:** It is likely to be skip logic. Surveys don't ask questions that don't apply to someone, such as a pregnancy question for respondents who are not biologically female, which reduces survey fatigue. The analyst still receives every column, so many values are legitimately missing. *(01:37:31)*

- **Q:** A question about alcohol consumption is almost entirely missing in your survey, and you know the population includes many people who don't drink for religious reasons. What do you check before treating the column as broken?
    - **A:** Check whether the missing values come from the survey's pathways. If people answered that they don't drink, they wouldn't be asked how many drinks they have. Thinking about what happened in your data, beyond the code, can explain the missing values. *(01:38:26)*

## 16. The pipe: reading code left to right

*01:39:20–01:42:17*

- **Q:** You have `colSums(is.na(nhanes))` and want to rewrite it so it reads left to right. What do you write?
    - **A:** `nhanes |> is.na() |> colSums()`. Read the pipe `|>` as "then": take `nhanes`, then check for missing, then sum the columns. Both lines give exactly the same result. *(01:40:19)*

- **Q:** An AI assistant gives you deeply nested code that you have to read from the inside out. What do you ask it to do, and why?
    - **A:** Ask it to rewrite the code with the pipe, in a style that reads left to right. You are still responsible for the result. Code that is easy for you to read is code you can actually check. *(01:41:16)*

- **Q:** You see `nhanes |> is.na()` written. How do you say that line out loud?
    - **A:** "nhanes, then is.na". The pipe is read as "then": the data on its left is passed into the function on its right. *(01:40:19)*

## 17. `filter()`: keeping rows

*01:42:17–01:50:26*

- **Q:** You want only the people aged 65 or older from `nhanes`, written in tidyverse style. What do you write?
    - **A:** `nhanes |> filter(Age >= 65)`. `filter()` keeps the rows where the condition is `TRUE`. The capital A matters, because that is the column's name. *(01:47:35)*

- **Q:** You run `nhanes |> filter(age >= 65)` and R says it can't find `age`. What is wrong, and how do you confirm it?
    - **A:** The column is called `Age` with a capital A, and R is case sensitive, so `age` doesn't exist. Check with `names(nhanes)`, then change it to `Age`. This kind of typo is the number-one problem when you first start coding, and it is very easy to miss. *(01:48:32)*

- **Q:** You ask an LLM to filter `nhanes` to age 65 and over, and it returns base R bracket code. It gives the same rows, but it doesn't look like the rest of your analysis. What do you prompt next?
    - **A:** Ask it to "rewrite this in tidyverse syntax", or mention tidyverse or dplyr in your request from the start. There are several correct ways to write the same R code. Steering the model keeps your code style consistent and readable. *(01:47:35)*

- **Q:** Your filter code fails with an error, and you ask the LLM for help. What do you paste into the chat?
    - **A:** Both the code you ran and the error message. The LLM can then spot problems such as `age` needing to be `Age`. It also keeps track of the conversation, so it remembers earlier requests like using tidyverse style. *(01:49:28)*

- **Q:** You find textbook or AI code that uses `%>%` instead of `|>` before `filter()`. Do you need to change it?
    - **A:** No. For this course, `%>%` and `|>` do the same job of passing the data on the left into the function on the right. `%>%` is the older form. *(01:44:14)*

## 18. `select()`: keeping columns

*01:50:26–01:54:40*

- **Q:** Your data has 100 rows and 15 columns, and you pipe it into `select()` naming three columns: ID, age and BMI. Predict the shape of the result.
    - **A:** 100 rows and 3 columns: ID, age and BMI. `select()` keeps only the columns you name and drops all the others. It doesn't change the number of rows. *(01:52:45)*

- **Q:** You pipe `nhanes` into `select()` and list age, gender and BMI, in that order, which is not their order in the dataset. In what order do the columns come back?
    - **A:** In the order you listed them: age, gender, BMI. You can use `select()` to reorder columns as well as to pick them. That is handy, for example, for putting a model's outcome variable first or last. *(01:53:42)*

- **Q:** You want to drop rows of `nhanes`, and you reach for `select()`. Is that the right choice?
    - **A:** No. Use `filter()` for rows. `select()` is for columns, following the naming used by database systems. Remember it as "filter rows, select columns". *(01:51:50)*

## 19. `mutate()` and `case_when()`: creating and changing columns

*01:54:40–02:01:21*

- **Q:** You pipe your selected `nhanes` columns into `mutate(Age = Age * 10)`. What happens to the `Age` column?
    - **A:** Every value of `Age` is multiplied by 10. The result is saved over the original `Age` column, so the original values are replaced. *(01:55:38)*

- **Q:** You want ages multiplied by 10 but want to keep the original `Age` column as well. How do you change the `mutate()` call?
    - **A:** Give the result a new name, such as `age_10`. `mutate()` then creates a new column holding age times 10 and leaves `Age` untouched. *(01:56:34)*

- **Q:** You run `mutate()` on a data frame with 105,000 rows. How many rows do you expect back?
    - **A:** 105,000. `mutate()` applies the calculation to every row and never drops any. You get either the same columns, with one replaced, or one extra column. In contrast, `filter()` returns the same number of rows or fewer. *(01:55:38)*

- **Q:** A `case_when()` recodes BMI with the conditions "less than 18.5 is underweight" listed before "less than 25 is normal". A person has a BMI of 18. Which label do they get?
    - **A:** Underweight. `case_when()` checks the conditions in order, and the first match wins. A value already caught by the 18.5 condition isn't relabelled by the later "less than 25" condition. *(02:00:24)*

- **Q:** The cascading `case_when()` makes you nervous that 18.5 might be caught by the 25 condition. What do you ask the LLM to do?
    - **A:** Ask it to make the conditions explicit ranges. For example, greater than or equal to 18.5 and less than 25 is normal, 25 to under 30 is overweight, and 30 and above is obese. Both versions are valid. The explicit one is easier to check by reading. *(02:00:24)*

- **Q:** Your research question is how many underweight people are in your dataset. Do you work with raw BMI values or BMI categories?
    - **A:** Categories. To count underweight people, you need to bin BMI into groups with `mutate()` and `case_when()`. If you wanted to describe the spread of BMI across the population, you would keep the raw numbers. *(01:57:32)*

## 20. `summarize()` and `group_by()`

*02:01:21–02:08:35*

- **Q:** You want rows where BMI is *not* missing. How do you write the condition inside `filter()`?
    - **A:** `filter(!is.na(BMI))`. `is.na(BMI)` is `TRUE` for missing values, and `!` (read as "not") flips `TRUE` and `FALSE`. That keeps the rows where BMI is present. *(02:04:34)*

- **Q:** You filter out missing BMI and missing income group, then use `summarize()` to get the count with `n()` and the mean BMI. The mean comes back `NA`. What do you conclude?
    - **A:** Something is wrong. You have already removed missing BMI values, so an `NA` here is a red flag. Go back and work out what in your code or data is causing it. *(02:05:34)*

- **Q:** You `summarize()` the whole filtered dataset down to a single mean BMI. What kind of object do you expect back?
    - **A:** A data frame with one row and one column, not a bare number. Tidyverse functions given a data frame return a data frame. That consistency makes it easier to pass results on to other functions. *(02:02:44)*

- **Q:** You want the count and mean BMI separately for each income group, and the income-group variable has three values. What do you add, and how many rows do you expect?
    - **A:** Add `group_by()` on the income-group variable after the filter and before `summarize()`. You get three rows, one per income group, each with its own count and mean BMI. *(02:07:25)*

- **Q:** Without `group_by()`, how would you get the mean BMI for each income group?
    - **A:** Filter to one income group, such as the "low income" group, then summarise. Repeat that separately for each of the three groups. `group_by()` does all of this for you in one step. *(02:07:25)*

## 21. Writing custom functions by prompting the LLM

*02:08:35–02:16:11*

- **Q:** You find yourself running the same summary calculation over and over on different columns. How do you package it, and what does the code look like?
    - **A:** Write a custom function. The skeleton is a name, assigned with `<-` to `function(inputs) { ... }`. The code between the curly braces runs each time you call the function with those inputs. You can prompt the LLM to write it if you describe the inputs and the output you want. *(02:09:32)*

- **Q:** You want an LLM to write a summary function for you. What do you put in your prompt?
    - **A:** Say what the function takes: a data frame and a column name given as a string. Say what it should return: the count, the number missing, the mean and the standard deviation. Ask it to show how to call the function on the BMI column of `nhanes`. Being specific about inputs and outputs gets you a function you can reuse. *(02:11:00)*

- **Q:** Your custom summary function works on `"BMI"`, and now you want the same summary for age. What do you change?
    - **A:** Call the same function with `nhanes` and `"Age"` instead of `"BMI"`. You get the same summary, now for the age column. Reusing it this way is the point of writing the function. *(02:14:41)*

- **Q:** Your generated function returns `NA` for the mean on a column with missing values. What do you look for, and what do you tell the LLM?
    - **A:** Check whether `mean()`, and `sd()` too, include `na.rm = TRUE`. If they don't, tell the LLM that your dataset has missing values and the mean is coming back as `NA`, so it can add the argument. *(02:13:50)*

- **Q:** The generated function counts missing values with `sum(is.na(...))`. Predict what that sum gives you.
    - **A:** The number of missing values in the column. `is.na()` gives `TRUE` for each missing value, and `TRUE` counts as 1 when summed. This is a common trick in generated code. *(02:13:50)*

- **Q:** You wrote a function to work on a single column, and you try to pass it a whole data frame instead. What do you expect?
    - **A:** It won't work as intended. A function only works with the kind of input it was designed and prompted for. Give it the inputs you originally specified. *(02:09:32)*

---

- prompt: prompt-recall-3-apply.md @ a4a33f4
- prompt-hash: c587751add14
- model: claude-opus-5-5 (requested: opus)
- backend: claude
- inputs: transcript-plaud.md, history.txt
- notes-input: notes-class-main--claude-opus-5-5.md @ 3c0a34dad5f4
- generated: 2026-12-02
