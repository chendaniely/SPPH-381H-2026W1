# Course introduction, reading R code and loading the NHANES data: review questions, tier 1 — Remember

Date: 2026-09-15

Instructor: Daniel Chen

*Tier 1 of 5: Remember. Answer each question before you read its answer; tiers 2 to 5 build on these.*

## 1. Welcome and the course philosophy

*00:00:00–00:04:41*

- **Q:** State the main thesis of SPPH 381H.
    - **A:** Just because code runs doesn't mean the code is correct. *(00:04:41)*

- **Q:** What graduate degree does the instructor hold?
    - **A:** A master's in public health, in epidemiology. *(00:00:00)*

- **Q:** Who wrote the course textbook, and what is the instructor's role with it?
    - **A:** An instructor in the School of Public Health and a group of students wrote it. Daniel teaches the course and edits the textbook as the course runs. *(00:00:00)*

- **Q:** What must students be able to do with code in this course, even if they don't type much of it?
    - **A:** Read it, or at least recognise what is happening. *(00:00:57)*

- **Q:** Which AI coding tool did the instructor say he pays for himself?
    - **A:** Claude Code. *(00:01:55)*

- **Q:** Now that AI models write code well, what did the instructor say the hard part of coding has become?
    - **A:** Dealing with all the output that comes out of the AI or LLM models. *(00:02:53)*

- **Q:** Besides what you want, what else must you tell an AI model to get the best results?
    - **A:** What you do *not* want it to do, as in "do it this way and don't do that." *(00:03:46)*

## 2. Course structure and the course website

*00:04:41–00:07:05*

- **Q:** Does this course have an exam?
    - **A:** No. The course is run off one large set of projects. *(00:04:41)*

- **Q:** How large are the groups for the milestone project?
    - **A:** Three or four students. You can form your own group, and students left over are put into groups. *(00:04:41)*

- **Q:** Where are almost all of the course materials, if not on Canvas?
    - **A:** On the course textbook web page, which is hosted on GitHub and doesn't require a login. *(00:05:38)*

- **Q:** Which publishing tool did the instructor say the class would eventually talk about?
    - **A:** Quarto. *(00:06:35)*

## 3. Week-zero setup, deadlines and the workspace

*00:07:05–00:13:00*

- **Q:** What account did the instructor say is the most important thing to have set up?
    - **A:** A GitHub.com account. *(00:09:00)*

- **Q:** What does the GitHub Student Pack give you?
    - **A:** Free credits for tools you would normally pay for, which the course relies on. *(00:08:04)*

- **Q:** What new textbook page did the instructor make, and what does it contain?
    - **A:** An assignment schedule page. It consolidates every assignment, individual or milestone, into one table. *(00:09:58)*

- **Q:** What day does the class meet, and when are assignments due?
    - **A:** Class meets on Tuesday. Assignments are due Monday at four. *(00:09:58)*

- **Q:** How many individual assignments count toward your grade?
    - **A:** Your best four out of six. A missed one is simply dropped. *(00:09:58)*

- **Q:** Which chapter did the instructor call the rate-limiting step before group work can begin?
    - **A:** The Git chapter on collaboration work. *(00:09:58)*

- **Q:** List the steps for opening the health data science workspace.
    - **A:** Fork the repository, click Code Spaces, then create a code space on main. *(00:11:52)*

- **Q:** Where should you post if the GitHub education pack isn't working for you?
    - **A:** On the message board on Canvas, or message the instructor. *(00:12:48)*

## 4. Protecting data when you work with AI

*00:13:00–00:15:43*

- **Q:** What must you never paste into an AI model when you ask for help with health data?
    - **A:** An actual row of data. In real health work, a row can represent a real person. *(00:14:38)*

- **Q:** Why would pasting a row of the course's current datasets be unlikely to cause harm?
    - **A:** They are public datasets, not personal patient information. *(00:13:42)*

- **Q:** Instead of real rows, what did the instructor say to give the model?
    - **A:** Your variable names and some examples of what each variable contains. *(00:13:42)*

- **Q:** What can you ask an AI tool to make so that you can safely paste in rows of data?
    - **A:** A fake example dataset with your column names. It doesn't have to match your real data's distribution. *(00:14:38)*

## 5. What the course expects, and why R

*00:16:00–00:18:42*

- **Q:** For the first couple of weeks, what is the main goal for students?
    - **A:** To become comfortable looking at code. *(00:16:00)*

- **Q:** What were students to do in the second half of the first class?
    - **A:** Go through data portals of health datasets and pick one dataset to work with for the rest of the course. *(00:16:53)*

- **Q:** Which programming language does the course use?
    - **A:** R. *(00:17:51)*

- **Q:** Which other language does the textbook have a section on?
    - **A:** Python, for data science. *(00:17:51)*

- **Q:** Which language did the instructor say he reads often but couldn't write from scratch?
    - **A:** JavaScript. *(00:17:51)*

## 6. Lecture recordings and AI-generated summaries

*00:18:42–00:24:17*

- **Q:** How are the lectures recorded, and what happens to the recording?
    - **A:** They are voice-recorded. The recording is transcribed, then a model summarises the transcript. *(00:19:35)*

- **Q:** If you don't want to be recorded when you talk to the instructor, when should you approach him?
    - **A:** At the very end of class, after he turns everything off. *(00:19:35)*

- **Q:** Where did the instructor say he plans to post the transcripts?
    - **A:** On GitHub. *(00:20:28)*

- **Q:** What can the class do together once it has learned Git and collaboration?
    - **A:** Collectively write the prompt that generates the lecture summaries. The instructor will then rerun all the summaries. *(00:21:23)*

- **Q:** On which day will the lecture materials probably appear, and why?
    - **A:** Wednesday. The instructor teaches from eight until about five thirty, so things may be on a one-day delay. *(00:23:19)*

## 7. R, the tidyverse, and loading packages with `library()`

*00:24:17–00:32:30*

- **Q:** Who developed R, and for what?
    - **A:** Statisticians, so they could do data work. *(00:24:17)*

- **Q:** In public health, epidemiology and medicine, R is one of which two languages that everyone uses?
    - **A:** R or SAS. *(00:24:17)*

- **Q:** Why are many people switching from SAS to R?
    - **A:** R is a free, open-source programming language. *(00:25:16)*

- **Q:** What is the company formerly called RStudio now called?
    - **A:** Posit. *(00:26:08)*

- **Q:** Where and when was the Posit conference being live-streamed?
    - **A:** On the fourth floor of the building, the day after class, from about 7 a.m. to 2 or 3 p.m. *(00:27:06)*

- **Q:** Who started the tidyverse, and around what year?
    - **A:** Hadley Wickham, around 2012. *(00:28:03)*

- **Q:** What is the tidyverse?
    - **A:** A collection of tools that makes data-processing code easier and more consistent to write. *(00:28:03)*

- **Q:** What is the R command that loads up a package?
    - **A:** `library()`, as in `library(tidyverse)`. *(00:28:58)*

- **Q:** Name the equivalent of R's `library()` in Python and in C++.
    - **A:** `import` in Python (probably also in JavaScript), and `include` in C++. *(00:28:58)*

- **Q:** What kind of thing is `library`, and where do its inputs go?
    - **A:** It is a function. Its inputs go inside parentheses. *(00:28:58)*

## 8. Files, folders and the working directory

*00:32:30–00:37:15*

- **Q:** Define the working directory.
    - **A:** The starting point of your code: the folder R thinks you started from. *(00:35:19)*

- **Q:** On Windows, what sequence of folders leads to your Downloads folder?
    - **A:** C drive, Users, your username, then Downloads. *(00:33:36)*

- **Q:** On a Mac, where is the Downloads folder?
    - **A:** Under `/Users/<your username>/Downloads`. *(00:34:24)*

- **Q:** What error do you get when you can see a file but your code has the wrong starting point?
    - **A:** "File or folder not found." *(00:36:16)*

- **Q:** Which two campus starting points did the instructor use in his Google Maps analogy?
    - **A:** ESB and the Nest. *(00:36:16)*

- **Q:** What folder was the instructor's starting point in the live demo?
    - **A:** The textbook folder. *(00:37:15)*

## 9. Data file formats: CSV, TSV and fixed-width

*00:37:15–00:42:28*

- **Q:** What does CSV stand for?
    - **A:** Comma-separated: a plain-text file in which commas separate the columns. *(00:37:15)*

- **Q:** What is the main advantage of CSV files?
    - **A:** Portability. Any computer can open a CSV without special software. *(00:38:08)*

- **Q:** What is a downside of CSV files?
    - **A:** They can be very big and slow to load when they have millions of rows. *(00:38:08)*

- **Q:** What does TSV stand for, and where is the tab key?
    - **A:** Tab-separated values. The tab key is to the left of the Q on your keyboard. *(00:39:07)*

- **Q:** Define a fixed-width data file.
    - **A:** A file in which columns are defined by character position. For example, positions one to five are the ID and six to twenty are the name. *(00:40:06)*

- **Q:** What do two dots (`..`) mean in a file path?
    - **A:** Go one folder back from your starting point. *(00:41:03)*

## 10. Reading a CSV with `read_csv()`

*00:42:28–00:45:48*

- **Q:** Name the base R function and the tidyverse function for reading a CSV file.
    - **A:** Base R has `read.csv()`. The tidyverse provides `read_csv()`, with an underscore, so it doesn't overwrite the existing function. *(00:42:28)*

- **Q:** Define a path.
    - **A:** The address of a particular file. *(00:43:25)*

- **Q:** In the class code, what was stored in the variable `nhanes_path`?
    - **A:** The location of the CSV file, which `read_csv()` then looks up. *(00:43:25)*

- **Q:** How do you give a function extra parameters?
    - **A:** As a comma-separated list inside the parentheses. *(00:44:21)*

- **Q:** Which `read_csv()` argument did the class set to `FALSE`, and what does `FALSE` do?
    - **A:** `show_col_types = FALSE`. It turns off the column-type display that is shown by default. *(00:45:18)*

## 11. Looking at a CSV by hand, and why to stop using Excel for analysis

*00:45:48–00:51:30*

- **Q:** What did the first row of the NHANES CSV show when it was opened as plain text?
    - **A:** The column names separated by commas, such as Cycle, BMI and Weight. *(00:47:18)*

- **Q:** What values did the second row of the NHANES CSV start with?
    - **A:** `1999-2000` for cycle, then `14.9` for BMI. *(00:47:18)*

- **Q:** What must code specify to load data from an Excel file with several sheets?
    - **A:** Both the Excel file and the sheet name. *(00:49:12)*

- **Q:** What happens to colour formatting, such as green and red cells, when a spreadsheet is loaded into code?
    - **A:** It doesn't get encoded, so that information is lost. *(00:50:08)*

- **Q:** What happens to a one-off calculation typed off to the side of your data in a spreadsheet when you load it in code?
    - **A:** It counts as part of that row. It contaminates the dataset with a random number and a bunch of missing values. *(00:50:08)*

- **Q:** For what does Excel remain useful, according to the instructor?
    - **A:** Entering and viewing data, though not as an analytics tool. *(00:51:03)*

## 12. Running `library(tidyverse)` live: typos, red text and conflicts

*00:58:47–01:08:37*

- **Q:** What error did `library(tidytidy)` print?
    - **A:** `Error in library(): there is no package called 'tidytidy'`. *(01:00:11)*

- **Q:** When R says something doesn't exist, what should you check first?
    - **A:** That you typed it correctly. For people new to coding, typos are probably the most common mistake. *(01:00:11)*

- **Q:** Does red text in R always mean you did something wrong?
    - **A:** No. Most of the time it does, but R also prints some normal messages in red. *(01:00:11)*

- **Q:** Define a meta package.
    - **A:** A package that contains many sub-packages and loads them all, as the tidyverse does. *(01:01:05)*

- **Q:** Which two masking conflicts did the `tidyverse_conflicts()` message list?
    - **A:** `dplyr::filter()` masks `stats::filter()`, and `dplyr::lag()` masks `stats::lag()`. *(01:05:46)*

- **Q:** When two loaded packages have a function with the same name, which one does R use?
    - **A:** The one loaded last takes precedence. *(01:05:46)*

- **Q:** What can you add to a prompt when an AI answers in unfamiliar base R code?
    - **A:** "Please write your code in tidyverse syntax." *(01:01:59)*

- **Q:** Instead of `library(tidyverse)`, which two `library()` calls might an AI give you for reading and subsetting data?
    - **A:** `library(readr)` and `library(dplyr)`. *(01:03:50)*

- **Q:** How does an AI coding agent learn what is in your dataset?
    - **A:** Only by running code that prints something to the screen, such as the first five rows. *(01:06:45)*

## 13. Assignment and printing the data

*01:08:37–01:12:46*

- **Q:** Which characters make up R's assignment arrow?
    - **A:** A less-than sign followed by a dash, with no space between: `<-`. *(01:10:29)*

- **Q:** What does `<-` do?
    - **A:** It takes everything on the right side and saves it to the name on the left. *(01:10:29)*

- **Q:** What else can you type for assignment in R instead of `<-`?
    - **A:** An equals sign, `=`. *(01:11:24)*

- **Q:** What happens when you type a variable's name, such as `nhanes_path`, in the R console?
    - **A:** R prints its value: `"examples/nhanes-equity/data/nhanes_equity_v6.csv"`. *(01:08:37)*

- **Q:** How many rows and columns did printing `nhanes_spine` show?
    - **A:** A tibble of 105,626 rows by 18 columns. *(01:11:48)*

## 14. `glimpse()` and data types

*01:12:46–01:18:32*

- **Q:** What does `glimpse()` print about a dataset?
    - **A:** The number of rows and columns, then for each column its name, its data type and some of its values. *(01:12:46)*

- **Q:** What does the type `<chr>` stand for, and which NHANES column had it?
    - **A:** Character. `Cycle` had it, with values like `"1999-2000"`. *(01:12:46)*

- **Q:** What does `<dbl>` stand for, and what kind of value does it hold?
    - **A:** Double: a floating-point number with a decimal component, such as `BMI`. *(01:13:44)*

- **Q:** What other numeric data type exists, and what is its advantage?
    - **A:** Integer. It doesn't store a decimal part, so it takes up slightly less memory. *(01:14:42)*

- **Q:** What does `NA` stand for in R?
    - **A:** Missing. *(01:15:54)*

- **Q:** Within a single column, what do R and the computer assume about data types?
    - **A:** That every value has the same data type. *(01:16:37)*

- **Q:** If someone types the word "missing" into a numeric column, what type does that column become?
    - **A:** Character. Not everything is a number, so the whole column becomes characters. *(01:16:37)*

## 15. File and folder names for coding

*01:18:32–01:20:53*

- **Q:** Are a folder named `examples` and a folder named `Examples` the same folder?
    - **A:** No. Capitalisation matters, so they are separate folder names (Macs are the odd exception). *(01:18:32)*

- **Q:** What case do people who code a lot tend to use for file and folder names?
    - **A:** All lowercase. *(01:19:28)*

- **Q:** What do coders use instead of spaces in file names?
    - **A:** Underscores or dashes. *(01:20:23)*

## 16. `dim()`, function names, and `NA`

*01:20:53–01:23:50*

- **Q:** What two numbers does `dim()` return for a dataset?
    - **A:** The number of rows, then the number of columns. *(01:21:23)*

- **Q:** What is "dim" short for?
    - **A:** Dimension, as in the dimensions of a matrix. *(01:21:23)*

- **Q:** How many columns does the NHANES dataset have?
    - **A:** 18. *(01:21:23)*

- **Q:** How does R read an empty cell in a CSV by default?
    - **A:** As `NA`, a missing value. *(01:22:19)*

- **Q:** What does `NA` mean, compared with an empty pair of quotes `""`?
    - **A:** `NA` says "I am missing". `""` is a character value with nothing in it. *(01:23:17)*

## 17. Missing-value codes and the NHANES dataset

*01:23:50–01:28:06*

- **Q:** List three possible meanings of a blank answer in interview-based survey data.
    - **A:** The question didn't apply to the person, the interviewer didn't ask it, or the person refused to answer. *(01:24:16)*

- **Q:** Which numeric codes did the instructor give for missingness in health surveys, and what do 99 and 98 mean?
    - **A:** Codes such as 99, 98 and 88. For example, 99 means missing and 98 means the patient refused. *(01:25:13)*

- **Q:** Which document tells you what codes like 99 and 98 represent?
    - **A:** The codebook. *(01:25:13)*

- **Q:** What kind of survey is NHANES, and which agency runs it?
    - **A:** A cross-sectional national survey, run by the US Centers for Disease Control (CDC). *(01:26:09)*

- **Q:** What does NHANES try to capture about the population?
    - **A:** Its nutritional status. *(01:26:09)*

- **Q:** What does each row of the class's NHANES dataset represent?
    - **A:** One person. It is an individual-level (micro-level) dataset. *(01:27:06)*

- **Q:** What is the other kind of health dataset, and at what level might it be grouped?
    - **A:** Aggregate data, for example data aggregated to census regions. *(01:27:06)*

## 18. AI-style path finding: `file.exists()`, vectors and subsetting

*01:34:24–01:46:38*

- **Q:** What does `file.exists()` do?
    - **A:** For each path it is given, it checks whether that file exists, returning yes or no. *(01:35:08)*

- **Q:** Define a vector.
    - **A:** A list in which every item has the same data type. `candidate_paths` is a character vector. *(01:40:54)*

- **Q:** What do `candidate_paths[1]` and `candidate_paths[3]` return?
    - **A:** `[1]` returns the first path. `[3]` returns `NA`, because there is no third item. *(01:41:50)*

- **Q:** What did `file.exists(candidate_paths)` return in class?
    - **A:** `TRUE FALSE`. The first path existed and the `../../` path did not. *(01:42:50)*

- **Q:** What is a true/false vector used to select items called?
    - **A:** A mask, or a filtering criteria. *(01:42:50)*

- **Q:** Why does the code add `[1]` after the filtered paths?
    - **A:** It guarantees a single path, because `read_csv()` only knows how to load one CSV at a time. *(01:43:44)*

- **Q:** Which analogy did the instructor use for taking one item out of a one-item vector?
    - **A:** A bus with only one person on it: you still call person one off the bus, not the whole bus. *(01:38:00)*

- **Q:** When he first learned R, which single step did the instructor do in R while doing everything else in Excel?
    - **A:** One data-pivoting step. *(01:45:40)*

## 19. Conditional checks with `if` and `stop()`

*01:46:38–01:50:50*

- **Q:** What does the `stop()` function do?
    - **A:** It creates an error with your own custom message. *(01:47:33)*

- **Q:** What did `stop("i have stopped")` print?
    - **A:** `Error: ! i have stopped`. *(01:47:33)*

- **Q:** What custom error message does the textbook's code show when the NHANES file can't be found?
    - **A:** `Could not find examples/nhanes-equity/data/nhanes_equity_v6.csv`. *(01:47:33)*

- **Q:** What is an `if (...) { ... }` block called?
    - **A:** A conditional statement. *(01:47:33)*

- **Q:** When does the code inside the curly brackets of an `if` statement run?
    - **A:** Only when the check returns `TRUE`. If it returns `FALSE`, the block is skipped. *(01:48:30)*

- **Q:** What did `is.na(nhanes_path)` return in class?
    - **A:** `FALSE`. *(01:48:57)*

- **Q:** What happened when the class ran `if (FALSE) {stop("hello")}`?
    - **A:** Nothing. The check was false, so `stop()` never ran. *(01:49:28)*

- **Q:** What error did `if (TURE) {stop("hello")}` produce?
    - **A:** `object 'TURE' not found`. *(01:49:28)*

## 20. Provenance, versions, and RDS files

*01:50:50–01:56:55*

- **Q:** What is the term for where a dataset sits on your own computer?
    - **A:** Its local path. *(01:51:23)*

- **Q:** Which R function downloads a file when you give it a URL?
    - **A:** `download.file()`. *(01:51:23)*

- **Q:** What character begins a code comment in R?
    - **A:** A hash, `#`. *(01:52:19)*

- **Q:** What did the instructor say you must always document about your dataset?
    - **A:** Its provenance: the source you got it from. *(01:52:19)*

- **Q:** Besides the source, what should you record because datasets get updated?
    - **A:** The date you downloaded the file, or the dataset's version tag. *(01:53:19)*

- **Q:** What file extension does R use to save its own representation of an object?
    - **A:** RDS. *(01:55:05)*

- **Q:** What is the downside of RDS files?
    - **A:** They are a binary memory representation, so you can't read them in a text editor. You can really only open them in R. *(01:55:05)*

- **Q:** Besides data frames, what kinds of object can an RDS file store?
    - **A:** Any R object, such as a single value or a fitted linear regression model with its coefficients. *(01:56:02)*

## 21. Survey weights, sampling and the limits of your data

*01:56:55–02:05:16*

- **Q:** What column do surveys typically include to make results represent the population?
    - **A:** A weight column. *(01:58:46)*

- **Q:** What data do surveys use to work out how to reweight their results?
    - **A:** Census data. *(01:57:55)*

- **Q:** What did the instructor warn happens if you fit a model to survey data without the survey weights?
    - **A:** Your model won't predict properly, and the claims you make won't be completely accurate. *(01:59:43)*

- **Q:** Whom does NHANES sample, and which two groups does it leave out?
    - **A:** Civilian, non-institutionalised people in the United States. It has no one living on a military base and no incarcerated people. *(02:00:38)*

- **Q:** What proportion of the instructor's DCI 100 students typically say they own an iPhone?
    - **A:** Around the upper sixties, about 68%. *(02:01:32)*

- **Q:** Which old polling method did the instructor say skews the sample toward older people?
    - **A:** Phone polls that dial landlines. *(02:04:17)*

- **Q:** Does a free, public dataset mean a good dataset?
    - **A:** No. Every dataset has problems, and it is your responsibility to find and address its limitations. *(02:04:17)*

## 22. `summary()` and communicating results

*02:05:16–02:10:30*

- **Q:** What does `N.unique` mean in `summary()` output, and what was it for `Cycle`?
    - **A:** The count of unique values. `Cycle` had 11. *(02:06:16)*

- **Q:** What were `N.blank`, `Min.nchar` and `Max.nchar` for the `Cycle` column?
    - **A:** `N.blank` was 0, and both `Min.nchar` and `Max.nchar` were 9 characters. *(02:06:16)*

- **Q:** What were the mean and median BMI in `summary(nhanes_spine)`?
    - **A:** The mean was 25.65 and the median was 24.90. *(02:08:14)*

- **Q:** What was the maximum BMI, and how did the instructor describe it?
    - **A:** 130.21, which he called "really terrifying". It could be real, or someone could have typed something wrong. *(02:07:14)*

- **Q:** What did the instructor warn against doing with raw output like `summary()`?
    - **A:** Reporting your results that way. If the audience can't make sense of your numbers, you've wasted your time. *(02:08:14)*

- **Q:** What do students produce at the end of the course?
    - **A:** A report and a presentation of their data analysis. *(02:09:10)*

## 23. The activity card: choosing and documenting a dataset

*02:10:30–02:17:40*

- **Q:** Where in the course textbook is the list of data sources for the activity card?
    - **A:** At the very bottom. *(02:10:05)*

- **Q:** What example of commercial use of a public dataset did the instructor give?
    - **A:** Using it inside an insurance company, which can require a commercial licensing fee. *(02:11:01)*

- **Q:** Does a dataset with no licence mean it is fair game?
    - **A:** No. Outside a classroom, using an unlicensed dataset is rolling the dice on whether you're allowed to. *(02:11:56)*

- **Q:** What does an "NC" licence prohibit?
    - **A:** Commercial use. *(02:12:49)*

- **Q:** In the activity card format, what did the instructor point out about variable names and values?
    - **A:** There are no spaces in variable names, and things are in quotes. *(02:15:38)*

- **Q:** What is this week's assignment?
    - **A:** Submitting the data card: pick a dataset, read its documentation, and think about what question you could answer. *(02:16:33)*

- **Q:** Which week and date was the class in when the activity card was set?
    - **A:** Week one, September 15. *(02:16:33)*

---

- prompt: prompt-recall-1-remember.md @ a4a33f4
- prompt-hash: 01819167624a
- model: claude-opus-5-5 (requested: opus)
- backend: claude
- inputs: transcript-plaud.md, history.R, R-console.txt
- notes-input: notes-class-main--claude-opus-5-5.md @ 89658ca3959e
- generated: 2026-12-02
