# Refactoring a Quarto Report into a Dashboard Prototype

Date: 2026-11-03

Instructor: Daniel Chen

## Summary

This Week 8 session moved the course from exploratory tables and figures toward **dashboard prototypes**, which are small interactive knowledge-translation products for a defined audience. The instructor opened with grading logistics. He then stressed that in an AI-assisted course, working code is only the minimum. Students are graded mostly on whether they can explain their own process, decisions, rationale and limitations, the way they would in a job interview. Because port forwarding is unreliable in GitHub Codespaces, the required work this week is a Quarto "dashboard-style" page, not a live Shiny app.

Most of the session walked through the dashboard starter file, which summarises mean BMI by NHANES cycle for adults aged 20–80 in one income group. The central idea was **refactoring**: pulling a value you keep changing, such as the income group, out into a single variable near the top (`selected_income`). The filter, the table and the figure title all read from that variable, so one edit updates everything. The instructor used the example to review earlier lessons:

- Know roughly what output to expect before asking an AI.
- Document every missing value you drop.
- Watch for misleading figures: a y-axis that does not start at zero, an axis that rescales between groups, and a line that silently bridges the missing COVID-era cycles.

He then showed how a refactored placeholder maps onto Shiny input widgets (checkbox groups, dropdowns, searchable "selectize" dropdowns) and demoed a working Shiny version. In that version the same code runs, with `input$selected_income` in place of the variable. He also corrected an earlier misreading of the starter's validity check. It does not stop with an error; it silently falls back to a default value.

The last part covered using an LLM to write figure captions:

- Give it rich context: unweighted, descriptive, ages 20–80, the cycles that are missing.
- Write your own draft first.
- Paste in tables you have already checked.
- Give it an explicit checklist of things to verify.
- Read every suggestion critically for overclaiming.

The session ended by introducing Assignment 7, the Dashboard KT Prototype, and opening studio time to work on it.

## Key takeaways

- Working code is now the minimum: you are graded on explaining your process, decisions, rationale and limitations, as you would in a job interview.
- Before asking an AI to compute something, know roughly what the answer should look like (for example, a `group_by()` and about 11 rows for 11 cycles) so you can check it.
- Whenever you drop missing values, document it and be ready to say how many people were dropped and why.
- Refactor values you keep changing into one variable near the top of the file, and use that variable everywhere, including the figure title, instead of find-and-replace.
- A line chart can mislead through a truncated y-axis, an axis that changes between groups, or a line that silently connects across missing years.
- Dashboard controls such as dropdowns protect users from typos, and a sensible default keeps a web app from crashing, but a report should usually stop with an error instead.
- When an AI writes captions, give it full context, start from your own draft, require it to state "unweighted" and avoid causal or population claims, and check every claim against the table.

## Knowledge Points

### 1. Course logistics: grades and dropped assignments

*00:01:13–00:02:37*

- **Grades released**: grades for all past homework were posted just before class.
- **Unexpected zeros**: some zeros are late assignments that have not been graded yet. Tell the instructor and it will be regraded; with a small class, this is not a problem.
- **Ungraded homework**: not every homework assignment carries a grade, so a zero may simply mean that assignment is not graded. Check which assignments, and which parts of them, actually count.
- **Best four of six**: for graded assignments, the best four of six count, which gives effectively two dropped assignments. Assignment 7 is part of this set.

### 2. What you are graded on in an AI-assisted course ([Overview](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/#overview))

*00:02:37–00:07:17*

- **Dashboard assignment scope**: you are not required to build a full dashboard this week, though the instructor demos one and you may explore it on your own.
- **Quarto dashboards via AI**: if you ask an AI for "a Quarto dashboard that renders as HTML", it will probably suggest pure JavaScript rather than R or Python. Quarto can handle that, and it is acceptable for this assignment.
- **The artifact is the minimum**: an artifact (a document, figure, table, dashboard or slide deck) that works is now the baseline, because Copilot or another LLM can always help you produce something. It is no longer enough on its own.
- **Grading focuses on your thinking**: especially for the final presentation, grading is mostly about whether you can describe the whole process, the decisions you made, why you made them, and the limitations.
- **The job-interview test**: imagine being asked "tell me about your last project". Detail about what was tricky ("I first did it this way, it was doing something wrong, so I guided it differently") shows understanding and shows you actually did the work.
- **"Graded harshly"**: this is what the instructor meant last week. A figure that makes sense is the minimum; how you talk about it and how you got there is what is assessed.
- **AI use is expected**: using an LLM does not stop you from discussing your work in a deep and meaningful way.

### 3. Plan for the session: dashboard prototypes and Codespaces limits ([Overview](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/#overview))

*00:07:17–00:09:29*

- **Prototypes, not dashboards**: this week is about dashboard *prototypes*, not a live interactive dashboard.
- **Why**: Codespaces has trouble with ports. A Shiny dashboard needs port forwarding to display, and that does not currently work reliably. The instructor may try rewriting the Codespace setup to fix this, but students are not required to run Shiny.
- **The detour**: the instructor planned to go "a little off script" and give a short lecture on dashboarding in the R, Python and Quarto ecosystem, drawn from another course he teaches.
- **Studio time**: the end of class was set aside to work through this week's homework with the LLM and fix any setup problems.

### 4. From exploration to refactoring, and how Shiny and JavaScript fit in ([What a Dashboard Is, and Three Pathways](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/dash01-overview-and-pathways.html#three-pathways-three-roles-in-this-course))

*00:09:29–00:14:23*

- **Where this sits**: the week before last covered visualisations and last week covered tables. Together these are exploratory data analysis (EDA).
- **Refactor**: the technical term for modifying your code's structure so that certain changes become easier, without changing what it computes.
  - Example: instead of copy-pasting figure code three times to see three views, change one value and re-render.
- **Refactoring as a precursor**: once your code is refactored, you can ask an LLM to "design a Shiny dashboard around what you've already done". You have already pointed it at the exact targets, which improves its first attempt.
- **Shiny**: the package in R (and Python) for building interactive dashboards.
- **JavaScript**: the language of web browsers. Whenever something on a web page updates in response to something else, JavaScript is usually doing it.
  - Shiny writes that JavaScript for you, so you can stay in R or Python.
- **Observable JS (OJS)**: an optional alternative for interactivity inside Codespaces.
  - The code chunk engine changes from `{r}` to `{ojs}`, meaning the interactivity is written in JavaScript instead of R.
  - The instructor described this as a very large, optional extra.

### 5. Designing a dashboard: audience, question, one control, limitation ([From One Finding to a Prototype: The 1-1-1-1-1 Rule](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/dash02-from-eda-to-prototype.html#the-1-1-1-1-1-rule))

*00:14:23–00:20:33*

- **Starting point**: you already have a cleaned data frame and want a summary table or a figure.
- **Audience first**: ask who you are presenting to. The audience can be yourself, but pinpoint it.
- **The question**: what are you actually trying to explore? Know why you built the thing. It is the first thing you will be asked in an interview or presentation.
- **One piece of interactivity**: start from a single control and add more later.
  - **Where good controls come from**: if you keep copying code to look at two subsets of a variable, that variable is a good candidate for a dropdown, radio button or text box.
  - Real dashboards may eventually have several dropdowns, buttons, text boxes, map clicks, or click events on bars.
- **What the control drives**: often a `ggplot` figure, but it could be a summary table built with `summarize()` (count, mean, minimum, maximum, standard deviation).
  - Today's example: one control that selects the income group, with the table updating to match.
- **Limitation**: every presentation has a limitation. Be clear about when your visualisation stops working, for example that it only looks at one variable.
- **Next step**: there is always a reason to expand. In public health, income group and age may interact as socioeconomic factors, so looking at one variable alone is a limitation worth naming. This applies to flat reports too, not only dashboards.

### 6. Know your data before you prompt the AI

*00:20:33–00:23:25*

- **Have a ballpark expectation**: even when an LLM writes the code, you should already know roughly what the result should look like.
- **Worked example**: you ask for "mean, median, minimum, maximum of BMI by income group". Expect to see:
  - a `group_by()` in the generated code;
  - about three rows of output.
- **How to build that expectation**: count the income group values first, or plot them with `ggplot()` + `geom_bar()`. You would see three groups plus a missing category.
- **Why it matters**: your expectation is how you check that the AI wrote the code correctly.

> [!WARNING]
>
> Don't be passive in how you work with the AI and your data. If you don't know what to expect, you can't tell when the AI's code is wrong.

### 7. The dashboard starter: filtering and dropping missing values ([Starter Dashboard: Summary](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/dash03-starter-dashboard.html#summary))

*00:24:16–00:31:34*

- **The file**: the class starts from the dashboard starter in the Codespace, `assignments/assignment07-dashboard/dashboard-starter.qmd`. As with other assignments, copy it into the submission folder as `dashboard.qmd`.
  - The Codespace restarted at the start of this demo, which cost a few minutes.
- **Data**: the course's NHANES dataset, with about 105,000 rows. After filtering, expect fewer than 105,000 rows.
- **Age filter, inclusive**: `Age >= 20` and `Age <= 80` keep ages 20 to 80 including both ends.
  - As practised last week, either prompt the AI explicitly for "greater than or equal to 20", or ask for "between 20 and 80" and then check and edit the code.
- **Income placeholder**: instead of a hard-coded `"Low Income (<1.3)"`, the filter uses `IncomeGroup == selected_income`, a variable acting as a placeholder.
- **Dropping missing values**: the two variables of interest are BMI and cycle, so the filter keeps only rows where `!is.na(BMI)` and `!is.na(Cycle)` are true.
  - The alternative is to keep the rows and use `na.rm = TRUE` inside the summary function.
  - There is no fixed rule. The instructor sometimes does both "because I don't trust myself".
- **Curated datasets**: if you filter, select columns (age, income, BMI, cycle) and save the result to a CSV or Excel file, tell the recipient which missing values you dropped.
- **Report the missingness**: once you say "we dropped the missing values", someone will ask "how many people were missing?" The AI may not prompt you to calculate this, so think of it yourself.
  - A figure caption stating the number missing is acceptable.

> [!WARNING]
>
> Any time you drop missing values, document where and how many. You don't want to hand someone a dataset or table that they think is complete when you actually dropped values. You can't just present a table and say "people aged 20 to 80" anymore; you have to report what is actually happening with your data.

### 8. Missing data in presentations, exclusion criteria and overclaiming

*00:31:34–00:37:53*

- **Where to report missingness**: in an academic presentation it belongs in the figure caption. You don't always need to show the full missingness table from two weeks ago.
- **Backup slides**: a 20-slide talk often has an appendix of backup slides. For this example the appendix might show how many people are missing BMI, how many are missing cycle, and how many are missing both.
  - The point is not to make extra slides. You have already done this work, and someone may ask about it.
- **Flow diagrams**: clinical trial papers usually pair Table 1 (demographics) with a flow diagram showing how many people were excluded at each step, for example from 105,000 down to 10,000, and why.
- **Inclusion and exclusion criteria**: studies can exclude people for being too healthy or too sick for the treatment under study.
- **Claims follow the sample**: you can only make claims about the population you actually studied. Here that means nothing about people under 20 or over 80, and nothing about people with missing values.
- **Captions written by an LLM**: letting an LLM draft a caption is fine, but check that it does not overclaim the group being measured.

### 9. Why captions and correctness matter more than running code

*00:37:53–00:40:37*

- **How papers are read**: in journal clubs, people go figure to figure. They read Table 1, its title and caption, then the next figure, and read the text later or on a second pass.
- **Captions are free space**: in many journals, figures and captions do not count toward the word limit. That is the place to spell out limitations clearly.
- **Limitations shape conclusions**: limitations change what conclusions you can draw, so they must be explicit.
- **Running code is the default now**: getting code to run without an error is no longer the hard part. The work is checking whether it is actually correct.
- **The shift in grading**: code used to earn most of the points because students wrote it themselves. Now the code is expected to run, and everything around it must be correct. That is what "graded a little harsher" means.

### 10. Checking the number of cycles, and why `.groups = "drop"` appears ([Starter Dashboard: Summary](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/dash03-starter-dashboard.html#summary))

*00:40:37–00:45:00*

- **The check**: before trusting `group_by(Cycle)`, find out how many unique cycles exist. That tells you how many rows to expect.
- **What the AI did**: asked how many unique cycle values there were, the model answered with a shell command that read the CSV directly, not with R. It found 11.
- **Ask again a different way**: re-asking ("can you make that calculation in R?") produced R code using `n_distinct()` on `Cycle` with `na.rm = TRUE`. It also gave 11.
  - If the same answer comes from two methods, you can be more confident it is right.
- **Unfamiliar functions**: if you haven't seen a function like `n_distinct()`, that is a cue to look up what it does. In R you could also use `unique()` or `count()`.
- **`summarise()` contents**: `n()` gives the number of rows per cycle, and `mean(BMI)` gives mean BMI.
- **Dropping groups**: after `group_by()` + `summarise()`, the result can stay grouped. A later calculation on it may then accidentally be done per cycle, which "has bitten people in the past".
  - The fix is `.groups = "drop"` inside `summarise()`, which is what the AI now tends to write, or `ungroup()` afterwards, which is the instructor's older habit.

### 11. Why a placeholder variable instead of grouping by everything ([Starter Dashboard: Control](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/dash03-starter-dashboard.html#control))

*00:45:00–00:48:38*

- **The alternative**: `group_by()` both cycle and income group to get 3 × 11 = 33 rows. That is correct, but 33 rows filling a page is hard to present.
- **Interactive filtering instead**: let the user focus on one income group at a time.
- **Checking the result**: printing the table in plain (less "pretty") form showed 11 rows, as expected for 11 cycles. It had three columns: cycle, `n`, and mean BMI.
- **Pull the value out**: rather than copy-pasting the code three times for low, middle and high income, save the filter value to `selected_income`. You now have one obvious place to make changes.
- **Separate the knobs from the calculation**: filter code can get complicated. Keep the values you tweak in one place, apart from where the calculations happen.

### 12. Reading the validity check and adding more "knobs" ([Starter Dashboard: Control](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/dash03-starter-dashboard.html#control))

*00:51:42–00:58:30*

- **Simplest version**: `selected_income <- "Low Income (<1.3)"`, then use `selected_income` in the filter. This is entirely acceptable.
- **The longer starter code, run piece by piece**:
  - `nhanes$IncomeGroup` is the whole column, all 105,000 values including missing ones.
  - `na.omit()` removes the missing values.
  - `unique()` keeps the distinct values.
  - `sort()` puts them in order. The order is **alphabetical** (High, Low, Middle), not low-medium-high.
  - The result, `available_income_groups`, lists every valid income group.
- **The `if` check**: `%in%` asks whether the value you typed is one of the valid groups. A typo such as a lowercase `"low"` would otherwise silently give an empty table, because text matching is case-sensitive.
- **Defensive programming**: code that checks its inputs, for example with an `if`, and handles bad input. AI-generated code often includes such checks, probably because its training data includes R package code full of tests.
  - If you don't understand such code, paste it into Copilot and ask it to explain.
- **Another knob**: the instructor replaced the hard-coded lower age bound with a variable `age_lower` and changed it from 20 to 30.
  - The first cycle's mean BMI changed from 28.8 to 29.3, because the underlying data had changed.
- **Toward a dashboard**: these placeholders later become dashboard controls, such as a dropdown of valid income groups or a slider for lower and upper age bounds (for example, 65+ for retirees).

### 13. Making the figure title follow the variable ([Starter Dashboard: Visualization](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/dash03-starter-dashboard.html#visualization))

*00:58:30–01:04:55*

- **The figure**: a line plot of mean BMI by cycle, with points on each line, built from the same `dashboard_summary` data frame as the table.
- **The title must match the parameter**: the title is `paste("Mean BMI for", selected_income)`, so it always names whichever group is selected.
- **Recoding for readable labels**: if a codebook stores income as `1`, the title would read "Mean BMI for 1". Create or recode a column with readable text (e.g. "Low Income") so it can go straight into titles.
- **Test the change**: switching `selected_income` to `"Middle Income"` and re-running every chunk changed the figure and gave the correct title.
  - Save the file and re-run all the code (or re-render) after any change.
- **Refactoring vs find-and-replace**: without a variable, text like "Middle Income" is **hard-coded** (typed in literally) in several places. Changing it then means find-and-replace.
  - Needing find-and-replace is your cue to replace those words with a variable.

> [!WARNING]
>
> Find-and-replace through your code is "one of the worst ways" to keep a report up to date. If you find yourself doing it, refactor so the value is set once and used everywhere.

### 14. What makes this figure deceptive

*01:04:55–01:10:52*

- **Truncated y-axis**: the y-axis doesn't start at zero, which exaggerates BMI changes. Grounded at zero, a change from about 28 to 30 looks almost flat.
- **Missing COVID-era cycles**: there is a gap in the cycles. The evenly spaced points make one line segment look like one step when it spans about three years.
  - **Fix used by the instructor**: insert an empty row for the missing cycle with every value `NA`. The figure then shows a gap or dotted line, and the table shows `NA`. You can prompt an AI to do this.
  - **Check why data is absent**: did you drop it as missing, or was it never in the dataset? These are two subtle and different causes.
- **An axis that rescales between groups**: when you switch income group, both the line and the y-axis range change. Every group looks like it is trending upward by the same amount, and you lose the magnitude, whether 10 BMI points or 2.
  - If the axis doesn't start at zero, at least fix it at a common value (e.g. 20) so groups can be compared.

> [!WARNING]
>
> A y-axis that doesn't start at zero, an axis range that changes as the control changes, and a line drawn straight across missing years are all deceptive. The figure can look clean and still mislead the reader about the size and timing of change.

### 15. Shiny input widgets for the refactored variable

*01:11:01–01:22:28*

- **Why refactor first**: the extracted `selected_income` variable is exactly what a dashboard input will fill in.
- **The workflow**:
  1. Get the code working.
  2. Choose the one control.
  3. Refactor it into one variable.
  4. Confirm that manually changing it updates everything.
  5. Then turn its valid values into options.
- **Checkbox group**: works well for about three options and allows multiple selections, like brand filters when shopping online.
- **Dropdown (select)**: suits many options you don't want displayed all at once. It can also allow multiple selections.
  - The current code handles only one income group. Multiple selection would need code changes.
- **Selectize dropdown**: a dropdown with built-in search, useful for long lists such as 50 U.S. states, or country codes on a phone-number form ("just type Canada").
- **Why widgets help**: users can't misspell the value.
  - The real income values are inconsistent: `"Low Income (<1.3)"`, `"Middle Income"`, `"High Income (>3.5)"`. Typing them exactly would be "absolute havoc".
- **Use the documentation**: give the LLM the Shiny documentation to help plan the app's look and feel.
- **`selectInput` anatomy**: the choices map what the user sees to what the code receives. The selected value is saved and reused instead of a hard-coded string.

### 16. Demo: the same analysis as a Shiny app ([Testing, Privacy-Safe Publishing, and the Shiny Demo](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/dash05-testing-privacy-and-shiny-demo.html#part-3-the-shiny-exemplar-demonstration-only))

*01:22:56–01:31:42*

- **What it shows**: a sidebar dropdown of income groups (in alphabetical order, which could be fixed) driving a figure and a table. It is the Quarto document with a dropdown in place of the hand-edited string.
- **Interpretive text still matters**: think about where findings, data source and limitations go, for example an "About" tab.
- **Familiar code**: loading the data and computing the unique income groups are unchanged from the Quarto file.
- **Shiny-specific parts**:
  - a **sidebar layout**, with collapsible controls on the left and output on the right;
  - "cards" for layout;
  - `selectInput()` for the income group, with choices set to the unique values.
- **Default selection**: the app starts with one option selected. If nothing were selected, the filter would get `NA` and nothing would render.
  - Choose the default deliberately, for example a group you plan to talk about.
- **Only small changes to the calculation**: the filtering code is essentially identical, except it uses `input$selected_income` (the `$` because it comes from Shiny's input).
  - The result is `dashboard_summary`, referenced as `dashboard_summary()` with parentheses because it is reactive.
  - The plotting code, including the title, is the same.
- **Learning strategy**: start from the parts of the code you understand, then ask about the new words.
- **Don't skip the groundwork**: you still need a research question, processed data, a correct non-misleading table and figure, and an understanding of why. A static report for one group may be all you need.

### 17. Correction: the validity check falls back to a default, it doesn't stop ([Starter Dashboard: Control](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/dash03-starter-dashboard.html#control))

*01:32:21–01:39:26*

- **What the instructor had said**: that the check would throw an error for an invalid value.
- **What the code actually does**:
  - `selected_income %in% available_income_groups` asks "does it exist?"
  - The `!` flips that answer to "does it NOT exist?"
  - If the value doesn't exist, `selected_income <- available_income_groups[1]` takes the first valid value.
  - Because the list is sorted alphabetically, the first value is the high income group.
- **Changing the fallback**: using `[3]` instead picks the middle income group, which is third in the alphabetical list.
- **Report vs web app**:
  - In a report where you type the value, you would want the code to **stop** with an error on a mistake.
  - On a website, crashing on a typo is a terrible user experience, so a default value is reasonable.
- **Silent fallbacks hide mistakes**: you typed "low" but the title says "middle". That mismatch is only visible because the title uses the variable, not hard-coded text. Always look at your rendered output.
- **Preset values where you can**: anything you or a user must type exactly is a candidate for a preset choice.

> [!WARNING]
>
> A fallback default means a typo won't break your code; it will quietly analyse the wrong group. Check that your titles and tables say what you expected, and read the code: the AI's "check" may not do what you assume.

### 18. Prompting an LLM to write captions: context and your own draft first

*01:40:33–01:50:12*

- **Set up and verify first**: the instructor set `selected_income` to low income and printed it to confirm. He checked the table values (about 28 to 34) against his notes.
- **A long, guiding prompt** told the model:
  - the task: adapting a Quarto dashboard;
  - the audience;
  - the results table, pasted as plain text (it needn't be nicely formatted);
  - the cohort (aged 20–80) and the source (NHANES);
  - that the data are unweighted and purely descriptive, with no cause or correlation claimed;
  - known limitations, such as the missing COVID cycle.
- **Images as input**: many models accept a pasted image of the figure, even if they can't generate images.
- **Dictation**: long context is easier to speak. The instructor uses macOS speech-to-text for long prompts.
- **Write your own description first**: his draft was the caption already in the starter: "Descriptive, unweighted classroom summary. Missing BMI, income group, cycle, and out-of-cohort ages are excluded."
  - Then ask the model to make it better. Bullet points of what's in your head work well.
- **Your writing as a sample**: the more of your own writing in a document, the more the output sounds like you.
- **AI-written text is recognisable**: it can look impressive to someone new to these tools, but regular users spot it, because "no one writes like this".
  - The instructor keeps "AI dump" and "human summary" sections separate in his own open-source work.

> [!WARNING]
>
> In professional and open-source settings, unedited AI output is often not read at all: it signals you didn't read it yourself. Curate your responses by writing your own explanation and having the AI edit it.

### 19. Evaluating the AI's captions

*01:50:12–01:57:05*

- **Request**: three alternative captions.
- **Caption 1**: "values broadly stable early on and higher in later listed cycles". Technically true, but risky.
  - With a truncated y-axis, the difference is about 1 BMI point, which may not be meaningful.
  - For a socioeconomic group, this kind of statement can overclaim.
- **Caption 2**: "mean BMI ranging from 28 to 34 across the listed cycles". This is better. It reports the range without claiming a trend, and allows for values that simply fluctuate.
- **Caption 3**: "2021–2023 has the highest listed mean". Also valid and not overstated, but it steers the reader's eye to one cycle, so you need a reason to emphasise it.
- **Wording directs attention**: small wording changes focus the reader differently and feed into your larger story.
- **Paste validated tables**: an agent may regenerate its own code to get numbers, or rewrite your code, and you may not catch it. Pasting tables you have already checked keeps it working from the right numbers.

### 20. Building a verification checklist into your prompt ([Starter Dashboard: Limitation](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/dash03-starter-dashboard.html#limitation))

*01:57:05–02:04:44*

- **Tell it to verify**: e.g. "don't just tell me 2021–2023 has the highest mean, go confirm it against the table and the plot".
- **Training data can override your data**: at a July talk, presenters flipped the correlations in a very common dataset. Asked to describe the plot, models still said horsepower and miles per gallon are negatively correlated, because that relationship dominates their training data.
- **Insist on "unweighted"**: national longitudinal surveys like NHANES come with survey weights. Readers must not assume the summary is weighted.
- **No causal or correlation claims**: report descriptive statistics only. If you do say "correlated", report a correlation number.
- **No population claims**: this is a preprocessed classroom version of NHANES, so it supports no claims about the U.S. population, and certainly not the Canadian population. Also tell the model not to call anything "significant".
- **Careful with "keep the wording simple"**: statistics classes insist on precise, sometimes clunky sentences, because small word changes alter the interpretation. Simplification can break that.
- **Result**: the revised captions all said "unweighted descriptive summary" and avoided claims about an overall trend. That was appropriate given only about a 2-point BMI change.

> [!WARNING]
>
> Make sure every caption explicitly says the summary is unweighted. Survey data analysed without its survey weights does not describe the population, and a reader who assumes it is weighted will misinterpret it.

> [!WARNING]
>
> Don't trust an LLM's description of a figure: it may report what its training data says instead of what your plot shows. Explicitly tell it to confirm every claim against your table and figure.

### 21. This week's homework: Assignment 7 ([Assignment 7: Dashboard KT Prototype](https://ehsanx.github.io/HDSx/assignments/assignment07-dashboard/README.html#tasks))

*02:04:44–02:05:28*

- **The assignment**: the Dashboard KT Prototype.
- **What to do**:
  - copy the dashboard starter into the submission folder;
  - work through refactoring parts of the code;
  - write an example audience, the research question, and the result.
- **Studio time**: the last 30 minutes, after the break, were for working on it. The instructor stayed to check everyone's code and submissions and to help with the refactoring.
- **Optional**: leaving early was allowed.

## Code from class

### Loading the data

Textbook: [Starter Dashboard: Setup](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/dash03-starter-dashboard.html#setup)

```r
library(tidyverse)
library(knitr)

candidate_paths <- c(
  "examples/nhanes-equity/data/nhanes_equity_v6.csv",
  "../../examples/nhanes-equity/data/nhanes_equity_v6.csv"
)

data_path <- candidate_paths[file.exists(candidate_paths)][1]  # first path that exists
if (is.na(data_path)) {
  stop("Could not find examples/nhanes-equity/data/nhanes_equity_v6.csv")
}

nhanes <- read_csv(data_path, show_col_types = FALSE)          # ~105,000 rows
```

### The control: the selected income group

Textbook: [Starter Dashboard: Control](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/dash03-starter-dashboard.html#control)

```r
available_income_groups <- sort(unique(na.omit(nhanes$IncomeGroup)))  # sorted alphabetically: High, Low, Middle
selected_income <- "Low Income (<1.3)"

if (!selected_income %in% available_income_groups) {   # "if it is NOT a valid group..."
  selected_income <- available_income_groups[1]        # ...silently fall back to the first one (High)
}

selected_income
```

The instructor also showed the simplest acceptable version, a single assignment used as a placeholder, and tested another group:

```r
selected_income <- "Low Income (<1.3)"
selected_income <- "Middle Income"     # change, save, re-run everything below
```

To show that the fallback picks by position, he changed `[1]` to `[3]`. With an invalid value, the middle income group was then selected:

```r
  selected_income <- available_income_groups[3]   # third alphabetically = Middle Income
```

### Summary table

Textbook: [Starter Dashboard: Summary](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/dash03-starter-dashboard.html#summary)

```r
dashboard_summary <- nhanes |>
  filter(
    Age >= 20,                        # inclusive at both ends
    Age <= 80,
    IncomeGroup == selected_income,   # the placeholder, not hard-coded text
    !is.na(BMI),                      # dropped missing values: document these!
    !is.na(Cycle)
  ) |>
  group_by(Cycle) |>
  summarise(
    n = n(),
    mean_bmi = round(mean(BMI), 1),
    .groups = "drop"                  # don't leave the result grouped
  )

kable(dashboard_summary)              # expect 11 rows, one per cycle
```

In class, the lower age bound was also pulled out into a variable, `age_lower <- 20`, and used as `Age >= age_lower` in the filter. Changing it to `age_lower <- 30` moved the first cycle's mean BMI from 28.8 to 29.3.

### Visualization

Textbook: [Starter Dashboard: Visualization](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/dash03-starter-dashboard.html#visualization)

```r
ggplot(dashboard_summary, aes(x = Cycle, y = mean_bmi, group = 1)) +
  geom_line(linewidth = 0.8, color = "#2f6f73") +
  geom_point(size = 2.4, color = "#2f6f73") +
  labs(
    title = paste("Mean BMI for", selected_income),   # title follows the control
    subtitle = "Adults age 20-80 in the prepared NHANES Health Equity classroom dataset",
    x = "NHANES cycle",
    y = "Mean BMI",
    caption = "Descriptive, unweighted classroom summary. Missing BMI, income group, cycle, and out-of-cohort ages are excluded."
  ) +
  theme_minimal(base_size = 12) +
  theme(axis.text.x = element_text(angle = 45, hjust = 1))
```

The class critiqued this figure without changing its code. The y-axis doesn't start at zero, the axis range changes with each income group, and the line connects straight across the missing COVID-era cycles. In the Shiny demo the same code ran with `input$selected_income` in place of `selected_income` and `dashboard_summary()` in place of `dashboard_summary`.

### What went wrong live

- **Codespace restarted**: the Codespace restarted just as the demo began, and the class waited for it to come back.
- **AI answered in the wrong language**: asked how many unique cycles there were, the model used a shell command on the CSV instead of R. Asking it to "make that calculation in R" produced `n_distinct()` with `na.rm = TRUE`, which confirmed the same 11 cycles.
- **Misreading the validity check**: the instructor first said the `if` check would throw an error for an invalid income group. Testing it with a nonexistent value showed no error: the code silently fell back to the first group alphabetically (High Income). He corrected this after the break.

## Questions

- **Q:** When we filter and drop missing values, should we document and keep track of where they're dropped, and how?
  **A:** Yes. Put it in a figure caption, a comment, or written prose. In an academic presentation it belongs in the caption. You don't always have to show a full missingness table, but keep backup slides showing how many are missing BMI, how many are missing cycle, and how many are missing both, because someone will ask. Clinical trial papers do this with a flow diagram showing how many people were excluded at each step and why.
- **Q:** (question inaudible) Does the starter's validity check actually stop with an error when an invalid income group is typed, and is that the right behaviour?
  **A:** No. The check flips "is it in the list?" with `!` and, if the value is invalid, assigns the first valid group as a default. Whether that is good depends on context. A report should stop on a mistake. A web dashboard should not crash on a typo, so a default is reasonable. Either way, check that your titles and tables show the group you meant.

## Assignments

- [ ] [Assignment 7: Dashboard KT Prototype](https://ehsanx.github.io/HDSx/assignments/assignment07-dashboard/README.html): copy `assignments/assignment07-dashboard/dashboard-starter.qmd` to `assignments/assignment07-dashboard/submission/dashboard.qmd`, work through refactoring the code, and state an audience, a research question and the result. Due the Monday after the Week 8 class, 4 PM. It counts toward the best-4-of-6 set.

## Textbook

- [Week 8: Overview](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/#overview): why this week is a Quarto dashboard prototype, with Shiny as a demo only.
- [What a Dashboard Is, and Three Pathways](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/dash01-overview-and-pathways.html#three-pathways-three-roles-in-this-course): Quarto vs Shiny vs JavaScript-based dashboards.
- [From One Finding to a Prototype: The 1-1-1-1-1 Rule](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/dash02-from-eda-to-prototype.html#the-1-1-1-1-1-rule): audience, question, one control, visualization, limitation.
- [Starter Dashboard: Setup](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/dash03-starter-dashboard.html#setup): loading the cached NHANES CSV.
- [Starter Dashboard: Summary](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/dash03-starter-dashboard.html#summary): the filter, `group_by()` and `summarise()` walked through in class.
- [Starter Dashboard: Control](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/dash03-starter-dashboard.html#control): the `selected_income` placeholder and its fallback check.
- [Starter Dashboard: Visualization](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/dash03-starter-dashboard.html#visualization): the line plot whose title follows the control, and whose axes the class critiqued.
- [Testing, Privacy-Safe Publishing, and the Shiny Demo: Part 3](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/dash05-testing-privacy-and-shiny-demo.html#part-3-the-shiny-exemplar-demonstration-only): the Shiny app demoed in class.
- [Starter Dashboard: Limitation](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/dash03-starter-dashboard.html#limitation): unweighted, descriptive, no causal or population claims, which the caption prompt enforced.
- [Assignment 7: Dashboard KT Prototype](https://ehsanx.github.io/HDSx/assignments/assignment07-dashboard/README.html#tasks): this week's homework.

---

- prompt: prompt-notes.md @ 47ff9ea
- prompt-hash: d3f96f95a529
- model: claude-opus-5-5 (requested: opus)
- backend: claude
- inputs: transcript-plaud.md, materials.md
- generated: 2026-12-02
