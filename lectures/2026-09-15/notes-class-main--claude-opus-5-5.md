# Week 1: Course Introduction, Reading R Code, and Loading the NHANES Data

Date: 2026-09-15

Instructor: Daniel Chen

## Summary

This was the first session of SPPH 381H. Daniel Chen introduced himself as the instructor and as the editor of the course textbook, *Health Data Science: AI and Knowledge Translation* (HDSx). The textbook was written by Ehsan and a group of students. Daniel set out the course's central idea: AI tools now make code cheap to produce, so the real skill is reading, checking and guiding code. **Just because code runs doesn't mean it is correct.** He covered the course structure (no exam, individual assignments, then group milestone projects) and the week-zero setup (a GitHub account, the GitHub Student Pack, and the course workspace in GitHub Codespaces). He also gave rules for using AI safely with health data and explained that lectures are voice-recorded and summarised by an AI model.

The middle of the session walked through the textbook's first block of R code, almost word by word, and then ran it live in an R console. Students learned what `library(tidyverse)` does and what a function and its arguments are. They also learned how working directories and file paths work, what CSV, TSV and fixed-width files are, and how `read_csv()` loads a dataset into a variable. They saw how `glimpse()`, `dim()` and `summary()` let you inspect it. The live demo included a misspelled package name and the tidyverse "conflicts" message. Daniel also took apart AI-style "defensive" code (`file.exists()`, square-bracket subsetting, `if` and `stop()`) to show why language models write so much checking code.

The final hour moved from code to the data itself. Daniel covered missing-value codes in survey data (such as 99 and 98), recording where your data came from (provenance) and its version, and RDS files. He stressed survey weights and the limits of who NHANES samples. He warned against reporting raw code output as a result. The session ended with the "activity card" exercise, in which each student picks a health dataset and documents its source, licence, geography and variables. Submitting that card is this week's assignment.

## Key takeaways

- Just because code runs doesn't mean it is correct; your job is to read, check and guide code, much of it written by AI.
- Never paste a real row of health data into an AI tool; give it variable names and examples, or have it generate a fake dataset.
- A file path only works relative to the working directory (R's starting point), and capitalisation and spaces in folder names matter.
- Use `glimpse()` to check each column's data type: a column you expect to be numeric showing up as `<chr>` signals something non-numeric hiding in the data.
- Survey datasets like NHANES use codes such as 99 or 98 for different kinds of missingness, and you need the codebook to interpret them.
- Population claims from survey data must use the survey weights, and you must not generalise beyond the population that was actually sampled.
- Raw output such as `summary()` is exploratory work, not a result; findings have to be written up so a non-coder can understand them.

## Knowledge Points

### 1. Welcome and the course philosophy

*00:00:00–00:04:41*

- **Who teaches the course**: Daniel Chen teaches SPPH 381H and edits the textbook as the course runs. It is the first time the course has been offered. He has an MPH in epidemiology and knows the datasets the course uses.
- **No prior coding needed**: the course is designed for people who have never coded. You will not have to type much code, but you must be able to read it, or at least recognise what is happening.
- **Tools cost nothing**: the AI tools come through the GitHub Education pack and GitHub Codespaces. Daniel may sometimes show Claude Code, which he pays for himself, so you can see a full "agentic" AI coding system in action.
- **Why reading matters more than writing**: modern language models (LLMs, the models behind tools like ChatGPT, Claude and Copilot) write code well. The hard part is now judging their output. Using these tools mostly means reading code and plans and writing English prompts.
- **Guiding the model**: you get better results when you tell the model what you want *and* what you don't want ("do it this way, don't do that"). That requires subject knowledge, which is where the "knowledge translation" in the course name comes in.
- **Main thesis**: just because code runs doesn't mean the code is correct.

### 2. Course structure and the course website

*00:04:41–00:07:05*

- **No exam**: grading is built around a set of projects.
- **Individual work first, then groups**: you first work alone to learn the mechanics. Then you form groups of three or four (students who don't pick a group are placed in one) and work on a milestone project for the rest of the course.
- **Presenting matters**: the project is designed to show that a plot or summary table is not useful if you cannot present it.
- **Materials live on the web, not Canvas**: almost everything is on the course textbook website. It is hosted on GitHub, publicly readable and built with the same tools you will learn, including Quarto, a system for turning code and text into websites and presentations.
- **Optional extras**: later, Daniel will point to ways to publish your work on your own GitHub account. He will also point to his master's-course materials on building a personal website, a possible start to a professional portfolio.

### 3. Week-zero setup, deadlines and the workspace

*00:07:05–00:13:00*

- **Week-zero tasks**: complete the week-zero assignment, which includes surveys on Canvas. Most importantly, create a GitHub.com account if you don't already have one.
- **GitHub Student Pack**: instructions are on the website and Canvas. The pack gives students free credits for tools that normally cost money, and the course relies on them. GitHub will be used heavily in about two weeks, and possibly touched on next week.
- **Assignment schedule**: Daniel added a new page, *Assignment Schedule*, near the top of the textbook. It brings every assignment and milestone into one table. Canvas shows the due dates, but every date is also in the textbook. Group work does not start for about a month; the slow step is getting through the Git chapter.
- **Deadlines and grading**: class meets Tuesdays. Assignments are due **Mondays at 4 p.m.** Not every assignment is graded. Only your best four of six individual assignments count, so one missed assignment is simply dropped.
- **The health data science workspace**: all the work happens in a GitHub repository (a project folder stored on GitHub), so nothing needs installing on your computer. You *fork* the repository (make your own copy of it), click **Code**, then **Codespaces**, then create a codespace on `main`. You will upload your datasets there.
- **If the Student Pack fails**: by a show of hands, most students had a GitHub account, but not all had the education pack working. Post on the Canvas message board or message Daniel. An old, expired application may be the cause.

### 4. Protecting data when you work with AI

*00:13:00–00:15:43*

- **Current datasets are public**: if you accidentally paste a row into a model, nothing bad should happen, because these rows are not personal patient information.
- **Real jobs are different**: in a hospital your dataset may hold individual patient identifiers. A single row can represent a real person.
- **What to give the model instead**: describe your data, for example "my variable is called this, and here are some example values".
- **Generate fake data**: ask the AI to "generate a fake example dataset with these columns". It does not need to match your real distributions; it just lets you run code. You can tweak it in Excel. Then you *can* paste rows from the fake data when asking for help.

> [!WARNING]
>
> Don't put an actual row of data into an AI model. In real health work a row can represent a real person.

### 5. What the course expects, and why R

*00:16:00–00:18:42*

- **Comfort first**: for the first weeks, and most of the course, the goal is to be comfortable looking at code. Code will be broken down almost word by word and connected to what happens on your computer. Typing from scratch may come later.
- **Picking a dataset today**: in the second half of class you browse data portals and pick a health dataset to use for the rest of the course. You may change it, but you will have invested effort in learning it. In group work you can still learn from classmates' datasets.
- **Programming language**: the course uses R. The textbook also has a section on Python for data science.
- **Reading other languages**: in real work you will meet several languages. Daniel reads JavaScript he couldn't write from scratch, because enough carries over. That is the level of reading the course aims for.

### 6. Lecture recordings and AI-generated summaries

*00:18:42–00:24:17*

- **Lectures are voice-recorded**: the recording is transcribed and an AI model summarises it into notes like these. Students in his other course use the headings as a self-check of what they understood.
- **Talking to Daniel at breaks**: during breaks the recorder is put away, but your voice may still be picked up. If you don't want to be recorded, wait until the end of class or tell him. He will repeat audience questions so they reach the transcript.
- **Transcripts and summaries on GitHub**: summaries may appear about a day late (expected on Wednesday) because Daniel teaches from 8 a.m. to 5:30 p.m.
- **A class-built prompt**: once Git and collaboration are covered (about a month away), the class can suggest changes to the summary prompt. Daniel will then re-run all the summaries. The goal is a prompt you could reuse for other technical courses.

### 7. R, the tidyverse, and loading packages with `library()`

*00:24:17–00:32:30*

- **R**: a free, open-source programming language built by statisticians for data work. It is widely used in public health, epidemiology, medicine and pharma, and people are moving to it from SAS (paid software). The textbook has optional appendix chapters on installing R yourself.
- **R vs Python installs**: R has essentially one way to install it. Python has many, which makes it harder to teach. Python will still be covered later.
- **Posit conference**: Posit (formerly RStudio) runs a conference, live-streamed on the fourth floor of the building on Wednesday, 2026-09-16, roughly 7 a.m. to 2–3 p.m. Students may drop in to hear industry talks or just to work.
- **The tidyverse**: a collection of R packages started around 2012 by Hadley Wickham. It makes data-analysis code easier and more consistent to write.
- **`library(tidyverse)`**: means "load up that collection of tools". Every language has an equivalent line near the top: `import` in Python and JavaScript, `#include` in C++. Scripts often start with several `library()` calls.
- **Functions and arguments**: `library` is a *function*, a named command. Its inputs (arguments) go inside parentheses.
- **Why load at all**: some packages, like the tidyverse, aren't installed by default. Even built-in tools load on demand so the language starts quickly. Packages also let you share code: if a function is fixed in one place, everyone who loads it gets the fix, instead of copies scattered across five files.

### 8. Files, folders and the working directory

*00:32:30–00:37:15*

- **Folders matter in code**: many people now find files by search and never think about folder structure. Code, however, needs the exact location of a file.
- **Full locations**: on Windows, Downloads is under `C:\Users\<username>\Downloads`. On a Mac it is `/Users/<username>/Downloads`.
- **Working directory**: the folder R considers its starting point. Every relative path is read from there. Different assignments live in different folders, so their working directories differ too.
- **"File not found" when you can see the file**: this usually means the starting point is wrong, not that the file is missing.
- **Google Maps analogy**: directions like "walk 500 m, turn left" take you to different places depending on whether you start at ESB or the Nest. A path is a set of turns from the working directory.
- **The class example**: Daniel's starting point is the textbook folder (`HDSx`). From there the path goes into `examples`, then `nhanes-equity`, then `data`, ending at `nhanes_equity_v6.csv`.

### 9. Data file formats: CSV, TSV and fixed-width

*00:37:15–00:42:28*

- **CSV (comma-separated values)**: a plain-text file in which commas separate the columns. It is very portable: any computer can open it without special software, and GitHub even shows CSVs as tables.
- **Downside of CSVs**: they can be large and slow to load when they have millions of rows.
- **Excel files are less portable**: you need software that reads `.xlsx`.
- **TSV (tab-separated values)**: the tab character (the key left of Q, which looks like a wide space but is a distinct character) separates columns. It is useful when the data itself contains commas.
- **Fixed-width files**: columns are defined by character position, for example positions 1–5 are the ID and 6–20 are the name. They are common in SAS-era and machine-generated health data.
- **Going up a folder**: `..` means "go one folder back" from the starting point. So `../../examples/...` goes up two folders and then down into `examples`.

### 10. Reading a CSV with `read_csv()`

*00:42:28–00:45:48*

- **`read_csv()` vs `read.csv()`**: base R has a built-in `read.csv()`. The tidyverse provides `read_csv()` (with an underscore) so it doesn't overwrite the built-in. Both read a CSV file into a dataset.
- **Path**: the address of a file. `read_csv()` takes a path as its first input.
- **Variables**: instead of typing the long path inline, the code stores it in a variable (`nhanes_path`). That way you can reuse it and keep lines short. R looks up the variable and substitutes its value.
- **Arguments separated by commas**: extra arguments tweak how a function behaves. `show_col_types = FALSE` turns off the column-type message that `read_csv()` prints by default; `FALSE` means "off".

### 11. Looking at a CSV by hand, and why to stop using Excel for analysis

*00:45:48–00:51:30*

- **Opening the file in a text editor**: the first line holds the column names separated by commas (`Cycle`, `BMI`, `Weight`, ...). The next line holds values such as `1999-2000` and `14.9`. Long rows wrap on screen.
- **Opening it in a spreadsheet**: the spreadsheet splits each line at the commas into columns A, B, and so on. You don't need an `.xlsx` file to view data in a spreadsheet.
- **Excel sheets complicate code**: reading an Excel file means naming both the file and the sheet. One CSV per sheet is flatter and easier to find.
- **Formatting is lost**: colour-coding (green for good, red for bad) doesn't survive loading the data into code.
- **Stray calculations contaminate data**: a quick `=` formula off to the side becomes part of a row when the file is loaded. You end up with mystery numbers and missing values.
- **Excel still has a place**: it is fine for entering and viewing data, but analysis migrates into code. The class then took a break, resuming at 00:58:47.

> [!WARNING]
>
> One-off calculations typed beside your data in a spreadsheet get loaded as part of the dataset and contaminate it with stray numbers and missing values.

### 12. Running `library(tidyverse)` live: typos, red text and conflicts

*00:58:47–01:08:37*

- **The console**: Daniel ran the code in an R console on his own machine, which looks similar to what you'll see in VS Code in Codespaces.
- **Typos are the most common error**: `library(tidytidy)` gave `there is no package called 'tidytidy'`. When something "doesn't exist", first check your spelling. Daniel spells things out letter by letter for this reason.
- **Red text isn't always an error**: R prints some normal messages in red, including the tidyverse loading message with its ✖ symbols.
- **Meta-package**: the tidyverse is a package that loads sub-packages (`dplyr`, `readr`, `ggplot2`, `tidyr`, ...). The message lists them.
- **Conflicts (masking)**: base R's `stats` package already has `filter()` and `lag()`. `dplyr` defines functions with the same names. The package loaded last takes precedence, so `filter()` now means `dplyr::filter()`.
- **Prompting for tidyverse style**: models sometimes answer in base R syntax, which looks unfamiliar. Re-prompt with "please write this in tidyverse syntax". You may also see `library(readr)` and `library(dplyr)` instead of `library(tidyverse)`. That is the same family of tools, loaded piece by piece. Which version you get is random variation in the model's output.
- **Models only know what is printed**: a coding agent does not keep a live R session in its head. It learns about your data only by running code that prints something (for example, the first five rows). Informative messages like the conflicts list help it.

> [!WARNING]
>
> Not all red text means something is wrong. R prints some routine messages in red. Read the message before panicking.

### 13. Assignment and printing the data

*01:08:37–01:12:46*

- **Simplifying the path**: Daniel set `nhanes_path` directly to `"examples/nhanes-equity/data/nhanes_equity_v6.csv"` to get a first load working.
- **Substitution**: typing a variable name prints its value. Using `nhanes_path` inside `read_csv()` is exactly like typing the string there.
- **Assignment with `<-`**: means "take the value on the right and save it under the name on the left". Calling `read_csv()` without assigning prints the data; assigning it stores it silently. `=` also works for assignment.
- **The printed dataset**: printing `nhanes_spine` shows a *tibble* (the tidyverse's table) with 105,626 rows and 18 columns, including `Cycle`, `BMI`, `Weight` and `Height`. Some IDEs offer a clickable spreadsheet view; Codespaces doesn't, which is why the next command is useful.

### 14. `glimpse()` and data types

*01:12:46–01:18:32*

- **`glimpse()`**: prints the number of rows and columns, then one line per column showing its name, its type, and its first values.
- **`<chr>` (character)**: text, such as `Cycle` values like `"1999-2000"`. Character values appear in quotes.
- **`<dbl>` (double)**: a number with a decimal component, such as `BMI`. R stores most numbers as doubles by default. An *integer* type also exists and uses slightly less memory, which can matter for very large datasets.
- **A column has one type**: rows mix types, but every value within a column shares a type.
- **Type check as a red flag**: if a column you expect to be numeric shows `<chr>`, somewhere a value isn't a number. A typical cause is someone typing "missing" instead of leaving the cell blank, which turns the whole column into text. Settings exist to treat non-numbers as missing, but sometimes the text means something, so think first.
- A student asked about the `NA` values here (see Questions).

> [!WARNING]
>
> If a column that should be numbers shows up as `<chr>` in `glimpse()`, something in that column is not a number. Find it before you analyse.

### 15. File and folder names for coding

*01:18:32–01:20:53*

- **Typing paths is unforgiving**: once you type paths instead of clicking, capital letters and spaces become a burden.
- **Case matters**: `examples` and `Examples` are different folders, and `data` is not `Data`. Macs are lenient about this, but other systems are not.
- **Avoid spaces**: coders use all-lowercase names with dashes or underscores, as in `nhanes_equity_v6.csv`.
- **Recap of loading**: find the file, write its path from the working directory, and pass that path to a function that reads it.

### 16. `dim()`, function names, and `NA`

*01:20:53–01:23:50*

- **`dim()`**: `dim(nhanes_spine)` returns two numbers, rows then columns. It is short for *dimension*, from the mathematical dimensions of a matrix.
- **Learn why a name was chosen**: knowing "dim = dimension" (not dimming a light) makes code easier to recognise next time. Don't rely only on the LLM for this.
- **`glimpse()`**: as in "take a quick peek" at rows, columns, names, types and examples.
- **`NA` is missing**: R reads empty CSV cells as `NA`. `NA` ("this value is missing") is different from `""` (a text value with nothing in it). The two can mean different things in your data.

### 17. Missing-value codes and the NHANES dataset

*01:23:50–01:28:06*

- **Why surveys use missing codes**: in interview-based surveys a blank is ambiguous. Did the question not apply, did the interviewer not ask, or did the person refuse? Surveys use numeric codes instead.
- **Typical codes**: 99, 98, 88. For example, 99 = missing and 98 = refused. A BMI of 99 makes no sense, which is a cue to check the **codebook** (the document defining each variable and code).
- **Your call as researcher**: you might recode all of these to `NA`, or keep the reasons if *why* data are missing matters to your study. Codes like these can also cause unexpected column types.
- **NHANES**: a cross-sectional national survey run by the US CDC on the population's health and nutrition. It uses complex sampling so a smaller sample supports conclusions about the whole population. It is often used as a baseline or reference dataset.
- **Individual vs aggregate data**: the class dataset is individual-level (one row per person). Other health data are aggregated, for example to census regions. The class then had a five-minute movement break led by a visiting volunteer (about 01:28–01:34).

### 18. AI-style path finding: `file.exists()`, vectors and subsetting

*01:34:24–01:46:38*

- **Defensive code from AI**: the textbook's loading code checks several *candidate paths* with `file.exists()`. LLMs write code like this because they can't see your folders and must test where files are.
- **Vectors**: `candidate_paths` is a *character vector*, a list-like container in which every item has the same type. (R also has true lists, which can mix types.) A data column is also a vector, which is why "column" and "vector" are often used interchangeably.
- **Square-bracket subsetting by position**: `candidate_paths[1]` gives the first item and `[2]` the second. `[3]` gave `NA` rather than an error, which surprised Daniel too.
- **`file.exists()`**: returned `TRUE FALSE`. The first path exists from the textbook folder; the `../../` one does not.
- **Logical masks**: putting a vector of `TRUE`/`FALSE` inside square brackets keeps only the `TRUE` items. This is the same idea behind filtering data, for example "age over 18".
- **Taking `[1]` anyway**: even a one-item result is still a container. Adding `[1]` guarantees a single path, because `read_csv()` reads one file. In the bus analogy, you call person one off the bus rather than taking the whole bus.
- **Computed inputs**: you can put the whole expression inside `read_csv()`. Code can compute which file to load, for example choosing only files from the 2010s, which is hard to do in a spreadsheet.
- **Mixing tools is fine**: Daniel once did one pivot step in R and everything else in Excel. Over time the R part grows.

### 19. Conditional checks with `if` and `stop()`

*01:46:38–01:50:50*

- **`is.na(nhanes_path)`**: asks whether the path search came back empty (`NA`). Here it returned `FALSE`.
- **`stop()`**: deliberately raises an error with your own message. `stop("i have stopped")` prints `Error: ! i have stopped`.
- **`if (...) { ... }`**: a *conditional statement*. The code in the curly braces runs only when the check is `TRUE`; otherwise it is skipped. `if (FALSE) {stop("hello")}` does nothing.
- **Why LLMs write checks**: a custom message like "Could not find examples/nhanes-equity/data/nhanes_equity_v6.csv" tells the model (and you) exactly where something failed. That is far clearer than a generic "file not found". Writing such checks is a good habit for you too.
- **But understand them**: Daniel sees student code full of checks the student can't explain. Using AI doesn't excuse not knowing why code is there.

### 20. Provenance, versions, and RDS files

*01:50:50–01:56:55*

- **Provenance**: record where your data came from (its source URL), not just where it sits on your machine (its local path).
- **`download.file()`**: given a URL, it downloads the file, and the code itself documents the source. Some sources need a login, so you can also record the source in a text file or a code comment starting with `#`.
- **Versions and dates**: publishers fix mistakes and recode variables, so "wave one" may exist in several versions. Record the download date or version tag. Summary statistics from January may differ in March, and you need to know why.
- **RDS files (`.rds`)**: R's binary format for saving any R object. They load faster but aren't readable in a text editor and only open in R.
- **Uses of RDS**: they can store non-table objects, such as a fitted linear regression model with its coefficients, so someone can make predictions without refitting.

### 21. Survey weights, sampling and the limits of your data

*01:56:55–02:05:16*

- **Know how the data were collected**: this tells you whether your numbers represent the population.
- **Survey weights**: surveys include weight columns (in this dataset, `WeightMEC`), calibrated against census data. Small groups are under-sampled by chance, and weights scale responses up or down so the results represent the population.
- **Census updates**: census and survey revisions are another reason datasets get re-versioned.
- **Who NHANES covers**: civilian, non-institutionalised US residents. It has no military-base residents and no incarcerated people, so it supports no claims about them.
- **Generalisation**: in his introductory data science course, Daniel asks students about iPhone ownership (around 68%). That figure might describe the class, but becomes less defensible for all of UBC, Vancouver, Canada or the world. Report the limits rather than overclaim.
- **Sampling biases**: rare diseases need targeted datasets. Stigmatised groups may not answer the door, for example immigrants when someone in a law-enforcement uniform knocks. Landline phone polls skew old.
- **Finding limitations is your job**: free and public does not mean good. It is better to name a limitation yourself than to have someone else show your claim is invalid.

> [!WARNING]
>
> If you analyse survey data such as NHANES without its survey weights, your model won't predict properly and your claims about the population won't be accurate.

> [!WARNING]
>
> Don't overclaim. A dataset only supports conclusions about the population it actually sampled. NHANES says nothing about incarcerated or military populations.

### 22. `summary()` and communicating results

*02:05:16–02:10:30*

- **`summary(nhanes_spine)`**: summarises every column. For character columns it shows `Length`, `N.unique` (count of unique values; `Cycle` has 11), `N.blank`, `Min.nchar`/`Max.nchar` (all `Cycle` values are 9 characters) and `NAs`. For numeric columns it shows the minimum, quartiles, median, mean, maximum and `NAs`.
- **Reading it**: mean BMI is 25.65 and the median 24.90. The maximum BMI of 130.21 is "really terrifying". It may be real, or it may be a data-entry error worth checking.
- **Exploratory only**: output like this is fine when you're working alone or quickly answering a group-mate. It is not a result.
- **Convey the finding**: code that runs and is correct is not enough. The course ends in a report and a presentation, which must answer a question in a way people outside the room understand.

> [!WARNING]
>
> Do not report your results as raw code output like `summary()`. If your audience can't make sense of your numbers, you've wasted your time.

### 23. The activity card: choosing and documenting a dataset

*02:10:30–02:17:40*

- **The exercise**: the textbook lists health data sources at the bottom. For one dataset, fill in an activity card with its name, source, access route, licence, geography, time coverage and variables.
- **Licences**: free to download does not mean free to use. Many datasets forbid commercial use (an "NC" licence), and work inside an insurance company counts as commercial. No licence does not mean fair game either. Classroom use is fine. Daniel had to verify commercial-use rights for every dataset in his own published textbook.
- **Choosing variables**: datasets can have hundreds of columns (some come from interviews lasting around four hours). Start from a research question, use the codebook to pick relevant variables, and in academic work check which variables published papers on the question used. Feeding everything to a machine-learning model doesn't tell you what the output means.
- **Card format**: no spaces in variable names and values in quotes. The format balances being readable by computers with being readable by people.
- **This week's assignment**: submit the activity (data) card through the Week 1 module on Canvas (paste the contents or upload the file). The class had about 30 minutes to start it, with Daniel and the TA answering questions.

> [!WARNING]
>
> A dataset with no licence is not automatically fair game. Outside a classroom, using it is rolling the dice.

## Code from class

### Loading the tidyverse

```r
library(tidyverse)   # load the tidyverse collection of packages
library(tidytidy)    # typo, so this errors (see What went wrong live)
```

The loading message, including the conflicts section Daniel explained:

```
── Conflicts ───────────────────────────────────────── tidyverse_conflicts() ──
✖ dplyr::filter() masks stats::filter()
✖ dplyr::lag()    masks stats::lag()
```

### The textbook's loading code (shown first, then taken apart)

```r
candidate_paths <- c(
  "examples/nhanes-equity/data/nhanes_equity_v6.csv",
  "../../examples/nhanes-equity/data/nhanes_equity_v6.csv"   # two folders up
)
nhanes_path <- candidate_paths[file.exists(candidate_paths)][1]   # first path that exists
if (is.na(nhanes_path)) {
  stop("Could not find examples/nhanes-equity/data/nhanes_equity_v6.csv")
}
nhanes_spine <- read_csv(nhanes_path, show_col_types = FALSE)
```

### Loading the NHANES data the simple way

```r
nhanes_path <- "examples/nhanes-equity/data/nhanes_equity_v6.csv"   # path from the working directory
nhanes_spine <- read_csv(nhanes_path, show_col_types = FALSE)       # load and save, prints nothing
nhanes_path                                                         # print the variable's value
read_csv("examples/nhanes-equity/data/nhanes_equity_v6.csv", show_col_types = FALSE)  # no assignment, so it prints
nhanes_spine = read_csv(nhanes_path, show_col_types = FALSE)        # = works as assignment too
nhanes_spine                                                        # print the tibble
glimpse(nhanes_spine)                                               # rows, columns, types, first values
```

What `glimpse()` printed (trimmed):

```
Rows: 105,626
Columns: 18
$ Cycle          <chr> "1999-2000", "1999-2000", "1999-2000", "1999-2000", ...
$ BMI            <dbl> 14.90, 24.90, 17.63, NA, 29.10, 22.56, 29.39, ...
$ WeightMEC      <dbl> 10982.899, 28325.385, 46192.257, 10251.260, ...
$ Gender         <chr> "Female", "Male", "Female", "Male", "Male", ...
```

Daniel also mentioned `dim(nhanes_spine)`, which returns the number of rows and columns.

### Taking apart the candidate-path search

```r
candidate_paths                                 # a character vector of two paths
candidate_paths[1]                              # first item
candidate_paths[2]                              # second item
candidate_paths[3]                              # no third item, returns NA
file.exists(candidate_paths)                    # TRUE FALSE
candidate_paths[file.exists(candidate_paths)]   # keep only the TRUE items (a logical mask)
candidate_paths[file.exists(candidate_paths)][1]
read_csv(candidate_paths[file.exists(candidate_paths)][1])   # a computed path works as input
nhanes_path <- candidate_paths[file.exists(candidate_paths)][1]
nhanes_path
```

Without `show_col_types = FALSE`, `read_csv()` prints its column specification. This shows the same types `glimpse()` reports:

```
Rows: 105626 Columns: 18
── Column specification ─────────────────────────────────────
Delimiter: ","
chr  (8): Cycle, Gender, Race, Education, Marital, EducationClean, MaritalClean, IncomeGroup
dbl (10): BMI, Weight, Height, Waist, WeightMEC, Strata, PSU, Age, PIR, WHtR
```

### Conditional errors with `if` and `stop()`

```r
stop("i have stopped")      # stop() always raises your own error message
stop("Could not find examples/nhanes-equity/data/nhanes_equity_v6.csv")
is.na(nhanes_path)          # FALSE, because a path was found
if (is.na(nhanes_path)) {   # condition FALSE, so the block is skipped
  stop("Could not find examples/nhanes-equity/data/nhanes_equity_v6.csv")
}
if (FALSE) {stop("hello")}  # never runs
```

### Summarising the dataset

```r
summary(nhanes_spine)   # per-column summary: exploratory only
```

```
       Cycle             BMI       
 Length   :105626   Min.   :  7.99 
 N.unique :    11   Median : 24.90 
 N.blank  :     0   Mean   : 25.65 
 Min.nchar:     9   Max.   :130.21 
 Max.nchar:     9   NAs    :9356   
```

### What went wrong live

- **Misspelled package name**: `library(tidytidy)` gave `Error in library(): there is no package called 'tidytidy'`. The package is `tidyverse`. Check spelling first whenever R says something doesn't exist.
- **Indexing past the end**: `candidate_paths[3]` returned `NA` instead of an error, because the vector has only two items. R doesn't stop you here, so an unexpected `NA` can be a sign of a bad index.
- **Typo in `TRUE`**: `if (TURE) {stop("hello")}` failed with `object 'TURE' not found`. R read the misspelling as the name of a variable that doesn't exist. The log shows no re-run; spelled correctly as `TRUE`, the condition holds and `stop("hello")` would raise its error.

## Questions

- **Q:** A student asked whether the `NA` shown in the data is how missing values appear.
  **A:** Yes. `NA` is R's way of saying a value is missing. R reads empty CSV cells as `NA`, and `NA` is different from an empty text value `""`. Daniel noted that survey data often also use numeric codes like 99 or 98 for different kinds of missingness, so check the codebook.

## Assignments

- [ ] Complete the week-zero tasks: the Canvas surveys, a GitHub.com account, and the GitHub Student Pack application. Report problems on the Canvas message board.
- [ ] Week 1: pick a health dataset from the textbook's list of data sources and submit your activity (data) card in the Week 1 Canvas module. Assignments are due Mondays at 4 p.m., so Monday, 2026-09-21. Confirm on the Assignment Schedule page of the [course textbook](https://ehsanx.github.io/HDSx/).

## Textbook

- [HDSx: Health Data Science: AI and Knowledge Translation](https://ehsanx.github.io/HDSx/): the syllabus and new Assignment Schedule page, the NHANES loading code walked through in class, and the list of data sources for the activity card.

---

- prompt: prompt-notes.md @ 47ff9ea
- prompt-hash: d3f96f95a529
- model: claude-opus-5-5 (requested: opus)
- backend: claude
- inputs: transcript-plaud.md, history.R, R-console.txt
- generated: 2026-12-02
