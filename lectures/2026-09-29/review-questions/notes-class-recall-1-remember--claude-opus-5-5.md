# Starting R in Codespaces, missing values and the core dplyr verbs: review questions, tier 1 — Remember

Date: 2026-09-29

Instructor: Daniel Chen

*Tier 1 of 5: Remember. Answer each question before you read its answer; tiers 2 to 5 build on these.*

## 1. Housekeeping: rebuilding the codespace and syncing the fork

*00:00:07–00:07:33*

- **Q:** What problem from the previous week was the start of this session meant to fix?
    - **A:** You could not see a previewed or rendered Quarto document in the browser. You had to right-click and download it every time to see it. *(00:00:07)*

- **Q:** Besides viewing rendered reports, what other annoyance does the new codespace setup fix?
    - **A:** When you run a single code cell that makes a figure, the figure now pops up. You no longer have to download it. *(00:01:05)*

- **Q:** Which AI tool did the instructor say helped him work out the fix for viewing reports?
    - **A:** Claude. *(00:01:05)*

- **Q:** What must you do with your work before you delete your old codespace?
    - **A:** Make sure it is saved, which means committed and pushed to GitHub. Any work left in a deleted codespace is gone, and you will never see it again. *(00:02:45)*

- **Q:** Which icon do you click to delete a codespace?
    - **A:** The little trash can next to it. *(00:02:45)*

- **Q:** Which two buttons, clicked in order on the repository page, bring the instructor's updates into your homework project?
    - **A:** **Sync fork**, which is just under the **Code** button, and then **Update branch**. *(00:04:41)*

- **Q:** After syncing the fork, what do you click to start the new codespace?
    - **A:** **Code**, then **Create a new codespace on main**. *(00:04:41)*

- **Q:** According to the instructor, when would pressing the sync button revert your own commits?
    - **A:** Only if you click the discard commit button, which throws away your changes. *(00:06:21)*

## 2. Today's plan, Copilot credits, and stopping a codespace

*00:07:33–00:11:34*

- **Q:** Whose models did the instructor say the class would use through Copilot to help write and understand code?
    - **A:** OpenAI's. *(00:07:33)*

- **Q:** When does your Copilot usage credit reset?
    - **A:** At the beginning of each month, so it was about to reset on October first. *(00:08:31)*

- **Q:** What did the instructor send out right before class?
    - **A:** A set of links to the textbook sections directly relevant to that day's class. *(00:08:31)*

- **Q:** What should you do with your codespace when you finish your homework or class?
    - **A:** Click Codespaces, click the instance you have loaded, and stop it. Do not just leave it running. *(00:09:40)*

- **Q:** What did the instructor compare stopping a codespace to?
    - **A:** Turning off the computer. It turns back on much faster than a deleted and recreated codespace, which takes another five to ten minutes to load. *(00:09:40)*

## 3. Review, the Dev Container, and checking that everything has loaded

*00:11:34–00:15:56*

- **Q:** In last week's Quarto documents, where does R code go, and where does prose go?
    - **A:** R code goes in chunks marked with backticks. Prose describing what you see and your conclusions goes in the non-backtick part of the file. *(00:11:34)*

- **Q:** What is the Dev Container?
    - **A:** The system that the environment you work in inside GitHub Codespaces comes from. The term appears in the class textbook. *(00:12:29)*

- **Q:** What should you click when the new workspace first shows up?
    - **A:** Trust the folder and continue. *(00:12:59)*

- **Q:** What visual cue in a Quarto document tells you that everything has loaded?
    - **A:** The color coding appears: headers are bolder, and code blocks after the three backticks get a gray background. *(00:13:58)*

- **Q:** Which tab can you check to see whether the extensions are still loading?
    - **A:** The **Extensions** tab. *(00:14:57)*

- **Q:** How can you use the command palette to check whether Quarto has loaded?
    - **A:** Type the greater-than symbol, then "Quarto". If Quarto commands don't show up, Quarto hasn't loaded yet. *(00:14:57)*

## 4. Previewing Quarto reports through port 8000

*00:15:56–00:19:30*

- **Q:** Which command, from last week, renders a live preview of a Quarto document?
    - **A:** The Quarto preview command. *(00:15:56)*

- **Q:** Which tab do you go to after running the preview, and which port do you look for there?
    - **A:** The **Ports** tab, and the port 8000 row. You can leave the other ports alone. *(00:15:56)*

- **Q:** What visibility setting do you give port 8000?
    - **A:** Public. *(00:16:51)*

- **Q:** What happens when you click the open-to-the-side button on port 8000?
    - **A:** A little browser opens inside the editor. You click continue at the warning that appears because the port is public. *(00:16:51)*

- **Q:** Once the small browser has loaded, what does it list, and how do you see a report?
    - **A:** It lists the same files you see on the left-hand side. You click the HTML report to see the rendered report beside your code. *(00:18:32)*

## 5. Running R in the terminal: assignment, printing, and case sensitivity

*00:19:30–00:24:20*

- **Q:** How do you start R in a Codespaces terminal?
    - **A:** Open the **Terminal** tab and click the plus button for a new terminal. Then type capital `R` and hit enter. *(00:20:26)*

- **Q:** What is R's assignment operator?
    - **A:** `<-`, a less-than sign followed by a dash. *(00:21:23)*

- **Q:** What did the instructor say you must put around the assignment operator, and why?
    - **A:** Spaces on both sides. Without them R may read it as "less than" followed by a negative value. *(00:21:23)*

- **Q:** What spreadsheet quirk did the instructor compare R's `<-` operator to?
    - **A:** In Excel, a calculation has to begin with an equals sign. *(00:21:23)*

- **Q:** What prints when you type `patient_age` after assigning it the value 55?
    - **A:** `[1] 55`. *(00:22:18)*

- **Q:** In the printed output `[1] 55`, what does the `[1]` mean?
    - **A:** It is the position (count) of the first value on that line. R treats the single number as a vector, so `55` is in position one. *(00:22:18)*

- **Q:** What happens when you type `Patient` with a capital P after creating `patient_age`?
    - **A:** R says the object `Patient` is not found. R is case sensitive. *(00:23:17)*

## 6. Vectors with `c()` and the bracketed position numbers

*00:24:20–00:29:27*

- **Q:** What is the technical term for a set of values in R that the instructor kept wanting to call a "list"?
    - **A:** A vector. *(00:24:47)*

- **Q:** What everyday analogy did the instructor give for a vector?
    - **A:** A shopping list: a list of things you can point to different parts of. *(00:24:47)*

- **Q:** What does the `c` in `c()` stand for?
    - **A:** Concatenate. It puts things together into a vector. *(00:26:39)*

- **Q:** What happens to `c(44, 55, 66)` if you add the text `"hello"` to it?
    - **A:** Everything in the vector comes back as a string. A vector holds only one data type. *(00:25:43)*

- **Q:** When printed output runs onto a second line and that line starts with `[26]`, what does the 26 mean?
    - **A:** The first value on that line is at position 26. It is just a visual reference, and you can usually ignore it. *(00:27:38)*

- **Q:** Which programming language did the instructor think is the only one that prints these position numbers at the side?
    - **A:** R. *(00:28:32)*

## 7. Functions and missing values: spreadsheet `AVERAGE` vs R `mean()`

*00:29:27–00:39:38*

- **Q:** What is the averaging function called in Google Sheets?
    - **A:** `AVERAGE`. The instructor first tried `MEAN`. *(00:29:27)*

- **Q:** What did the spreadsheet error look like when a cell referred to itself?
    - **A:** It showed "ref", the spreadsheet's error marker. *(00:31:19)*

- **Q:** What does an error look like in R?
    - **A:** `Error` followed by the actual error message. *(00:31:50)*

- **Q:** What does `mean()` return for the vector `c(10, 20, 30)`?
    - **A:** `20`. *(00:32:52)*

- **Q:** What did the spreadsheet do with blank cells in the range it averaged?
    - **A:** It silently ignored them and still gave 20. *(00:32:52)*

- **Q:** What would the average of 10, 20 and 30 have been if the blank cells had been filled with zeros?
    - **A:** 10, because zeros count towards the denominator. Missing is not the same as zero. *(00:34:48)*

- **Q:** How is a missing value written in R?
    - **A:** `NA`: capital N, capital A. *(00:33:51)*

- **Q:** By default, what does `mean()` return when its input contains a missing value?
    - **A:** `NA`. R is being explicit that it doesn't know what you want done with the missing value. *(00:34:48)*

- **Q:** What names are given to the optional inputs that tweak how a function behaves?
    - **A:** Parameters, or arguments. At an introductory level you can use the two words interchangeably, though they technically mean slightly different things. *(00:36:42)*

- **Q:** Which argument makes `mean()` drop missing values, and what value do you set it to?
    - **A:** `na.rm`, set to `TRUE`. *(00:37:42)*

- **Q:** In `na.rm`, what do the dot and the `rm` mean?
    - **A:** The dot just joins two parts of the name, like a space. `rm` is the accepted abbreviation for "remove". *(00:37:42)*

- **Q:** How did the instructor describe the spreadsheet behaviour of ignoring anything that isn't a number?
    - **A:** As "kind of terrifying". *(00:38:40)*

## 8. `NA` vs `"NA"` vs empty text

*00:39:38–00:41:20*

- **Q:** What are the visual cues that a value is a real missing value in R?
    - **A:** It shows as `NA` in all caps, and syntax highlighting often turns it red. *(00:39:38)*

- **Q:** What is `"NA"` written in quotes?
    - **A:** The literal letters N and A, a piece of text. It is not a missing value. *(00:39:38)*

- **Q:** Is an empty string the same as `NA`?
    - **A:** No. A piece of text with nothing in it is not the same as a missing value. *(00:39:38)*

- **Q:** Which example of user-submitted text did the instructor use to show the different kinds of "nothing"?
    - **A:** The homework URL submission. Not submitting, hitting the space bar, submitting empty, and typing "na" as a string are all different things on the analysis side. *(00:39:38)*

## 9. Strings vs variables, and opening Copilot chat

*00:41:20–00:48:58*

- **Q:** What is the difference between `"Apple"` and `Apple` in R?
    - **A:** `"Apple"` in quotes is the literal text. `Apple` without quotes asks for a variable called Apple, so R says the object is not found. *(00:41:33)*

- **Q:** What error does R give for `"Apple" + 5`?
    - **A:** "non-numeric argument to binary operator". You tried to do maths with something that isn't a number. *(00:41:33)*

- **Q:** Which keyboard shortcut opens the command palette?
    - **A:** Control Shift P. *(00:42:30)*

- **Q:** What happens by default to a file you have open when you start a Copilot chat?
    - **A:** It is read into the chat as context. When you send a message, the whole file is read and sent to the model. *(00:43:01)*

- **Q:** How can you keep a file out of the chat's context?
    - **A:** Close the file before you start the chat, or click the little X on the file in the chat panel. *(00:44:00)*

- **Q:** What warning did the instructor give about files open while you chat with Copilot?
    - **A:** Be very careful what you have open. With private data you would be leaking it to the model. *(00:44:54)*

- **Q:** What lets hospitals and companies use AI tools with private information?
    - **A:** A legal agreement with the AI company that the conversations and data won't be stored on its servers or used as training data. *(00:45:46)*

- **Q:** What tech-world saying did the instructor quote about free AI tools?
    - **A:** "If you're not paying for it, you're the actual product." What you type can be used as training data. *(00:45:46)*

- **Q:** What kind of data does this class use, given that it works on the free tier?
    - **A:** Public data sets only, so nothing private gets leaked. *(00:45:46)*

- **Q:** Which personal details did the instructor say to be really mindful of before using a data set with Copilot?
    - **A:** Your student ID number or your address. Take these out of the data set or the project first. *(00:45:46)*

- **Q:** What did the instructor say UBC's own Microsoft Copilot is?
    - **A:** More like a chatbot. In his understanding, it isn't integrated into the coding environment as a coding agent. *(00:46:42)*

## 10. Using chat to explain errors

*00:48:58–00:51:18*

- **Q:** What might happen the first time you open the Copilot chat window?
    - **A:** It may prompt you that Copilot isn't set up, with a link to click to enable it. If that happens, raise your hand. *(00:48:28)*

- **Q:** Which prompt did the instructor use when pasting an error into the chat?
    - **A:** "Explain this R error message". He said this is something you should do regularly. *(00:49:55)*

- **Q:** What did the instructor add to the prompt to make the very long answer shorter?
    - **A:** "In one sentence". *(00:50:26)*

- **Q:** What one-sentence explanation did Copilot give for the error from `"Apple" + 5`?
    - **A:** R's plus operator requires numeric operands, but Apple is text, so R cannot add it to five. *(00:50:26)*

## 11. Checklist before the break

*00:51:18–01:01:24*

- **Q:** What should you see in the Ports tab to know that the browser preview is ready?
    - **A:** Port 8000, with Python three somewhere on its line, and its visibility set to public. *(00:51:18)*

- **Q:** What happens if you type `3 + 3` in a terminal without first running `R`?
    - **A:** The terminal doesn't know the command, because you are not in the R coding environment. *(00:52:15)*

- **Q:** What do you type in the command palette to find the Copilot chat options?
    - **A:** A greater-than sign followed by "chat". Options include focus on chat view or new chat. *(00:53:13)*

## 12. Copying the assignment into the submissions folder

*01:01:24–01:06:46*

- **Q:** How do you tell the teaching team which assignment file to grade?
    - **A:** Copy the assignment file from the assignments folder into the submissions folder. *(01:02:53)*

- **Q:** What is the easiest way to copy the assignment file?
    - **A:** Right-click it to copy, then paste it into the submissions folder. *(01:02:53)*

- **Q:** What is `cp`?
    - **A:** The computer's copy command. It is not an R command. *(01:03:51)*

- **Q:** What is the starter file called, and which folder is it in?
    - **A:** The starter analysis `.qmd`, in the assignment 2 folder inside the assignments folder. *(01:03:51)*

- **Q:** What is the copied file named in the submissions folder?
    - **A:** The analysis note `.qmd`. *(01:04:47)*

- **Q:** Which path example from the first day did the instructor recall when explaining the path in the `cp` command?
    - **A:** `data/patients`. *(01:04:47)*

- **Q:** Where do you paste and run the `cp` command?
    - **A:** In a regular bash terminal opened with the little plus. *(01:05:44)*

- **Q:** What happens under the hood when you right-click, copy and paste a file with the mouse?
    - **A:** It generates and runs essentially the same copy command for you. *(01:05:44)*

## 13. Running chunks, loading the tidyverse, and reading the NHANES CSV

*01:06:46–01:13:42*

- **Q:** What happens when you run an R cell in the Quarto document?
    - **A:** The editor finds the terminal that is running R and copies the R command into it. *(01:06:46)*

- **Q:** How does the co-instructor record AI edits in the course material?
    - **A:** As comments in the code, with dates. The instructor records his own in commits instead. *(01:07:38)*

- **Q:** What is the tidyverse?
    - **A:** A meta-package: a toolbox of tools loaded together with `library(tidyverse)`. *(01:07:38)*

- **Q:** What does the output of `library(tidyverse)` list, despite the X marks in it?
    - **A:** All the little tools in the toolbox that you can now use to manipulate your data. *(01:07:38)*

- **Q:** Which function reads a comma-separated file into R?
    - **A:** `read_csv()`. *(01:08:34)*

- **Q:** What is the NHANES file the class loaded called, and which top-level folder is it in?
    - **A:** `nhanes_equity.csv`, under the `examples` folder. *(01:08:34)*

- **Q:** In the raw NHANES CSV, what separates the columns, and what is on the first line?
    - **A:** A literal comma separates the columns, and the first line holds the column names. *(01:09:32)*

- **Q:** What does `show_col_types = FALSE` do in `read_csv()`?
    - **A:** It makes the code "talk less" by not printing the extra text that describes each column's type. *(01:09:32)*

- **Q:** What variable was the NHANES data saved to?
    - **A:** `nhanes`. *(01:10:29)*

- **Q:** How does the printed `nhanes` data frame differ from Google Sheets or Excel?
    - **A:** You can't click on a cell and edit it. It shows row numbers on the left, columns on top, and the type of each column. *(01:10:29)*

- **Q:** How did missing values appear in the NHANES CSV file?
    - **A:** As a capital N and capital A. *(01:11:53)*

- **Q:** Besides `NA`, what does R understand as a missing value in a CSV by default?
    - **A:** Nothing between two commas. *(01:11:53)*

- **Q:** If you typed NA into a spreadsheet by hand, how might it show up in R?
    - **A:** As the string `"NA"`, not as a missing value. *(01:12:51)*

- **Q:** What did the instructor say is the first thing to do when you load a data set?
    - **A:** Check whether values that look missing are actually being read as missing. Anything not shown as a red `NA` is not being read as missing. *(01:12:51)*

- **Q:** How many rows does printing a data frame show, and what is that view for?
    - **A:** The first ten rows, as a quick spot check that everything is okay. *(01:13:42)*

## 14. Asking Copilot about selected code, and usage limits

*01:13:42–01:18:06*

- **Q:** What appeared in the Copilot chat when the instructor highlighted the `read_csv()` line?
    - **A:** The file name, a colon and a line number. Line 17 of the file was pinned as context. *(01:14:39)*

- **Q:** What did the instructor type to ask about the highlighted code?
    - **A:** "Tell me what is happening with the code I have selected". *(01:14:39)*

- **Q:** How did the chat answer describe a data frame?
    - **A:** As the actual data object: R's representation of a spreadsheet. *(01:15:13)*

- **Q:** What happened when the instructor changed `show_col_types` to `TRUE` and ran the code?
    - **A:** Extra text describing the columns was printed. *(01:16:10)*

- **Q:** About how many Copilot chat messages per month did the instructor recall the free tier allowing?
    - **A:** Fifteen hundred, counted per message sent regardless of size, though he said he could be wrong. *(01:17:08)*

- **Q:** What did the instructor suggest to use less of your free-tier allowance?
    - **A:** Put a whole list of questions into one message. *(01:17:08)*

## 15. Exploring a data frame: `dim()`, brackets, `names()`, `glimpse()`

*01:18:06–01:26:33*

- **Q:** What happens when you hover your cursor over a function in Codespaces?
    - **A:** It shows that function's documentation. *(01:18:06)*

- **Q:** How does the documentation describe `dim()`, and where does the term come from?
    - **A:** "Dimensions of an object". The term comes from maths, as in a matrix's dimensions. *(01:19:05)*

- **Q:** What did `dim(nhanes)` return?
    - **A:** About one hundred five thousand, and 18. *(01:20:04)*

- **Q:** In the output of `dim()`, which number is rows and which is columns?
    - **A:** The first number is the number of rows, and the second is the number of columns. *(01:20:04)*

- **Q:** What are square brackets used for, as in the `dim()` documentation examples?
    - **A:** To pull things out of a container by position. `[1]` gives the first item (rows) and `[2]` the second (columns). *(01:21:02)*

- **Q:** What did the instructor warn against doing with positions, using a spreadsheet cell like B7 as the example?
    - **A:** Hardcoding cell positions in your code. Rows or columns can be added, sorted or shifted, so the value at a position can change. *(01:21:57)*

- **Q:** Which function returns all the column names of a data frame?
    - **A:** `names()`. *(01:23:47)*

- **Q:** What did the instructor say you still need to know, even though LLMs mean you don't have to remember commands?
    - **A:** That the feature exists. *(01:23:47)*

- **Q:** What does `glimpse()` show?
    - **A:** The number of rows and columns, every column name, each column's data type, and its first few values. *(01:24:45)*

- **Q:** How does simply printing a data frame limit what you see?
    - **A:** It truncates to what fits in the panel: only so many columns and the first ten rows, the "top left-hand corner" of the data. *(01:25:42)*

- **Q:** What type is the race variable in `nhanes`, as shown by `glimpse()`?
    - **A:** Character. *(01:25:42)*

## 16. Counting missing values: nested functions, `is.na()`, `colSums()`

*01:26:33–01:39:20*

- **Q:** When functions are nested inside one another, which one runs first?
    - **A:** The innermost one. Its value is passed to the function outside it. *(01:26:33)*

- **Q:** What maths notation did the instructor compare nested functions to?
    - **A:** f of g of x. g runs first, and its result goes into f. *(01:27:09)*

- **Q:** What does a function name beginning with `is` usually signal?
    - **A:** That it returns a true/false value. *(01:27:09)*

- **Q:** What does `is.na()` do when given the whole `nhanes` data set?
    - **A:** It asks every value whether it is missing. It returns `TRUE` if it is and `FALSE` if not, which is far too much output. *(01:28:07)*

- **Q:** What numeric values do `TRUE` and `FALSE` have?
    - **A:** `TRUE` is 1 and `FALSE` is 0. *(01:34:17)*

- **Q:** Which function adds up each column, giving the number of missing values per column when combined with `is.na()`?
    - **A:** `colSums()`. *(01:34:17)*

- **Q:** What did the instructor say about a column where the vast majority of values are missing?
    - **A:** It is probably not very useful for analysis. *(01:36:11)*

- **Q:** Which two survey questions did the instructor give as examples of questions that should be skipped for some respondents?
    - **A:** "Are you currently pregnant?" for respondents who are not biologically female, and how many drinks you have for respondents who say they don't drink. *(01:37:31)*

- **Q:** What does skipping questions that don't apply help with for the person taking the survey?
    - **A:** It limits the number of questions and helps with survey fatigue. *(01:37:31)*

- **Q:** What example did the instructor give of an alcohol question coming back mostly missing?
    - **A:** The people surveyed don't drink alcohol for religious reasons. *(01:38:26)*

## 17. The pipe: reading code left to right

*01:39:20–01:42:17*

- **Q:** How is the pipe, written as a vertical bar followed by a greater-than sign (`|>`), usually pronounced?
    - **A:** "Then". *(01:40:19)*

- **Q:** Do `colSums(is.na(nhanes))` and `nhanes |> is.na() |> colSums()` give different results?
    - **A:** No. The two lines do exactly the same thing. *(01:40:19)*

- **Q:** In which direction does piped code read?
    - **A:** Left to right, the way English is read. *(01:40:19)*

- **Q:** What did the instructor suggest telling the LLM about code style, given that you remain responsible for the result?
    - **A:** Ask it to write the code in a way that is easy for you to read, so you can actually check what it is doing. *(01:41:16)*

## 18. `filter()`: keeping rows

*01:42:17–01:50:26*

- **Q:** Which package, loaded by the tidyverse, provides `filter()` and the other verbs?
    - **A:** dplyr. *(01:42:17)*

- **Q:** What does the name dplyr stand for?
    - **A:** Data frame pliers: tools for manipulating data frames. *(01:42:17)*

- **Q:** Which rows does `filter()` keep?
    - **A:** Those for which the check you give it returns true. *(01:43:14)*

- **Q:** What other pipe symbol did the instructor say does the same job as `|>` in this class?
    - **A:** `%>%`, the older way of writing the pipe. *(01:44:14)*

- **Q:** What was the filter condition in the class example on `nhanes`?
    - **A:** `Age >= 65`: age greater than or equal to sixty-five. *(01:45:12)*

- **Q:** What kind of past project did the instructor give as an example of filtering by age?
    - **A:** A retirement insurance problem, which started by subsetting to older people. *(01:45:12)*

- **Q:** What can you add to a prompt when an LLM writes R code in a style you don't want?
    - **A:** Hint at the tools, such as "use dplyr" or "use tidyverse", or say "Please rewrite this in tidyverse syntax". *(01:47:35)*

- **Q:** How is the age column spelled in `nhanes`, and what happens if you use lowercase `age` in `filter()`?
    - **A:** `Age`, with a capital A. Lowercase `age` gives an error because R has no idea what `age` is. *(01:48:32)*

- **Q:** What did the instructor call the number one problem when coding for the first time?
    - **A:** Typos, such as a subtle lowercase a vs capital A, which are very easy to miss. *(01:48:32)*

- **Q:** What should you paste into the LLM when your code fails?
    - **A:** The code you ran and the error message. *(01:49:28)*

- **Q:** What did the LLM remember when it fixed the `age` error?
    - **A:** The earlier part of the conversation, so it rewrote the answer in tidyverse style as asked before. *(01:49:28)*

## 19. `select()`: keeping columns

*01:50:26–01:54:40*

- **Q:** What is the mnemonic for `filter()` and `select()`?
    - **A:** We filter rows and we select columns. *(01:50:26)*

- **Q:** What did the instructor say hospitals use instead of emailing CSV files of patient data around?
    - **A:** A database: one central place that stores the data and handles many people reading and writing at the same time. *(01:50:54)*

- **Q:** What can the same dplyr code talk to, according to the instructor?
    - **A:** A CSV file, an Excel file, and also a database. *(01:51:50)*

- **Q:** Why does `select` refer to columns rather than rows?
    - **A:** Because of database syntax. *(01:51:50)*

- **Q:** After a line that only uses `select()`, what happens to the number of rows?
    - **A:** It stays the same. Only the named columns remain. *(01:52:45)*

- **Q:** Which columns did the class select from `nhanes`?
    - **A:** Age, gender and BMI. *(01:52:45)*

- **Q:** In what order do the columns come back from `select()`?
    - **A:** In the order you list them. *(01:53:42)*

## 20. `mutate()` and `case_when()`: creating and changing columns

*01:54:40–02:01:21*

- **Q:** What spreadsheet action did the instructor compare `mutate()` to?
    - **A:** Using the equals sign in Excel to make a new column, such as three times column B, and filling it down. *(01:54:40)*

- **Q:** How many rows does `mutate()` return compared with its input?
    - **A:** The same number, no matter what. *(01:55:38)*

- **Q:** What does `mutate(Age = Age * 10)` do?
    - **A:** It multiplies every value of age by ten and saves the result over the existing age column. *(01:55:38)*

- **Q:** How did the class keep the original age column while adding a multiplied one?
    - **A:** By naming a new column, `age_10`. *(01:56:34)*

- **Q:** Which function was used inside `mutate()` to recode BMI into categories?
    - **A:** `case_when()`. *(01:59:28)*

- **Q:** What are the four BMI categories and their cut-offs, as the instructor stated them explicitly?
    - **A:** Underweight below 18.5; normal at 18.5 or more and below 25; overweight at 25 or more and below 30; obese at 30 or more. *(02:00:24)*

- **Q:** In `case_when()`, which condition applies when a value matches more than one?
    - **A:** The first match. *(02:00:24)*

- **Q:** What can you ask the LLM to do if the cascading conditions in `case_when()` worry you?
    - **A:** Make the filtering more explicit, with full ranges for each category. The instructor sometimes writes his own code that way. *(02:00:24)*

## 21. `summarize()` and `group_by()`

*02:01:21–02:08:35*

- **Q:** What do tidyverse functions return when given a data frame, even if the answer is a single number?
    - **A:** A data frame, such as one row and one column. *(02:02:44)*

- **Q:** What does the exclamation point `!` do, and how is it pronounced?
    - **A:** It flips true to false and false to true. It is pronounced "not". *(02:04:34)*

- **Q:** Which two variables did the class filter to be not missing before summarizing?
    - **A:** BMI and the income group. *(02:04:34)*

- **Q:** In the `summarize()` example, what gives the count?
    - **A:** `n()`. *(02:05:34)*

- **Q:** Which function makes `summarize()` calculate its results separately for each group?
    - **A:** `group_by()`. *(02:06:30)*

- **Q:** Which spreadsheet program did the instructor say has a function called group?
    - **A:** Excel. *(02:06:30)*

- **Q:** How many distinct values does the NHANES income group variable have?
    - **A:** Three. *(02:07:25)*

## 22. Writing custom functions by prompting the LLM

*02:08:35–02:16:11*

- **Q:** What is the skeleton for creating a function in R?
    - **A:** A new function name, assigned with `<-`, then `function`, the inputs in parentheses, and the code to run between curly braces. *(02:09:32)*

- **Q:** What did the textbook prompt ask the LLM's function to take as inputs?
    - **A:** A data frame and a column name, with the column name given as a string. *(02:11:00)*

- **Q:** Which four results did the prompt ask the function to return?
    - **A:** The count, the number missing, the mean and the standard deviation. *(02:11:00)*

- **Q:** Which column of `nhanes` did the prompt ask to see the function called on?
    - **A:** BMI. *(02:11:00)*

- **Q:** What does the double square bracket notation do in the generated function?
    - **A:** It pulls out the values of a particular column. *(02:11:57)*

- **Q:** What is a data frame called in tidyverse mode?
    - **A:** A tibble. The instructor thinks the name comes from "tidyverse table". *(02:12:52)*

- **Q:** Which argument did the generated function include in `mean()`, and what did the instructor admit about it?
    - **A:** `na.rm = TRUE`. He said he would probably forget it when writing by hand, and then wonder why he got missing values. *(02:13:50)*

- **Q:** What is the R function for standard deviation?
    - **A:** `sd`. *(02:14:41)*

- **Q:** After calling the custom function on BMI, which other column did the class call it on?
    - **A:** Age. *(02:14:41)*

## 23. This week's homework

*02:16:11–02:18:05*

- **Q:** Which file do you work in for this week's homework?
    - **A:** Your analysis note, the copy you made of the assignment. *(02:16:11)*

- **Q:** What kind of research question are you asked to write about the NHANES data?
    - **A:** Your own filtering question: an interesting cut of the data. *(02:17:08)*

- **Q:** What are you asked to do with a custom function in the homework?
    - **A:** Create a function, or prompt for one, and reuse it a couple of times, for example the summary calculation on different variables. *(02:17:08)*

- **Q:** What output do you create and save?
    - **A:** A summary table of your exploratory cut, following the instructions in the assignment. *(02:18:05)*

---

- prompt: prompt-recall-1-remember.md @ a4a33f4
- prompt-hash: 01819167624a
- model: claude-opus-5-5 (requested: opus)
- backend: claude
- inputs: transcript-plaud.md, history.txt
- notes-input: notes-class-main--claude-opus-5-5.md @ 3c0a34dad5f4
- generated: 2026-12-02
