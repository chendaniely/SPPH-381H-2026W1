# Refactoring a Quarto report into a dashboard prototype: review questions, tier 2 — Understand

Date: 2026-11-03

Instructor: Daniel Chen

*Tier 2 of 5: Understand. Explain each answer in your own words before you read it; tier 1 (Remember) covers the facts, tiers 3 to 5 put them to use.*

## 1. What you are graded on in an AI-assisted course ([Overview](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/#overview))

*00:02:37–00:07:17*

- **Q:** Why is a working artifact, such as a figure, table, report or dashboard, no longer enough on its own in this course?
    - **A:** You always have Copilot or another LLM to help you get the work through, so producing something that works is now the bare minimum. Most of the grading is about whether you can describe the whole process: the decisions you made, why you made them, and what the limitations are. *(00:04:06)*

- **Q:** Why does the instructor compare presenting your project to answering "tell me about your last project" in a job interview?
    - **A:** In both settings, people judge how well you understand the material by how much detail you know about your own project. That includes what was tricky and what you struggled with. You should be able to talk through the problem that way, not just show that the artifact works. *(00:05:34)*

- **Q:** Explain why describing a wrong turn, such as "I first did it this way, it was doing something wrong, so I guided it another way", strengthens how you present your project.
    - **A:** First, it shows that you understood the problem: you ran into something specific and you explain how you dealt with it. Second, from an interviewer's point of view, it is evidence that you actually did the work yourself. *(00:06:16)*

- **Q:** What did the instructor mean when he said students would be "graded harshly"?
    - **A:** A figure that makes sense is a bare-minimum expectation, so it earns little on its own. What is graded is the presentation: how you talk about the work and how you got to that point. *(00:06:38)*

- **Q:** Why doesn't using an AI or LLM for your work lower the expectation that you can discuss it?
    - **A:** AI assistance is expected in the course. But relying on an AI does not mean you cannot talk about your work in a deep and meaningful way, and you are expected to. *(00:06:59)*

## 2. From exploration to refactoring, and how Shiny and JavaScript fit in ([What a Dashboard Is, and Three Pathways](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/dash01-overview-and-pathways.html))

*00:09:29–00:14:23*

- **Q:** Explain what refactoring does to your code, and why it is a step towards a dashboard.
    - **A:** Refactoring means modifying your code so that certain changes become easier to make. You might want several views of one figure, for example. Instead of copy-pasting the figure code three times, you change one variable and get a different view. Code refactored this way plays well into turning the analysis into an interactive dashboard. *(00:11:08)*

- **Q:** How does refactored code help when you later ask an LLM to "design a Shiny dashboard around what you've already done"?
    - **A:** Once your code is refactored, all the pieces are already in place. You have effectively prompted, hinted and guided the LLM towards the exact targets you want it to work with. The goal is to get a good first result out of the model. *(00:12:08)*

- **Q:** Explain how Shiny relates to JavaScript.
    - **A:** JavaScript is the language of the internet. When something on a web page updates because something else changed, JavaScript is typically doing it. Shiny writes that JavaScript for you, so you can stay in your R or Python data science ecosystem. *(00:13:53)*

- **Q:** What is the difference between a Quarto code chunk with the `r` engine and one with the `ojs` engine?
    - **A:** The engine named in the chunk header says which language runs the chunk. With OJS (Observable JS), you are no longer using R or Python: you are using JavaScript for the interactive components of the Quarto document. The instructor described this as a big, optional route for getting interactivity inside GitHub Codespaces. *(00:13:00)*

## 3. Designing a dashboard: audience, question, one control, limitation ([From One Finding to a Prototype: The 1-1-1-1-1 Rule](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/dash02-from-eda-to-prototype.html))

*00:14:23–00:20:33*

- **Q:** Why should you pin down who your audience is and what question you are exploring before building a figure or dashboard?
    - **A:** Outside class, you will always be doing work for a particular reason, so it helps to identify what that reason is. The audience can even be yourself. In an interview or a presentation, "why did you build this, and what are you trying to do?" is a question you are expected to be able to answer. *(00:18:18)*

- **Q:** How can your own exploratory analysis tell you which variable should become a dashboard control?
    - **A:** Suppose you keep copying the same code so that you can look at two subsets of a variable. That variable is a good candidate for a dropdown, a radio button, or a box the user types into. *(00:15:41)*

- **Q:** Explain how the control, the result and the presentation connect when you show a visualization.
    - **A:** Why you built the visualization flows into how it is used, and that flows into the control. The control produces a result, and from that result you point out what is interesting. All of this shapes how you present the visualization. *(00:18:43)*

- **Q:** Explain why a view that looks only at income group can be a limitation in a public health context.
    - **A:** Income group and age may have an interaction effect, because both are part of the socioeconomic factors in your research question. Studies have shown these variables are related. So looking at income alone is a limitation, and expanding to both variables would show whether anything differs. *(00:19:41)*

- **Q:** Why does the instructor say there is "always a next step", even for a flat report?
    - **A:** Every presentation has a limitation, and you should know when your visualization stops working, for example because it looks at only one variable. Knowing that limitation, and why you would want to look at other variables, points to what to build next. This applies to any report, not only dashboards. *(00:20:13)*

## 4. Know your data before you prompt the AI

*00:20:33–00:23:25*

- **Q:** Why should you have a ballpark idea of the answer before asking an LLM to compute something on your data?
    - **A:** Your expectation is how you check that the AI or LLM wrote the code correctly. If you have no sense of what to expect, you cannot tell when the code is wrong. The instructor's warning: don't be passive in how you work with the AI and your data. *(00:22:50)*

- **Q:** If you ask for the mean, median, minimum and maximum of BMI by income group, why should you expect a `group_by()` in the code and about three rows of output?
    - **A:** You asked for the result "by income group", so the code should group by that variable. If you know the variable has three income groups, you should get roughly three rows back. *(00:22:12)*

- **Q:** How can you build that expectation the first time you meet the income group variable?
    - **A:** Get a count of the income group values, or pass the variable to `ggplot()` with `geom_bar()`. Either way, you would see three groups plus a missing category. *(00:22:31)*

## 5. The dashboard starter: filtering and dropping missing values ([Starter Dashboard: Summary](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/dash03-starter-dashboard.html#summary))

*00:24:16–00:31:34*

- **Q:** The NHANES dataset has about 105,000 rows. Why should you expect fewer rows after the starter's `filter()` step runs?
    - **A:** The filtering step keeps only rows that meet its conditions: ages 20 to 80, the selected income group, and non-missing BMI and cycle. Every other row is removed, so the result should have fewer than 105,000 rows. *(00:25:40)*

- **Q:** Why does the instructor warn you to be careful when getting an AI to write the age filter `Age >= 20`, `Age <= 80`?
    - **A:** If you want both ends, 20 and 80, included, the filter must actually include them. Either prompt explicitly for "greater than or equal to 20", or ask for "between 20 and 80" and then go back and check or modify the code. *(00:26:13)*

- **Q:** What is the difference between dropping missing values in the filter with `!is.na(BMI)` and `!is.na(Cycle)`, and using `na.rm = TRUE` in the summary statistic?
    - **A:** The filter removes rows with missing BMI or cycle before anything is calculated. `na.rm = TRUE` instead tells the summary function to ignore missing values when it computes. There is no fixed rule. The instructor sometimes does both "because I don't trust myself", but either way you must keep track of what was dropped and report it. *(00:29:32)*

- **Q:** Why must you tell the person you hand a filtered CSV or Excel file to that rows with missing BMI and cycle were dropped?
    - **A:** You don't want them to think the dataset or table is complete when you actually dropped values. They might assume it is complete because the survey itself was complete. *(00:28:52)*

- **Q:** Why should you be ready to report how many people were missing, and why can't you count on the AI to remind you?
    - **A:** Once you say "I dropped the missing values", someone is going to ask how many people were missing. The AI might not tell you to make that calculation. You have to think it through yourself. A figure caption stating the number missing is an acceptable place to report it. *(00:30:41)*

## 6. Missing data in presentations, exclusion criteria and overclaiming

*00:31:34–00:37:53*

- **Q:** Why does the instructor recommend keeping an appendix of backup slides, for example on how many people are missing BMI, cycle, or both?
    - **A:** The goal is not to make extra slides. You have already done that work while thinking through the analysis, so you might as well include it, because it might come up when someone asks a question. *(00:33:28)*

- **Q:** What does the flow diagram next to Table One in a clinical trials paper show, and why is it there?
    - **A:** It shows how many people started in the study and how many were filtered out at each step because of inclusion or exclusion criteria. Readers can then see where the people went and why: for example, how a study went from 105,000 people to 10,000. *(00:35:22)*

- **Q:** Explain how a person can be excluded from a research study for being too healthy or too sick.
    - **A:** Research studies have inclusion and exclusion criteria. You might not be sick enough for the study, or you might be too sick for the treatment being studied, so you are filtered out. *(00:35:08)*

- **Q:** Why can't the starter's results say anything about people under 20 or over 80?
    - **A:** You can only make a claim about the population you actually did the research on. The filter dropped people outside ages 20 to 80, and people with missing values, so they are not covered. *(00:36:49)*

- **Q:** Letting an LLM draft a figure caption is fine. Why must you still review that caption?
    - **A:** You need to check that the caption does not overclaim: it must not describe a larger group than the one the data actually measures. *(00:36:31)*

## 7. Why captions and correctness matter more than running code

*00:37:53–00:40:37*

- **Q:** Why is a figure caption a good place to spell out limitations in a research paper?
    - **A:** Readers often go figure to figure: they look at Table 1, its title and its caption before reading the text. Also, figures and figure captions are not part of the word count, so you have room to explain the limitations there. *(00:38:01)*

- **Q:** Why must limitations be spelled out clearly?
    - **A:** Limitations affect how you draw conclusions from what you are looking at. *(00:38:18)*

- **Q:** How has grading changed now that students work with LLM tools?
    - **A:** It used to be that if your code worked, you got most of the points, because getting it to run yourself was the hard part. Now code running without error is the default. What is graded is whether everything around the code is actually correct. *(00:39:51)*

## 8. Checking the number of cycles, and why groups are dropped ([Starter Dashboard: Summary](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/dash03-starter-dashboard.html#summary))

*00:40:37–00:45:00*

- **Q:** Why find out how many unique values `Cycle` has before trusting the `group_by(Cycle)` summary?
    - **A:** If there are 11 unique cycles, you should expect around 11 rows in the summary. This is how you test, for yourself, whether code the LLM gave you is correct, instead of simply trusting it. *(00:41:59)*

- **Q:** Why ask an LLM the same question a second way, as the instructor did with "can you make that calculation in R?"
    - **A:** There are multiple ways to solve the same problem. Asking again in a different way makes the model recalculate it differently. If you get the same value, here 11 both times, you can be more confident the answer is right. *(00:42:32)*

- **Q:** The model answered the unique-cycles question without using R. What does that show about working with an LLM?
    - **A:** The LLM does whatever it does to give you an answer. Here it read the CSV file and wrote its own small piece of code to make the calculation. You therefore can't assume how it got the number, and you need ways to check it. *(00:41:50)*

- **Q:** If generated R code uses a function you haven't seen before, why is that worth stopping on?
    - **A:** It is a good cue to go and read what the function actually does. Then you can confirm it uses the variable you asked about, `Cycle`, and handles missing values the way you expect. *(00:43:08)*

- **Q:** Why does code drop the groups after `group_by()` and `summarise()`, with `.groups = "drop"` or `ungroup()`?
    - **A:** After a `group_by()`, the data frame stays in grouping mode. If you then made another calculation from it, the calculation might be done by cycle when you didn't want that, which "has hurt and bitten people in the past". The LLM now tends to write the group-dropping in for you. *(00:44:33)*

## 9. Why a placeholder variable instead of grouping by everything ([Starter Dashboard: Control](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/dash03-starter-dashboard.html#control))

*00:45:00–00:48:38*

- **Q:** Grouping by both cycle and income group would give every result at once. Why not present it that way?
    - **A:** It would produce 3 × 11 = 33 rows. On a dashboard, in a report or in a figure, you probably don't want 33 rows filling a page. An interactive filter lets the user hone in on one income group at a time. *(00:45:50)*

- **Q:** Interpret the printed low-income summary table, which had 11 rows and three columns.
    - **A:** Eleven rows is what was expected, because there are 11 cycles. The three columns are the values the code was meant to calculate: the number of people, the mean BMI, and the cycle itself. *(00:46:41)*

- **Q:** Why save the income value to a variable, `selected_income`, instead of copy-pasting the code three times for low, middle and high income?
    - **A:** It gives you one simple, clear location for a value you want to modify. To use a different income group, you only find that line and change the value. *(00:48:00)*

- **Q:** Why keep the values you plan to tweak separate from the code that does the calculations?
    - **A:** The filter part of your code can get really complicated. If you know a value will change constantly, pull it out of the complicated part. Then all your controls are in one place, separate from where the calculations happen. *(00:48:22)*

## 10. Reading the validity check and adding more "knobs" ([Starter Dashboard: Control](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/dash03-starter-dashboard.html#control))

*00:51:42–00:58:30*

- **Q:** Explain, piece by piece, how `sort(unique(na.omit(nhanes$IncomeGroup)))` builds `available_income_groups`.
    - **A:**
        - `nhanes$IncomeGroup` is the entire column: all 105,000 values, including missing ones.
        - `na.omit()` returns the same column without the missing values.
        - `unique()` keeps only the distinct values that exist.
        - `sort()` orders them.

      The result lists every valid income group in the column. *(00:53:28)*

- **Q:** Why doesn't sorting `available_income_groups` put them in the order low, middle, high?
    - **A:** `sort()` orders the values alphabetically, not by the actual low, middle, high meaning. So in this case the sort doesn't carry any meaningful order. *(00:53:47)*

- **Q:** What problem does checking whether `selected_income` is one of the valid income groups guard against?
    - **A:** Nothing stops you from typing "low" with a lowercase l instead of a capital L. The filter matches text exactly, so that typo would silently give an empty table. The check confirms that whatever you typed already exists in the column. *(00:54:27)*

- **Q:** Why does AI-generated code so often include checks like this `if`, and what can you do if one confuses you?
    - **A:** Checking inputs like this is defensive programming. The instructor guessed that LLMs are trained on R package code, which contains a lot of testing checks. If you're confused about why the code exists, paste it into Copilot and have it explain. *(00:55:51)*

- **Q:** After the lower age bound was pulled into its own variable and changed from 20 to 30, the first mean BMI went from 28.8 to 29.3. Interpret that change.
    - **A:** The summary was calculated on a different underlying dataset, because a different set of people passed the age filter. A variable near the top that sets the "knobs" lets everything below it update when you rerun the code. *(00:56:59)*

- **Q:** Explain how these placeholder variables lead towards a larger dashboard.
    - **A:** Each placeholder can become a control. The income group can become a dropdown that only lets the user pick valid income groups. The age bounds can become a slider that sets the lower and upper bound. *(00:57:59)*

## 11. Making the figure title follow the variable ([Starter Dashboard: Visualization](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/dash03-starter-dashboard.html#visualization))

*00:58:30–01:04:55*

- **Q:** Once the income group is a parameter, why must the figure title be built from `selected_income`, as in `paste("Mean BMI for", selected_income)`?
    - **A:** The income group can now be low, middle or high, so the visualization code must match that output. The title is no longer always "mean BMI for low income". Building it from the variable makes it name whichever group was selected. *(01:00:19)*

- **Q:** Why might you need to recode a variable before using its values in a figure title?
    - **A:** In a codebook, low income might be stored as the value `1`. Then the title would read "mean BMI for 1". Recoding or creating a new column with readable text lets you put the value straight into the title. *(01:01:06)*

- **Q:** What does "hard-coded" mean, and why does the instructor call find-and-replace "one of the worst ways" to update a report?
    - **A:** Hard-coded text is a value such as "middle income" typed out literally in several places in your code. Changing it means a find-and-replace through the code, which is a poor way to keep a report up to date. Needing find-and-replace is your cue to fill those places with a variable, so one change updates everything. *(01:03:22)*

- **Q:** After changing `selected_income`, why save the file and rerun all of the code?
    - **A:** Every change you made has to be applied for the outputs to be up to date. The instructor reran the figure chunk and saw the figure change and the title become correct. Use whatever checklist you need to make sure your changes are reflected. *(01:04:38)*

## 12. What makes this figure deceptive

*01:04:55–01:10:52*

- **Q:** Why is the mean BMI figure's y-axis, which doesn't start at zero, deceptive?
    - **A:** It exaggerates the BMI changes. If the axis were grounded at zero, the BMI would look almost unchanged, because going from about twenty to thirty over the years is a very small change. *(01:10:25)*

- **Q:** Explain why the missing COVID-era cycles make the line deceptive.
    - **A:** The dots look evenly spaced, as if each is one step apart. The line segment across the gap looks like one step when it really spans about three years. The figure suggests a slight rise over that time, when in fact you just don't have that data. *(01:06:38)*

- **Q:** How does inserting an empty row for a missing cycle, with every value `NA`, fix the problem?
    - **A:** When the figure is drawn, the missing cycle shows up as empty space or a dotted line. That signals a span of time with missing values. The table shows `NA` for that cycle as well. *(01:07:21)*

- **Q:** When data you expected is absent from a figure, why ask whether you dropped it or whether it was never in the dataset?
    - **A:** These are two subtly different causes. Maybe the cycle really is in the data, and something happened when you dropped missing values. Even though you dropped NAs, `NA` values can still belong in the tables you report. *(01:08:17)*

- **Q:** Why is it misleading for the y-axis range to change when you switch income group, and what helps?
    - **A:** When the line changes, the axis changes too. Every group looks like it is trending upward by the same amount, and you lose the magnitude: was it 10 BMI points or 2? If the axis doesn't start at zero, fix it at a common value, such as twenty, so the bottom doesn't move and the trends can be compared. *(01:09:40)*

## 13. Shiny input widgets for the refactored variable

*01:11:01–01:22:28*

- **Q:** Why get the code working with `selected_income` as one refactored variable before building an interactive control?
    - **A:** Once manually changing that one value updates the rest of your code, it is easy to show all the unique income groups as options to select. The user no longer has to change the code to see your output. The selected text is inserted into the rest of your code automatically. *(01:12:39)*

- **Q:** What is the difference between a checkbox group and a dropdown, and when does each suit?
    - **A:** A checkbox group shows every option at once and works well with about three options, like a brand filter when shopping online. A dropdown suits many options that you don't want displayed immediately, so users don't have to scroll past them. *(01:16:50)*

- **Q:** What does a selectize dropdown add, and why is it useful?
    - **A:** It has search built in. With a long list, such as 50 U.S. states plus territories, the user doesn't have to scroll through the whole list. Similarly, with phone country codes you could just type Canada and hit enter. *(01:18:07)*

- **Q:** Why are input widgets better than asking users to type the income group?
    - **A:** They help users avoid typos. The real values are not even consistent: low income is "Low Income" followed by "(<1.3)", middle income has no number, and high income has another number in parentheses. Having to type exactly the right string would be "absolute havoc". *(01:15:02)*

- **Q:** The class's code handles a single income group. Why would allowing several income groups to be selected need more than a new widget?
    - **A:** You could modify the code so it accepts one or more income groups. You would also need an input component that allows multiple selections, such as a checkbox group or a select dropdown that allows several choices. *(01:17:04)*

- **Q:** Explain how a select input separates what the user sees from what the code receives.
    - **A:** Each option has a label the user sees, and a value the code gets when that option is chosen. You control both. The selected value can be saved to a variable and reused, in place of a manually typed string. *(01:21:23)*

## 14. Demo: the same analysis as a Shiny app ([Part 3 — The Shiny exemplar (demonstration only)](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/dash05-testing-privacy-and-shiny-demo.html#part-3-the-shiny-exemplar-demonstration-only))

*01:22:56–01:31:42*

- **Q:** Why should a Shiny app start with one income group already selected, and how might you choose it?
    - **A:** The data depends on the selected value. If nothing is selected, the variable becomes `NA`, nothing renders, and you have told the app to filter on nothing. Pick the starting value strategically: something interesting you found, or the group you plan to talk about. *(01:26:53)*

- **Q:** How does the filtering code in the Shiny app differ from the Quarto document's?
    - **A:** It is almost exactly the same code. The only difference is that it uses the income group selected in the app's input, with `input$` in front, instead of the `selected_income` variable. The `$` is there because the value comes from Shiny's interactive component. *(01:28:50)*

- **Q:** Why is the filtered and summarised data saved to `dashboard_summary` in the Shiny app?
    - **A:** The same summary is used for both the table and the visualization. Saving it once lets both outputs draw on it. The plotting code, including the title, is the same as in the Quarto document. *(01:29:55)*

- **Q:** What strategy did the instructor suggest for reading Shiny code full of words you haven't seen?
    - **A:** Find the parts you already understand, such as loading the data and the filter, group-by and summarise code, and branch out from there. Then ask what each new word does. That is how you slowly learn new components. *(01:28:14)*

- **Q:** Why does a Shiny dashboard not let you skip the groundwork of a static report?
    - **A:** You still need a research question, processed data, a table and a figure, and to understand why things are happening. You also need to make sure the figure is not misleading. A report for one group may even be all that's needed, without an interactive dashboard. *(01:31:09)*

## 15. Correction: the validity check falls back to a default ([Starter Dashboard: Control](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/dash03-starter-dashboard.html#control))

*01:32:21–01:39:26*

- **Q:** Explain what the `!` does in `if (!selected_income %in% available_income_groups)`.
    - **A:** `selected_income %in% available_income_groups` asks whether the typed value exists in the list of valid groups: true or false. The `!` flips that answer, so the condition is true when the value does not exist. The code does something special only when you haven't given a valid income group. *(01:34:31)*

- **Q:** Why did typing an income group that doesn't exist produce a summary for high income, with no error?
    - **A:** When the value isn't valid, the code takes the first item of `available_income_groups` with `[1]`. Because that list is sorted alphabetically, the first item is the high income group. The code doesn't stop; it pulls out the first value as a default. *(01:35:00)*

- **Q:** Why did changing `available_income_groups[1]` to `[3]` make the fallback pick middle income?
    - **A:** The square bracket pulls out an item by its position in the list. In the alphabetical list, middle income is item number three. *(01:36:47)*

- **Q:** Explain why falling back to a default suits a web dashboard, but stopping with an error suits a report.
    - **A:** In a report where you type the value yourself, stopping the code on a mistake is a reasonable ask. On a website, crashing because a user mistyped something, so they have to refresh and navigate back, is a terrible user experience. There, a default value keeps things from completely breaking. *(01:36:45)*

- **Q:** Why is a silent fallback a risk, and how does refactoring help you catch it?
    - **A:** The code runs through the whole flow, so you might type low income and still get the middle income group. You only notice if you look at your report: the title says something you didn't expect. That works only because the title uses the variable instead of a hard-coded "low income". *(01:38:17)*

- **Q:** Why preset the values for anything that must be typed exactly into an interactive component?
    - **A:** Otherwise you rely on yourself or the user to type the right spelling and case. Like shoppers on an e-commerce site, users should still get a result back. Dropdowns and preset choices remove that reliance on typing. *(01:39:26)*

## 16. Prompting an LLM to write captions: context and your own draft first

*01:40:33–01:50:12*

- **Q:** Why tell the model that the data are ages 20 to 80, from NHANES, and unweighted?
    - **A:** These are things the model doesn't necessarily know, but you should know them about your data. The more context you give the model, the higher your chance of getting the result you want. *(01:42:55)*

- **Q:** Why is it fine to paste a raw, plain-text table of results into the prompt?
    - **A:** The LLM can generally recognise that plain text is a table. It doesn't need to be nicely formatted, as long as it is in some plain text format. *(01:42:20)*

- **Q:** Why does the instructor sometimes dictate prompts with speech-to-text instead of typing them?
    - **A:** He often has to give the model a very long description, because there are so many things he needs to give it context on. Speaking that description is easier than typing it all. *(01:44:14)*

- **Q:** Why write your own description first, and then ask the AI to improve it?
    - **A:** You should always know what you're doing before you tell the AI to create something. Starting from your own version gives the model much more context than a blank request. The more of your own writing it sees, the more the output reads like you rather than like AI. *(01:46:34)*

- **Q:** Why should you curate and edit AI output instead of handing it over unedited?
    - **A:** It is obvious to people who use these models regularly that "no one writes like this". In professional and open-source settings, unedited AI output often isn't even read. It signals that you didn't read it yourself, because otherwise you would have edited it. *(01:48:38)*

- **Q:** Explain why the instructor keeps an "AI dump" section and his own short summary section in his open-source work.
    - **A:** He only reads the human summary, even for his own work, because it is much shorter. He keeps the AI part so that later AI work can read it to fill its own context. *(01:49:30)*

## 17. Evaluating the AI's captions

*01:50:12–01:57:05*

- **Q:** Why is the caption "values are broadly stable early on and higher in later listed cycles" risky, even though it is technically true?
    - **A:** The y-axis is truncated, and the difference is only about one BMI point, which is probably not a big change. For a socioeconomic group, a trend statement like this can overclaim and get you into trouble. *(01:51:35)*

- **Q:** Why is the caption giving mean BMI "ranging from 28 to 34 across the listed NHANES cycles" an improvement?
    - **A:** It reports the empirical range without claiming a trend. It doesn't say values started low and ended high, so it allows for values that simply fluctuate, which is valid. *(01:52:41)*

- **Q:** Interpret the effect of a caption saying 2021–2023 has the highest listed mean.
    - **A:** It is true and doesn't overstate anything, but it focuses the reader's eye on one particular cycle. Writing it suggests a bigger reason for highlighting that year, such as building a case that values are increasing. *(01:53:46)*

- **Q:** Why paste tables you have already checked into the AI, instead of letting an agent recompute the numbers?
    - **A:** An agent that needs values may generate and run its own code, or rewrite yours, and you may not catch it. That can produce wrong numbers or a wrong "highest" value. Pasting validated output keeps it from doing something you don't expect. *(01:56:10)*

## 18. Building a verification checklist into your prompt ([Starter Dashboard: Limitation](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/dash03-starter-dashboard.html#limitation))

*01:57:05–02:04:44*

- **Q:** Why should a prompt tell the AI to confirm its claims against your table and plot?
    - **A:** At a talk, presenters flipped the correlations in a very common dataset and asked a model to describe the plot. It still said horsepower and miles per gallon are negatively correlated, because that relationship is all over its training data. You should not trust that it is doing the right thing. *(01:59:04)*

- **Q:** Why must a caption for this NHANES summary say explicitly that it is unweighted?
    - **A:** Countrywide longitudinal surveys like NHANES always come with a survey weight. Readers must not assume your summary is weighted when it is unweighted. That assumption would change how the result is interpreted. *(02:00:13)*

- **Q:** Why can't captions for this data make claims about the U.S. population, let alone the Canadian population?
    - **A:** The data come from NHANES, but this is a preprocessed version of it. So it can't support claims about the U.S. population, and certainly not about Canada. *(02:00:51)*

- **Q:** Why be careful about asking an AI to "keep the wording simple"?
    - **A:** Statistics classes are strict about how you construct a sentence when reporting a model. Very small changes in wording can completely change the interpretation. Oversimplifying can therefore misstate what the results mean. *(02:02:36)*

- **Q:** Why was it appropriate that the revised captions avoided claiming an overall pattern?
    - **A:** There was only about a two-point BMI change across all the years. Describing it as just an unweighted descriptive summary, without claiming a trend, fits what the data show. *(02:04:03)*

---

- prompt: prompt-recall-2-understand.md @ a4a33f4
- prompt-hash: 11fa82d241b9
- model: claude-opus-5-5 (requested: opus)
- backend: claude
- inputs: transcript-plaud.md, materials.md
- notes-input: notes-class-main--claude-opus-5-5.md @ 80e3bfab5191
- generated: 2026-12-02
