# Reading R code and loading the NHANES data: review questions, tier 3 — Apply

Date: 2026-09-15

Instructor: Daniel Chen

*Tier 3 of 5: Apply. Work each situation through before you read the answer; tiers 1 (Remember) and 2 (Understand) cover the facts and reasons it relies on.*

## 1. Week-zero setup, deadlines and the workspace

*00:07:05–00:13:00*

- **Q:** You want to start working in the health data science workspace on GitHub. In order, what do you click?
    - **A:** Fork the repository, click **Code**, then **Codespaces**, then the green button to create a codespace on `main`. Nothing needs to be installed on your own computer, because all the work happens in that codespace. *(00:11:52)*

- **Q:** You applied for the GitHub Student Pack, but the education benefits are not showing on your GitHub account. What do you do?
    - **A:** Post on the Canvas message board or message the instructor so the problem can be traced. One possible cause is an old application that has since expired. The course relies on the pack's free credits, so get this fixed rather than ignoring it. *(00:12:48)*

- **Q:** You miss one of the six individual assignments. How does that affect your grade?
    - **A:** Only your best four of six individual assignments count. The missed one is simply dropped as a zero. *(00:09:58)*

## 2. Protecting data when you work with AI

*00:13:00–00:15:43*

- **Q:** You work with a hospital dataset that contains patient identifiers, and you want an AI assistant's help writing code for it. What do you give the model, and what do you hold back?
    - **A:** Describe the data: give the variable names and some example values. Never paste an actual row of data into the model. In real health data a single row can represent a real person. *(00:13:42)*

- **Q:** You need to test some code with an AI assistant, but you cannot share any of your real data. What do you ask the model for?
    - **A:** Ask it to "generate a fake example dataset with these columns". The fake data does not have to match your real distributions; it only has to let you run code. You can tweak it in Excel if you need to add more. *(00:14:38)*

- **Q:** You have made a fake dataset with the same column names as your real one. Can you now paste rows from it into an AI chat when you ask for help?
    - **A:** Yes. Rows from a fake dataset don't represent real people, so you can paste them and say "here's what my dataset looks like". That gives the model concrete examples without exposing any real information. *(00:14:38)*

## 3. R, the tidyverse, and loading packages with `library()`

*00:24:17–00:32:30*

- **Q:** You start a new R script that will use tidyverse functions such as `read_csv()`. What line goes at the top, and why is it needed?
    - **A:** Put `library(tidyverse)` at the top. The tidyverse is not part of R by default. Even built-in tools are loaded only on demand, so R starts quickly and you tell it what you need. *(00:29:57)*

- **Q:** Your script needs two different packages. How do you write the loading code?
    - **A:** Write one `library()` call per package, each on its own line, near the top of the script. `library()` is a function, and the package name you want to load goes inside its parentheses. *(00:28:58)*

- **Q:** You wrote a useful function and need it in five different analysis files. Instead of copy-pasting it into each file, what do you do, and what problem does that avoid?
    - **A:** Put the function in a package and load it wherever you need it. If you copy-paste it, every change has to be made in five or six places. With a package, one change applies everywhere it is loaded. *(00:31:45)*

## 4. Files, folders and the working directory

*00:32:30–00:37:15*

- **Q:** You can see `nhanes_equity_v6.csv` in your file browser, and it even opens in Excel. Yet `read_csv()` says the file cannot be found. What do you check first?
    - **A:** Check the working directory, which is R's starting point, against the path you gave. A relative path is a series of turns from that starting point. If the starting point is wrong, the same directions lead somewhere else, even though the file exists. *(00:36:16)*

- **Q:** Your code for assignment one loads its data correctly. You copy the same relative path into assignment two, which lives in a different folder, and it fails. What is the likely cause?
    - **A:** Each assignment's folder gives a different working directory. A path written from assignment one's starting point does not lead to the file from assignment two's. Rewrite the path from the new starting point. *(00:35:19)*

- **Q:** Your working directory is the `HDSx` textbook folder. The data sits in `examples`, then `nhanes-equity`, then `data`. What path do you give `read_csv()`?
    - **A:** `"examples/nhanes-equity/data/nhanes_equity_v6.csv"`. The path is written from the starting point, with a slash between each folder, and ends with the file name and its `.csv` extension. *(00:37:15)*

## 5. Data file formats: CSV, TSV and fixed-width

*00:37:15–00:42:28*

- **Q:** You must send a dataset to collaborators who may not own any special software. Which format do you choose, and why?
    - **A:** Use CSV. It is a plain-text file with commas between the columns, so any computer can open it without installing anything. An Excel file needs software that can read `.xlsx`. *(00:38:08)*

- **Q:** Your data contains text values with commas inside them, so a comma-separated file would split those values wrongly. What file format avoids the problem?
    - **A:** Use a TSV (tab-separated values) file. The tab character, not a comma, separates the columns, so commas inside values do no harm. *(00:39:07)*

- **Q:** A health dataset arrives as plain text in which positions 1–5 of each line are the ID and positions 6–20 are the name. What kind of file is it, and how are its columns defined?
    - **A:** It is a fixed-width file. Columns are defined by character position, not by a separator. This layout is common in SAS-era and machine-generated data. *(00:40:06)*

- **Q:** Your working directory is `HDSx`. You run `file.exists()` on `"../../examples/nhanes-equity/data/nhanes_equity_v6.csv"`. Predict the result.
    - **A:** `FALSE`. Each `..` means "go one folder back", so this path leaves `HDSx`, goes up two levels, and looks for `examples` there. The data folder is not there. The same check on `"examples/nhanes-equity/data/nhanes_equity_v6.csv"` returns `TRUE`. *(01:42:50)*

## 6. Reading a CSV with `read_csv()`

*00:42:28–00:45:48*

- **Q:** You have loaded the tidyverse and want to read a CSV file in tidyverse style. An AI suggestion uses `read.csv()`. Which function do you use instead?
    - **A:** Use `read_csv()`, with an underscore. `read.csv()`, with a dot, is base R's built-in function. The tidyverse named its version differently so it would not overwrite the built-in. *(00:42:28)*

- **Q:** You run `read_csv(candidate_paths[file.exists(candidate_paths)][1])` without `show_col_types = FALSE`. What appears before the data?
    - **A:** A "Column specification" message appears. It shows `Delimiter: ","` and lists `chr (8)` columns such as `Cycle` and `Gender`, and `dbl (10)` columns such as `BMI` and `Age`. Adding `show_col_types = FALSE` as an extra argument, after a comma, turns that message off. *(01:44:42)*

- **Q:** You will use the long path `"examples/nhanes-equity/data/nhanes_equity_v6.csv"` several times, and your lines are getting wide. How do you restructure the code?
    - **A:** Save the path once in a variable: `nhanes_path <- "examples/nhanes-equity/data/nhanes_equity_v6.csv"`. Then call `read_csv(nhanes_path, show_col_types = FALSE)`. R substitutes the variable's value, so this works exactly as if you had typed the string, and the lines stay short. *(01:09:38)*

## 7. Looking at a CSV by hand, and why to stop using Excel for analysis

*00:45:48–00:51:30*

- **Q:** While viewing your data in a spreadsheet, you typed a quick `=` calculation in a cell beside the data and saved the file. What happens when you load the file in R?
    - **A:** The stray calculation is loaded as part of that row. Your dataset is contaminated with a mystery number, and the empty cells around it become missing values. Keep side calculations out of any file you will analyse. *(00:50:08)*

- **Q:** You colour-coded rows green and red in Excel to mark good and bad results. What do you expect to see after loading the file into R?
    - **A:** The colours are gone. Formatting is not stored as data when the file is loaded, so that information is lost. If the distinction matters, it has to be recorded as a value in a column. *(00:50:08)*

- **Q:** Your data comes as one Excel file with several sheets. How do you make it easier to load in code?
    - **A:** Save each sheet as its own CSV file. Code can then load each file by name. With the Excel file you have to give both the file and the sheet name, and type the sheet name correctly. *(00:49:12)*

## 8. Running `library(tidyverse)` live: typos, red text and conflicts

*00:58:47–01:08:37*

- **Q:** You run `library(tidytidy)` and R replies `there is no package called 'tidytidy'`. What do you do?
    - **A:** Check the spelling first: the package is `tidyverse`, so run `library(tidyverse)`. For a beginner, a typo is the most common cause of an error saying that something does not exist. *(01:00:11)*

- **Q:** You run `library(tidyverse)`, and the output includes red text and ✖ symbols under "Conflicts". Did something go wrong?
    - **A:** No. R prints some routine messages in red. This message lists the sub-packages the tidyverse loaded and the names that clash. Read the message before you assume there is an error. *(01:01:05)*

- **Q:** After `library(tidyverse)`, you call `filter()` in your code. Which version runs?
    - **A:** `dplyr::filter()` runs. The conflicts message says `dplyr::filter() masks stats::filter()`, and in R the package loaded last takes precedence. *(01:05:46)*

- **Q:** You asked an AI assistant to subset a dataset, and it returned R code in a notation you have never seen. What do you do?
    - **A:** Re-prompt it: "please write this in tidyverse syntax". Models sometimes answer in base R, which looks very different from tidyverse code. Asking for the style you know gets you code you can read and check. *(01:02:55)*

- **Q:** An AI assistant's answer begins with `library(readr)` and `library(dplyr)` instead of `library(tidyverse)`. Is the code wrong?
    - **A:** Not necessarily. `readr` and `dplyr` are pieces of the tidyverse, loaded individually: one for reading data and one for working with it. Whether the model gives you the pieces or the whole collection is random variation in its output. *(01:03:50)*

- **Q:** You are using an AI coding agent and want it to understand what is in a dataset you have just loaded. What must happen first?
    - **A:** The agent has to run code that prints the data, for example its first five rows. It does not keep a live R session in its head, so it only knows what has been printed to the screen. *(01:06:45)*

## 9. Assignment and printing the data

*01:08:37–01:12:46*

- **Q:** Predict the difference between `read_csv(nhanes_path, show_col_types = FALSE)` and `nhanes_spine <- read_csv(nhanes_path, show_col_types = FALSE)`.
    - **A:** Both load the data. The first prints the tibble (105,626 × 18) to the screen and keeps nothing. The second stores the data in `nhanes_spine` and prints nothing, because `<-` saves the value on the right under the name on the left. *(01:10:29)*

- **Q:** You find `<-` awkward to type. What else can you write to assign the loaded data to `nhanes_spine`?
    - **A:** `nhanes_spine = read_csv(nhanes_path, show_col_types = FALSE)`. The `=` sign does the same assignment, although `<-` is how most R code is written. *(01:11:24)*

- **Q:** You want to confirm which file `nhanes_path` points to. What do you type, and what do you expect?
    - **A:** Type `nhanes_path` on its own. R prints its value: `[1] "examples/nhanes-equity/data/nhanes_equity_v6.csv"`. *(01:08:37)*

## 10. `glimpse()` and data types

*01:12:46–01:18:32*

- **Q:** You loaded `nhanes_spine` in Codespaces, which has no clickable spreadsheet view. How do you see its size, column names and types at once?
    - **A:** Run `glimpse(nhanes_spine)`. It prints the number of rows (105,626) and columns (18), then one line per column with its name, its type such as `<chr>` or `<dbl>`, and its first values. *(01:12:46)*

- **Q:** In `glimpse()` output, you expect `BMI` to show `<dbl>`, but it shows `<chr>`. What do you conclude, and what do you look for?
    - **A:** Somewhere in the column a value is not a number, for example someone typed "missing" instead of leaving the cell blank. Because a column holds only one type, R turned the whole column into text. Find that value before you analyse; don't simply force non-numbers to missing, because the text may mean something. *(01:17:34)*

- **Q:** Predict the type `glimpse()` reports for `Cycle`, whose values look like `1999-2000`. How can you tell from the output?
    - **A:** `<chr>`, character. The values are shown in quotes, as in `"1999-2000"`, which is the visual cue for text. *(01:15:39)*

## 11. File and folder names for coding

*01:18:32–01:20:53*

- **Q:** Your path says `examples/nhanes-equity/Data/nhanes_equity_v6.csv`, but the folder is actually named `data`. Predict what happens.
    - **A:** R will not find the file. On most systems, `Data` and `data` are different folder names, so the path is wrong even though your starting point is correct. Only Macs are lenient about capitalisation. *(01:19:28)*

- **Q:** You are creating a folder for your project data and want to call it "My Health Data". What name do you give it instead?
    - **A:** Use all lowercase letters, with dashes or underscores instead of spaces, for example `my_health_data`. Spaces and capital letters make paths harder to type and easier to get wrong. *(01:20:23)*

- **Q:** In order, what are the steps for getting a data file into R?
    - **A:** First find where the file is. Then write its path from the working directory, with slashes between folders. Finally, pass that path to a function such as `read_csv()` that reads it. *(01:20:23)*

## 12. `dim()`, function names, and `NA`

*01:20:53–01:23:50*

- **Q:** You run `dim(nhanes_spine)`. Predict the output and what each number means.
    - **A:** It returns two numbers: rows first, then columns. For this dataset that is 105,626 rows and 18 columns. `dim` is short for *dimension*. *(01:21:23)*

- **Q:** A cell in your CSV is completely empty. What value do you expect in that position after `read_csv()`?
    - **A:** `NA`, which is R's marker for a missing value. You can see it in rows like the fourth row of `nhanes_spine`, where `BMI` and `Height` are `NA`. *(01:22:19)*

- **Q:** One column contains both `NA` values and empty text values `""`. Should you treat them as the same thing?
    - **A:** Not automatically. `NA` says "this value is missing", whereas `""` is a character value with nothing in it. Depending on how the data were encoded, the two can mean different things, so check before you merge them. *(01:23:17)*

## 13. Missing-value codes and the NHANES dataset

*01:23:50–01:28:06*

- **Q:** While plotting BMI from a survey dataset, you find values of 99. What do you do?
    - **A:** Check the codebook. A BMI of 99 makes no sense, which is a cue that 99 may be a code; in many surveys, 99 means missing and 98 means refused. Decide how to handle the code only after you know what it means. *(01:25:13)*

- **Q:** Your study cares about *why* answers are missing, for example refusals versus questions that were never asked. How do you handle codes like 98 and 99?
    - **A:** Keep them as distinct codes rather than recoding them all to `NA`. Surveys encode these reasons on purpose so the information is not lost. Deciding what to do with them is your job as the researcher. *(01:25:13)*

- **Q:** A survey variable you expected to be numeric loads with an unexpected type, or contains numbers that seem impossible. What possible cause do you check?
    - **A:** Check for missing-value codes. Surveys use them to mark different kinds of missingness, and they can cause mismatched column types or values that make no sense. The codebook tells you what each code stands for. *(01:26:09)*

## 14. AI-style path finding: `file.exists()`, vectors and subsetting

*01:34:24–01:46:38*

- **Q:** `candidate_paths` holds two file paths. Predict what `candidate_paths[3]` returns.
    - **A:** `[1] NA`, not an error. In R, asking for a position past the end of a vector gives `NA`. So an unexpected `NA` can be a sign that you used a bad index. *(01:41:50)*

- **Q:** From the `HDSx` folder, you run `file.exists(candidate_paths)` on the two candidate paths. Predict the output.
    - **A:** `[1]  TRUE FALSE`. `file.exists()` checks each path in the vector and returns one `TRUE` or `FALSE` for each. The first path exists from the starting point; the `../../` path does not. *(01:42:50)*

- **Q:** Predict what `candidate_paths[file.exists(candidate_paths)]` returns.
    - **A:** `[1] "examples/nhanes-equity/data/nhanes_equity_v6.csv"`. A `TRUE`/`FALSE` vector inside square brackets acts as a mask that keeps only the `TRUE` items. The same idea underlies filtering data, for example keeping people over 18. *(01:42:50)*

- **Q:** Your mask keeps only the paths that exist, but `read_csv()` reads only one file at a time. How do you guarantee it gets a single path?
    - **A:** Add `[1]` to the end: `candidate_paths[file.exists(candidate_paths)][1]`. Even a one-item result is still a container, and `[1]` pulls out exactly one item, so `read_csv()` never receives two paths. *(01:43:44)*

- **Q:** Instead of saving the path in a variable first, you put `candidate_paths[file.exists(candidate_paths)][1]` directly inside `read_csv()`. Will the data load?
    - **A:** Yes. The expression evaluates to the path string, so `read_csv()` loads the dataset exactly as if you had typed the string. Code can calculate which file to load. *(01:44:42)*

- **Q:** You have one file per survey year and need only the files from the 2010s. How would you select them in code?
    - **A:** Write a check that is `TRUE` for files whose year starts with `201`, then use it as a mask over the list of file names. Anything that comes back `TRUE` is kept. This kind of mass filtering is hard to do in a spreadsheet. *(01:44:42)*

## 15. Conditional checks with `if` and `stop()`

*01:46:38–01:50:50*

- **Q:** You run `stop("i have stopped")` on its own. Predict the output.
    - **A:** `Error:` followed by `! i have stopped`. `stop()` always raises an error, using your own message. *(01:47:33)*

- **Q:** `nhanes_path` holds a real path, so `is.na(nhanes_path)` is `FALSE`. Predict what `if (is.na(nhanes_path)) { stop("Could not find examples/nhanes-equity/data/nhanes_equity_v6.csv") }` does.
    - **A:** Nothing visible happens. The code inside the curly braces runs only when the check is `TRUE`; here it is `FALSE`, so the block is skipped and the script continues. *(01:48:57)*

- **Q:** You type `if (TURE) {stop("hello")}` and get `object 'TURE' not found`. What went wrong, and what happens once you fix it?
    - **A:** `TURE` is a typo for `TRUE`, so R looked for a variable with that name and found none. Spelled correctly, `if (TRUE) {stop("hello")}` meets its condition, so the block runs and raises the `hello` error. *(01:49:28)*

- **Q:** Predict the output of `if (FALSE) {stop("hello")}`.
    - **A:** Nothing. The condition is `FALSE`, so `stop("hello")` never runs. *(01:49:28)*

- **Q:** AI-written code you are submitting is full of `if` and `stop()` checks you cannot explain. What do you do before you keep it?
    - **A:** Work through each check until you can say what it tests and why it is there. LLMs write such checks so that their own error messages point to where something failed. But code you can't explain shows you didn't learn anything from it. *(01:49:28)*

## 16. Provenance, versions, and RDS files

*01:50:50–01:56:55*

- **Q:** You downloaded a government health dataset from a website, and it now sits in your project folder. Besides its local path, what do you record, and how?
    - **A:** Record its source. You can download it in code with `download.file()` and its URL, so the code itself documents where the data came from. If the source needs a login, record the URL in a text file or in a code comment starting with `#`. *(01:52:19)*

- **Q:** Your summary statistics from January don't match the ones you get in March, from the same code and the same survey wave. What do you check?
    - **A:** Check whether the dataset itself changed. Publishers fix mistakes and recode variables, so one wave can exist in several versions. This is why you record the download date or version tag of every file. *(01:54:09)*

- **Q:** You fitted a linear regression in R and want a colleague who also uses R to make predictions without refitting it. What file format do you save it in?
    - **A:** Save it as an RDS (`.rds`) file. RDS can store any R object, including a fitted model with its coefficients, not just tables. *(01:56:02)*

- **Q:** A colleague without R wants to look at your cleaned data in a text editor. Should you send the RDS file?
    - **A:** No. RDS is R's binary format: in a text editor it looks like boxes and symbols, and it really only opens in R. Send a CSV, which anyone can open. *(01:55:05)*

## 17. Survey weights, sampling and the limits of your data

*01:56:55–02:05:16*

- **Q:** You want to report the average BMI of the US population from `nhanes_spine`. Can you take the plain mean of `BMI`?
    - **A:** No. NHANES is survey data, so population claims must use the survey weights (in this dataset, `WeightMEC`). The weights scale up groups that were under-sampled. Without them, your estimates and models won't accurately represent the population. *(01:58:46)*

- **Q:** Using NHANES, you plan to describe the health of incarcerated people in an age group. Is that a valid claim?
    - **A:** No. NHANES samples only civilian, non-institutionalised US residents, so it contains no one in prison and no one living on a military base. To study incarcerated people, you would need a survey that includes them. *(02:00:38)*

- **Q:** You survey your own class and find that 68% own iPhones. How far can you generalise that figure?
    - **A:** It is safe for your class, and it gets harder to defend for all of UBC, Vancouver, Canada or the world. Report the limits instead of overclaiming, because the data only cover the people you actually surveyed. *(02:01:32)*

- **Q:** Your research question is about a rare disease. Do you estimate it from a general-population health survey?
    - **A:** No. Look for a dataset that specifically studies and targets people with that disease. A proportion from the general population will not generalise. *(02:02:29)*

- **Q:** A poll was run only by calling landlines, and its respondents' average age is in the seventies. How do you interpret that?
    - **A:** It is a sampling bias. Few people have landlines these days, and those who do skew older. Check how the data were collected, and state the limitation yourself rather than overclaim. *(02:04:17)*

## 18. `summary()` and communicating results

*02:05:16–02:10:30*

- **Q:** `summary(nhanes_spine)` shows a maximum `BMI` of 130.21. What do you do with that value?
    - **A:** Check it before trusting it. It could be a real person, or it could be a data-entry error. Extreme values like this one deserve a closer look. *(02:07:14)*

- **Q:** In `summary(nhanes_spine)`, the `Cycle` column shows `N.unique: 11`, `N.blank: 0`, and `Min.nchar` and `Max.nchar` of 9. What do you conclude about `Cycle`?
    - **A:** It has 11 distinct values, none of them blank, and every value is exactly nine characters long (like `1999-2000`). Nothing in the column is missing. *(02:06:16)*

- **Q:** A groupmate asks what the average BMI is. Is raw `summary()` output fine as an answer, and is it fine in your final report?
    - **A:** It is fine for quick exploratory work: you can pull out the mean of 25.65 and tell them. Do not put raw `summary()` output in a report. Findings must answer a question in a way people outside the room understand; if they can't make sense of your numbers, you've wasted your time. *(02:08:14)*

## 19. The activity card: choosing and documenting a dataset

*02:10:30–02:17:40*

- **Q:** You work for an insurance company and find a free dataset online with a no-commercial-use ("NC") licence. Can you use it at work?
    - **A:** Not without paying for a commercial licence. Using it inside an insurance company is commercial use, and ignoring the licence can get the company sued. Free to download does not mean free to use. *(02:11:56)*

- **Q:** Outside a classroom, you find a dataset with no licence at all. Is it fair game?
    - **A:** No. Without a licence you are rolling the dice on whether you are allowed to use it. Confirm your rights first, as the instructor had to do for every dataset in his own published textbook. *(02:11:56)*

- **Q:** Your chosen dataset has hundreds of columns. In order, how do you decide which ones to use?
    - **A:** Start from your research question, then go through the codebook for the variables relevant to it. For academic work, also check which variables published papers on that question used. Feeding every column to a model does not tell you what the output means. *(02:14:43)*

- **Q:** You are filling in the activity card. How do you write the variable names and values so the card works for both computers and people?
    - **A:** Write variable names without spaces, and put values in quotes. This format balances being easy for the computer to read with being easy for people to read and fill in. *(02:15:38)*

---

- prompt: prompt-recall-3-apply.md @ a4a33f4
- prompt-hash: c587751add14
- model: claude-opus-5-5 (requested: opus)
- backend: claude
- inputs: transcript-plaud.md, history.R, R-console.txt
- notes-input: notes-class-main--claude-opus-5-5.md @ 89658ca3959e
- generated: 2026-12-02
