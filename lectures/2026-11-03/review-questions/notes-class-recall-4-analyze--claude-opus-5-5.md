# Refactoring a Quarto report into a dashboard prototype: review questions, tier 4 — Analyze

Date: 2026-11-03

Instructor: Daniel Chen

*Tier 4 of 5: Analyze. Take each one apart yourself before you read the answer; tiers 1 to 3 cover the facts, reasons and steps it relies on.*

## 1. From exploration to refactoring, and how Shiny and JavaScript fit in ([What a Dashboard Is, and Three Pathways](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/dash01-overview-and-pathways.html))

*00:09:29–00:14:23*

- **Q:** The instructor connected refactored R code, Shiny, JavaScript and Observable JS (OJS) into one picture of interactive output. Break that picture down: what role does each piece play, and how does each depend on the others?
    - **A:** JavaScript is the language of the web browser, and it is usually what updates one part of a page when another part changes. Shiny is an R (or Python) package that writes that JavaScript for you, so you can stay in your data science language. OJS takes the other route: the code chunk engine becomes `ojs` instead of `r`, and the interactivity is written directly in JavaScript inside a Quarto document. Refactored code sits upstream of both. Once your code is refactored, you can ask an LLM to design a Shiny dashboard around what you have already built, and it has clear targets to work with. *(00:13:53)*

## 2. Designing a dashboard: audience, question, one control, limitation ([From One Finding to a Prototype: The 1-1-1-1-1 Rule](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/dash02-from-eda-to-prototype.html))

*00:14:23–00:20:33*

- **Q:** Break down the chain of design decisions the instructor described for a dashboard, from audience to limitation. How does each decision feed the next one?
    - **A:** First you pinpoint the audience, which can be yourself. Then you name the actual question, which is the reason you built the thing at all. The question determines the one piece of interactivity to offer. A good candidate is any variable whose subsets you keep copying code to compare. That control flows into the visualization, either a figure or a `summarize()` table; in class, an income-group control drove the table. Finally, the result has a limitation, such as looking at only one variable. The limitation points to a next step, for example adding age because it may interact with income group. *(00:18:43)*

## 3. Know your data before you prompt the AI

*00:20:33–00:23:25*

- **Q:** The instructor asked an LLM for BMI summary statistics broken down by income group. Break down the expectations he said you should already hold before reading its code and output, and match each expectation to the piece of the AI's work it lets you check.
    - **A:** Because the request says "by income group", you should expect to see a group by in the generated code. Because there are three income groups, you should expect about three rows of output. You get that row count by first counting the income group variable, or by plotting it with `geom_bar`, which shows three groups plus a missing category. Each expectation checks a different part of the AI's work: the structure of the code and the size of the output. He warned that this is how you catch AI code that is wrong, so don't be passive in how you work with the AI and your data. *(00:22:50)*

## 4. The dashboard starter: filtering and dropping missing values ([Starter Dashboard: Summary](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/dash03-starter-dashboard.html#summary))

*00:24:16–00:31:34*

- **Q:** Break down the `filter()` call that builds `dashboard_summary` from the roughly 105,000-row NHANES data. What does each condition contribute, and how do they combine to shape the rows that are summarised?
    - **A:** `Age >= 20` and `Age <= 80` keep ages 20 to 80 with both ends included. The instructor warned that you have to prompt for or check the inclusive bounds yourself. `IncomeGroup == selected_income` keeps one income group, using a placeholder variable instead of typed-in text. `!is.na(BMI)` and `!is.na(Cycle)` drop rows that are missing the two variables being analysed. Together these conditions should leave fewer than 105,000 rows, and every later count and mean describes only this subset. *(00:27:16)*

- **Q:** Trace what happens to missing BMI and cycle values in the starter's workflow, from the point where they are dropped to the moment someone else receives your data. Where can the drop cause a problem, and what must travel with the data?
    - **A:** You can drop missing values in the filtering step, or keep the rows and use `na.rm = TRUE` in the summary statistic. The instructor sometimes does both "because I don't trust myself". The drop causes trouble when you save the filtered, column-selected data to a CSV or Excel file and hand it on. The recipient may think the data or the table is complete when values were actually removed. So the drop must be documented wherever the data or table goes. You should also be ready to say how many people were missing, which the AI may not prompt you to calculate. *(00:28:52)*

## 5. Missing data in presentations, exclusion criteria and overclaiming

*00:31:34–00:37:53*

- **Q:** Follow the class's NHANES data from about 105,000 rows to the rows actually summarised. Relate each exclusion to what you should report and to the claim it rules out.
    - **A:** The age filter removes people under 20 and over 80, so nothing can be said about them. The BMI and cycle filters remove people with no value, and the instructor said he would keep backup counts of how many were missing BMI, how many were missing cycle, and how many were missing both. Clinical trial papers show this sequence as a flow diagram next to Table 1, showing where the excluded people went and why. Because you can only make claims about the people you actually studied, any caption, including one an LLM drafts, must not overclaim beyond the filtered group. *(00:36:49)*

## 6. Checking the number of cycles, and why `.groups = "drop"` appears ([Starter Dashboard: Summary](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/dash03-starter-dashboard.html#summary))

*00:40:37–00:45:00*

- **Q:** The number 11 appeared three times in class while the instructor checked `group_by(Cycle)`. Trace where each 11 came from and how the three fit together as a check.
    - **A:** The first 11 came from the LLM, which answered "how many unique cycles?" without using R. It read the CSV and took the unique values itself. The second 11 came from asking it to make the same calculation in R. That produced R code counting distinct `Cycle` values with missing values removed, a different method that gave the same answer, which raises confidence. Those two results set the expectation of about 11 rows in the summary. The third 11 was the printed table itself, one row per cycle, confirming the expectation. *(00:46:41)*

- **Q:** Follow the data frame produced by `group_by(Cycle)` and `summarise()` into a later calculation. At which point can leftover grouping change a result, and how do `.groups = "drop"` and `ungroup()` each intervene?
    - **A:** After `group_by()`, the data frame stays in grouping mode, so the grouping is still attached to the summary. If you then make another calculation from that result, it may be done per cycle without your intending it. The instructor said this "has bitten people in the past". `.groups = "drop"` inside `summarise()` removes the grouping immediately, and the AI now tends to write this. `ungroup()` written after the summary does the same job and was the instructor's older habit. *(00:44:33)*

## 7. Why a placeholder variable instead of grouping by everything ([Control](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/dash03-starter-dashboard.html#control))

*00:45:00–00:48:38*

- **Q:** Line up the approaches the class discussed for looking at BMI by cycle across low, middle and high income. Compare grouping by both cycle and income, copy-pasting the code once per group, and filtering on `selected_income`, on output size, presentation and where you make a change.
    - **A:** Grouping by both cycle and income gives 3 × 11 = 33 rows. That is correct, but it is too much to fill a page or a dashboard. Copy-pasting the code three times gives three separate tables, but the income value is buried in each copy of the filter. Filtering on `selected_income` gives 11 rows for one group at a time, which suits an interactive filter. It also places the value you tweak in one obvious spot, separate from the complicated calculation code. *(00:48:09)*

## 8. Reading the validity check and adding more "knobs" ([Control](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/dash03-starter-dashboard.html#control))

*00:51:42–00:58:30*

- **Q:** Break down `sort(unique(na.omit(nhanes$IncomeGroup)))` and the `%in%` check that follows, step by step as the instructor ran them. What does each step contribute to `available_income_groups` and to the check?
    - **A:** `nhanes$IncomeGroup` is the whole column, about 105,000 values including missing ones. `na.omit()` removes the missing values, `unique()` keeps the possible values, and `sort()` orders them alphabetically, not as low, middle, high. The result is the list of valid income groups. `%in%` then asks whether the typed `selected_income` is one of them. This guards against a typo such as a lowercase "low", which would otherwise string-match nothing and return an empty table. *(00:53:40)*

- **Q:** Trace the change the instructor made to the lower age bound, from the new variable through to the summary table. Why did the first value change from 28.8 to 29.3?
    - **A:** He pulled the hard-coded 20 out into a variable, `age_lower`, and used that variable in the age filter. Then he changed the variable to 30. Re-running sent the new bound through the filter, which removed people aged 20 to 29. The group means were then computed on a different underlying data set, which is why the first value moved from 28.8 to 29.3. The same pattern means that as long as the knob-setting code is run, everything below it updates. *(00:56:59)*

## 9. Making the figure title follow the variable ([Visualization](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/dash03-starter-dashboard.html#visualization))

*00:58:30–01:04:55*

- **Q:** Trace a change to `selected_income` from `"Low Income (<1.3)"` to `"Middle Income"` through the starter. Which parts update, what must you do for them to update, and how does that differ from a version with the group name hard-coded?
    - **A:** The variable feeds the filter, so `dashboard_summary` and the table change. The figure title is built with `paste("Mean BMI for", selected_income)`, so it also names the new group. In class the figure jumped and the title was correct, but only after he saved the file and re-ran every piece of the code. If "Middle Income" were hard-coded in several places, you would need find-and-replace, which the instructor called one of the worst ways to keep code up to date. This also requires the dataset to hold readable text: a codebook value of `1` would produce the title "Mean BMI for 1". *(01:03:22)*

## 10. What makes this figure deceptive

*01:04:55–01:10:52*

- **Q:** Separate the three deceptive features the class found in the line plot of mean BMI by cycle. What does each one distort for a reader?
    - **A:** The y-axis does not start at zero, which exaggerates BMI changes. Grounded at zero, a change from about 20 to 30 looks almost flat. The missing COVID-era cycles make one line segment look like a single step when it spans about three years. The y-axis range also changes each time the income group changes, so every group appears to trend upward by the same amount. That hides whether the change is 10 or 2 BMI points. The instructor said a fixed common bottom, such as 20, would at least let you compare groups. *(01:09:02)*

- **Q:** Distinguish the two possible reasons the COVID-era cycles were absent from the class's figure. Then break down how inserting empty rows changes both the figure and the table.
    - **A:** The data might be absent because you dropped missing values during filtering, or because it never made it into the dataset. The instructor called these two subtle, different causes that you should investigate. His fix was to insert a row for the missing cycle with every other value left as `NA`. In the figure, that row produces a dotted line or visible gap marking the span of missing time. In the table, it shows `NA`, so dropping NAs earlier does not mean NAs never belong in a reported table. *(01:08:17)*

## 11. Shiny input widgets for the refactored variable

*01:11:01–01:22:28*

- **Q:** Break down the workflow the instructor laid out for turning the Quarto starter into a dashboard control. What does each step make possible for the next?
    - **A:** First, get the code working. Then identify the one control you want, here the income group. Refactor it out into one variable and confirm that changing it by hand updates the rest of the code. Once that works, the variable's unique values can become options in an input. The user then picks a group instead of editing code, and the selected text is inserted where the variable was. *(01:12:39)*

- **Q:** Differentiate the checkbox group, dropdown (select) and selectize dropdown the instructor showed, on number of options, multiple selection and search. Relate all three to the class's income group values.
    - **A:** A checkbox group works for about three options and allows several selections, like brand filters when shopping online. A dropdown suits many options you don't want shown all at once, and it can also allow multiple selections. Because the class's code handles only one income group, multiple selection would need code changes. A selectize dropdown adds built-in search, which suits long lists such as U.S. states or phone country codes. All three spare the user from typing inconsistent strings like "Low Income (<1.3)" versus "Middle Income" exactly. *(01:14:25)*

## 12. Demo: the same analysis as a Shiny app ([Part 3 — The Shiny exemplar (demonstration only)](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/dash05-testing-privacy-and-shiny-demo.html#part-3-the-shiny-exemplar-demonstration-only))

*01:22:56–01:31:42*

- **Q:** Set the Quarto starter and the demoed Shiny app side by side. Which parts are the same, which are new or changed, and why must the app start with an option selected?
    - **A:** The same parts are loading the dataset, computing the unique income groups, the filtering and summary calculation, and the plotting code, including the title. New Shiny-specific parts are the sidebar layout, cards, and a `selectInput` for income group whose choices are the unique values. Changed references are `input$selected_income` in place of the `selected_income` variable, and `dashboard_summary()` with round parentheses. The app starts with an option selected because, with nothing selected, the variable becomes NA, the filter gets nothing, and nothing renders. *(01:28:50)*

## 13. Correction: the validity check falls back to a default, it doesn't stop ([Control](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/dash03-starter-dashboard.html#control))

*01:32:21–01:39:26*

- **Q:** Trace an invalid income group value through `if (!selected_income %in% available_income_groups)` as the instructor did after his correction. Where does the value end up, and how could you notice that something went wrong?
    - **A:** `%in%` returns FALSE because the value is not in the list. The `!` flips it to TRUE, so the `if` body runs. It assigns `available_income_groups[1]`, which is High Income because the list is alphabetical. Changing it to `[3]` would pick Middle Income instead. Nothing errors, so the analysis quietly runs on the wrong group. You can only catch this because the title uses the variable: you typed low, but the output says middle. *(01:37:25)*

- **Q:** Distinguish how the instructor said a mistyped income group should be handled in a report versus a web dashboard. Relate each choice to what happens downstream.
    - **A:** In a report where you type the value yourself, he would want the code to stop with an error, so a mistake cannot go further. On a website, crashing on a typo is a terrible experience, because the user has to refresh and navigate back. So there, a default value that keeps things running is reasonable. The price of the default is a silent substitution, which you must catch by reading your rendered titles and tables. Presetting values with a dropdown removes the reliance on anyone typing the string correctly. *(01:36:45)*

## 14. Prompting an LLM to write captions: context and your own draft first

*01:40:33–01:50:12*

- **Q:** Break down the long caption prompt the instructor built for the low-income table and figure. What does each part supply that the model would not otherwise know or do?
    - **A:** The task and audience tell the model what it is adapting and who it is for. The results table, pasted as plain text, gives it the actual numbers. The cohort (ages 20 to 80), the source (NHANES), "unweighted" and "descriptive, not causal or correlational" are facts about the data the model doesn't know. Known limitations, such as the missing COVID cycle, cover gaps the model might miss. His own draft caption gives the model a starting point to improve and a writing sample in his voice, instead of unedited AI text. *(01:46:02)*

## 15. Evaluating the AI's captions

*01:50:12–01:57:05*

- **Q:** Differentiate the three captions the LLM proposed for the low-income figure. What does each one claim, and where does each direct the reader's attention?
    - **A:** "Broadly stable early on and higher in later listed cycles" is technically true but claims a trend. On a truncated y-axis that trend is about a one-point BMI change, which can overclaim for a socioeconomic group. "Ranging from 28 to 34 across the listed cycles" reports only the range, makes no trend claim, and allows for simple fluctuation, so the instructor called it a good improvement. "2021–2023 has the highest listed mean" is valid and not overstated. However, it focuses the eye on one cycle, so you need a reason to emphasize it. *(01:54:03)*

- **Q:** Trace how a number in an AI-written caption could end up wrong when an agent reads your `dashboard.qmd` instead of being given your tables. How does pasting checked tables cut off that path?
    - **A:** To get values, the agent generates and runs its own code. It might copy your code, or it might rewrite its own version of the filter and group by. If that happens inside large AI blocks, you may not catch it, and the numbers or the "highest" cycle may be wrong. Pasting the tables you already validated means the model works from checked numbers instead of recomputing them. *(01:56:10)*

## 16. Building a verification checklist into your prompt ([Limitation](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/dash03-starter-dashboard.html#limitation))

*01:57:05–02:04:44*

- **Q:** Break down the checklist the instructor added to his caption prompt. Match each item to the failure it guards against.
    - **A:** "Confirm it against the table and the plot" guards against the model reporting its training data instead of your figure. At a July talk, models still called horsepower and miles per gallon negatively correlated after the correlation had been flipped. "Say unweighted" guards against readers assuming weights, because surveys like NHANES come with survey weights. "No cause or correlation, and nothing significant" keeps the caption descriptive. "Don't claim the U.S. or Canadian population" reflects that this is a preprocessed classroom version of NHANES. With the checklist, the revised captions all said "unweighted descriptive summary" and claimed no overall trend. *(02:00:13)*

---

- prompt: prompt-recall-4-analyze.md @ a4a33f4
- prompt-hash: 1fe17cd65a6c
- model: claude-opus-5-5 (requested: opus)
- backend: claude
- inputs: transcript-plaud.md, materials.md
- notes-input: notes-class-main--claude-opus-5-5.md @ 80e3bfab5191
- generated: 2026-12-02
