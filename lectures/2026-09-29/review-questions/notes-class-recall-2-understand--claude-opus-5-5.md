# Starting R in Codespaces, Missing Values and the Core dplyr Verbs: review questions, tier 2 — Understand

Date: 2026-09-29

Instructor: Daniel Chen

*Tier 2 of 5: Understand. Explain each answer in your own words before you read it; tier 1 (Remember) covers the facts, tiers 3 to 5 put them to use.*

## 1. Housekeeping: rebuilding the codespace and syncing the fork

*00:00:07–00:07:33*

- **Q:** Why couldn't you view a rendered Quarto report in the browser last week without right-clicking and downloading it?
    - **A:** The course tools are not installed on your own computer. They run in GitHub Codespaces, so that students don't have to do the install. The trade-off is that you are working on another server, and its permissions created friction the instructor hadn't expected, such as reports and figures not opening directly. *(00:01:05)*

- **Q:** Why must you commit and push your work before you delete your codespace?
    - **A:** Deleting the codespace throws away everything in it. Only work that has been committed and pushed up to GitHub survives. If you have unsaved work in the codespace, the instructor warned, "you're never going to see that again." *(00:02:45)*

- **Q:** What do the **Sync fork** and **Update branch** buttons do for your homework repository?
    - **A:** Together they bring the changes the instructor made on their side into your own homework assignment project. You then create a new codespace on `main`, which picks up those updates. *(00:04:41)*

- **Q:** When you sync your fork, how does clicking **Update branch** differ from clicking the discard-commits button?
    - **A:** **Update branch** brings in the instructor's changes and keeps your own commits. The discard-commits button throws away your changes. Your commits are only reverted if you click discard. *(00:06:21)*

- **Q:** Why are homework assignments copied into your own folder instead of being edited where they are?
    - **A:** The instructor may sometimes need to change the original assignment files. Because your work is in your own copy, you can get those changes without "a whole bunch of other complicated things." The instructor also avoids changing the files students edit. *(00:03:43, 00:06:21)*

- **Q:** Why did the instructor have students rebuild their codespace instead of handing out setup commands to paste?
    - **A:** The other option was a "big giant file of things you don't understand," which students would paste and then still have to do half the steps anyway. Rebuilding the codespace was the easier of the two ways to set up everyone's machine and deliver the updates. *(00:07:02, 00:07:33)*

## 2. Today's plan, Copilot credits, and stopping a codespace

*00:07:33–00:11:34*

- **Q:** What is the difference between stopping a codespace and deleting it?
    - **A:** Stopping it is essentially turning the computer off, so it turns on again much faster when you click on it. Deleting it and creating a new one means another five to ten minutes of loading everything up. *(00:09:40)*

- **Q:** Why should you stop your codespace when you finish working, instead of leaving it for the auto-shutdown?
    - **A:** The instructor had said last week that you could leave it alone, but codespaces draw on monthly usage credits. Closing the codespace when you aren't working saves you time and saves your workspace time for the month. *(00:10:37)*

- **Q:** Why was the end of September a good time to make heavy use of Copilot?
    - **A:** Usage credits reset at the beginning of each month. With October 1 close, students could ask a lot before they had to start rationing the free tier. *(00:08:31)*

## 3. Review, the Dev Container, and checking that everything has loaded

*00:11:34–00:15:56*

- **Q:** In a Quarto document, how does the text inside the backtick chunks differ from the text outside them?
    - **A:** Inside the backtick chunks you type regular R code. Outside them you write ordinary prose, describing what you see or the conclusions you reach. *(00:11:34)*

- **Q:** Why does the Dev Container take so long to load when a new codespace starts?
    - **A:** After you trust the folder, the container runs extra setup in the background. The instructor called the slow start a trade-off: the course set up the installation remotely, so you don't have to install everything yourself. *(00:12:59)*

- **Q:** When you open a `.qmd` file, what does it mean if the headers aren't bold and the code blocks have no grey background?
    - **A:** It usually means the environment hasn't finished loading. Typically you should wait another minute. The colour coding is the visual cue that everything is up and ready. *(00:13:58, 00:14:57)*

- **Q:** Why is it a mistake to start running commands as soon as the codespace opens?
    - **A:** The environment may not be fully turned on yet. The instructor found that when he was "a little too eager" and ran commands early, things weren't ready. Check the visual cues first. *(00:13:58)*

- **Q:** If you type `>` in the command palette and then "Quarto", what does it mean when nothing shows up?
    - **A:** Quarto hasn't loaded yet. That is also why the syntax highlighting and colour coding aren't showing in the document. *(00:14:57)*

## 4. Previewing Quarto reports through port 8000

*00:15:56–00:19:30*

- **Q:** Why go through the port 8000 steps at all?
    - **A:** They let you view your rendered HTML reports in a small browser inside Codespaces. You no longer have to right-click, download, and open a report every time you want to check a change. *(00:18:32, 00:52:15)*

- **Q:** When you open port 8000 in the small browser, why do you see a warning that you have to click **Continue** past?
    - **A:** You made the port public, and the warning is the tool "not very happy" about that. You click continue because you made it public on purpose. *(00:16:51)*

- **Q:** What should the small browser show once port 8000 has loaded, and how do you get from there to your report?
    - **A:** It lists the same files you see in the Explorer on the left-hand side. You click the HTML report, and the rendered report opens beside your code. *(00:17:41, 00:18:32)*

- **Q:** How did the instructor describe the port 8000 steps, compared with the R work in the course?
    - **A:** He said they have nothing to do with your code. They are "wrangling the actual tool," and they were the easiest of the methods he could think of to get viewing working in Codespaces. *(00:16:51, 00:18:32)*

## 5. Running R in the terminal: assignment, printing, and case sensitivity

*00:19:30–00:24:20*

- **Q:** How is the R you start by typing `R` in a terminal related to the R that runs your Quarto code chunks?
    - **A:** It is essentially the same R that runs when you execute code inside the backticks. In this console you can type any R command you could put in a chunk. *(00:20:26)*

- **Q:** Why should you put spaces on both sides of the assignment operator `<-`, as in `patient_age <- 55`?
    - **A:** The spaces tell R that this is the assignment operator. Without them, R may read it as "less than" followed by a negative number, which is typically not what you mean. The instructor called this one of the language's quirks, like Excel formulas having to begin with `=`. *(00:21:23)*

- **Q:** After you run `patient_age <- 55`, why does nothing print, and how do you see the stored value?
    - **A:** Assigning only saves the value, so nothing shows up. To see what you saved, type the name `patient_age` and R prints the value. *(00:22:18)*

- **Q:** What does the output `[1] 55` mean?
    - **A:** R treats even a single value as a vector, so `[1]` marks the position of the value that follows: position one. The part that matters is the value itself, `55`. *(00:22:18, 00:23:17)*

- **Q:** Why does typing `Patient` with a capital P give "object 'Patient' not found" when you saved `patient_age`?
    - **A:** R is case sensitive. A capital letter makes it a different name, and no object with that name exists. *(00:23:17)*

## 6. Vectors with `c()` and the bracketed position numbers

*00:24:20–00:29:27*

- **Q:** The instructor compared a vector to a shopping list. What does the comparison get right, and how is a vector different?
    - **A:** Like a shopping list, a vector holds multiple things, and you can point to different parts of it. It is a special type of list, though, because everything in it must be the same type of information. "Vector" is the technical term. *(00:24:47, 00:25:43)*

- **Q:** Why does `c(44, 55, 66)` stay numeric, but every element turns into text once you add `"hello"`?
    - **A:** A vector expects all its elements to be the same data type. Putting a string into it makes the whole thing come back as strings. The instructor compared this to an Excel column that mixes numbers and text, where formulas can't add the values up. *(00:25:43, 00:26:39)*

- **Q:** What does `c()` do, and where does its name come from?
    - **A:** `c` stands for concatenate. The function combines values together into a vector in which everything has the same data type. *(00:26:39)*

- **Q:** When a long vector prints over several lines and a line starts with `[26]`, what does that tell you?
    - **A:** The first value on that line is at position 26. The bracketed numbers are a visual aid for roughly counting how many items there are. They don't change the values, so you can usually ignore them. *(00:27:38, 00:28:32)*

- **Q:** Why does the instructor like live coding, and what did he encourage you to do with your own "what if…?" questions?
    - **A:** Learners always have "what if…?" questions, such as what happens with a negative number. Nothing stops you from typing the case into the console yourself and seeing the result straight away. *(00:26:39, 00:27:38)*

## 7. Functions and missing values: spreadsheet `AVERAGE` vs R `mean()`

*00:29:27–00:39:38*

- **Q:** Why does it matter whether a cell is blank or contains zero when you take an average?
    - **A:** A blank is missing and gets ignored. Zeros are added to the total and also count in the denominator. In the class example, averaging 10, 20 and 30 gave 20 with blanks, but filling the blanks with zeros would have changed the answer to 10. *(00:33:51, 00:34:48)*

- **Q:** Why does R's `mean()` return `NA` when the vector contains a missing value?
    - **A:** R is being explicit, because the situation is ambiguous. It doesn't know whether you want the value skipped, whether you expected a fully clean data set, or whether missing should count as zero. When it's ambiguous, R gives you a missing value back. *(00:35:47)*

- **Q:** If `mean()` on a patient-age column returns `NA` even though you can see numbers in the column, what should you conclude?
    - **A:** It is a visual cue that the column contains missing values. Not everything is missing; R is telling you some values are. *(00:34:48, 00:35:47)*

- **Q:** How does adding `na.rm = TRUE` change what `mean()` does, and how does that compare with a spreadsheet?
    - **A:** It tells `mean()` to remove missing values, dropping them from the denominator entirely before it calculates. That matches the spreadsheet's default of ignoring blank cells. *(00:37:42, 00:38:40)*

- **Q:** In `na.rm`, what do the dot and the `rm` mean?
    - **A:** The dot is like a space that separates two parts of a compound word. It is just part of the name and doesn't access anything. `rm` is the accepted coding abbreviation for "remove", so `na.rm` means "remove missing values". *(00:37:42)*

- **Q:** What are function arguments, or parameters, for?
    - **A:** They are optional values you pass in to tweak how a function behaves. Without them, `mean()` would just return `NA` whenever it met a missing value, which isn't very useful. You would have to clean out the missing values yourself first. *(00:36:42)*

- **Q:** How does an error look different in a spreadsheet compared with R?
    - **A:** In the spreadsheet, the error showed up in the cell as `REF`. In R, you get `Error` followed by the actual error message. *(00:31:19, 00:31:50)*

## 8. `NA` vs `"NA"` vs empty text

*00:39:38–00:41:20*

- **Q:** What is the difference between `NA` and `"NA"` in R?
    - **A:** `NA` without quotes is how R represents a missing value. `"NA"` in quotes is just the literal letters N and A, a piece of text. A real missing value shows as `NA` in capitals and is often highlighted in red. *(00:39:38)*

- **Q:** Why isn't an empty string the same as a missing value?
    - **A:** An empty string is a piece of text with nothing in it. It is still text, not R's missing value `NA`. *(00:39:38)*

- **Q:** Using the homework-URL form as the example, why do these differences matter when you analyse human-entered responses?
    - **A:** Not submitting anything gives a missing value. Hitting space, submitting an empty answer, or typing "na" as a string all arrive as something different. People enter all of these, sometimes deliberately bad values to see what breaks, so they show up as distinct cases on the analysis side. *(00:39:38, 00:40:36)*

## 9. Strings vs variables, and opening Copilot chat

*00:41:20–00:48:58*

- **Q:** What is the difference between `"Apple"` and `Apple` in R?
    - **A:** `"Apple"` in quotes is the literal text Apple. Without quotes, R tries to find a variable called `Apple`. If no such variable exists, you get "object not found". *(00:41:33)*

- **Q:** What does the error "non-numeric argument to binary operator" from `"Apple" + 5` mean?
    - **A:** You asked R to do a math operation and gave it something that isn't a number. The text `"Apple"` can't be added to `5`. *(00:41:33, 00:42:30)*

- **Q:** Why should you check which files are attached when you open Copilot chat?
    - **A:** Any file you have open is read in by default. When you start chatting, the file is read from top to bottom and sent to the model. To avoid leaking private data, remove the file with its X or close it before you chat. *(00:43:01, 00:44:00, 00:44:54)*

- **Q:** Why can hospitals and companies use AI tools with private information when this class can't?
    - **A:** They have legal agreements with the AI company saying it must not store or train on their conversations and data. The class uses free versions with no such agreement. Under "if you're not paying for it, you're the actual product", what you type can become training data, so the course uses only public data sets. *(00:44:54, 00:45:46)*

- **Q:** Why might your own grades be fine to put into a chat, but not a data set that includes your student ID number or address?
    - **A:** On the free tier, whatever you type may be used as training data. The instructor didn't care about his grades going to OpenAI. Identifying details like a student ID or an address are things to take out first, so they don't end up in training data. *(00:45:46, 00:46:42)*

- **Q:** How does an integrated coding agent like Copilot in Codespaces differ from a chatbot such as UBC's Copilot or ChatGPT in a browser?
    - **A:** With a chatbot, you paste in an error and it answers from what you pasted. An integrated agent can also see the file you're working on and read it. Such agents can even write code and act on your computer, which the instructor called "really scary". *(00:47:32, 00:48:28)*

## 10. Using chat to explain errors

*00:48:58–00:51:18*

- **Q:** Why did the instructor add "in one sentence" to his prompt about the error?
    - **A:** These tools are usually very verbose. Asking for one sentence changes the behaviour of the output and gives a shorter version of the response. *(00:50:26)*

- **Q:** In plain terms, how did Copilot explain why `"Apple" + 5` fails?
    - **A:** R's `+` operator needs numeric operands. `"Apple"` is text, so R cannot add it to 5. *(00:50:26)*

- **Q:** Why is pasting error messages into a chat a reasonable habit for someone new to coding?
    - **A:** The class assumes you haven't coded before. Asking the chat to explain an error is something the instructor said you should be doing regularly. Nothing stops you from copying error messages into the chat interface you're used to. *(00:49:55, 00:50:26)*

## 11. Checklist before the break

*00:51:18–01:01:24*

- **Q:** You open a terminal and type `3 + 3`, and it says it doesn't know the command `3`. What does that tell you?
    - **A:** You never ran the `R` command, so you aren't in the R environment. Without typing capital `R` first, the terminal doesn't understand R code. *(00:52:15)*

- **Q:** In the Ports tab, what does a line showing Python 3 or port 8000 set to Public tell you?
    - **A:** The browser preview workaround is working, and you're good to go. You can open the directory and view your HTML documents directly instead of rendering, right-clicking and downloading. *(00:51:18, 00:52:15)*

- **Q:** Why did the instructor have everyone send a test message in Copilot chat during the break?
    - **A:** Getting a response back confirms that the chat is working. That was one of several checks to make sure all the pieces had loaded properly before the class moved on to the homework. *(00:53:13)*

## 12. Copying the assignment into the submissions folder

*01:01:24–01:06:46*

- **Q:** Why do you copy the starter file into the submissions folder?
    - **A:** That is how you tell the teaching team which assignment you want graded. Each assignment's original sits in its own folder in the assignments folder. *(01:02:53)*

- **Q:** What is `cp` in the copy command from the Canvas announcement, and how is it different from R code?
    - **A:** `cp` is the computer's command for copying a file, not an R command. When you right-click and copy a file, essentially that same command runs under the hood. *(01:03:51)*

- **Q:** What does the long path in the copy command describe?
    - **A:** It spells out the sequence of folders, from the root directory of your project, that leads to the file: through the assignments folder and the assignment 2 folder to the starter analysis `.qmd`. It is like the `data/patients` path from the first day. Typing the path does the job of double-clicking through folders. *(01:03:51, 01:04:47)*

- **Q:** How is right-click copy and paste related to running the `cp` command yourself?
    - **A:** They do the same thing. Copy generates the first part of the command, and paste works out the destination and runs the full command under the hood. The buttons you click essentially generate these commands for you. *(01:05:44)*

## 13. Running chunks, loading the tidyverse, and reading the NHANES CSV

*01:06:46–01:13:42*

- **Q:** What happens when you run an R cell in a Quarto document in Codespaces?
    - **A:** The editor looks for the terminal you have open that is running R. It then essentially copies and pastes the R code into that terminal. *(01:06:46)*

- **Q:** Why are there dated comments about AI edits in the course materials?
    - **A:** The co-instructor who put the material together documents AI-made code changes directly as comments. The instructor records his in commits instead, but that is why you see AI edits with dates. *(01:06:46, 01:07:38)*

- **Q:** What does the output after `library(tidyverse)` mean, even though it contains X marks?
    - **A:** The tidyverse is a meta-package: a toolbox that loads many tools together. The output just lists the tools in that giant toolbox that you can now use to manipulate your data. *(01:07:38)*

- **Q:** Why is `nhanes_equity.csv` called a comma-separated values file?
    - **A:** Opened as raw text, its first line holds the column names, and a literal comma separates each column from the next. *(01:09:32)*

- **Q:** What does `show_col_types = FALSE` do in the `read_csv()` call?
    - **A:** It stops `read_csv()` from printing a message about each column's detected type. Some parameters exist to make your code "talk a little bit less". *(01:09:32, 01:16:10)*

- **Q:** Why might a value you typed as `NA` in a spreadsheet not be read as missing in R?
    - **A:** The spreadsheet may store it as the text "NA", so it shows up in R as a string rather than as a missing value. If it doesn't appear as `NA`, styled red, it isn't being read as missing. *(01:12:51)*

- **Q:** Why is checking how missing values were read one of the first things to do after loading a data set?
    - **A:** Values that look missing may not actually be read as missing. Printing the data frame shows the first ten rows, which gives you a quick spot check that everything is okay. *(01:12:51, 01:13:42)*

## 14. Asking Copilot about selected code, and usage limits

*01:13:42–01:18:06*

- **Q:** How does asking Copilot about selected code differ from asking ChatGPT in a browser?
    - **A:** When you select a line, it is pinned into the chat's context, for example as line 17 of the file. You can then just ask what the code does without pasting anything. The chat is integrated with your code and reads that content under the hood. *(01:14:39, 01:15:13)*

- **Q:** What is a data frame, as the chat explained it for `nhanes`?
    - **A:** It is the actual data object: R's representation of a spreadsheet. *(01:15:13)*

- **Q:** Instead of asking the chat what would happen if `show_col_types` were `TRUE`, what else could you do, and what would it show you?
    - **A:** While you're learning, you can change the code yourself and run it. Doing that printed the extra column-type text. That showed what it means for code to be made "a little bit quieter". *(01:16:10)*

- **Q:** Why might you put several questions in one chat message?
    - **A:** As the instructor recalled the free tier, the limit counts each message you send, not how big it is. A list of questions in one go uses less of your allowance, which he suggested is a good approach when you're learning. *(01:17:08)*

## 15. Exploring a data frame: `dim()`, brackets, `names()`, `glimpse()`

*01:18:06–01:26:33*

- **Q:** Why is the function that gives rows and columns called `dim()`?
    - **A:** It stands for the dimensions of an object. R is a stats language, and stats grew out of mathematics, so much of its terminology comes from math, here a matrix's dimensions. *(01:19:05)*

- **Q:** How do you read the two numbers from `dim(nhanes)`?
    - **A:** The first number is the number of rows and the second is the number of columns. With a very big data set, the really big number is usually the rows. *(01:20:04)*

- **Q:** How do square brackets pull values out, as in `dim(nhanes)[1]` and `dim(nhanes)[2]`?
    - **A:** Square brackets pull things out of a container by position. `[1]` gives the first item, the number of rows, and `[2]` gives the second, the number of columns. *(01:21:02)*

- **Q:** Why shouldn't you hardcode a position, like "item 17", to get a value you care about?
    - **A:** Positions change. Rows might be added, the data might be shuffled or sorted, or a new column might be inserted, just as cell B7 in a spreadsheet won't always hold the same value. Write code that pulls out the particular value instead. *(01:21:57)*

- **Q:** If an AI can tell you the command, why should you still know that `names()` exists?
    - **A:** The LLM tools mean you no longer have to remember or type these commands, but you still have to know the feature exists so you can ask for it. In code you can't scroll to the last column, so `names()` is how you check that all your columns were read in. *(01:22:53, 01:23:47)*

- **Q:** How does `glimpse()` differ from just printing a data frame?
    - **A:** Printing truncates to what fits in the panel: some columns and the first ten rows, the top-left corner. `glimpse()` gives the row and column counts, every column name, each column's type, and its first few values. It is like a transposed quick view of the whole data set. *(01:24:45, 01:25:42)*

## 16. Counting missing values: nested functions, `is.na()`, `colSums()`

*01:26:33–01:39:20*

- **Q:** In what order does R run `colSums(is.na(nhanes))`?
    - **A:** From the inside out. The innermost function runs first and its result is passed to the outer function, just like f(g(x)) in math, where g runs first and its result goes into f. *(01:26:33, 01:27:09)*

- **Q:** What does a function name starting with `is`, such as `is.na()`, signal?
    - **A:** It usually signals that the function returns true or false. `is.na()` literally asks "is this missing?" of every value. *(01:27:09, 01:28:07)*

- **Q:** How can `colSums()` count missing values when `is.na()` only gives `TRUE` or `FALSE`?
    - **A:** `TRUE` has a value of one and `FALSE` a value of zero. Summing each column of the true/false results adds up the trues, which gives the number of missing values per column. *(01:34:17, 01:35:13)*

- **Q:** Why is it worth knowing how many values are missing in each column?
    - **A:** If the vast majority of a column is missing, it probably won't be very useful for analysis. Unexpected missingness can also raise the question of why data you thought were collected are all missing. *(01:36:11)*

- **Q:** Why do surveys like NHANES legitimately produce many missing values?
    - **A:** Respondents may skip questions that aren't required. Surveys also route people past questions that don't apply, such as a pregnancy question for someone not biologically female, or drinks per week for a non-drinker. This limits survey fatigue, but the analyst receives every column, so those skipped answers show up as missing. *(01:36:11, 01:37:31)*

- **Q:** Using the alcohol example, what was the instructor's main point about missing data?
    - **A:** A mostly missing alcohol question might reflect a population that doesn't drink for religious reasons. Thinking about what is actually happening in your data, without even thinking about the code, is the important analysis. You can always ask the AI for the code itself. *(01:38:26, 01:39:20)*

## 17. The pipe: reading code left to right

*01:39:20–01:42:17*

- **Q:** How does the pipe change the way you read `colSums(is.na(nhanes))`?
    - **A:** Instead of finding the innermost function and working outward, you read left to right: take `nhanes`, then check whether each value is missing, then give the column sums. The pipe is pronounced "then", and the two versions do exactly the same thing. *(01:40:19)*

- **Q:** Why do many R users prefer the piped form?
    - **A:** It reads left to right, the way English is read, which makes it easier to figure out what's happening. In math terms, you take x, pass it to g, then pass the result to f. *(01:40:19, 01:41:16)*

- **Q:** Why might you tell an AI agent to write its code in a readable style?
    - **A:** You are still responsible for the result that comes out. Code that is easy for you to read is code you can actually check. *(01:41:16)*

## 18. `filter()`: keeping rows

*01:42:17–01:50:26*

- **Q:** What does the name dplyr mean?
    - **A:** It is "data frame pliers": the d stands for data frame, and pliers are the tool. It is a set of tools for manipulating data frames, loaded as part of the tidyverse. *(01:42:17)*

- **Q:** How does `filter()` decide which rows to keep?
    - **A:** You give it a check, which returns true or false for each row. Rows where the check is true are kept. *(01:43:14)*

- **Q:** How does the `%>%` pipe compare with the pipe used in class?
    - **A:** For this class they are essentially the same thing. `%>%` is the older way, and newer versions of R adopted the convention with their own pipe. *(01:44:14)*

- **Q:** Why might you have to tell an LLM to "use tidyverse" or "use dplyr"?
    - **A:** There are multiple ways to write the same R code. The non-tidyverse version the instructor showed gave the same result but didn't match the codebase's style. Hinting the model towards the tidyverse keeps your coding style consistent. *(01:46:10, 01:47:35)*

- **Q:** Why does filtering with `age` fail on `nhanes` when filtering with `Age` works?
    - **A:** R is case sensitive, and the column is named `Age` with a capital A, as `names(nhanes)` shows. Lowercase `age` doesn't exist. Typos like this are a very common, subtle mistake and the number one problem when coding for the first time. *(01:48:32)*

- **Q:** When you ask the LLM about this kind of error, why paste both the code and the error message?
    - **A:** Together they let it see what went wrong and tell you, for example, that there is no lowercase `age`. It also tracks the conversation history, so it remembered the earlier request for tidyverse style when it rewrote the answer. *(01:49:28, 01:50:26)*

## 19. `select()`: keeping columns

*01:50:26–01:54:40*

- **Q:** Why do hospitals keep data in databases instead of emailing CSV files around?
    - **A:** Emailing files creates multiple copies, with no centralized true, up-to-date version. CSV and Excel files are not good sources when many people read and edit at once. Databases are built to handle multiple reads and writes to a common shared data set. *(01:50:54, 01:51:50)*

- **Q:** Why does `select()` choose columns rather than rows?
    - **A:** dplyr code can talk to CSV files, Excel files and databases, so its functions are named to fit database syntax. Select could easily have meant selecting rows, but in database syntax it is used for columns. *(01:51:50)*

- **Q:** How does `select()` change a data frame's rows and columns?
    - **A:** The number of rows stays the same. Only the columns you name are kept, and all the others disappear. *(01:52:45)*

- **Q:** Why can the order in which you list columns in `select()` be useful?
    - **A:** The columns come back in the order you list them, so you can reorder them. The instructor has used this when fitting models, putting the variable to predict first or last. *(01:53:42)*

## 20. `mutate()` and `case_when()`: creating and changing columns

*01:54:40–02:01:21*

- **Q:** How is `mutate()` like working in Excel?
    - **A:** It is like typing an `=` formula in a new column, such as three times column B, and filling it all the way down. `mutate()` either changes an existing column or creates a new one by applying the calculation to every row. *(01:54:40, 01:56:34)*

- **Q:** How does `mutate()` differ from `filter()` in the number of rows it returns?
    - **A:** `filter()` returns the same number of rows or fewer, because it may drop some. `mutate()` always returns the same number of rows, because it applies the calculation to every row. You get the same number of columns or one more. *(01:55:38)*

- **Q:** What is the difference between `mutate(Age = Age * 10)` and creating a column called `age_10`?
    - **A:** Using the existing name multiplies every value by ten and saves the result over the `Age` column. Giving a new name such as `age_10` creates a new column and leaves the original alone. *(01:55:38, 01:56:34)*

- **Q:** Why might you recode BMI into categories instead of keeping the raw numbers?
    - **A:** It depends on your research question. If you want to count how many underweight people there are, you need to bin the numbers into categories. If you care about the spread of values in the population, you want the raw numbers. *(01:57:32)*

- **Q:** In the BMI recode with `case_when()`, why isn't everyone below 25 labelled "normal", including people below 18.5?
    - **A:** `case_when()` checks its conditions in order and takes the first match. A value below 18.5 is caught as underweight first, and later conditions apply only to what's left. It cascades down the list. *(01:59:28, 02:00:24)*

- **Q:** If the cascading order of `case_when()` worries you, why ask the LLM for explicit ranges?
    - **A:** Writing each range out in full, such as greater than or equal to 18.5 and less than 25 for normal, makes clear what is happening when you read the code. The instructor sometimes writes his own code that way for exactly this reason. *(02:00:24, 02:01:21)*

## 21. `summarize()` and `group_by()`

*02:01:21–02:08:35*

- **Q:** Why is it useful that a tidyverse summary returns a data frame even when the result is a single number?
    - **A:** Everything comes back in a consistent two-dimensional form, which makes life easier when you pass results to other functions. In spreadsheet terms, one value in A1 is still a spreadsheet. You don't want it to become a different kind of file depending on how many values it holds. *(02:02:44, 02:03:40)*

- **Q:** What does the `!` in front of `is.na(BMI)` do inside `filter()`?
    - **A:** It is pronounced "not", and it flips true to false and false to true. `filter()` then keeps the rows where BMI is not missing. *(02:03:40, 02:04:34)*

- **Q:** If the mean BMI came back as `NA` after you had already filtered out missing BMI, how should you interpret that?
    - **A:** It would be even more surprising, a sign that something is going wrong. You would have to go back to your code to figure out why it still gives `NA` after filtering. *(02:05:34)*

- **Q:** How does adding `group_by()` before `summarize()` change the result?
    - **A:** The summary is calculated separately for each group. With three income groups, you get a count and an average BMI for each. *(02:06:30, 02:07:25)*

- **Q:** How would you get the same per-group summary without `group_by()`, and why is `group_by()` better?
    - **A:** You would filter to each income group in turn and summarize each one, three separate times. `group_by()` gives you that "almost free". *(02:07:25)*

## 22. Writing custom functions by prompting the LLM

*02:08:35–02:16:11*

- **Q:** Why write your own function?
    - **A:** When you want a particular result that isn't built in, you don't want to write the same code 50 times. Wrapping it in a function lets you reuse the calculation, as the class did on `BMI` and then `Age`. *(02:08:35, 02:15:38)*

- **Q:** How does the skeleton for creating a function work?
    - **A:** You assign a new function name to `function()`, with the inputs in the parentheses. The code between the curly braces runs each time you call the function with those inputs. *(02:08:35, 02:09:32)*

- **Q:** Why does a custom function only work with the inputs it was designed for?
    - **A:** It does what you prompted it to do. A function written to work on a column from a data frame can't just be handed an entire data frame, because that's not what it was built for. *(02:09:32)*

- **Q:** How does the function the LLM generated count the non-missing values?
    - **A:** It uses the trick that `TRUE` is one and `FALSE` is zero, summing the true/false results of checking whether values are missing. For the number missing, it sums `is.na()` without inverting it. The instructor called this a common trick, which is why LLMs write it that way. *(02:12:52, 02:13:50)*

- **Q:** Why does the generated function pass `na.rm = TRUE` to `mean()` and `sd()`?
    - **A:** The column has missing values, so without it the results would come back as `NA`. The instructor admitted he often forgets this himself. If an LLM leaves it out, tell it your data set has missing values. *(02:13:50, 02:14:41)*

- **Q:** What are the double square brackets and the "tibble" in the generated code?
    - **A:** The double brackets pull out the values of the named column. A tibble is the tidyverse's name for a data frame, the rectangular object you asked to get back. *(02:11:57, 02:12:52)*

---

- prompt: prompt-recall-2-understand.md @ a4a33f4
- prompt-hash: 11fa82d241b9
- model: claude-opus-5-5 (requested: opus)
- backend: claude
- inputs: transcript-plaud.md, history.txt
- notes-input: notes-class-main--claude-opus-5-5.md @ 3c0a34dad5f4
- generated: 2026-12-02
