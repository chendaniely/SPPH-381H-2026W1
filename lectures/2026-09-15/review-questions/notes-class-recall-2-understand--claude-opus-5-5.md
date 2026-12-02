# Reading R code and loading the NHANES data: review questions, tier 2 — Understand

Date: 2026-09-15

Instructor: Daniel Chen

*Tier 2 of 5: Understand. Explain each answer in your own words before you read it; tier 1 (Remember) covers the facts, tiers 3 to 5 put them to use.*

## 1. Welcome and the course philosophy

*00:00:00–00:04:41*

- **Q:** Why does this course put more weight on reading code than on writing it?
    - **A:** Models such as Claude and the GPT models now write code well, so writing code has become cheap. The hard part is now dealing with everything these AI tools produce. Most of the time you would have spent typing code now goes into reading code or plans. *(00:02:53)*

- **Q:** Why should a prompt to an AI assistant say what you do *not* want, as well as what you want?
    - **A:** You can simply tell an LLM to "analyze this dataset", but you get much better results when you guide it. That guidance covers both what you want to see and what it should not do: "do it this way, and don't do that". Giving that guidance takes subject knowledge, which is where knowledge transfer comes in. *(00:03:46)*

- **Q:** Explain the course's main thesis, "just because code runs doesn't mean the code is correct", in terms of how coding with AI works.
    - **A:** An AI tool can produce code that runs from top to bottom, but running is not the same as doing the right thing. Writing code is now the easy part. Your job is to read the output and judge it, and to steer the model through English prompts. *(00:04:41)*

- **Q:** How does working with AI change what you type during coding?
    - **A:** You end up typing more English prose than code, such as instructions and constraints for the model. Daniel described this as the likely nature of coding over the next few years. *(00:03:46)*

## 2. Course structure and the course website

*00:04:41–00:07:05*

- **Q:** Why does the course end in a presented project rather than just working code?
    - **A:** Code that produces a plot or a summary table is not useful if you can't present it in some form. The milestone project is set up to make that point. *(00:04:41)*

- **Q:** Why is the course work split into individual work first and group work later?
    - **A:** You first work on your own so you learn how to do the mechanics yourself. Then you form groups of three or four and work on the milestone project for the rest of the course. *(00:04:41)*

- **Q:** Why are the course materials on the textbook website instead of Canvas?
    - **A:** The website is not behind Canvas, so you don't need to log in anywhere to read it. It is also built with the same tools you will learn in the course, so it shows the kind of thing you will be able to make yourself. *(00:05:38)*

## 3. Week-zero setup, deadlines and the workspace

*00:07:05–00:13:00*

- **Q:** Why does the course ask every student to apply for the GitHub Student Pack?
    - **A:** The pack gives students credits for many tools that normally cost money, and the course relies heavily on those credits. That is why you shouldn't have to pay for anything. *(00:08:04)*

- **Q:** Why do assignments fall due on Monday at 4 p.m. when the class meets on Tuesday?
    - **A:** The Monday deadline leaves time to collect everyone's homework before class. *(00:09:58)*

- **Q:** Why is missing a single individual assignment not a disaster in this course?
    - **A:** Only your best four of six individual assignments count. If you miss one, it just gets dropped, so you can take the zero. *(00:09:58)*

- **Q:** Why does group work not begin until about a month into the course?
    - **A:** The slow step is getting through the Git chapter, which is needed for collaboration. The class needs that time, but everyone still needs to set up their accounts now. *(00:09:58)*

- **Q:** Why does nothing need to be installed on your own computer for this course?
    - **A:** All the work happens in the health data science workspace. You fork the repository, click Code, then Codespaces, and create a codespace on `main`. Everything should already be set up there, and you upload your datasets into it. *(00:11:52)*

## 4. Protecting data when you work with AI

*00:13:00–00:15:43*

- **Q:** Why would accidentally pasting a row of the course datasets into an AI model probably do no harm, when doing the same at a hospital would be a problem?
    - **A:** The current course datasets are public, so a row does not contain personal patient information. A hospital dataset can hold individual patient identifiers. There a single row can represent a real person, which is not good. *(00:13:42)*

- **Q:** How can you get an AI model's help with your data without giving it a real row?
    - **A:** Describe the data instead: tell it your variable's name and give some examples of what it contains. That gives the model enough to help without exposing anyone's record. *(00:13:42)*

- **Q:** Why is asking an AI to generate a fake dataset with your columns useful?
    - **A:** The fake data doesn't need to match your real distributions, because it only exists so you can run code. Since it represents no one, you *can* paste its rows into a prompt and ask how to solve your problem without worrying about real information. You can tweak it in Excel if your use case needs more. *(00:14:38)*

## 5. What the course expects, and why R

*00:16:00–00:18:42*

- **Q:** What does the course expect from you in its first weeks, and what will typing code from scratch look like over time?
    - **A:** The goal is to be comfortable looking at code. Code will be broken down almost word by word and linked to what is happening on your computer, so it becomes less scary to read. Typing from scratch may come later, but being able to read code is "essentially good enough" at the start. *(00:16:00)*

- **Q:** Why is it sensible to keep the dataset you pick today for the rest of the course, even though you may change it?
    - **A:** You will put a lot of work into figuring out what is in it, so you might as well keep it. Picking one dataset doesn't trap you, because in group work you can still learn from classmates' datasets. *(00:16:53)*

- **Q:** Why is reading code in a language you can't write still useful?
    - **A:** In real work you will usually meet several languages. Daniel reads JavaScript that he couldn't write from scratch, because enough carries over from what he already knows to follow what's going on. That is the reading level the course aims for. *(00:17:51)*

## 6. Lecture recordings and AI-generated summaries

*00:18:42–00:24:17*

- **Q:** Why does the instructor repeat questions asked from the audience?
    - **A:** The voice recorder usually can't pick up a question asked from the audience. Repeating it gets the question into the transcript that the summaries are built from. *(00:19:35)*

- **Q:** How can a student use the headings of an AI-generated lecture summary as a self-check?
    - **A:** Read a heading, such as "repository setup and cloning", and think about what it entails and what words you expect to see. If you can't, that topic is something to look up in the textbook. Daniel's master's students learn concepts this way. *(00:20:28)*

- **Q:** Why does the instructor plan to let the class build the summary prompt together?
    - **A:** It is a hands-on example of tweaking an LLM's behaviour. Once Git is covered, the class can suggest changes, and Daniel will rerun all the summaries. The result is a prompt for summarising a technical course that you could adapt for your other UBC courses. *(00:21:23)*

- **Q:** Why might lecture summaries appear about a day after class?
    - **A:** Daniel teaches from 8 a.m. until about 5:30 p.m. without really stopping. He processes everything the next day, so things may arrive on a one-day delay. *(00:23:19)*

## 7. R, the tidyverse, and loading packages with `library()`

*00:24:17–00:32:30*

- **Q:** Why are people in public health and related fields switching from SAS to R?
    - **A:** R is a free, open-source language. You can do the same data analysis that SAS and similar tools do without paying for anything. *(00:25:16)*

- **Q:** Why is R easier than Python to set up, especially for teaching?
    - **A:** There is essentially one way to install R, but many ways to install Python. With Python, an instructor has no idea what happens when a student types `python`. R is more likely to just work without caveats. *(00:26:08)*

- **Q:** What does the tidyverse add, given that R can already analyse data on its own?
    - **A:** R can analyse data right out of the box. Hadley Wickham's tidyverse, started around 2012, is a collection of tools that makes data-analysis code easier and more consistent to write. *(00:28:03)*

- **Q:** Explain what `library(tidyverse)` does, and compare it with the equivalent in other languages.
    - **A:** `library` is R's "load it up" command, so `library(tidyverse)` loads the tidyverse collection of tools. Every language has such a line near the top of the code: `import` in Python and JavaScript, and `include` in C++. *(00:28:58)*

- **Q:** What do the parentheses after a function name like `library` mean?
    - **A:** `library` is a function, a named command. The parentheses hold its inputs, so `library(tidyverse)` passes one input, the package name. Loading another package takes another `library()` call on its own line. *(00:28:58)*

- **Q:** Why do languages make you load tools explicitly instead of loading everything at startup?
    - **A:** Loading everything would make the language slow to start, like waiting for a computer to reboot every time you open it. Instead, the language starts quickly and you tell it what you actually need. Some packages, like the tidyverse, also aren't installed by default. *(00:30:51)*

- **Q:** Why is loading a shared function as a package better than copy-pasting it into each file?
    - **A:** If you copy a function into five files, every change has to be made in five or six places, and you have to remember them all. Loading it as a package means one change applies everywhere it is used. Daniel called this a form of automation. *(00:31:45)*

## 8. Files, folders and the working directory

*00:32:30–00:37:15*

- **Q:** Why do you need to understand folder structure to code, even if you normally find files by search?
    - **A:** The computer needs to know exactly where a file is. Even a Downloads folder sits at the end of a sequence of folders, such as C drive, Users, your username, Downloads on Windows. You have to give that sequence in code rather than click a shortcut. *(00:33:36)*

- **Q:** What is a working directory, and why can two of your assignments have different ones?
    - **A:** The working directory is the folder R treats as its starting point when you run code. Each assignment lives in its own folder, so the starting point differs between assignments. As a result, the addresses to your data files differ too. *(00:35:19)*

- **Q:** Why can R report "file or folder not found" for a file you can see and open in Excel?
    - **A:** The file exists, but the address you gave starts from the wrong place. The computer follows the address from its starting point, so if that starting point is wrong, it can't find the file. *(00:36:16)*

- **Q:** Explain the Google Maps analogy for file paths.
    - **A:** Directions like "walk 500 metres, turn left" lead to very different places depending on whether you start at ESB or the Nest. A path is that same sequence of turns, so it only works from the correct starting point, the working directory. *(00:36:16)*

## 9. Data file formats: CSV, TSV and fixed-width

*00:37:15–00:42:28*

- **Q:** Why are CSV files so common for sharing health data?
    - **A:** A CSV is a plain-text file with commas between the columns. Every computer can open one without installing anything, whatever program you use, so it is very portable. *(00:38:08)*

- **Q:** How does an Excel file differ from a CSV in portability?
    - **A:** An Excel file needs a special tool that can read it, which is a barrier. A CSV can be opened by any program, even on a computer where nothing has been installed. *(00:37:15)*

- **Q:** What is the downside of CSV files?
    - **A:** CSVs can get very big. With millions of rows they can be slow to load. *(00:38:08)*

- **Q:** Why might a dataset be stored as a TSV (tab-separated values) instead of a CSV?
    - **A:** The data themselves may contain commas, which would be confused with the separators between columns. The easiest fix is to separate columns with a tab character instead. A tab looks like a wide space but is a distinct character. *(00:39:07)*

- **Q:** How does a fixed-width file mark its columns, and why does that remove separator problems?
    - **A:** Each column is a range of character positions, for example positions 1 to 5 for the ID and 6 to 20 for the name. It doesn't matter whether a value contains a tab or a space, only the position counts. Such files often come out of machines, which follow rigid patterns. *(00:40:06)*

- **Q:** What does `..` mean in a file path such as `"../../examples/nhanes-equity/data/nhanes_equity_v6.csv"`?
    - **A:** Two dots means "go one folder back" from the starting point, like clicking a back button. Two of them go back two folders before going into `examples` and down to the file. *(00:41:58)*

## 10. Reading a CSV with `read_csv()`

*00:42:28–00:45:48*

- **Q:** Why does the tidyverse provide `read_csv()` when base R already has `read.csv()`?
    - **A:** The tidyverse doesn't want to overwrite an existing built-in function. It uses a different name, with an underscore, for its own version. Either way, the name signals a function that you give a CSV file and that loads it as a dataset. *(00:42:28)*

- **Q:** Why does the class code store the file's path in the variable `nhanes_path` instead of typing it inside `read_csv()`?
    - **A:** A variable lets you reuse the path in several places. It also stops a line of code from getting very long with a giant block of text. `read_csv()` looks up the variable and uses its value. *(00:43:25)*

- **Q:** How does `show_col_types = FALSE` change what `read_csv(nhanes_path, show_col_types = FALSE)` does?
    - **A:** Extra arguments, separated by commas, change how a function behaves. `show_col_types` controls something that is normally shown, and setting it to `FALSE` turns it off. The data are still loaded. *(00:44:21)*

## 11. Looking at a CSV by hand, and why to stop using Excel for analysis

*00:45:48–00:51:30*

- **Q:** When you open `nhanes_equity_v6.csv` in a text editor, how can you tell where one column ends and the next begins?
    - **A:** A literal comma separates them. The first row reads cycle, comma, BMI, comma, weight, which look like column names. In the second row, `1999-2000` is the cycle and `14.9` is the BMI. *(00:47:18)*

- **Q:** How does a spreadsheet program display a CSV file as columns?
    - **A:** It finds each comma and splits the line there, so values go into column A, column B, and so on. That is why you can view a CSV in Excel without needing an `.xlsx` file. *(00:48:14)*

- **Q:** Why are Excel files with several sheets harder to work with in code than CSV files?
    - **A:** To load one sheet, code needs both the file and the sheet name, and you have to find and type the sheet name correctly. If each sheet is its own CSV, you know what to load just from the file name. The data stay flat, transparent and easy to find. *(00:49:12)*

- **Q:** Why is colour-coding cells in a spreadsheet a way of losing information?
    - **A:** Formatting such as green for good grades and red for poor ones isn't encoded in the data. When you load the file into code, the colours and their meaning are gone. *(00:50:08)*

- **Q:** Why do one-off calculations typed beside your data in a spreadsheet contaminate the dataset?
    - **A:** When the file is loaded, that stray number counts as part of its row. The dataset suddenly gains a confusing mystery value and a lot of missing values. This is why data analysis gradually moves out of Excel. *(00:50:08)*

- **Q:** What role does Excel keep once you analyse data in code?
    - **A:** Excel is still useful for entering and viewing data. As an analysis tool you start leaving it, because stray calculations cause problems when you load the data into code. *(00:51:03)*

## 12. Running `library(tidyverse)` live: typos, red text and conflicts

*00:58:47–01:08:37*

- **Q:** What does the error `there is no package called 'tidytidy'` after `library(tidytidy)` most likely mean, and what should you check first?
    - **A:** It means R found no package with that name, and here the cause was a typo for `tidyverse`. When something "doesn't exist", first make sure you typed it correctly. For beginners, a typo is probably the most common mistake. Daniel spells things out letter by letter for this reason. *(01:00:11)*

- **Q:** Why doesn't red text in the R console always mean you did something wrong?
    - **A:** R also prints some routine messages in red, including ones that say things worked. The tidyverse loading message, with its ✖ symbols, is red but not an error. Most red text is a problem, but some is just R telling you something is happening. *(01:00:11)*

- **Q:** Why does one line, `library(tidyverse)`, print a whole list of packages?
    - **A:** The tidyverse is a meta-package: a package that contains sub-packages and has to load all of them. The message lists everything it just loaded, showing how much happens under the hood. *(01:01:05)*

- **Q:** Interpret the conflicts line `dplyr::filter() masks stats::filter()`.
    - **A:** R already has a built-in `filter` function. Loading the tidyverse loads `dplyr`, which also has one. In R, the last thing loaded takes precedence, so from then on `filter` means the `dplyr` version, which has "clobbered" the older one. *(01:05:46)*

- **Q:** Why add "please write it in tidyverse syntax" to a prompt for R code?
    - **A:** R code can be written in several styles. A model might answer in base R, for example to subset a dataset, and that notation looks very different from what you learned in class. Unfamiliar notation is your cue to re-prompt for tidyverse. Sometimes you'd want the opposite, base R, to avoid installing many packages. *(01:01:59)*

- **Q:** Why might AI-written code start with `library(readr)` and `library(dplyr)` instead of `library(tidyverse)`?
    - **A:** It loads only the pieces it needs, `readr` to read data and `dplyr` to work with it, instead of the whole collection. Which version you get from a similar prompt is random LLM variation. *(01:03:50)*

- **Q:** Why do coding agents depend on what code prints to the screen?
    - **A:** A model doesn't keep a live R session, so it doesn't remember a variable or dataset it loaded. The only way it learns what happened is by running code that prints something, such as the first five rows. That is why informative printed messages are useful to these models. *(01:06:45)*

## 13. Assignment and printing the data

*01:08:37–01:12:46*

- **Q:** How does R use the variable `nhanes_path` when it runs `read_csv(nhanes_path, show_col_types = FALSE)`?
    - **A:** It substitutes the variable's value, the path string, where the name appears and then runs the code. The result is exactly as if you had typed the string there yourself: a copy and replace. *(01:08:37)*

- **Q:** Why can shorter lines of code be easier to read?
    - **A:** Books aren't super wide, because shifting your eyes sideways is a lot of work. Saving things as variables shortens lines, so you read more down the page and your eyes don't jump sideways. *(01:09:38)*

- **Q:** Why did `read_csv("examples/nhanes-equity/data/nhanes_equity_v6.csv", show_col_types = FALSE)` print the data, while `nhanes_spine <- read_csv(nhanes_path, show_col_types = FALSE)` printed nothing?
    - **A:** Both loaded the dataset. The first had no assignment, so R dumped the result to the screen. In the second, `<-` takes everything on the right and saves it under the name on the left, so nothing is printed. *(01:10:29)*

- **Q:** How do `<-` and `=` compare for assignment in R?
    - **A:** `<-` is R's assignment operator and a quirk of the language. Daniel finds that getting used to quirks like this helps you think in the language, and it's how most people write R. If it bothers you, `=` does the same thing: `nhanes_spine = read_csv(nhanes_path, show_col_types = FALSE)`. *(01:11:24)*

- **Q:** Why is `glimpse()` useful in GitHub Codespaces in particular?
    - **A:** Some data science tools let you click a dataset and see a mini spreadsheet view. Codespaces doesn't have those features built in. `glimpse()` gives you a look at the data without opening a spreadsheet. *(01:12:46)*

## 14. `glimpse()` and data types

*01:12:46–01:18:32*

- **Q:** Interpret the line `$ Cycle <chr> "1999-2000", ...` from `glimpse(nhanes_spine)`.
    - **A:** `Cycle` is the column name. `<chr>` means it stores characters, regular words or text. Then come its first values, which are in quotes as the visual cue for text. *(01:12:46)*

- **Q:** What does `<dbl>` mean for the `BMI` column, and how does it differ from an integer?
    - **A:** `dbl` (double) is a number with a decimal component; R stores most numbers this way by default. An integer has no decimal component, so it takes slightly less memory. Treating everything as a double means you don't have to worry about how big a number is. Forcing integers only matters when memory is tight for a very large dataset. *(01:14:42)*

- **Q:** Why should every value in a column share the same data type, while a row can mix types?
    - **A:** A row can hold numbers and text side by side, but you expect everything within a column to be the same kind of thing. The computer assumes this too. For example, a column of grades should be all numbers so you can average them. *(01:16:37)*

- **Q:** Why is a column you expected to be numeric showing up as `<chr>` a warning sign?
    - **A:** It means a value somewhere in that column is not a number. A typical case is typing the word "missing" instead of leaving a cell blank. The computer still has to load the column, so it turns everything into characters. That is usually the first sign that something weird is happening in the dataset. *(01:17:34)*

- **Q:** Why shouldn't you always just tell R to treat non-numbers in a numeric column as missing?
    - **A:** Settings exist that do exactly that, and sometimes you want it. But the text might actually mean something else, so you have to be mindful before throwing it away. *(01:17:34)*

## 15. File and folder names for coding

*01:18:32–01:20:53*

- **Q:** Why do capital letters in folder names cause trouble once you work in code?
    - **A:** You have to type the path exactly, and `examples` with a lowercase e is a different folder from `Examples` (Macs are the exception). If you get `Data` instead of `data` wrong, the computer won't find the file, even when your starting point is correct. *(01:18:32)*

- **Q:** Why do people who code a lot use all-lowercase names with dashes or underscores, as in `nhanes_equity_v6.csv`?
    - **A:** Capitals and spaces make paths hard to type correctly, and spaces become problematic in code. When you work through code, you care about loading a dataset easily, not about folder names looking pretty. *(01:19:28)*

- **Q:** Summarise the steps the class used to load a dataset from a file.
    - **A:** Find where the file is and navigate to it by typing out the folders, separated by slashes, from the starting point. Then call a function that takes that path and loads the dataset. *(01:20:23)*

## 16. `dim()`, function names, and `NA`

*01:20:53–01:23:50*

- **Q:** Interpret the two numbers that `dim(nhanes_spine)` returns, and explain the function's name.
    - **A:** The first number is the number of rows and the second is the number of columns (18 here). `dim` is short for dimension, from the mathematical idea of a matrix's dimensions. It has nothing to do with dimming a light. *(01:21:23)*

- **Q:** Why is it worth learning where a function's name comes from, rather than relying on the LLM?
    - **A:** Knowing what the authors had in mind, such as dim meaning dimension, makes the code make sense the second time you read it. Daniel goes down that rabbit hole because it helps him recognise functions later. *(01:21:23)*

- **Q:** How does `NA` differ from an empty text value `""` in R?
    - **A:** `NA` says "I am missing". `""` is a character value that has nothing in it. They are different concepts, and in your data an empty string might represent something other than "no information". *(01:23:17)*

## 17. Missing-value codes and the NHANES dataset

*01:23:50–01:28:06*

- **Q:** Why do interview-based surveys like NHANES use codes for missing values instead of leaving answers blank?
    - **A:** A blank is ambiguous. It could mean the question didn't apply, the interviewer didn't ask, or the person refused to answer. Codes keep that information as the survey goes from qualitative answers to quantitative data. *(01:24:16)*

- **Q:** Why can a value such as `99` in a health survey be a missing value rather than a real number?
    - **A:** Surveys often use codes such as 99 for missing and 98 for refused. A BMI of 99 makes no sense, which is a cue that something is odd, and the codebook tells you what the code means. *(01:25:13)*

- **Q:** Why might a researcher not simply recode every missing code to `NA`?
    - **A:** Depending on your study, you may care *why* a value is missing, for example missing versus refused. The researcher decides what to do with the 99s and 98s. *(01:25:13)*

- **Q:** How can missing-value codes explain a mismatch in a column's type or a value that makes no sense?
    - **A:** Coded values sit in the data alongside real ones. They can produce numbers that don't make sense, like a BMI of 99, or a column type you didn't expect. *(01:26:09)*

- **Q:** Why is NHANES often used as a baseline or reference dataset?
    - **A:** It is a national cross-sectional survey run by the US CDC. Its sampling methods let a smaller sample support conclusions about the larger population. Comparing groups, such as rural and city life, requires adjusting for other baseline differences, and datasets like this serve that purpose. *(01:27:06)*

- **Q:** How does an individual-level dataset differ from an aggregate one?
    - **A:** In the class NHANES dataset, each row represents one person. In aggregate data, values are summarised over groups such as census regions. *(01:27:06)*

## 18. AI-style path finding: `file.exists()`, vectors and subsetting

*01:34:24–01:46:38*

- **Q:** Why does AI-written loading code check several candidate paths with `file.exists()`?
    - **A:** A model writing code doesn't have access to the files and folders on your computer. It has to find out where things are, so it writes code to test whether each candidate location exists. *(01:35:08)*

- **Q:** How does a vector such as `candidate_paths` differ from a list in R?
    - **A:** A vector is like a list in which every item has the same data type, so `candidate_paths` is a character vector. A true R list can store mixed types. *(01:40:54)*

- **Q:** Why are a data frame's columns often called vectors?
    - **A:** All values in a column are expected to have the same type, which is what makes something a vector. The term comes from R's maths and statistics background, where you can do vector maths on such things. *(01:41:50)*

- **Q:** What happened when the class ran `candidate_paths[3]` on a two-item vector, and how does that differ from some other languages?
    - **A:** R returned `NA` instead of an error. Some other programs would throw an error when you ask for an item that doesn't exist. *(01:41:50)*

- **Q:** Explain how `candidate_paths[file.exists(candidate_paths)]` keeps only the path that exists.
    - **A:** `file.exists(candidate_paths)` returned `TRUE FALSE`. Putting those TRUE/FALSE values in square brackets acts as a filter, or mask: items marked `TRUE` come back and the rest are dropped. The same idea filters data, such as keeping people "older than 18". *(01:42:50)*

- **Q:** Why does the code add `[1]` to the result, even though only one path matched?
    - **A:** The result is still a container, even with one item, just as you'd call person one off a bus rather than take the whole bus. In principle more than one file could match, and `read_csv()` loads only one CSV at a time. Taking item one guarantees a single path. *(01:43:44)*

- **Q:** Why is it useful that `read_csv()` can take a computed expression, such as `read_csv(candidate_paths[file.exists(candidate_paths)][1])`, instead of a fixed path?
    - **A:** The expression evaluates to the path string, so code can work out which file to load. With one file per year, for example, you could filter for the files from the 2010s. This is hard to do in a spreadsheet program. *(01:44:42)*

## 19. Conditional checks with `if` and `stop()`

*01:46:38–01:50:50*

- **Q:** What does `stop()` do, as in `stop("i have stopped")`?
    - **A:** It creates an error with your own message wherever you put it, so R printed `Error: ! i have stopped`. The loading code uses it to raise a custom error saying it could not find the NHANES file. *(01:47:33)*

- **Q:** Explain how `if (is.na(nhanes_path)) { stop(...) }` decides whether to raise its error.
    - **A:** It is a conditional statement. The block in curly braces runs only if the check returns `TRUE`, meaning no path was found. If the check is `FALSE`, R skips the block and keeps going. *(01:48:30)*

- **Q:** Why did running the `if (is.na(nhanes_path))` block, and `if (FALSE) {stop("hello")}`, print nothing?
    - **A:** `is.na(nhanes_path)` returned `FALSE` because a path was found. With a `FALSE` check, everything inside the braces is skipped, so nothing ran. Only a `TRUE` check would run `stop()`. *(01:49:28)*

- **Q:** Why do LLMs write so much checking code with custom error messages?
    - **A:** When their code errors, the specific message gives them a hint about exactly where to look and what to correct. For you, a clear message like "could not find" a named file is far more useful than a generic "file not found". Writing such tests is a good habit. *(01:50:28)*

- **Q:** Why is using AI not an excuse for submitting code full of checks you can't explain?
    - **A:** Daniel sees student code full of such checks and concludes the student didn't learn anything. You still need to understand why each piece of code is there. *(01:49:28)*

## 20. Provenance, versions, and RDS files

*01:50:50–01:56:55*

- **Q:** How does a dataset's provenance differ from its local path, and why document provenance?
    - **A:** The local path is where the file sits on your computer. Provenance is where you got the data from, its source. Documenting the source is important for research and reproducible work. *(01:51:23)*

- **Q:** Why is using `download.file()` with the source URL a good way to record provenance?
    - **A:** The code itself then documents exactly where the dataset came from. When a source needs a login, you can instead record it in a separate text file or a code comment beginning with `#`. *(01:52:19)*

- **Q:** Why is knowing the survey wave not enough, and why record the download date or version?
    - **A:** Publishers find mistakes or recode variables and update the public data, so one wave can exist in several versions. Summary statistics from January might differ in March. Your code keeps the steps the same, but you also need to document the inputs so you can tell why a number changed. *(01:54:09)*

- **Q:** How does an RDS file compare with a CSV file?
    - **A:** An RDS file saves R's binary in-memory representation of an object, so it loads a bit faster. But you can't open it in a text editor, where it looks like boxes and symbols. It isn't easy to send to someone or view online, because only R can load it. *(01:55:05)*

- **Q:** Why are RDS files used to save fitted models?
    - **A:** An RDS file can store any R object, not only rectangular data frames: a single value or a whole model. You can save a fitted linear regression with its coefficients. Someone else can then make predictions without the dataset and without refitting. *(01:56:02)*

## 21. Survey weights, sampling and the limits of your data

*01:56:55–02:05:16*

- **Q:** Why do survey datasets include a weight column?
    - **A:** Random sampling produces fewer responses from small groups, such as a minority group, simply because there are fewer of them. Weights, worked out from census data, multiply those results so they are on par with the rest of the population. This lets you make claims about it. *(01:58:46)*

- **Q:** Why does ignoring the survey weights undermine an analysis of NHANES?
    - **A:** To make claims about the population, you have to incorporate the weights, because they up- and down-sample responses to match the census. If you fit a model without them, it won't predict properly and your claims won't be completely accurate. *(01:59:43)*

- **Q:** Why can't NHANES be used to make claims about incarcerated people or people on military bases?
    - **A:** NHANES samples civilian, non-institutionalised people in the United States. Military and incarcerated people are never surveyed, so the data say nothing about them. A comparison with those groups would need a different survey. *(02:00:38)*

- **Q:** Explain what the iPhone-ownership example shows about generalising from a sample.
    - **A:** A proportion of about 68% from one class may describe that section, and maybe all the course's sections. It becomes harder and harder to defend for all of UBC, Vancouver, Canada or the world, because only that classroom was surveyed. Report the limits rather than overclaim. *(02:01:32)*

- **Q:** Give an example from class of how the way data are collected can bias who is represented.
    - **A:** Immigrants may not open the door to someone in a law-enforcement uniform, so they can be underrepresented. Polls done by landline reach mostly older people, since few others have landlines. For a rare disease, you need a dataset that targets those patients, not a general-population survey. *(02:04:17)*

- **Q:** Why is it your job to find your dataset's limitations, even for a free, public government dataset?
    - **A:** Free and public doesn't mean good, and every dataset has problems. It is better to find a limitation yourself than to overclaim and have someone else show your work is invalid. *(02:05:16)*

## 22. `summary()` and communicating results

*02:05:16–02:10:30*

- **Q:** Interpret the `summary(nhanes_spine)` output for `Cycle`: `N.unique: 11`, `N.blank: 0`, `Min.nchar: 9`, `Max.nchar: 9`.
    - **A:** N means a count, so there are 11 unique cycle values and no blanks. The minimum and maximum number of characters are both 9, so every response is nine characters long, like `1999-2000`. *(02:06:16)*

- **Q:** How should you read the maximum BMI of 130.21 in the `summary()` output?
    - **A:** Daniel called it "really terrifying". It could be a real person, or someone could have typed something wrong, so it is worth questioning. The mean of 25.65 and the median of 24.90 describe the typical values. *(02:07:14)*

- **Q:** Why should raw output like `summary(nhanes_spine)` never be reported as a result?
    - **A:** Results need to be understandable to the general public, and raw output shows no effort to make them presentable. It also doesn't say what question you were answering or what to look at. If your audience can't make sense of your numbers, you've wasted your time. *(02:08:14)*

- **Q:** When is raw `summary()` output acceptable, and why is code that runs correctly still not enough?
    - **A:** It is fine for exploratory work, such as quickly answering a group-mate who asks for an average. But you wrote the code for a specific reason, so you have to write up and present the result so it can do something. That is why the course ends in a report and a presentation. *(02:09:10)*

## 23. The activity card: choosing and documenting a dataset

*02:10:30–02:17:40*

- **Q:** Why does a dataset's licence matter, even when you can download it for free?
    - **A:** Being able to access a dataset doesn't mean you can always use it. Many licences forbid commercial use, and using the data inside an insurance company counts as commercial. A company that ignores that risks being sued. Daniel had to confirm commercial-use rights for every dataset in his published textbook. *(02:11:56)*

- **Q:** Why is a dataset with no licence not automatically fair game?
    - **A:** In a classroom you won't get in trouble. At a company such as an insurer, using a dataset with no licence means you're rolling the dice on whether you're allowed to use it. *(02:11:56)*

- **Q:** Why start from a research question when picking variables from a dataset with hundreds of columns?
    - **A:** Your question doesn't need all the columns, only a subset. Starting from it lets you use the codebook to pick the relevant variables. Feeding everything into a machine-learning model doesn't tell you what the output means. *(02:14:43)*

- **Q:** Why check published papers when choosing variables for academic work?
    - **A:** A first pass through the codebook reflects only your own judgement. Reviewers may not agree that you used all the correct variables. Looking at papers that use the dataset or address the same question helps make sure those variables are included. *(02:14:43)*

- **Q:** Why does the activity card use variable names with no spaces and values in quotes?
    - **A:** The format is a middle ground between easy for the computer to read and easy for a human to read and enter. That balance matters because we now work with computers so much. *(02:15:38)*

---

- prompt: prompt-recall-2-understand.md @ a4a33f4
- prompt-hash: 11fa82d241b9
- model: claude-opus-5-5 (requested: opus)
- backend: claude
- inputs: transcript-plaud.md, history.R, R-console.txt
- notes-input: notes-class-main--claude-opus-5-5.md @ 89658ca3959e
- generated: 2026-12-02
