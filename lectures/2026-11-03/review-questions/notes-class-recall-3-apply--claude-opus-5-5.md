# Refactoring a Quarto report into a dashboard prototype: review questions, tier 3 — Apply

Date: 2026-11-03

Instructor: Daniel Chen

*Tier 3 of 5: Apply. Work each situation through before you read the answer; tiers 1 (Remember) and 2 (Understand) cover the facts and reasons it relies on.*

## 1. From exploration to refactoring, and how Shiny and JavaScript fit in ([What a Dashboard Is, and Three Pathways](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/dash01-overview-and-pathways.html))

*00:09:29–00:14:23*

- **Q:** You want three views of the same BMI figure, each for a different value of one variable. What do you do instead of copy-pasting the figure code three times?
    - **A:** Refactor the code. Pull the value you keep changing out into one place, so changing it and re-rendering gives you a new view. Refactoring changes the code's structure so that this kind of change is easier, and it is the first step towards an interactive dashboard. *(00:11:08)*

- **Q:** You have refactored your Quarto analysis so that the value you change sits in one variable, and now you want a Shiny version. How do you prompt the LLM to get a good first result?
    - **A:** Ask it to design a Shiny dashboard around what you have already done. Your refactored variable, table and figure show it exactly which targets to work with. That guidance is what makes a good first result more likely. *(00:11:56)*

- **Q:** You ask an AI for "a Quarto dashboard that renders as HTML", and it gives you JavaScript instead of R. Can you use it for the dashboard part of this week's assignment?
    - **A:** Yes. Quarto can handle pure JavaScript, and that is acceptable for this part of the assignment. Expect an AI to suggest JavaScript for this request, because JavaScript is what makes web pages interactive. *(00:03:31)*

- **Q:** You want interactivity that works inside GitHub Codespaces, where Shiny's port forwarding is unreliable. What do you guide the LLM to use, and what changes in the code chunk?
    - **A:** Guide it to use Observable JS instead of Shiny. The chunk engine changes from the `r` you are used to (three backticks, then `{r}`) to `ojs`. The interactive parts are then written in JavaScript rather than R. This is a large, optional extra. *(00:12:41)*

## 2. Designing a dashboard: audience, question, one control, limitation ([From One Finding to a Prototype: The 1-1-1-1-1 Rule](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/dash02-from-eda-to-prototype.html))

*00:14:23–00:20:33*

- **Q:** You have a cleaned data frame and are about to build a summary table or figure for a dashboard. In order, what do you pin down first?
    - **A:** First, who you are presenting to; the audience can be yourself, but name it. Second, the actual question you are trying to explore. Third, the one piece of interactivity you will give that audience. *(00:15:12)*

- **Q:** While analysing your data, you keep copying the same code twice so you can look at two subsets of one variable. What does that tell you about your dashboard?
    - **A:** That variable is a good candidate for a control, such as a dropdown, a radio button or a box the user types into. Repeatedly copying code to compare subsets shows you which interaction the user actually needs. *(00:15:41)*

- **Q:** You are planning a dashboard and want several dropdowns, buttons and click events at once. Where do you start?
    - **A:** Start from one piece of interactivity. Real dashboards often end up with several controls, but you add more as you go. *(00:16:34)*

- **Q:** Your dashboard shows mean BMI only by income group. What limitation do you name, and what next step could follow from it?
    - **A:** The limitation is that it only looks at one variable. A next step could be to add age, because income group and age may interact as socioeconomic factors. You would then expand the view to see whether the combination differs. *(00:19:22)*

## 3. Know your data before you prompt the AI

*00:20:33–00:23:25*

- **Q:** You ask an LLM for the mean, median, minimum and maximum of BMI by income group. Before reading its code, how many rows of output do you expect?
    - **A:** About three rows, one per income group. Having that ballpark in advance is how you check that the AI wrote the code correctly. *(00:22:12)*

- **Q:** This is your first time looking at the income group variable, so you don't yet know what to expect from a summary by income group. How do you build that expectation?
    - **A:** Get a count of the income group values, or pass the variable to `ggplot()` with `geom_bar()` and plot it. You would see three groups plus a missing category. That tells you roughly what the grouped summary should contain. *(00:22:31)*

- **Q:** You asked for a BMI summary *by* income group, and the code an LLM wrote for it has no `group_by()` in it. What do you conclude?
    - **A:** Something is off. A breakdown by income group should show a `group_by()` on income group. Don't accept the code passively: compare it with what you expected, and question or fix it before you trust the output. *(00:22:50)*

## 4. The dashboard starter: filtering and dropping missing values ([Summary](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/dash03-starter-dashboard.html#summary))

*00:24:16–00:31:34*

- **Q:** The NHANES dataset has about 105,000 rows. You run the starter's `filter()` step on `Age`, `IncomeGroup`, `BMI` and `Cycle`. What size of result do you expect?
    - **A:** Fewer than 105,000 rows. Every condition in the filter can only remove rows, so a result as large as the original would mean the filter did nothing. *(00:25:40)*

- **Q:** You want ages 20 to 80 with both ends included, and you prompt an AI with "filter between 20 and 80". What do you do with the code it returns?
    - **A:** Check whether both ends are included, and edit the code if they aren't. The starter keeps both ends with `Age >= 20` and `Age <= 80`. The alternative is to prompt explicitly for "greater than or equal to 20" so the AI writes it that way from the start. *(00:26:13)*

- **Q:** You need mean BMI by `Cycle`, and some rows are missing `BMI` or `Cycle`. What are your two options for handling them?
    - **A:** Either drop the rows in the filter with `!is.na(BMI)` and `!is.na(Cycle)`, or keep them and use `na.rm = TRUE` inside the summary function. There is no fixed rule, and doing both is acceptable. Either way, you must keep track of where the missing values were dropped. *(00:27:42)*

- **Q:** You filter NHANES, keep only age, income, BMI and cycle, drop the rows missing BMI or cycle, and save the result as a CSV for a colleague. What must go with the file?
    - **A:** Tell them that the rows where BMI and cycle are missing have already been dropped. Otherwise they may think the dataset is complete, because the original survey results were complete. *(00:28:52)*

- **Q:** You present a table described as "people aged 20 to 80" after dropping missing values, and the AI that helped you never mentioned missingness. What do you prepare before presenting?
    - **A:** Calculate how many people were missing, because once you say you dropped them, someone will ask. The AI may not prompt you to do this, so you have to think of it yourself. The number can go in the figure caption. *(00:30:21)*

## 5. Missing data in presentations, exclusion criteria and overclaiming

*00:31:34–00:37:53*

- **Q:** You are giving an academic presentation of a table built after dropping missing values. Where does the missingness go, and do you need to show the full missingness table?
    - **A:** List it in the figure caption. You don't always have to present the full missingness table. *(00:32:59)*

- **Q:** Your BMI-by-cycle analysis dropped rows missing `BMI` and rows missing `Cycle`. What do you put on backup slides in case someone asks?
    - **A:** Put a table or figure in an appendix of backup slides showing how many people are missing BMI, how many are missing cycle, and how many are missing both. You have already done this work, so include it, because the question may come up. *(00:34:09)*

- **Q:** Your study sample shrinks from 105,000 people to about 10,000 after applying inclusion and exclusion criteria. What do you show readers next to your Table 1?
    - **A:** Show a flow diagram of how many people were filtered out at each step and why. Readers can then see where the other people went, as clinical trial papers commonly show. *(00:35:22)*

- **Q:** An LLM drafts a caption for your summary of ages 20 to 80, with missing values dropped. What do you check before keeping the caption?
    - **A:** Check that it doesn't overclaim beyond the group actually measured. You can only make claims about the people you studied. Here that means nothing about people under 20 or over 80, and nothing about the people whose values were dropped. *(00:36:31)*

## 6. Checking the number of cycles, and why `.groups = "drop"` appears ([Summary](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/dash03-starter-dashboard.html#summary))

*00:40:37–00:45:00*

- **Q:** You have found that `Cycle` has 11 unique values. How many rows do you expect from `group_by(Cycle) |> summarise(n = n(), mean_bmi = round(mean(BMI), 1), .groups = "drop")`?
    - **A:** About 11 rows, one per cycle. Knowing the number of unique values first lets you test whether the grouped output is correct, rather than trusting the code because the LLM gave it to you. *(00:41:59)*

- **Q:** You ask an LLM how many unique cycles there are, and it answers with a shell command that reads the CSV directly instead of with R. How do you become more confident in its answer of 11?
    - **A:** Ask the same question a different way, for example "Can you make that calculation in R?". If the second method gives the same value, you can be more confident it is right. *(00:42:32)*

- **Q:** The R code an LLM gives you for counting cycles uses `n_distinct()`, a function you haven't seen before. What do you do before relying on it?
    - **A:** Read what the function actually does. Then check that it is applied to the right variable, `Cycle`, and that missing values are handled with `na.rm = TRUE`. Only then accept its result of 11. *(00:43:08)*

- **Q:** You run `group_by(Cycle) |> summarise(...)` without dropping the groups, save the result, and then compute something else from it. What can go wrong, and how do you prevent it?
    - **A:** The data frame stays grouped, so the later calculation may be done per cycle when you didn't intend that. Prevent it with `.groups = "drop"` inside `summarise()`, or with `ungroup()` afterwards. This has bitten people in the past. *(00:44:26)*

## 7. Why a placeholder variable instead of grouping by everything ([Control](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/dash03-starter-dashboard.html#control))

*00:45:00–00:48:38*

- **Q:** You `group_by()` both cycle and income group to see all three income groups across 11 cycles. How many rows do you get, and why might you choose a filter control instead?
    - **A:** You get 3 × 11 = 33 rows. That is correct, but 33 rows filling a page is hard to present on a dashboard, in a report or in a figure. An interactive filter lets the user focus on one income group at a time. *(00:45:38)*

- **Q:** You print the summary table for the low income group in plain (not "pretty") form. What shape do you check for?
    - **A:** 11 rows, matching the 11 cycles. It should also have three columns: the cycle, the count `n`, and mean BMI. *(00:46:41)*

- **Q:** Your summary works for `"Low Income (<1.3)"`, and you also want the middle and high income tables. What do you do?
    - **A:** Pull the filter value out into a variable, `selected_income`, and use `IncomeGroup == selected_income` in the filter. Don't copy-paste the code three times. Changing that one variable then gives you each table. *(00:47:08)*

- **Q:** Your `filter()` call has grown complicated, and you keep changing one value buried inside it. Where do you put that value?
    - **A:** Pull it out of the complicated code into its own variable, so that all your controls sit in one place, separate from where the calculations happen. To change the analysis, you then edit only that one line. *(00:48:09)*

## 8. Reading the validity check and adding more "knobs" ([Control](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/dash03-starter-dashboard.html#control))

*00:51:42–00:58:30*

- **Q:** You run `sort(unique(na.omit(nhanes$IncomeGroup)))` one piece at a time, starting from `nhanes$IncomeGroup`. Predict what each step gives you.
    - **A:** `nhanes$IncomeGroup` is the whole column: all 105,000 values, with missing ones among them. `na.omit()` removes the missing values, leaving fewer than 105,000. `unique()` keeps only the distinct valid groups. `sort()` puts them in order. *(00:53:06)*

- **Q:** You expect `available_income_groups` to come out in the order low, middle, high. What order does `sort()` actually produce?
    - **A:** Alphabetical: high, low, middle. `sort()` sorts the text alphabetically, not by the meaning of low, medium and high. *(00:53:47)*

- **Q:** You use the simplest version of the control with no validity check, and type `selected_income <- "low income"` with a lowercase l. What does the summary table show?
    - **A:** An empty table. The filter matches text exactly, and the data contain `"Low Income (<1.3)"` with a capital L, so no rows match. *(00:54:27)*

- **Q:** AI-generated code for your control contains an `if` with `%in%`, and you don't understand why it is there. What do you do?
    - **A:** Paste it into Copilot and ask it to explain why the code exists. An `if` is a telltale sign of defensive programming. Here it checks whether the value you typed is one of the valid income groups. *(00:55:51)*

- **Q:** You want to compare adults aged 30–80 with adults aged 20–80 without editing the filter each time. What do you change, and what do you expect in the output?
    - **A:** Create a variable for the lower age bound, starting at 20, and use it in the age filter. Set it to 30 and re-run the code. The values change because the underlying data are different: the first cycle's mean BMI went from 28.8 to 29.3. *(00:56:35)*

## 9. Making the figure title follow the variable ([Visualization](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/dash03-starter-dashboard.html#visualization))

*00:58:30–01:04:55*

- **Q:** You switch `selected_income` to `"Middle Income"`, but your figure title still reads "Mean BMI for Low Income". What is wrong, and how do you fix it?
    - **A:** The title is hard-coded, so it doesn't follow the parameter. Build it from the variable with `title = paste("Mean BMI for", selected_income)`. The title then always names the selected group. *(01:00:39)*

- **Q:** In your dataset, the codebook stores low income as the value `1`, and your title is built from the income variable. What will the title say, and what do you do about it?
    - **A:** It will say "Mean BMI for 1". Recode the variable, or create a new column with readable text such as "Low Income", so the actual text can go straight into the figure title. *(01:01:06)*

- **Q:** You change `selected_income` from low to middle income in your Quarto file. In order, what do you do to see the correct result?
    - **A:** Replace the value and save the file. Then re-run all the code below it, including the figure chunk. Finally, check that the figure changed and that the title now names the middle income group. *(01:04:38)*

- **Q:** To produce a report for a different income group, you find yourself running find-and-replace on "Middle Income" throughout your code. What should that prompt you to do?
    - **A:** Refactor. Replace every hard-coded occurrence with a variable that is set once, so a single change fills in everywhere else. Find-and-replace is one of the worst ways to keep a report up to date. *(01:03:22)*

## 10. What makes this figure deceptive

*01:04:55–01:10:52*

- **Q:** Your line chart of mean BMI by cycle has a y-axis running from about 28 to 30. What impression does it give, and what would the same data look like with the y-axis starting at zero?
    - **A:** Because the axis doesn't start at zero, it exaggerates the BMI changes and makes them look large. Grounded at zero, the line would look almost flat, because 20 to 30 BMI points over the years is a very small change. *(01:05:40)*

- **Q:** Your cycle axis skips the COVID-era cycles, so one line segment silently spans about three years. How do you fix the figure and the table?
    - **A:** Insert an empty row for the missing cycle, with every other value `NA`. The figure then shows a gap or a dotted line for that span, and the table shows `NA`. You can prompt an AI to insert the missing cycles this way. *(01:07:01)*

- **Q:** A cycle you expected is absent from your summary table. What two causes do you check?
    - **A:** First, whether you removed it yourself when dropping missing values. Second, whether it never made it into the dataset at all. These are two subtle and different reasons for absent data. *(01:08:17)*

- **Q:** You switch between income groups, and both the line and the y-axis range change each time. What does this hide, and how do you fix it?
    - **A:** Every group seems to trend upward by the same amount, so you lose the magnitude: you can't tell whether it is 10 BMI points or 2. Fix the y-axis at a common range, for example with its bottom at 20 if it doesn't start at zero. The trends can then be compared across groups. *(01:09:40)*

## 11. Shiny input widgets for the refactored variable

*01:11:01–01:22:28*

- **Q:** In order, how do you get from a working Quarto report to a dashboard control for income group?
    - **A:** Get the code working. Choose the one control you want, here the income group. Refactor it into one variable and check that changing it by hand updates the rest of the code. Then turn its unique values into options the user can select. *(01:12:10)*

- **Q:** Users of your dashboard must type the income group into a text box. What goes wrong, and what do you use instead?
    - **A:** They will mistype values such as `"Low Income (<1.3)"`, `"Middle Income"` or `"High Income (>3.5)"`, which are inconsistent and case-sensitive. A typo then returns no results. Use a selection widget, so users click an option and cannot misspell it. *(01:14:25)*

- **Q:** Your control has about three options, and users may want to tick more than one. Which input do you choose?
    - **A:** A checkbox group. It works well for around three options and allows multiple selections, like brand filters when shopping online. *(01:13:28)*

- **Q:** Your control has many options, and you don't want them all displayed on the page. Which input do you choose?
    - **A:** A dropdown (select). Users can still click an option rather than type it, but the list stays collapsed until they need it. *(01:16:50)*

- **Q:** Your dashboard filters on U.S. states, with 50 states plus the territories. Which input do you choose, and why?
    - **A:** A selectize dropdown. It has search built in, so users type the state's name instead of scrolling through the whole list. It can also allow multiple selections. *(01:17:44)*

- **Q:** You want users to compare two income groups at once, but your summary code filters on a single `selected_income`. What has to change?
    - **A:** Two things. Modify the code so it can take one or more income groups, and use an input that allows multiple selections: a checkbox group, or a special select dropdown that permits more than one choice. *(01:17:04)*

- **Q:** You want your dropdown to show readable labels while your code receives a specific value. How does a select input handle this?
    - **A:** Its choices map what the user sees to what the code sees, so you control both. The selected value can then be saved to a variable and reused, in place of a hard-coded string. *(01:21:04)*

## 12. Demo: the same analysis as a Shiny app ([Part 3 — The Shiny exemplar (demonstration only)](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/dash05-testing-privacy-and-shiny-demo.html#part-3-the-shiny-exemplar-demonstration-only))

*01:22:56–01:31:42*

- **Q:** Your Shiny app loads with nothing selected in the income group dropdown. What happens to the figure and table, and how do you prevent it?
    - **A:** The variable becomes `NA`, the filter matches nothing, and nothing renders. Set the app to start up with one of the options already selected. *(01:26:25)*

- **Q:** You plan to talk specifically about the low income group when you present your Shiny app. How do you set up the dropdown?
    - **A:** Make the low income group the initial selection, so it is the first thing people see. Choose the default deliberately, for example a group you found something interesting about. *(01:26:53)*

- **Q:** You move your Quarto filtering and plotting code into a Shiny app. What changes in how the code refers to the selected income group and to the summary data?
    - **A:** `selected_income` becomes `input$selected_income`. The `$` is there because the value comes from Shiny's input. The summary is referred to as `dashboard_summary()`, with round parentheses. Otherwise the filtering and plotting code, including the title, stays essentially the same. *(01:28:37)*

- **Q:** Your dashboard needs a lot of interpretive text: findings, the data source and limitations. Where can you put it without crowding the figure?
    - **A:** Plan a place for it, for example a separate tab such as an "About" page that lists the limitations. Interpretive text still matters in a dashboard, so it needs a home. *(01:24:11)*

- **Q:** You open AI-written Shiny code full of words you haven't seen before. How do you work through it?
    - **A:** Start from the parts you understand, such as the data loading and the filter and summary code you already know. Then ask about each new word from there. That way you learn the new components gradually. *(01:28:14)*

## 13. Correction: the validity check falls back to a default, it doesn't stop ([Control](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/dash03-starter-dashboard.html#control))

*01:32:21–01:39:26*

- **Q:** With the starter's check `if (!selected_income %in% available_income_groups) { selected_income <- available_income_groups[1] }`, you set `selected_income` to a value that doesn't exist. Predict the result.
    - **A:** No error. The `!` flips "does it exist?" to "does it not exist?", so for an invalid value the code assigns the first valid group instead. Because the list is sorted alphabetically, that is the high income group. *(01:35:00)*

- **Q:** You change `available_income_groups[1]` to `available_income_groups[3]` in the fallback, then enter an invalid income group. Which group does the code select?
    - **A:** The middle income group. In the alphabetically sorted list (high, low, middle), middle is the third item. *(01:36:47)*

- **Q:** You typed the value for low income into the control, but your rendered figure title says middle income. What happened?
    - **A:** What you typed wasn't an exact valid value, so the check silently fell back to the default group. The code ran through without failing. Look at your rendered output: the mismatch is only visible because the title uses the variable, not hard-coded text. *(01:37:25)*

- **Q:** Your output is a report where you type the income group yourself, and you don't want a typo to analyse a different group silently. How do you modify the check?
    - **A:** Replace the fallback with code that throws an error and stops when the value isn't in the valid list. For a report, stopping on a mistake is a reasonable thing to ask. A silent default would analyse the wrong group without telling you. *(01:35:58)*

- **Q:** Your output is a public web dashboard, and a user enters a value that doesn't exist. Do you stop with an error or fall back to a default?
    - **A:** Fall back to a default. Crashing the whole site on a typo is a terrible user experience, and a sensible default keeps things from breaking. *(01:36:17)*

## 14. Prompting an LLM to write captions: context and your own draft first

*01:40:33–01:50:12*

- **Q:** You are about to ask an LLM to interpret your low income results. What do you check first?
    - **A:** Confirm the control is set the way you think: print `selected_income` to check it is low income. Then check that the table and figure values match what you expect. That way you are not giving the model the wrong group's results. *(01:40:59)*

- **Q:** You are writing a prompt asking an LLM to draft captions for your dashboard. What context do you include?
    - **A:** Include:
        - the task: adapting a Quarto dashboard;
        - the audience;
        - your table of results;
        - the cohort (ages 20 to 80) and the source (NHANES);
        - that the data are unweighted;
        - that it is a descriptive table that claims no cause or correlation;
        - known limitations, such as the missing COVID cycle.

      The model doesn't know these things unless you tell it. *(01:42:55)*

- **Q:** Your results table is plain console output, not nicely formatted. Do you need to reformat it before pasting it into the chat?
    - **A:** No. As long as it is in some plain-text form, you can paste the raw table, and the model can generally work out that it is a table. *(01:42:20)*

- **Q:** You want the LLM to take your figure into account without writing its own code to redraw it. What can you do?
    - **A:** Copy the figure and paste it into the chat. Many models accept images as input, even though not all of them can generate images. *(01:45:01)*

- **Q:** In order, how do you get a good caption from an LLM?
    - **A:** First write your own description, for example "Descriptive, unweighted classroom summary. Missing BMI, income group, cycle, and out-of-cohort ages are excluded." Then give it to the model and ask it to make it better. Bullet points of what is in your head work well as a starting point. *(01:45:20)*

- **Q:** An LLM has written a long, polished paragraph about your results, and you are tempted to submit it unedited. What is the risk, and what do you do instead?
    - **A:** People who use these tools regularly recognise unedited AI output, and in professional and open-source settings they often don't read it at all, because it signals you didn't read it either. Write your own explanation and have the AI edit it. The more of your own writing it works from, the more the result sounds like you. *(01:48:16)*

## 15. Evaluating the AI's captions

*01:50:12–01:57:05*

- **Q:** An LLM's caption says mean BMI values "are broadly stable early on and higher in later listed cycles". What do you check before keeping it?
    - **A:** Look at the actual figure. The y-axis is truncated, and the difference is only about one BMI point. The statement is technically correct, but for a socioeconomic group it risks overclaiming a trend. *(01:51:11)*

- **Q:** You want a caption that describes your low income results without claiming a trend. Which kind of statement do you choose?
    - **A:** Report the range: mean BMI for the low income group ranged from 28 to 34 across the listed NHANES cycles. It states the minimum and maximum without saying values rose. That allows for values that simply fluctuate. *(01:52:18)*

- **Q:** An LLM offers a caption saying that 2021–2023 has the highest listed mean. When would you choose it?
    - **A:** When you have a reason to focus the reader on that cycle, for example because you are looking at that particular year or building a case about change over time. The statement is valid and not overstated, but it steers the reader's eye to one cycle. *(01:53:09)*

- **Q:** You have already checked your filter and summary code, and you now ask an agent-mode LLM a question about your results. How do you stop it from producing its own, possibly wrong, numbers?
    - **A:** Paste your validated output tables into the chat. Otherwise the agent may write and run its own code, or rewrite yours. You might not catch that, and it could report the wrong values or the wrong highest cycle. *(01:55:12)*

## 16. Building a verification checklist into your prompt ([Limitation](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/dash03-starter-dashboard.html#limitation))

*01:57:05–02:04:44*

- **Q:** An LLM tells you that 2021–2023 has the highest mean BMI. What do you add to your prompt?
    - **A:** Tell it not just to state the claim but to go and confirm it against the actual table, and against the plot if you have one. You can't assume it is doing the right thing, so you have to ask it to verify what it reports back. *(01:57:37)*

- **Q:** You give an LLM a plot from a very well-known dataset in which you have changed the relationships, and its description matches the usual relationship rather than your plot. What happened, and how do you guard against it?
    - **A:** The model reported what its training data says rather than what your figure shows. When horsepower and miles per gallon had been flipped, models still called them negatively correlated. Explicitly tell the model to confirm every claim against your table and figure. *(01:58:23)*

- **Q:** Your NHANES summary is unweighted. What must every caption say, and why?
    - **A:** It must explicitly say the summary is unweighted. National longitudinal surveys like NHANES come with survey weights, and a reader who assumes the summary is weighted will interpret it differently. Put this requirement in your prompt. *(01:59:47)*

- **Q:** An LLM's caption for the classroom NHANES data describes mean BMI among "U.S. adults". What do you change?
    - **A:** Remove the population claim. This is a preprocessed classroom version of NHANES, so it supports no claims about the U.S. population, and certainly none about the Canadian population. Tell the model what you don't want to see, including the word "significant". *(02:00:51)*

- **Q:** You are tempted to write that BMI and income group are correlated in your descriptive summary. What do you do instead?
    - **A:** Stick to descriptive statistics, with no claims of cause or correlation. If you do say "correlated", report a correlation number to back it up. *(02:03:13)*

- **Q:** You add "please keep the wording simple" to your caption prompt for a lay audience. What do you check in the output?
    - **A:** Check that the simplification hasn't changed the meaning. Small changes in wording can completely change how a statistical result is interpreted, so a clunky but precise sentence may be the correct one. *(02:01:35)*

---

- prompt: prompt-recall-3-apply.md @ a4a33f4
- prompt-hash: c587751add14
- model: claude-opus-5-5 (requested: opus)
- backend: claude
- inputs: transcript-plaud.md, materials.md
- notes-input: notes-class-main--claude-opus-5-5.md @ 80e3bfab5191
- generated: 2026-12-02
