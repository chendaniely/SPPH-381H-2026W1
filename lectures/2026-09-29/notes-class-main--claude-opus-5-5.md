# Starting R in Codespaces: Vectors, Missing Values and the Core dplyr Verbs

Date: 2026-09-29

Instructor: Daniel Chen

## Summary

The session opened by fixing a problem from the week before. Rendered Quarto reports, and figures from individual code cells, could not be viewed inside GitHub Codespaces without downloading them first. Students made sure their work was committed and pushed, deleted their old codespace, synced their fork of the homework repository to pick up the instructor's fixes, and started a fresh codespace. Once it had loaded, port 8000 in the Ports tab could be made public and opened in a simple browser beside the code. Reports could then be viewed directly. Along the way the instructor explained how to tell when the Dev Container has finished loading, and why stopping a codespace is better than deleting it.

The first half then moved into R itself, run from a terminal by typing `R`. It covered the assignment operator `<-`, what the `[1]` in printed output means, case sensitivity, and vectors built with `c()`, which hold one data type only. A spreadsheet comparison led into missing values. R writes missing values as `NA`, and `mean()` returns `NA` when it meets one unless you pass `na.rm = TRUE`. The literal string `"NA"` and an empty string are not missing values. Students also opened the GitHub Copilot chat inside Codespaces. They used it to explain error messages and saw how a file that is open gets sent to the model automatically. That raised a firm warning about leaking private data to free AI tools.

After the break the class copied this week's starter analysis into the submissions folder and loaded the NHANES equity CSV with `read_csv()`. They explored it with `dim()`, `names()`, `glimpse()` and `colSums(is.na())`, and learned the pipe for reading code left to right. The session then worked through the main dplyr verbs: `filter()`, `select()`, `mutate()` (including `case_when()`), `summarize()` and `group_by()`. It finished with writing a custom function by prompting the LLM. The emphasis throughout was that the AI can write the code, but the student must know these tools exist, read what comes back, and keep asking the data real questions.

The session closed with an outline of the homework. Students explore NHANES, write their own filtering question, build and reuse a custom function, and save a summary table.

## Key takeaways

- Commit and push your work before you delete a codespace, and stop it rather than leaving it running when you finish.
- In R, `NA` (no quotes) means missing, and functions like `mean()` return `NA` when they meet one unless you add `na.rm = TRUE`.
- A vector made with `c()` holds only one data type, so adding a single piece of text turns every element into text.
- R is case sensitive: `Age` and `age` are different names, and a wrong capital letter is one of the most common beginner errors.
- Anything open in your editor can be sent to Copilot, and on the free tier it may be used as training data, so never expose private data.
- `filter()` keeps rows, `select()` keeps columns, `mutate()` creates or changes columns, and `group_by()` with `summarize()` computes summaries per group.
- Ask the AI to write code in tidyverse style with the pipe so you can actually read and check it, because you remain responsible for the result.

## Knowledge Points

### 1. Housekeeping: rebuilding the codespace and syncing the fork

*00:00:07–00:07:33*

- **The problem being fixed**: last week, previewing or rendering a Quarto document in Codespaces did not show it in the browser. Students had to right-click and download the HTML, and the same applied to figures from individual code cells. The cause is that the work runs on a remote server rather than the student's own computer.
  - The instructor found a fix with help from Claude. It also makes figures appear when you run a single code cell.

Daniel worked out this week's setup fix live, about an hour before class, so these steps aren't in the textbook yet. Do them once, in this order. They take about 10 minutes, mostly waiting.

1. Open your workspace repository on GitHub. It's the URL you submitted for last week's homework.
2. Click the green **Code** button, open the **Codespaces** tab, and click your codespace's randomly generated name to open it.
3. In the codespace, commit and push anything you want to keep. ⚠️ The next step deletes this codespace, and any work that isn't pushed to GitHub is gone for good.
4. Back on the repository page, click **Code → Codespaces** again and click the trash-can icon next to your codespace to delete it. A codespace keeps the setup it was built with, so you need a new one to get the fix.
5. On the same page, just under the **Code** button, click **Sync fork**, then click the green **Update branch** button. This copies the instructors' changes into your copy of the project.
   ⚠️ Do **not** click the red **Discard commits** button. It throws away your own commits.

   ![The Sync fork menu open on a GitHub repository page, reading "This branch is out-of-date", with a red Discard commits button on the left and a green Update branch button on the right.](screenshot-sync-fork.png)

6. Click **Code → Create codespace on main**. Setup takes about 5–10 minutes. Click **Trust folder and continue** if you are asked.

- **Why assignments are copied into your own folder**: the instructor can then update the original assignment files without touching your edits.

> [!WARNING]
>
> Deleting a codespace deletes everything in it that has not been committed and pushed to GitHub. If you have work in there that you want to keep, you will never see it again.

### 2. Today's plan, Copilot credits, and stopping a codespace

*00:07:33–00:11:34*

- **Goals for the day**: write more R code, start thinking about data transformations and basic data processing, and use the Copilot assistant (running an OpenAI model) both to write code and to understand it.
- **Usage credits**: Copilot's free-tier usage resets at the start of each month. With October 1 close, students could use it freely before the reset.
- **Links sent before class**: the instructor sent textbook links relevant to the day's topics.
- **Stop, don't delete, when you finish**: in the Codespaces list, click your running instance and choose **Stop**. Stopping works like turning the computer off, so it starts again quickly.
  - Deleting and recreating a codespace means another 5–10 minute load.
  - The instructor had said last week that you could leave a codespace to auto-shut down. Stopping it yourself is better, because it saves your monthly codespace hours.

### 3. Review, the Dev Container, and checking that everything has loaded

*00:11:34–00:15:56*

- **Review of last week**: Quarto documents mix R code in chunks fenced by backticks with ordinary prose outside them, where you describe what you see and what you conclude.
- **Dev Container**: the system that defines the environment you are working in inside GitHub Codespaces. The term appears in the course textbook.
- **Trust the folder**: when the new workspace opens, click to trust the folder and continue. This triggers further setup in the background.
- **Visual cues that loading has finished**:
  - In a `.qmd` file, headers appear bold and code blocks get a grey background. If they don't, wait another minute.
  - The **Extensions** tab shows loading screens until everything is ready.
  - In the command palette (type `>`), typing "Quarto" should show Quarto commands. If they are missing, Quarto has not loaded yet.
- **Don't be too eager**: the instructor found that running commands before the container had fully loaded caused problems.

### 4. Previewing Quarto reports through port 8000

*00:15:56–00:19:30*

Last week the only way to see a rendered report was to right-click the `.html` file and download it. The new setup runs a small web server inside your codespace, on **port 8000**, so you can read reports without leaving the editor. A **port** is a numbered channel a program uses to serve web pages. The **Ports** tab lists the ones Codespaces lets your browser reach.

1. Open your `.qmd` file and run **Quarto: Preview** from the command palette. Allow everything it asks for. This renders your document into an `.html` file.
2. At the bottom of the window, click the **Ports** tab, next to **Terminal**. Find the row for port **8000**. It's labelled **Rendered reports**, and its Running Process column shows `python3 -m http.server 8000`. Leave the other ports alone. If there is no port 8000 row, follow **If port 8000 is missing** below.
3. Right-click the port 8000 row and choose **Port Visibility → Public**. Its Visibility column changes from Private to Public.

   ![The Ports tab in Codespaces. The port 8000 row, whose running process is python3 -m http.server 8000, has been right-clicked, and the menu is open at Port Visibility with Public highlighted.](screenshot-port-8000-public.png)

   ⚠️ Public means anyone who has this port's web address can open the files in your codespace while it is running. That's fine in this course, which uses only public datasets. Never make a port public on a project that holds private data.

4. Right-click the row again and choose **Preview in Editor**. It is also one of the small icons next to the address. A small browser opens inside the editor. Click **Continue** at the warning, which appears because the port is public.
5. The small browser lists the same files and folders as the Explorer on the left. It can take a minute to load. Click through the folders to your `.html` file to see the rendered report.

**If port 8000 is missing**

The server behind port 8000 normally starts by itself each time the editor connects to your codespace. If it didn't start, or the terminal it runs in was closed, the port disappears. Start it yourself:

1. Open the **Terminal** tab and click **+** to open a new terminal. Don't start R in this one.
2. Paste this command and press Enter:

   ```bash
   python3 -m http.server 8000 --bind 127.0.0.1
   ```

3. It prints `Serving HTTP on 127.0.0.1 port 8000` and then seems to stop, with no new prompt. That is correct: the server is running and waiting. Leave this terminal open, because closing it (or pressing Ctrl+C in it) stops the server. Click **+** again to open a separate terminal for R.

   ![A bash terminal in Codespaces after running python3 -m http.server 8000 --bind 127.0.0.1, showing the reply "Serving HTTP on 127.0.0.1 port 8000".](screenshot-http-server-terminal.png)

4. Go back to the **Ports** tab. Port 8000 is there now, so continue from step 3 above.

If the command prints `Address already in use`, the server is already running. Look for port 8000 in the Ports tab again.

- The instructor stressed that this is about handling the tool, not about R, and that it removes the right-click, download, open cycle from homework.

### 5. Running R in the terminal: assignment, printing, and case sensitivity

*00:19:30–00:24:20*

- **Starting R**: in the **Terminal** tab, click **+** for a new terminal, then type `R` (capital) and press Enter. This is the same R that runs when you execute a code chunk.
- **Assignment operator `<-`**: saves a value under a name, as in `patient_age <- 55`. Nothing is printed when you assign.
  - Put spaces on both sides of `<-`. Without them R may read `<-` as "less than" followed by a negative number.
  - The instructor compared it to Excel, where formulas must begin with `=`. Every tool has quirks like this.
- **Printing a value**: type the name (`patient_age`) to see `[1] 55`.
- **What `[1]` means**: R treats even one number as a **vector** (a container of values), and `[1]` marks the position of the first value shown on that line. The value you care about is `55`.
- **Case sensitivity**: typing `Patient` with a capital P gives an "object not found" error.

### 6. Vectors with `c()` and the bracketed position numbers

*00:24:20–00:29:27*

- **Vector**: R's name for a collection of values. You can think of it as a "list", like a shopping list you can point into, but the technical term is vector (in R a "list" is something else).
- **`c()`**: short for *concatenate*. It combines values into a vector, as in `c(44, 55, 66)`.
- **One data type per vector**: if you add a piece of text such as `"hello"`, every element comes back as text. This is like an Excel column that mixes numbers and text, which formulas can't add up.
- **Long output**: when a vector runs over several lines, each line begins with the position of its first element, such as `[26]`. This is a reading aid for roughly counting how many items there are. You can ignore it.
- **Experiment yourself**: the instructor encouraged trying "what if…?" cases, such as a negative number, directly in the console.

### 7. Functions and missing values: spreadsheet `AVERAGE` vs R `mean()`

*00:29:27–00:39:38*

- **Spreadsheet comparison**: in Google Sheets the instructor first typed `=MEAN`, then found the function there is called `AVERAGE`. Every tool has a baseline vocabulary you learn over time.
  - A spreadsheet error looks like `#REF!`. In R an error is printed as `Error ...` followed by a message.
- **R's version**: `mean(c(10, 20, 30))` returns `20`.
- **Missing vs zero**: the spreadsheet averaged a range that included blank cells and silently ignored them. Zeros would have counted towards the denominator and given 10 instead of 20, so a blank and a zero are not the same thing.
- **`NA`**: R's representation of a missing value (capital N, capital A, no quotes).
- **Default behaviour**: if a vector given to `mean()` contains `NA`, the result is `NA`. R is being explicit. It cannot know whether you want missing values skipped, counted as zero, or treated as a sign of dirty data.
  - If you take the mean of a patient-age column and get `NA` even though you can see numbers, that tells you the column has missing values.
- **Arguments and parameters**: optional inputs that change how a function behaves. The two terms are often used interchangeably at this level.
- **`na.rm = TRUE`**: tells `mean()` to remove missing values before calculating, which matches the spreadsheet's behaviour.
  - The dot in `na.rm` is just part of the name, like a space in a compound word. `rm` is a common abbreviation for "remove".
  - The instructor noted it is "kind of terrifying" that spreadsheets ignore anything that isn't a number. R does not do that silently.

> [!WARNING]
>
> Missing is not zero. Treating missing values as zeros changes your average, and R returning `NA` from `mean()` is a signal to check your data, not something to paper over without thinking.

### 8. `NA` vs `"NA"` vs empty text

*00:39:38–00:41:20*

- **Visual cue**: a real missing value prints as `NA` in capitals and is often shown in red by syntax highlighting.
- **`"NA"` in quotes** is just the letters N and A, a piece of text. It is not missing.
- **An empty string** (`""`), or a string containing only a space, is also not the same as `NA`.
- **Why it matters**: with human-entered data, such as a homework URL form, "didn't submit", "submitted something empty", "submitted a space", and "typed `na` on purpose" are all different situations you'll see on the analysis side.

> [!WARNING]
>
> Missing data can arrive in disguise. The text "NA", a blank string, or a single space will not be treated as missing unless you check for and handle them.

### 9. Strings vs variables, and opening Copilot chat

*00:41:20–00:48:58*

- **Quotes matter**: `"Apple"` is the literal text Apple. `Apple` without quotes asks R for a variable of that name, which gives "object not found" if none exists.
- **A type error**: `"Apple" + 5` fails with "non-numeric argument to binary operator". You asked R to do arithmetic on something that isn't a number.
- **Opening Copilot chat**: open the command palette (Ctrl+Shift+P, or type `>`), type "chat", and choose the option to open or focus the chat view. This is your AI coding agent inside Codespaces.
- **Files open in the editor are added as context**: the chat panel shows which file it will read. Remove a file with its **×**, or close it before chatting.
- **Why this matters**: when you send a message, the whole attached file is read and sent to the model.
  - Hospitals and companies use AI tools with private data only under legal agreements that stop the provider storing it or training on it.
  - The class uses the free tier, so there is no such agreement. In the instructor's words, "if you're not paying for it, you're the actual product": what you type can become training data. This is why the course uses public data sets only.
  - Your own grades are probably fine. Anything with your student ID number or address is not.
- **UBC's Microsoft Copilot**: in the instructor's understanding, UBC's own Copilot is a chatbot, not a coding agent built into the editor. You can paste an error into it, but it can't read your files the way an integrated agent can.
- **Agents vs chatbots**: integrated coding agents can read your files and even act on your computer. That is powerful and "really scary", and very different from typing into a chatbot in a web browser.

> [!WARNING]
>
> Be very careful what you have open when you chat with Copilot. Anything in the attached file is sent to the model, and on the free tier it may be used as training data. Never have private or identifying data open or attached.

### 10. Using chat to explain errors

*00:48:58–00:51:18*

- **First use**: the first time you open chat you may be prompted to enable Copilot. If there is no link to enable it, ask for help.
- **Explaining errors**: paste the code and error with a prompt such as "Explain this R error message". The instructor recommended doing this regularly.
- **Steering the output**: answers tend to be long. Adding "in one sentence" gave a short answer: R's `+` operator needs numeric operands, but `"Apple"` is text, so R can't add it to 5.
- **For beginners**: there is nothing wrong with copying error messages into a chat window. That is a sensible habit while learning.

### 11. Checklist before the break

*00:51:18–01:01:24*

- **Browser preview**: in the Ports tab, port 8000 should be listed (the process may show as Python 3) and set to Public, so you can open the file directory and view HTML reports.
- **R in the terminal**: open a terminal with **+** and run `R`. If you skip this, typing `3 + 3` fails because you are still in the ordinary shell, not R.
- **Copilot chat**: in the command palette, type `>chat` and open the chat view. Send a message and check that you get a reply.
- **Persistent preview problems**: these won't stop you doing the homework, but the goal was to fix them by the end of class.

### 12. Copying the assignment into the submissions folder

*01:01:24–01:06:46*

- **Assignments folder**: each assignment has its own folder holding the starter file. This week's is the starter analysis `.qmd` file in the assignment 2 folder.
- **How you tell staff what to grade**: copy the starter file into the **submissions** folder, renaming it to the analysis note `.qmd`. Right-click, copy and paste is the easiest way.
- **The `cp` command**: the Canvas announcement sent before class ends with an equivalent terminal command. `cp` is the computer's copy command, not an R command.
  - The command spells out a **path**: the sequence of folders from the project's root to the file, like `data/patients` on the first day.
  - Run it in a plain (bash) terminal opened with **+**. The new file appears immediately.
- **Under the hood**: clicking copy and paste with the mouse generates and runs essentially the same command for you.

### 13. Running chunks, loading the tidyverse, and reading the NHANES CSV

*01:06:46–01:13:42*

- **Running a chunk**: when you run an R cell, the editor finds the terminal that is running R and sends the code there.
- **AI edit comments**: a co-instructor records AI-made edits as dated comments in the code, which is why you'll see them. The instructor records his in commit messages instead.
- **`library(tidyverse)`**: the tidyverse is a meta-package, a toolbox of packages loaded together. The message it prints, even with its ✖ marks, just lists the tools now available.
- **The raw file**: `nhanes_equity.csv`, in the project's `examples` folder. Opened as text, the first line holds the column names and commas separate the columns, hence "comma-separated values".
- **`read_csv()`**: reads the file and saves it as a data frame called `nhanes`.
  - `show_col_types = FALSE` suppresses the message describing each column's detected type. It makes your code "talk less".
- **Printing the data frame**: shows column types and the first ten rows, a quick spot check. It looks like a spreadsheet, but you can't edit cells.
- **Missing values in the file**: here missing values appear in the CSV as the letters `NA`. R also treats an empty field between two commas as missing by default.
  - If something shows up in R without the red `NA` styling, it is not being read as missing. For example, if you typed `NA` into Excel, it may arrive as the text `"NA"`.

> [!WARNING]
>
> When you load a data set, the first thing to do is check whether missing values are really being read as missing. Values that only *look* like `NA` will be treated as text.

### 14. Asking Copilot about selected code, and usage limits

*01:13:42–01:18:06*

- **Selecting code adds it as context**: highlighting the `read_csv()` line attached "file:line 17" to the chat. Asking "tell me what is happening with the code I have selected" worked without pasting anything.
- **The explanation it gave**: the line loads the data into a **data frame** called `nhanes`, R's representation of a spreadsheet-like table. `show_col_types = FALSE` suppresses the column-type messages.
- **Try it yourself**: rather than asking "what happens if this is TRUE?", you can change it and run it. Doing so printed the extra column-type text.
- **Message allowance**: the instructor recalled about 1,500 messages per month on the free tier, counted per message sent rather than by size, though he said he could be wrong. Batching several questions into one message uses less of the allowance.

### 15. Exploring a data frame: `dim()`, brackets, `names()`, `glimpse()`

*01:18:06–01:26:33*

- **Hover help**: hovering over a function in Codespaces shows its R documentation, the same text an AI often draws on.
- **`dim()`**: "dimensions of an object", a term borrowed from matrix maths. `dim(nhanes)` gave about 105,000 and 18. The first number is rows, the second columns.
- **Square brackets `[ ]`**: pull items out of a vector by position. `dim(nhanes)[1]` gives the number of rows and `dim(nhanes)[2]` the number of columns.
- **Don't hardcode positions**: like a cell reference such as B7, a position can change when rows are added or sorted, or when columns are inserted. Write code that finds the value you want.
- **`names()`**: returns all column names, a way to confirm every column was read in. LLMs mean you no longer have to memorise commands like this, but you still need to know the capability exists.
- **`glimpse()`**: shows the row and column counts, every column name, each column's type, and its first few values, laid out sideways. Plain printing, by contrast, truncates to what fits on screen and shows only the top-left corner of the data.

### 16. Counting missing values: nested functions, `is.na()`, `colSums()`

*01:26:33–01:39:20*

- **Nested functions**: in `colSums(is.na(nhanes))`, R runs the innermost function first and passes the result outward, just like *f(g(x))* in maths.
- **`is.na()`**: asks "is this missing?" of every cell and returns `TRUE` or `FALSE`. Function names starting with `is` usually return true/false. On the whole data set this prints far too much output.
- **TRUE/FALSE as numbers**: `TRUE` counts as 1 and `FALSE` as 0, so summing true/false values counts the trues.
- **`colSums()`**: sums each column, giving the number of missing values per column.
- **Why count missingness?** A column that is mostly missing is probably not useful for analysis, and unexpected missingness can show that something went wrong in data collection.
- **Survey skip logic**: surveys like NHANES come in waves and parts. They skip questions that don't apply, such as a pregnancy question for respondents who are not biologically female, or a drinks-per-week question for non-drinkers. This reduces survey fatigue, but the analyst receives every column, so many values are legitimately missing.
  - Example: a mostly missing alcohol question may reflect a population that doesn't drink for religious reasons.
- **The real point**: the code is easy to get from an AI. Your job is to think about why data are missing and what that means for the analysis.
- (A short movement break ran from about 01:29:18 to 01:33:30, with a survey and raffle link to be posted on Canvas.)

### 17. The pipe: reading code left to right

*01:39:20–01:42:17*

- **Pipe `|>`**: passes what is on its left into the function on its right. Read it aloud as "then".
- `colSums(is.na(nhanes))` and `nhanes |> is.na() |> colSums()` do exactly the same thing. The piped version reads "take nhanes, then check for missing, then sum the columns".
- **Why it is preferred**: it reads left to right, like English, instead of inside out.
- **Readable code you can check**: you are still responsible for the result. Ask the agent to write code in a readable style so that you can actually check what it did.

### 18. `filter()`: keeping rows

*01:42:17–01:50:26*

- **dplyr**: a package loaded by the tidyverse. Its name means "data frame pliers": tools for manipulating data frames.
- **`filter()`**: keeps the rows where a condition is `TRUE`. Example: `nhanes |> filter(Age >= 65)`.
  - The instructor described filtering to older ages as an early step in a retirement-insurance analysis he once worked on.
- **`%>%`**: the older tidyverse pipe. For this class it does the same job as `|>`, and the textbook will be updated to use `|>`.
- **Steer the LLM's style**: there are several ways to write the same R code. Base R bracket syntax gave the same rows but didn't match the course's style, so prompt "use tidyverse" or "use dplyr", or "please rewrite this in tidyverse syntax".
- **Case sensitivity again**: the column is `Age` with a capital A. `filter(age >= 65)` fails because `age` doesn't exist. Check with `names(nhanes)`.
  - When asking an LLM for help, paste both the code and the error. It also remembers earlier parts of the conversation, such as your request for tidyverse style.

> [!WARNING]
>
> Typos, especially capitalisation such as `age` vs `Age`, are the number-one problem when coding for the first time. They are very easy to miss and produce confusing "not found" errors.

### 19. `select()`: keeping columns

*01:50:26–01:54:40*

- **Mnemonic**: filter rows, select columns.
- **Database connection**: hospitals keep data in shared databases rather than emailing CSV files around. That avoids many conflicting copies and supports many people reading and writing at once. dplyr code can talk to CSV files, Excel files and databases, which is why the verbs follow database naming, with `select` meaning columns.
- **Usage**: pipe the data into `select()` and list the columns to keep. The row count stays the same, and only the named columns remain.
- **Ordering**: columns come back in the order you list them, which is handy for putting a model's outcome variable first or last.

### 20. `mutate()` and `case_when()`: creating and changing columns

*01:54:40–02:01:21*

- **`mutate()`**: the equivalent of writing an `=` formula in a new Excel column and filling it down. It creates a new column or overwrites an existing one.
  - The number of rows never changes. `filter()` returns the same number of rows or fewer.
- **Overwrite vs new**: `mutate(Age = Age * 10)` replaces `Age`, while naming a new column such as `age_10` keeps the original.
- **Recoding BMI with `case_when()`**: turns BMI values into categories: underweight below 18.5, then normal, overweight, and obese at 30 and above.
  - Whether to use categories or raw numbers depends on your research question. Counting underweight people needs bins. Describing the spread of BMI needs the raw values.
- **How `case_when()` works**: conditions are checked in order and the first match wins. A BMI of 18 is labelled underweight and is not reconsidered when the "< 25" condition comes later.
  - If that cascading worries you, ask the LLM to write explicit ranges such as `>= 18.5 & < 25`. The instructor sometimes writes his own code that way.
- **Trusting AI code**: these days generated syntax is usually correct, but errors in your data can still be there.

### 21. `summarize()` and `group_by()`

*02:01:21–02:08:35*

- **`summarize()`**: computes summary statistics. Tidyverse functions given a data frame return a data frame, even for a single number (a one-row, one-column table). That consistency makes chaining functions easier.
- **`!` (not)**: flips `TRUE` and `FALSE`. `filter(!is.na(BMI))` keeps the rows where BMI is *not* missing. The example also filtered out missing income group.
- **In the summary**: `n()` gives the count and `mean(BMI)` the average. After filtering out missing BMI, an `NA` result would be a red flag that something is wrong.
- **`group_by()`**: placed before `summarize()`, it computes the summary separately for each group. The NHANES income-group variable has three values, so the result has one row per group. It is like Excel's grouping.
  - Doing this by hand would mean filtering to each income group and summarising three separate times.

### 22. Writing custom functions by prompting the LLM

*02:08:35–02:16:11*

- **Why write a function**: to reuse a calculation you need repeatedly that is not built in.
- **Skeleton**: `name <- function(inputs) { ... }`. The code inside the curly braces runs each time you call the function with those inputs.
- **The prompt used (from the textbook)**: write a function that takes a data frame and a column name given as a string, and returns the count, the number missing, the mean and the standard deviation. Then show how to call it on the BMI column of `nhanes`.
- **Reading what came back**:
  - `[[ ]]` (double brackets) pulls a column's values out by name.
  - The result is a **tibble**, the tidyverse's data frame.
  - The count uses the TRUE = 1 trick, summing `!is.na()`, and missing values are counted by summing `is.na()`.
  - `mean()` and `sd()` both include `na.rm = TRUE`. The instructor admitted he often forgets this himself. If your mean comes back `NA`, tell the LLM your data has missing values.
- **Reuse**: calling the same function with `"Age"` instead of `"BMI"` gave the same summary for age. A function only works with the inputs it was designed for, such as a column, not a whole data frame.

### 23. This week's homework

*02:16:11–02:18:05*

- **Where to work**: in your analysis note `.qmd` in the submissions folder, not the original starter file.
- **Tasks described**: load and explore NHANES as in class, then write your own filtering question, an interesting cut of the data. Use the class example or the LLM to help.
- **Custom function**: create a function, or prompt for one, that you reuse a few times, for example the summary calculation on different variables.
- **Save output**: create and save a summary table of your exploratory cut. The exact format is in the assignment instructions.

## Code from class

### Fallback if port 8000 doesn't appear in the Ports tab

```bash
# In a new terminal (+), not in R:
python3 -m http.server 8000 --bind 127.0.0.1   # serves your project files on port 8000
```

Leave that terminal running. The full steps, with screenshots, are in Knowledge Point 4 under **If port 8000 is missing**.

### R basics in the console

```r
patient_age <- 55        # assign; spaces around <- matter
patient_age              # prints [1] 55
Patient                  # Error: object 'Patient' not found (case sensitive)
c(44, 55, 66)            # a numeric vector
mean(c(10, 20, 30))      # 20
```

The class then added `NA` values to the vector to show that `mean()` returns `NA`, and added `na.rm = TRUE` to get 20 again.

### Exploring and filtering `nhanes`

```r
library(tidyverse)
dim(nhanes)                       # rows, columns
dim(nhanes)[1]                    # number of rows
dim(nhanes)[2]                    # number of columns
names(nhanes)                     # column names
glimpse(nhanes)                   # sideways overview
colSums(is.na(nhanes))            # missing per column, read inside out
nhanes |> is.na() |> colSums()    # same thing, read left to right
nhanes |> filter(Age >= 65)       # capital A; `age` fails
```

The data were loaded with `read_csv()` from `nhanes_equity.csv` into `nhanes`, using `show_col_types = FALSE`.

## Questions

- **Q:** A student who had edited the practice report `.qmd` asked whether pressing **Sync fork** would revert their commits.
  **A:** Only if you click the button to discard your commits, which throws your changes away. The instructor is careful never to change the files students edit. That is also why homework is copied into your own folder, and any instructor changes will normally be to future material.

## Assignments

- [ ] Copy the assignment 2 starter analysis `.qmd` into the submissions folder as your analysis note `.qmd`. Then explore the NHANES data, write your own filtering question, create and reuse a custom function, and save a summary table of your exploratory cut, following the instructions in the assignment file.

---

- prompt: prompt-notes.md @ 47ff9ea
- prompt-hash: d3f96f95a529
- model: claude-opus-5-5 (requested: opus)
- backend: claude
- inputs: transcript-plaud.md, history.txt
- generated: 2026-12-02
