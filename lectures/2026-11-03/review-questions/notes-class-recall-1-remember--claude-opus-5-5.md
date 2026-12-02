# Refactoring a Quarto report into a dashboard prototype: review questions, tier 1 — Remember

Date: 2026-11-03

Instructor: Daniel Chen

*Tier 1 of 5: Remember. Answer each question before you read its answer; tiers 2 to 5 build on these.*

## 1. Course logistics: grades and dropped assignments

*00:01:13–00:02:37*

- **Q:** When were grades for all past homework assignments released?
    - **A:** In the ten minutes before class. *(00:01:13)*

- **Q:** What should you do if a late assignment shows a zero you didn't expect?
    - **A:** Tell the instructor. It wasn't graded because it was late, and it will be regraded. *(00:01:39)*

- **Q:** Does every homework assignment carry a grade?
    - **A:** No. A zero may simply mean that assignment isn't graded, so check which assignments, and which parts, actually count. *(00:02:01)*

- **Q:** How many of the graded assignments count toward your grade?
    - **A:** The best four out of six, so you effectively have two dropped assignments. *(00:02:30)*

## 2. What you are graded on in an AI-assisted course ([Overview](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/#overview))

*00:02:37–00:07:17*

- **Q:** Are you required to build a full-blown dashboard for this week's assignment?
    - **A:** No. The instructor demos some of it, and you can explore it on your own if you want. *(00:02:37)*

- **Q:** If you ask an AI for a Quarto dashboard that renders as HTML, what will it probably suggest instead of R or Python?
    - **A:** Something in pure JavaScript, which Quarto can handle. That is acceptable for this part of the assignment. *(00:03:31)*

- **Q:** What did the instructor call "the bare minimum" for a project?
    - **A:** Things working, such as having a working Quarto dashboard or report. *(00:04:29)*

- **Q:** List the kinds of data science artifact the instructor said are no longer enough on their own.
    - **A:** A document, a figure, a table, a dashboard, or a presentation slide deck. *(00:05:10)*

- **Q:** What is most of the grading about, especially for the final presentation?
    - **A:** Whether you can identify the whole process you went through, the decisions you made, why you made them, and what the limitations are. *(00:04:06)*

- **Q:** What situation did the instructor say you should be able to talk through your project in?
    - **A:** A job interview where you are asked, "What was the last project you've done? Tell me about it." *(00:04:29)*

- **Q:** Besides showing your understanding, what does explaining the details of your project let an interviewer assess?
    - **A:** Whether you actually did the work. *(00:06:30)*

- **Q:** Does using an AI or LLM for your work mean you can't discuss it in depth?
    - **A:** No. AI assistance is expected, and you should still be able to talk about your work in a deep and meaningful way. *(00:06:59)*

## 3. Plan for the session: dashboard prototypes and Codespaces limits ([Overview](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/#overview))

*00:07:17–00:09:29*

- **Q:** What is this week's topic: actual dashboards, or dashboard prototypes?
    - **A:** Dashboard prototypes. It is not an actual dashboard. *(00:07:17)*

- **Q:** What technical limitation in CodeSpaces stops a Shiny dashboard from working?
    - **A:** Ports. Port forwarding for a Shiny dashboard doesn't currently work, so students are not required to run one. *(00:07:28)*

- **Q:** Where did the dashboarding "detour" lecture come from?
    - **A:** From another course the instructor teaches that is purely about dashboarding. *(00:07:56)*

- **Q:** What was the last part of class set aside for?
    - **A:** Working through this week's homework with the LLM and fixing any setup problems. *(00:08:21)*

## 4. From exploration to refactoring, and how Shiny and JavaScript fit in ([What a Dashboard Is, and Three Pathways](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/dash01-overview-and-pathways.html))

*00:09:29–00:14:23*

- **Q:** What were the topics of last week and the week before?
    - **A:** Last week was tables. The week before was visualizations. *(00:09:38)*

- **Q:** What process do making tables and making visualizations together make up?
    - **A:** Exploratory data analysis. *(00:09:45)*

- **Q:** What is the technical term for modifying your code so that certain changes become easier to make?
    - **A:** Refactoring. *(00:09:53)*

- **Q:** Define Shiny as the instructor described it.
    - **A:** The package in R or Python that does dashboarding. *(00:12:41)*

- **Q:** What do you write as the code chunk engine to use Observable JS instead of R in a Quarto document?
    - **A:** `ojs`, in place of the `r` you are used to seeing. It means the interactive parts are written in JavaScript. *(00:13:00)*

- **Q:** Which language did the instructor call "the language of the internet"?
    - **A:** JavaScript. It usually handles interactivity in a web browser. *(00:13:36)*

- **Q:** What does Shiny do with JavaScript?
    - **A:** It writes the JavaScript for you, so you can stay in R or Python. *(00:13:53)*

## 5. Designing a dashboard: audience, question, one control, limitation ([From One Finding to a Prototype: The 1-1-1-1-1 Rule](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/dash02-from-eda-to-prototype.html))

*00:14:23–00:20:33*

- **Q:** Who did the instructor say your audience could be, at minimum?
    - **A:** Yourself. Even then, it is important to pinpoint who you are presenting to. *(00:14:53)*

- **Q:** List the two things to pin down before building a figure or dashboard.
    - **A:** Who you are presenting to, and what question you are trying to explore. *(00:15:17)*

- **Q:** How many pieces of interactivity should you start with?
    - **A:** One. You can add more as you go. *(00:16:34)*

- **Q:** What habit signals that a variable is a good candidate for a dashboard control?
    - **A:** Copying your code to look at different subsets of that variable. That suggests a dropdown, radio button, or something the user can type in. *(00:15:54)*

- **Q:** Which statistics did the instructor list for a summary table built with `summarize()`?
    - **A:** The count, average, minimum, maximum, and maybe the standard deviation of a variable. *(00:16:54)*

- **Q:** What was the one control in the class example, and what did it update?
    - **A:** Selecting different income groups, which updates the table. *(00:17:27)*

- **Q:** State the rule of thumb for building a dashboard or presentation.
    - **A:** Build it for at least one person, even if it's for yourself. *(00:17:53)*

- **Q:** What public health example did the instructor give of a limitation from looking at only one variable?
    - **A:** Income group and age may have an interaction effect as socioeconomic factors, so looking at only one is a limitation. *(00:19:41)*

## 6. Know your data before you prompt the AI

*00:20:33–00:23:25*

- **Q:** If you ask an LLM for summary statistics of BMI broken down by income group, what function should you expect in its code?
    - **A:** A group by. *(00:22:12)*

- **Q:** How many rows did the instructor say to expect for BMI summary statistics by income group?
    - **A:** About three. *(00:22:12)*

- **Q:** Which plot did the instructor suggest for a first look at the income group variable, and what would it show?
    - **A:** `ggplot` with `geom_bar`. It would show three groups plus a missing category. *(00:22:31)*

- **Q:** What warning did the instructor give about working with AI and your data?
    - **A:** Don't be passive. Knowing what to expect is how you check that the AI wrote the code correctly. *(00:22:50)*

## 7. The dashboard starter: filtering and dropping missing values ([Summary](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/dash03-starter-dashboard.html#summary))

*00:24:16–00:31:34*

- **Q:** Which file in the code space does this week's work start from, and what do you name your copy in the submission folder?
    - **A:** The dashboard starter file. You copy it into your submissions folder as `dashboard.qmd`. *(00:24:23)*

- **Q:** Which dataset does the dashboard starter use, and roughly how many rows does it have?
    - **A:** The NHANES dataset, with about 105,000 rows. *(00:25:24)*

- **Q:** Which ages does the starter's filter keep?
    - **A:** Ages 20 to 80, including both ends. *(00:26:13)*

- **Q:** What is the placeholder variable used in place of a hard-coded income value in the filter?
    - **A:** `selected_income`. *(00:26:53)*

- **Q:** Which two variables have their missing values dropped in the starter's filter?
    - **A:** BMI and cycle. *(00:27:16)*

- **Q:** Instead of dropping missing values in the filter, what argument can you use in the summary statistic call?
    - **A:** `na.rm = TRUE`. *(00:27:46)*

- **Q:** Where does the instructor sometimes handle missing values in his own code, and why?
    - **A:** In both the filter and the summary statistic, because he doesn't trust himself. *(00:29:32)*

- **Q:** What warning did the instructor give about handing a filtered dataset, saved as a CSV or Excel file, to someone else?
    - **A:** Tell them you dropped the rows with missing BMI and cycle. Otherwise they may think the dataset or table is complete when it isn't. *(00:28:52)*

- **Q:** Once you say you dropped missing values, what question will someone ask?
    - **A:** How many people were missing. *(00:30:21)*

- **Q:** Name one acceptable place to report the number of people missing.
    - **A:** A figure caption. *(00:31:09)*

## 8. Missing data in presentations, exclusion criteria and overclaiming

*00:31:34–00:37:53*

- **Q:** In an academic presentation, where should information about missing values be listed?
    - **A:** In the figure caption. *(00:32:59)*

- **Q:** What goes after the main presentation to hold extra analysis that may come up in questions?
    - **A:** An appendix of backup slides. *(00:33:28)*

- **Q:** For the BMI-by-cycle example, what three missingness counts would the instructor have ready?
    - **A:** How many are missing BMI, how many are missing cycle, and how many are missing both. *(00:34:15)*

- **Q:** What figure typically appears next to Table One in clinical trials papers?
    - **A:** A flow diagram of how many people were filtered out of the study at each step and why. *(00:35:15)*

- **Q:** What are the rules that decide who can be in a research study called?
    - **A:** Inclusion and exclusion criteria. You can even be too healthy, or too sick, for a study. *(00:35:08)*

- **Q:** Who can you make claims about from a study?
    - **A:** Only the population you actually did the research on. Here, nothing can be said about people under 20 or over 80. *(00:36:49)*

- **Q:** What must you check when an LLM writes or you review a caption?
    - **A:** That it isn't overclaiming the group being measured. *(00:36:31)*

## 9. Why captions and correctness matter more than running code

*00:37:53–00:40:37*

- **Q:** How did the instructor say people typically read a journal paper?
    - **A:** Figure to figure, starting with Table One, its title and caption. The text is read later, and papers are read multiple times. *(00:37:20)*

- **Q:** Do figures and figure captions count toward a research paper's word count?
    - **A:** No, so there is room to spell out the limitations clearly. *(00:38:01)*

- **Q:** What did the instructor say about getting code to run without an error?
    - **A:** It is essentially the default now and no longer the hard part. The work is checking whether it is actually correct. *(00:38:43)*

- **Q:** What did the instructor mean last week by "graded a little harsher"?
    - **A:** The code is expected to run, so everything around the code now has to be correct. *(00:40:14)*

## 10. Checking the number of cycles, and why `.groups = "drop"` appears ([Summary](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/dash03-starter-dashboard.html#summary))

*00:40:37–00:45:00*

- **Q:** Name two R functions the instructor mentioned for finding the number of unique values in `Cycle`.
    - **A:** `unique()` and `count()`. *(00:41:16)*

- **Q:** When asked how many unique cycles there were, did the LLM use R?
    - **A:** No. It read the CSV file directly and computed the unique values with its own non-R code. *(00:41:26)*

- **Q:** How many unique cycle values are there, so how many rows should the summary table have?
    - **A:** Eleven. *(00:41:59)*

- **Q:** What happened when the instructor asked the LLM to make the cycle calculation in R?
    - **A:** It wrote R code, and R gave the same answer of 11. *(00:43:08)*

- **Q:** In the starter's `summarise()` step, what does `n()` give?
    - **A:** The number of rows for each of the 11 cycles. The step also calculates the average BMI. *(00:43:50)*

- **Q:** Which function did the instructor use to write, instead of dropping groups inside `summarise()`?
    - **A:** `ungroup()`. *(00:43:59)*

- **Q:** What did the instructor warn can happen if you leave a data frame grouped after `group_by()`?
    - **A:** It stays in grouping mode, so a later calculation may accidentally be done by cycle. This "has bitten people in the past". *(00:44:33)*

## 11. Why a placeholder variable instead of grouping by everything ([Control](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/dash03-starter-dashboard.html#control))

*00:45:00–00:48:38*

- **Q:** How many rows would you get from grouping by both cycle and income group?
    - **A:** 33 (3 income groups × 11 cycles). *(00:45:38)*

- **Q:** How many rows and columns did the printed low income summary table have?
    - **A:** Eleven rows, and three columns: the cycle, the number, and the BMI. *(00:46:41)*

- **Q:** Instead of copy-pasting the code three times for the three income groups, what did the instructor do?
    - **A:** Pulled the filter value out and saved it to a variable, `selected_income`. *(00:47:31)*

- **Q:** Where should the values you keep changing live in your code?
    - **A:** In one place, separate from the complicated part of the code that does the calculations. *(00:48:09)*

## 12. Reading the validity check and adding more "knobs" ([Control](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/dash03-starter-dashboard.html#control))

*00:51:42–00:58:30*

- **Q:** How many values were in the full `IncomeGroup` column when the instructor printed it?
    - **A:** All 105,000, including missing values. *(00:53:06)*

- **Q:** In what order does sorting put the income groups in `available_income_groups`?
    - **A:** Alphabetically, not low, medium, high. *(00:53:47)*

- **Q:** What does the starter's check on `selected_income` test?
    - **A:** Whether the value you typed is one of the valid income groups in the list. *(00:54:13)*

- **Q:** What happens if you filter on income with a lowercase "l" in "low"?
    - **A:** You get an empty table, because the string matching is case-sensitive. *(00:54:27)*

- **Q:** What word is a telltale sign of the AI's input-checking code?
    - **A:** `if`. *(00:54:27)*

- **Q:** What did the instructor call code that checks its inputs and throws an error to stop on bad values?
    - **A:** Defensive programming. *(00:55:17)*

- **Q:** Why did the instructor guess AI tools often write these checks?
    - **A:** They are probably trained on R package code, which has a lot of testing checks. *(00:55:17)*

- **Q:** What did the instructor suggest if you don't understand why such checking code exists?
    - **A:** Copy-paste it into Copilot and have it explain. *(00:55:51)*

- **Q:** When the lower age bound was changed from 20 to 30, how did the first cycle's mean BMI change?
    - **A:** From 28.8 to 29.3, because the underlying data had changed. *(00:56:59)*

- **Q:** Which dashboard controls could these placeholders later become?
    - **A:** A dropdown of valid income groups, or a slider for the lower and upper bounds. *(00:57:59)*

## 13. Making the figure title follow the variable ([Visualization](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/dash03-starter-dashboard.html#visualization))

*00:58:30–01:04:55*

- **Q:** What does the dashboard figure plot?
    - **A:** Mean BMI by cycle, as a line with points at each value. *(00:59:24)*

- **Q:** What code makes the starter figure's title follow the selected group?
    - **A:** `title = paste("Mean BMI for", selected_income)`. *(01:00:39)*

- **Q:** If a codebook stores low income as the value 1, what would the title wrongly say?
    - **A:** "Mean BMI for 1". You may need to recode to readable text. *(01:01:06)*

- **Q:** What happened when `selected_income` was changed to middle income and the code was re-run?
    - **A:** The figure changed, and the title was correct. *(01:02:23)*

- **Q:** What is text typed literally into several places in your code called?
    - **A:** Hard-coded. *(01:03:12)*

- **Q:** What did the instructor call "one of the worst ways" of keeping your code up to date?
    - **A:** Doing a find and replace through your code. Needing to is your cue to use a variable. *(01:03:22)*

- **Q:** What should you do after changing a value like `selected_income`?
    - **A:** Save the file and rerun all of the code. *(01:04:38)*

## 14. What makes this figure deceptive

*01:04:55–01:10:52*

- **Q:** What is deceptive about the figure's y-axis?
    - **A:** It doesn't start at zero, which exaggerates the BMI changes. *(01:05:40)*

- **Q:** Which years are missing from the cycles?
    - **A:** The COVID years. *(01:06:13)*

- **Q:** How is the line segment across the missing COVID years deceptive?
    - **A:** It looks like one year apart when it really spans about three years. *(01:06:38)*

- **Q:** What fix has the instructor used for the missing years?
    - **A:** Inserting empty rows for the missing cycle with everything `NA`, so the figure shows a dotted line or gap. *(01:07:10)*

- **Q:** List the two reasons a cycle might be absent from your table.
    - **A:** You dropped it as missing values, or it never made it into the dataset. *(01:08:17)*

- **Q:** What else changed when the instructor switched to a different income group?
    - **A:** The y-axis range changed as well as the line. *(01:09:02)*

- **Q:** If the y-axis doesn't start at zero, at what common value did the instructor suggest fixing it?
    - **A:** Twenty. *(01:09:40)*

- **Q:** What does the BMI trend look like if the y-axis is grounded at zero?
    - **A:** Almost as if BMI isn't changing at all, since 20 to 30 is a very small change. *(01:10:25)*

## 15. Shiny input widgets for the refactored variable

*01:11:01–01:22:28*

- **Q:** Which variable was refactored out to become a dashboard control?
    - **A:** The income group. *(01:11:46)*

- **Q:** Name the Shiny input types shown for the refactored income group.
    - **A:** A checkbox group, and a select (dropdown), including select multiple. *(01:11:54)*

- **Q:** About how many options does a checkbox group work well for, and what everyday example did the instructor give?
    - **A:** About three options. The example was filtering on brands when shopping online. *(01:13:28)*

- **Q:** Quote the actual low income value in the dataset.
    - **A:** "Low income (less than 1.3)". The values are inconsistent: middle income has no number, and high income has another number in parentheses. *(01:14:25)*

- **Q:** What brand did the instructor use to show how a case-sensitive text field causes problems?
    - **A:** Lululemon, typed with a lowercase L. *(01:14:25)*

- **Q:** What do these user interface pieces help users avoid?
    - **A:** Typos. *(01:15:16)*

- **Q:** When is a dropdown more useful than a checkbox group?
    - **A:** When there are many options you don't want displayed all at once. *(01:16:50)*

- **Q:** Can the code from class handle more than one income group at a time?
    - **A:** No. It only works for a single income group. *(01:17:04)*

- **Q:** What is a selectize dropdown?
    - **A:** A dropdown with search built in, useful for long lists such as the 50 U.S. states. *(01:17:44)*

- **Q:** What everyday web form did the instructor wish used a searchable dropdown?
    - **A:** The country code dropdown for a phone number, where you could just type Canada. *(01:18:20)*

- **Q:** What can you give an LLM to help plan your Shiny app's look and feel?
    - **A:** The Shiny documentation. *(01:15:28)*

- **Q:** Which Shiny input creates the dropdown, and what do its choices let you control?
    - **A:** Select input. Its choices let you control what the user sees separately from what your code sees. *(01:21:16)*

## 16. Demo: the same analysis as a Shiny app ([Part 3 — The Shiny exemplar (demonstration only)](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/dash05-testing-privacy-and-shiny-demo.html#part-3-the-shiny-exemplar-demonstration-only))

*01:22:56–01:31:42*

- **Q:** Where did the instructor suggest putting limitations and the data source in a dashboard?
    - **A:** In another tab, such as an "about" page. *(01:24:20)*

- **Q:** What is the Shiny layout called that has collapsible controls on the left and figures on the right?
    - **A:** A sidebar interface. *(01:25:14)*

- **Q:** Why should a Shiny app start with one option already selected?
    - **A:** If nothing is selected, the variable becomes NA and nothing renders. *(01:26:25)*

- **Q:** Quote the subtitle text the Shiny app shows about who is included.
    - **A:** Adults 20 to 80 in the prepared NHANES data set. *(01:27:13)*

- **Q:** What are "cards" in Shiny?
    - **A:** How Shiny lays things out. *(01:27:29)*

- **Q:** In the Shiny app's filter, what replaces the `selected_income` variable?
    - **A:** `input$selected_income`, with a dollar sign because it comes from Shiny's interactive input. *(01:28:50)*

- **Q:** What is the variable that holds the filtered summary, used for both the table and the plot?
    - **A:** `dashboard_summary`, written with round parentheses in Shiny. *(01:30:14)*

## 17. Correction: the validity check falls back to a default, it doesn't stop ([Control](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/dash03-starter-dashboard.html#control))

*01:32:21–01:39:26*

- **Q:** What had the instructor wrongly said the starter's check would do with an invalid income value?
    - **A:** That it would error. *(01:33:30)*

- **Q:** What does the exclamation mark `!` do in the starter's check?
    - **A:** It flips the answer to "does it exist?", so the code acts when the value is not a valid income group. *(01:34:20)*

- **Q:** What does the starter code do when the typed income group doesn't exist?
    - **A:** It takes the first valid value, which happens to be high income. It does not stop with an error. *(01:34:49)*

- **Q:** Which income group is selected if the fallback index is changed to 3?
    - **A:** Middle income, the third item in the list. *(01:36:47)*

- **Q:** In a report where you type the value, what should happen on a misspecified value?
    - **A:** The code should just stop. *(01:35:58)*

- **Q:** Why is a default value reasonable on a website?
    - **A:** Crashing the entire site on a typo is a terrible user experience. *(01:36:17)*

- **Q:** What general advice did the instructor give about values that must be typed correctly in an interactive component?
    - **A:** Preset those values, so you don't rely on your own or the user's typing. *(01:39:26)*

## 18. Prompting an LLM to write captions: context and your own draft first

*01:40:33–01:50:12*

- **Q:** Which income group was `selected_income` set to for the caption-writing demo?
    - **A:** Low income. The instructor printed it to confirm. *(01:41:06)*

- **Q:** Does a results table pasted into an LLM have to be nicely formatted?
    - **A:** No. Plain text is fine. *(01:42:10)*

- **Q:** List the facts about the data the instructor put into the caption prompt.
    - **A:** Ages 20 to 80, from the NHANES dataset, not weighted. *(01:42:55)*

- **Q:** What did the prompt say the summary does not claim?
    - **A:** It is just descriptive: no claim that one thing causes another, and not even that they are correlated. *(01:44:14)*

- **Q:** Name a known limitation the instructor added to the prompt.
    - **A:** That there is no COVID cycle. *(01:44:31)*

- **Q:** What tool does the instructor use for long prompts?
    - **A:** Speech to text on a Mac, to dictate. *(01:43:49)*

- **Q:** Can many models take a figure image as input?
    - **A:** Yes, a lot of models accept images, though not all can generate them. *(01:45:01)*

- **Q:** Quote the instructor's own draft description before asking the AI to improve it.
    - **A:** "Descriptive, unweighted classroom summary. Missing BMI, income group, cycle, and out-of-cohort ages are excluded." *(01:45:20)*

- **Q:** What can you ask the model to use your own writing as?
    - **A:** A writing sample. *(01:46:46)*

- **Q:** What warning did the instructor give about unedited AI output in professional or open-source settings?
    - **A:** People often don't read it at all, because it shows you didn't read the output yourself. *(01:48:16)*

- **Q:** What two sections does the instructor keep in his own open-source work?
    - **A:** An AI dump of what it wrote, and his own human summary. *(01:49:17)*

## 19. Evaluating the AI's captions

*01:50:12–01:57:05*

- **Q:** How many alternative captions did the instructor ask the LLM to write?
    - **A:** Three. *(01:50:19)*

- **Q:** About how large is the BMI change behind the caption saying values are higher in later cycles?
    - **A:** About one BMI point. The y-axis is truncated, so it is probably not a big difference. *(01:51:11)*

- **Q:** What range of mean BMI did the second caption report for the low-income group?
    - **A:** 28 to 34 across the listed NHANES cycles. *(01:52:07)*

- **Q:** Which cycle did the third caption say had the highest listed mean?
    - **A:** 2021 to 2023. *(01:53:04)*

- **Q:** What effect do small wording changes in captions have?
    - **A:** They focus the reader's eyes in different ways. *(01:54:03)*

- **Q:** Why paste tables you have already checked into the AI?
    - **A:** Otherwise an agent may generate its own code to get numbers, which you may not check and which may give wrong values. *(01:55:36)*

## 20. Building a verification checklist into your prompt ([Limitation](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/dash03-starter-dashboard.html#limitation))

*01:57:05–02:04:44*

- **Q:** At the July talk, what wrong claim did models make about a dataset whose correlations had been flipped?
    - **A:** That horsepower and miles per gallon are negatively correlated, because that is what their training data says. *(01:58:23)*

- **Q:** What should you tell the AI to do with its claims?
    - **A:** Confirm them against the actual table and validate them against the plot. *(01:59:26)*

- **Q:** Why must the caption explicitly say the summary is unweighted?
    - **A:** Countrywide longitudinal surveys always come with a survey weight, and readers must not assume this is weighted. *(01:59:47)*

- **Q:** If you do say two things are correlated, what must you report?
    - **A:** A correlation number. *(02:03:13)*

- **Q:** Which populations can't you make claims about from this preprocessed NHANES data?
    - **A:** The U.S. population, and definitely not the Canadian population. *(02:00:36)*

- **Q:** What word did the instructor tell the AI not to use in the captions?
    - **A:** "Significant." *(02:01:08)*

- **Q:** What caution did the instructor give about asking for simple wording?
    - **A:** Be careful simplifying. Small changes in wording can completely change how a statistical result is interpreted. *(02:02:36)*

- **Q:** How did the revised captions describe the summary?
    - **A:** As an unweighted descriptive summary, with no claim about an overall pattern, given only about a two-point BMI change. *(02:04:03)*

## 21. This week's homework: Assignment 7 ([Assignment 7: Dashboard KT Prototype](https://ehsanx.github.io/HDSx/assignments/assignment07-dashboard/README.html))

*02:04:44–02:05:28*

- **Q:** What is this week's homework assignment called?
    - **A:** The dashboard prototype assignment. *(02:04:54)*

- **Q:** What do you do with the dashboard starter for the assignment?
    - **A:** Copy it, then go through and refactor some of its code. *(02:04:54)*

- **Q:** List the three things you type in for the assignment.
    - **A:** An example audience, the research question you're trying to answer, and the result. *(02:04:54)*

- **Q:** What was the last part of class used for?
    - **A:** Working on the assignment, with the instructor checking everyone's code and submissions and helping with refactoring. Leaving early was allowed. *(02:05:28)*

---

- prompt: prompt-recall-1-remember.md @ a4a33f4
- prompt-hash: 01819167624a
- model: claude-opus-5-5 (requested: opus)
- backend: claude
- inputs: transcript-plaud.md, materials.md
- notes-input: notes-class-main--claude-opus-5-5.md @ 80e3bfab5191
- generated: 2026-12-02
