# Reading R code and loading the NHANES data: review questions, tier 4 — Analyze

Date: 2026-09-15

Instructor: Daniel Chen

*Tier 4 of 5: Analyze. Take each one apart yourself before you read the answer; tiers 1 to 3 cover the facts, reasons and steps it relies on.*

## 1. Protecting data when you work with AI

*00:13:00–00:15:43*

- **Q:** Break down the workflow Daniel described for getting an AI model's help with a health dataset without exposing a patient. What does each step contribute, and which step makes it safe to paste rows?
    - **A:** First, recognise the setting. The course datasets are public, so an accidental paste is harmless, but in a hospital a single row can represent a real person, so you never paste an actual row. Second, describe the data instead: give the model your variable names and some examples of what they contain. Third, ask the model to generate a fake example dataset with those columns. It does not need to match your real distribution, only to let you run code, and you can tweak it in Excel. Only this fake dataset makes it safe to paste a row and say "here's what my dataset looks like". *(00:14:38)*

## 2. Files, folders and the working directory

*00:32:30–00:37:15*

- **Q:** Break down a relative path such as `examples/nhanes-equity/data/nhanes_equity_v6.csv` into its starting point and its "turns", and use the parts to explain how R can report "file not found" for a file you can see on screen.
    - **A:** A relative path has two parts. The working directory is where R thinks it started; for Daniel that was the textbook folder. The folder names after it are the turns taken from that point. The path only states the turns, so in the Google Maps analogy the same "walk 500 metres, turn left" ends in different places depending on whether you start at ESB or the Nest. If you open the file by double-clicking, you prove it exists. But if R's starting point differs, for example because each assignment sits in its own folder, the same turns lead nowhere and R cannot find it. *(00:36:16)*

## 3. Data file formats: CSV, TSV and fixed-width

*00:37:15–00:42:28*

- **Q:** Distinguish CSV, TSV and fixed-width files on three points: how each marks where one column ends, what problem each format handles, and where each tends to come from.
    - **A:** A CSV marks column boundaries with a literal comma. It is plain text, so any computer can open it, but it can be slow to load at millions of rows. A TSV uses a tab character instead, which avoids confusion when the data itself contains commas. A fixed-width file uses no separator at all: character positions define the columns, for example positions 1–5 for the ID and 6–20 for the name. So tabs versus spaces no longer matter. Daniel said fixed-width files are common in SAS datasets and output that comes out of a machine. *(00:40:06)*

## 4. Reading a CSV with `read_csv()`

*00:42:28–00:45:48*

- **Q:** Break down the call `read_csv(nhanes_path, show_col_types = FALSE)` into its parts, and say what each part contributes to what you see when it runs.
    - **A:** `read_csv()` is the tidyverse function, named with an underscore so it does not overwrite base R's `read.csv()`. It turns a CSV file into a dataset. Its first input, `nhanes_path`, is a variable. R looks up the stored path string and substitutes it, exactly as if the long string had been typed there. After a comma comes an extra parameter that tweaks the function's behaviour. Setting `show_col_types = FALSE` switches off a message that is normally shown. The log shows that message when the argument is left out: running `read_csv(candidate_paths[file.exists(candidate_paths)][1])` printed a "Column specification" block listing 8 `chr` and 10 `dbl` columns. *(00:44:21)*

## 5. Looking at a CSV by hand, and why to stop using Excel for analysis

*00:45:48–51:30*

- **Q:** Trace three common spreadsheet habits (separate sheets, colour formatting, and a one-off `=` calculation beside the data) through to the dataset that code loads. What happens to each, and which one damages the data?
    - **A:** Sheets add work: code must name both the Excel file and the sheet, and type the sheet name correctly, whereas one CSV per sheet is flat and easy to find. Colour formatting, such as green for doing well and red for doing poorly, is simply not encoded, so that information is lost on loading. The stray calculation is the damaging one. It is loaded as part of that row, so the dataset gains a mysterious extra number and a bunch of missing values in the cells around it. Daniel's conclusion was that Excel is still fine for entering and viewing data, but these habits are why analysis moves into code. *(00:50:08)*

## 6. Running `library(tidyverse)` live: typos, red text and conflicts

*00:58:47–01:08:37*

- **Q:** Separate the console output of `library(tidyverse)` from the output of `library(tidytidy)`. Both are partly red: which parts are information and which is a real error, and what does each part tell you?
    - **A:** `library(tidyverse)` printed two informational sections. "Attaching core tidyverse packages" lists the sub-packages that the meta-package loads, such as `dplyr`, `readr` and `ggplot2`. "Conflicts" uses ✖ marks to say that `dplyr::filter()` masks `stats::filter()` and `dplyr::lag()` masks `stats::lag()`. The last package loaded takes precedence, so `filter()` now means `dplyr`'s version. None of this is an error, despite the red text and X's. `library(tidytidy)` gave a real error, `there is no package called 'tidytidy'`, caused by a typo. That is why Daniel said to check spelling first whenever something "doesn't exist". *(01:01:05)*

- **Q:** When you ask an AI model to read a dataset and subset it, Daniel said you may get `library(tidyverse)`, `library(readr)` plus `library(dplyr)`, or base R. Distinguish these three answers on what they load, how familiar they will look to you, and how you steer between them.
    - **A:** `library(tidyverse)` loads the whole collection, on the assumption that you will do more after reading. `library(readr)` plus `library(dplyr)` loads only the reading and subsetting pieces of that same family, and the code that follows is still tidyverse style. Base R subsetting looks very different from what the class teaches, so unfamiliar notation is your cue to re-prompt with "please write your code in tidyverse syntax". Sometimes you want the opposite and ask for base R so you don't have to install a lot of packages. Which form you get unprompted is random variation in the model's output. *(01:03:50)*

## 7. Assignment and printing the data

*01:08:37–01:12:46*

- **Q:** In the log, `nhanes_spine <- read_csv(nhanes_path, show_col_types = FALSE)` printed nothing, while `read_csv("examples/nhanes-equity/data/nhanes_equity_v6.csv", show_col_types = FALSE)` printed a tibble. Break down what differs between the two lines, and point out what is the same.
    - **A:** Both lines load the same dataset: the path variable and the typed string are the same value, because R just substitutes the variable. The difference is the `<-` assignment. It takes everything on its right and saves it under the name on the left, so the result is stored silently in `nhanes_spine`. Without assignment, R has nowhere to keep the result, so it dumps it to the screen: a tibble of 105,626 × 18. Typing `nhanes_spine` afterwards printed the same tibble, and `nhanes_spine = read_csv(...)` showed that `=` does the same job as `<-`. *(01:10:29)*

## 8. `glimpse()` and data types

*01:12:46–01:18:32*

- **Q:** Follow a numeric column, say a grade or BMI column where someone typed the word "missing" instead of leaving cells blank, from data entry through loading to `glimpse()`. Where does the problem enter, what does `glimpse()` show, and why does it affect the whole column?
    - **A:** The problem enters at data entry. The word "missing" makes a visually clear note in a spreadsheet, but letters are not numbers. At loading, R assumes everything in a column shares one type, so it turns the entire column into characters, not just the cells that hold text. In `glimpse()`, a column you expect to show `<dbl>`, as `BMI` did, then shows `<chr>`, even though most of its values look like numbers. Daniel called that "a first line of something weird happening". Settings can force such values to missing, but the text may mean something, so you have to decide before analysing. *(01:17:34)*

## 9. Missing-value codes and the NHANES dataset

*01:23:50–01:28:06*

- **Q:** Distinguish three ways a value can be "missing" in a health dataset: `NA`, an empty string `""`, and a code such as 99 or 98. How does each arise, what does R do with it, and which one hides inside your numbers?
    - **A:** `NA` is R's actual missing value. R assigns it when a CSV cell is empty, and it says "I am missing". `""` is different: it is a character value with nothing in it, which may mean something else in your data. Codes like 99 (missing) or 98 (refused) come from interview surveys such as NHANES. A blank would be ambiguous about why the answer is absent, so the surveys keep that information as a number. R reads those codes as ordinary values, so a BMI of 99 sits among real BMIs and can also cause column-type mismatches. Only the codebook tells you what they mean, and it is your decision whether to recode them all to `NA` or keep the reasons. *(01:25:13)*

## 10. AI-style path finding: `file.exists()`, vectors and subsetting

*01:34:24–01:46:38*

- **Q:** Break down `candidate_paths[file.exists(candidate_paths)][1]` from the inside out, giving what each piece returned in the class's console.
    - **A:** `candidate_paths` is a character vector of two paths: `"examples/nhanes-equity/data/nhanes_equity_v6.csv"` and `"../../examples/nhanes-equity/data/nhanes_equity_v6.csv"`. `file.exists(candidate_paths)` returned `TRUE FALSE`. From the textbook folder the first path exists, but the second, which goes two folders up, does not. Putting those values inside square brackets acts as a logical mask that keeps only the `TRUE` items, leaving the first path. The final `[1]` pulls out one item, which guarantees a single path because `read_csv()` loads one CSV at a time. In Daniel's analogy, you call person one off the bus rather than taking the whole bus. *(01:43:44)*

## 11. Conditional checks with `if` and `stop()`

*01:46:38–01:50:50*

- **Q:** Trace the textbook's loading code for the case where neither candidate path exists. At which step does the failure first appear, and how does it travel to the error message?
    - **A:** `file.exists(candidate_paths)` would return `FALSE` for both paths, so the mask would keep nothing. Taking `[1]` of nothing gives `NA`. The class saw this behaviour when `candidate_paths[3]` returned `NA` instead of an error. `nhanes_path` would therefore be `NA`, `is.na(nhanes_path)` would be `TRUE`, and the `if` block would run `stop("Could not find examples/nhanes-equity/data/nhanes_equity_v6.csv")`. The custom error halts the code before `read_csv()` runs. Daniel said this explicit message is far clearer than a generic "file not found", and it tells an LLM exactly where to look. *(01:38:57)*

- **Q:** Differentiate the outcomes of four lines from the class's console: `stop("i have stopped")`, `if (is.na(nhanes_path)) {...}`, `if (FALSE) {stop("hello")}` and `if (TURE) {stop("hello")}`. What caused each result?
    - **A:** `stop("i have stopped")` always raises an error with your own message, printing `Error: ! i have stopped`. The `if (is.na(nhanes_path))` block printed nothing, because `is.na(nhanes_path)` was `FALSE` and the code in the curly braces is skipped unless the check is `TRUE`. `if (FALSE) {stop("hello")}` does nothing for the same reason. `if (TURE)` failed with `object 'TURE' not found`. The typo meant R never reached the condition: it looked for a variable named `TURE`, which doesn't exist. *(01:49:28)*

## 12. Provenance, versions, and RDS files

*01:50:50–01:56:55*

- **Q:** Break down the documentation Daniel said a dataset needs (its local path, its source, and its version or download date). Which question does each record answer when your summary statistics from January differ in March?
    - **A:** The local path records where the file sits on your computer, so your code can load it. The source records where you got it. You can document it in code with `download.file()` and a URL, or in a text file or a `#` comment. The version or download date matters because publishers fix mistakes and recode variables, so the same survey wave can exist in several versions. Your code keeps the analysis steps the same, so when a January number differs in March, the version record lets you check whether the input changed. *(01:54:09)*

- **Q:** Set a CSV file and an RDS file side by side on several points: readability, speed, sharing, and what each can store.
    - **A:** A CSV opens in any text editor, where you see the commas, while an RDS file looks like boxes and symbols because it is R's binary memory representation of an object. RDS loads a little faster, but you cannot easily send it to someone or view it on the internet, so only R can really open it. A CSV can only hold a rectangular table. An RDS can store any R object, such as a single value or a fitted linear regression model with its coefficients, so others can make predictions without refitting. *(01:56:02)*

## 13. Survey weights, sampling and the limits of your data

*01:56:55–02:05:16*

- **Q:** Daniel treated survey weights and NHANES's sampling frame differently: one as "not necessarily a limitation", the other as "an actual limitation". Distinguish the two. How does each affect a claim about a population, and can each be fixed in the analysis?
    - **A:** Weights correct for groups that random sampling under-represents. They scale responses up or down against census data, so you can't take the values as-is when making population claims. If you ignore them, your model won't predict properly and your claims won't be accurate, but you can fix this by incorporating the weights. The sampling frame is different: NHANES covers civilian, non-institutionalised US residents, so it contains no one on military bases and no incarcerated people. No analysis can fix that, because the dataset never surveyed them; you would need a different survey, and you must not make claims about those groups. *(02:00:38)*

- **Q:** Break down the three collection problems Daniel gave (a rare disease, a stigmatised group, and a landline poll). Which part of the data-collection process does each distort, and how?
    - **A:** For a rare disease, a general-population sample contains too few cases to generalise, so you should look for a dataset that targets people with that disease. For a stigmatised group, people may not answer the door, for example when the surveyor wears a law-enforcement-style uniform, so the group ends up under-represented. A landline poll distorts who can be reached: few people have landlines now, so the average respondent age might be in the seventies. In each case the bias comes from how the data were collected, which is why Daniel said you should look for limitations yourself rather than overclaim. *(02:04:17)*

## 14. `summary()` and communicating results

*02:05:16–02:10:30*

- **Q:** Separate the `Cycle` and `BMI` blocks of `summary(nhanes_spine)`. What does each line tell you, which value calls for a check, and why is this whole output still not a result?
    - **A:** `Cycle` is a character column, so it shows counts rather than arithmetic. `N.unique` is 11, `N.blank` is 0, and `Min.nchar` and `Max.nchar` are both 9, so every value has nine characters and nothing is blank. `BMI` is numeric, so it shows a minimum of 7.99, a median of 24.90, a mean of 25.65, a maximum of 130.21 and 9356 `NAs`. Daniel called the 130.21 maximum "really terrifying": it could be real or a typing error, so it needs checking. The output is fine for exploratory work, but it answers no research question, and reporting it raw means your audience can't make sense of it. *(02:07:14)*

## 15. The activity card: choosing and documenting a dataset

*02:10:30–02:17:40*

- **Q:** Break down the activity card's fields (source and access, licence, geography and time, and variables). What does each one control about what you can later do or claim with the dataset?
    - **A:** Source and access record where the data came from and how you got it. The licence controls whether you may use the data at all. Free to download does not mean free to use: a non-commercial licence forbids use inside, for example, an insurance company. No licence does not make a dataset fair game either; outside a classroom you are rolling the dice. Geography and time set how broadly you can talk about your findings. Variables are chosen by starting from a research question, using the codebook, and checking which variables published papers used, rather than feeding a model all of the hundreds of columns. *(02:11:56)*

---

- prompt: prompt-recall-4-analyze.md @ a4a33f4
- prompt-hash: 1fe17cd65a6c
- model: claude-opus-5-5 (requested: opus)
- backend: claude
- inputs: transcript-plaud.md, history.R, R-console.txt
- notes-input: notes-class-main--claude-opus-5-5.md @ 89658ca3959e
- generated: 2026-12-02
