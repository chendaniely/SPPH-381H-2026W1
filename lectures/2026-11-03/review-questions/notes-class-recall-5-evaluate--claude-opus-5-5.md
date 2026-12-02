# Refactoring a Quarto report into a dashboard prototype: review questions, tier 5 — Evaluate

Date: 2026-11-03

Instructor: Daniel Chen

*Tier 5 of 5: Evaluate. Decide and justify your verdict before you read the answer; the criteria are the ones given in class.*

## 1. What you are graded on in an AI-assisted course

*00:02:37–00:07:17*

- **Q:** Your group's final presentation shows a working dashboard, a clean figure and a table, but says nothing about the decisions you made or what went wrong along the way. Judge whether this meets the course's standard.
    - **A:** It does not. A working artifact is now "the bare minimum", because Copilot or an LLM can always help you produce something. Most of the grade is for talking through the process, the decisions, the rationale and the limitations, as you would if an interviewer asked about your last project. *(00:04:29)*

- **Q:** For this week's dashboard part, an AI assistant suggests building your Quarto dashboard in pure JavaScript instead of R. Decide whether you can accept that suggestion.
    - **A:** Yes, for this part of the assignment. The instructor said the AI will probably suggest JavaScript, which Quarto can handle, and that this is okay. You are graded on whether you can explain the work, not on producing the artifact a particular way. *(00:03:36)*

## 2. From exploration to refactoring, and how Shiny and JavaScript fit in ([What a Dashboard Is, and Three Pathways](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/dash01-overview-and-pathways.html))

*00:09:29–00:14:23*

- **Q:** A teammate wants to skip refactoring and prompt an LLM straight away with "build me a Shiny dashboard of BMI by income". Assess this plan against refactoring the Quarto code first.
    - **A:** Refactoring first is better. Once your code is refactored, asking the LLM to "design a shiny dashboard around what you've already done" hints and guides it toward the exact targets you want. That gives you the best chance of a good first result from the model. *(00:12:08)*

## 3. Designing a dashboard: audience, question, one control, limitation ([From One Finding to a Prototype: The 1-1-1-1-1 Rule](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/dash02-from-eda-to-prototype.html#the-1-1-1-1-1-rule))

*00:14:23–00:20:33*

- **Q:** A first dashboard plan has five dropdowns, two sliders and a map, and no named audience or question. Critique the plan.
    - **A:** It starts in the wrong place. The instructor's rule of thumb is to build for at least one person, even if that person is you, and to know the question you are trying to explore. Then start from just one piece of interactivity and add more later. *(00:16:34)*

- **Q:** While exploring, you keep copying the same summary code twice to look at two subsets of one variable. Judge whether that variable is a good choice for your dashboard's one control.
    - **A:** Yes. Repeatedly copying code to view different subsets of a variable is exactly the sign the instructor gave of a good candidate for a dropdown, radio button or other user input. *(00:15:41)*

- **Q:** Your BMI dashboard looks only at income group, and you plan to present it with no limitation, because flat reports "don't need" one. Defend or reject this plan.
    - **A:** Reject it. Every presentation has a limitation, and you should be clear about when the visualization stops working, for example that it looks at only one variable. Income and age may interact as socioeconomic factors, which is a reason to name the limitation and a next step. This applies to flat reports too, not only to dashboards. *(00:19:41)*

## 4. Know your data before you prompt the AI

*00:20:33–00:23:25*

- **Q:** You ask an AI for summary statistics of BMI by income group. Its code runs, but you had no expectation of what the output should look like, so you accept whatever comes back. Is that acceptable?
    - **A:** No. You should already expect a `group_by()` in the code and about three rows of output, one per income group. You can get that expectation by first counting the groups, or by plotting them with `geom_bar()`. That expectation is how you check whether the AI wrote the code correctly, so "don't be passive" with the AI and your data. *(00:22:50)*

## 5. The dashboard starter: filtering and dropping missing values ([Starter Dashboard: Summary](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/dash03-starter-dashboard.html#summary))

*00:24:16–00:31:34*

- **Q:** You filter the NHANES data to ages 20–80, drop rows with missing `BMI` and `Cycle`, save the result as a CSV and send it to a colleague with no note. Is that acceptable?
    - **A:** No. You must tell the recipient that you dropped the rows where `BMI` and `Cycle` were missing. Otherwise they may think the dataset or table is complete. Whenever you drop missing values, document where they were dropped. *(00:28:52)*

- **Q:** A teammate says you must drop missing BMI with `!is.na(BMI)` in the `filter()` step, and that using `na.rm = TRUE` in `summarise()` is wrong. Judge this claim.
    - **A:** It is wrong. The instructor said there is no fixed rule: either approach works, and he sometimes uses both because he doesn't trust himself. What does matter is reporting that missing values were dropped when you present the table or figure. *(00:29:32)*

- **Q:** You prompt an AI for a filter "between 20 and 80" and use its code without reading it. Assess this for a cohort that should include ages 20 and 80.
    - **A:** It is risky. If you want both ends included, either prompt explicitly for "greater than or equal to 20" or check and edit the code the AI writes. The cohort definition depends on whether the boundaries are inclusive. *(00:26:13)*

## 6. Missing data in presentations, exclusion criteria and overclaiming

*00:31:34–00:37:53*

- **Q:** A classmate thinks it's wasted effort to keep backup slides showing how many people were missing BMI, missing cycle, and missing both. Argue for or against keeping them.
    - **A:** Keep them. Once you say you dropped missing values, someone will ask how many people were missing. You have already done the work, so a backup appendix shows you thought the problem through. The point is not to make extra slides. *(00:33:28)*

- **Q:** An LLM drafts a caption for your figure of adults aged 20–80 that describes "adults" in general. Would you accept it?
    - **A:** No. You may let an LLM draft a caption, but it must not overclaim the group actually measured. You can only make claims about the people you did the research on, so nothing about people under 20, people over 80, or the people dropped for missing values. *(00:36:31)*

## 7. Why captions and correctness matter more than running code

*00:37:53–00:40:37*

- **Q:** Your AI-generated analysis runs with no red text or errors, so a teammate says it's ready to submit. Judge this.
    - **A:** It isn't ready. Code that runs without errors is now the default, not the hard part. The real work is checking whether the code is actually correct, and that is what the course grades more harshly. *(00:39:10)*

- **Q:** To keep a figure caption short, you plan to put the limitations only in the body text. Recommend whether to do this.
    - **A:** Don't. Readers often go figure to figure, reading table titles and captions before the text. Captions usually don't count toward the word limit. That makes the caption the place to spell out limitations clearly, because they affect the conclusions a reader draws. *(00:38:01)*

## 8. Checking the number of cycles, and why `.groups = "drop"` appears ([Starter Dashboard: Summary](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/dash03-starter-dashboard.html#summary))

*00:40:37–00:45:00*

- **Q:** Asked how many unique values `Cycle` has, the AI read the CSV with a shell command rather than R and answered 11. Decide whether to accept that number as your expected row count.
    - **A:** Not on its own: put yourself in a position where you don't simply trust the LLM. Ask the same question a different way, for example "can you make that calculation in R?", which gave `n_distinct()` and also 11. Getting the same value from two methods makes you more confident it is right. *(00:42:32)*

- **Q:** A teammate deletes `.groups = "drop"` from the `summarise()` call because the table looks the same without it. Critique this change.
    - **A:** It is a bad change. Without dropping the groups, the result stays grouped by `Cycle`. A later calculation on it can then accidentally be done per cycle, which "has hurt and bitten people in the past". *(00:44:33)*

## 9. Why a placeholder variable instead of grouping by everything ([Starter Dashboard: Control](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/dash03-starter-dashboard.html#control))

*00:45:00–00:48:38*

- **Q:** For the dashboard, a teammate proposes `group_by()` on both `Cycle` and income group, giving 33 rows in one table. Assess this against filtering on `selected_income`.
    - **A:** The 33-row table is correct, but it is a poor fit for a dashboard or report, because 33 rows just fill a page. An interactive filter lets the user focus on one income group at a time. *(00:45:50)*

- **Q:** To see low, middle and high income, a teammate copy-pastes the summary code three times with a different string in each. Recommend an approach.
    - **A:** Pull the filter value out into one variable, `selected_income`, and use it in the filter. That gives you one clear place to make changes, kept separate from the complicated calculation code. *(00:47:31)*

## 10. Reading the validity check and adding more "knobs" ([Starter Dashboard: Control](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/dash03-starter-dashboard.html#control))

*00:51:42–00:58:30*

- **Q:** You replace the starter's `if` check with a single line, `selected_income <- "Low Income (<1.3)"`. Judge whether that is acceptable, and name its risk.
    - **A:** It is acceptable; the instructor called it "totally acceptable". But nothing then stops you from typing a lowercase `"low"`. The filter does case-sensitive text matching, so that typo would silently produce an empty table. *(00:54:27)*

## 11. Making the figure title follow the variable ([Starter Dashboard: Visualization](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/dash03-starter-dashboard.html#visualization))

*00:58:30–01:04:55*

- **Q:** Your plot's title is the literal text "Mean BMI for low income group", while `selected_income` can now be changed. Is that acceptable?
    - **A:** No. Once the income filter is a parameter, the figure code must match it. Build the title from the variable, as `paste("Mean BMI for", selected_income)` does, so it always names the group actually selected. *(01:00:39)*

- **Q:** To produce a report for a different income group, a teammate uses find-and-replace to swap "Middle Income" everywhere in the file. Critique this.
    - **A:** It is "one of the worst ways" to keep code up to date. Needing find-and-replace is your cue to refactor: replace those hard-coded words with a variable, so one change fills in every place. *(01:03:22)*

- **Q:** The income variable is coded `1` in the codebook, so your title reads "Mean BMI for 1". Would you put that in your report?
    - **A:** No. Recode the variable, or create a new column with readable text such as "Low Income", so that text can go straight from the data into the title. *(01:01:06)*

## 12. What makes this figure deceptive

*01:04:55–01:10:52*

- **Q:** Your line plot of mean BMI by `Cycle` has a y-axis that starts near 28. Assess whether the figure is honest about the size of the change.
    - **A:** It isn't. A y-axis that doesn't start at zero exaggerates the BMI changes. Grounded at zero, a change of roughly 28 to 30 looks almost flat. *(01:05:40)*

- **Q:** The plotted cycles skip the COVID years, but the points are evenly spaced and joined by a line. Is the figure acceptable as it is?
    - **A:** No. One line segment looks like a single step when it actually spans about three years, which is deceptive. The instructor's fix is to insert an empty row for the missing cycle, with every value `NA`, so the figure shows a gap or dotted line and the table shows `NA`. Also check whether the cycle is absent because you dropped it as missing or because it was never in the data. *(01:07:01)*

- **Q:** When you switch `selected_income`, the y-axis rescales to fit each group. Decide whether readers can compare income groups across these figures.
    - **A:** They can't. Every group looks like it trends upward by the same amount, and you lose whether the change was 10 BMI points or 2. If the axis doesn't start at zero, at least fix it at a common value, for example 20, so the groups can be compared. *(01:09:40)*

## 13. Shiny input widgets for the refactored variable

*01:11:01–01:22:28*

- **Q:** A dashboard plan lets users type the income group into a free-text box. Critique this.
    - **A:** It is a poor choice. The real values, such as `"Low Income (<1.3)"`, `"Middle Income"` and `"High Income (>3.5)"`, are inconsistent, and one wrong letter or case returns nothing. A checkbox group or dropdown lets the user click an option, so nothing can be misspelled. *(01:14:25)*

- **Q:** A plan uses a checkbox group to let users filter by U.S. state. Recommend whether to keep it.
    - **A:** Don't keep it. A checkbox group works well with about three options. With 50 states plus territories, a selectize dropdown with built-in search saves users from scrolling through the whole list. *(01:17:44)*

## 14. Demo: the same analysis as a Shiny app ([Testing, Privacy-Safe Publishing, and the Shiny Demo](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/dash05-testing-privacy-and-shiny-demo.html#part-3-the-shiny-exemplar-demonstration-only))

*01:22:56–01:31:42*

- **Q:** A Shiny app is set to load with no income group selected, "so the user chooses". Judge this default.
    - **A:** It is a bad default. If nothing is selected, the variable the filter depends on becomes `NA`, and nothing renders. Start the app with one option loaded, ideally chosen on purpose, such as a group you plan to talk about. *(01:26:25)*

- **Q:** A teammate wants to jump straight to building the Shiny app and skip the static table, figure and research question. Is that sound?
    - **A:** No. You still need a research question, processed data, a table and a figure that make sense and are not misleading, and an understanding of why. You start from that before moving to an interactive dashboard, and sometimes a static report for one group is all the audience needs. *(01:31:09)*

## 15. Correction: the validity check falls back to a default, it doesn't stop ([Starter Dashboard: Control](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/dash03-starter-dashboard.html#control))

*01:32:21–01:39:26*

- **Q:** In a report where you type `selected_income` by hand, a typo makes the code silently fall back to `available_income_groups[1]`. Is that the behaviour you want?
    - **A:** Not for a report. If you misspecified something, you want the code to stop with an error, which is a reasonable thing to ask of a report. A silent default suits a web dashboard instead, where crashing on a typo would be a terrible user experience. *(01:35:58)*

- **Q:** You read the starter's `if (!selected_income %in% available_income_groups)` check, conclude it will throw an error on bad input, and stop checking. Assess this.
    - **A:** It is unsafe. The instructor himself misread this code, and only testing it with a nonexistent value showed that it quietly picks a default group instead of failing. Read and test the code, and look at your rendered output: a title that says "middle" when you typed low is the clue. *(01:37:25)*

## 16. Prompting an LLM to write captions: context and your own draft first

*01:40:33–01:50:12*

- **Q:** You ask an LLM to "write a caption for this figure" and give it nothing else. Judge this prompt.
    - **A:** It is too thin. The model doesn't know what you know: that the data cover ages 20 to 80, come from NHANES, are unweighted and purely descriptive, and are missing the COVID cycle. You should supply that context so the model has a higher chance of producing what you want. *(01:42:55)*

- **Q:** A classmate lets the AI write the caption from scratch rather than drafting one first. Recommend an approach.
    - **A:** Write your own description first, then ask the model to make it better. You should always know what you're doing before asking the AI to create something. Your own writing also acts as a sample, so the output sounds more like you. *(01:45:20)*

- **Q:** You paste the AI's caption text into your report without editing it. Is that acceptable in a professional or open-source setting?
    - **A:** No. People who use these tools regularly recognise unedited AI output and often won't read it at all, because it shows you didn't read it yourself. Write your own explanation and have the AI edit it. *(01:48:16)*

## 17. Evaluating the AI's captions

*01:50:12–01:57:05*

- **Q:** An AI caption says mean BMI for the low-income group was "broadly stable early on and higher in later listed cycles". Would you use it?
    - **A:** Only with great care. It is technically true, but on a truncated y-axis the difference is about one BMI point, which is probably not a big difference. For a socioeconomic group, a trend statement like this can get you into trouble by overclaiming. *(01:51:35)*

- **Q:** Rank two AI captions: one claiming a rising trend, and one saying mean BMI ranged from 28 to 34 across the listed cycles.
    - **A:** The range caption is better. It reports the minimum and maximum without claiming a trend, which allows for values that simply fluctuate. The instructor called it a much better way of describing what's happening. *(01:52:18)*

- **Q:** An AI caption says "2021–2023 has the highest listed mean." Decide whether it is acceptable.
    - **A:** It is acceptable: it is true and doesn't overstate anything. However, it steers the reader's eye to one cycle, so you need a reason for emphasising that year. *(01:53:46)*

- **Q:** You let an agent compute the caption's numbers from your `dashboard.qmd` itself, rather than pasting in tables you have already checked. Assess the risk.
    - **A:** It is risky. The agent may rewrite its own code, which you won't see or check, and its numbers, such as which cycle is highest, could be wrong. If you have already checked your tables, paste them in so the AI works from numbers you know are right. *(01:56:20)*

## 18. Building a verification checklist into your prompt ([Starter Dashboard: Limitation](https://ehsanx.github.io/HDSx/weeks/week08-dashboard-kt/dash03-starter-dashboard.html#limitation))

*01:57:05–02:04:44*

- **Q:** You give an LLM your plot and accept its description of the relationship without asking it to confirm anything. Judge this.
    - **A:** Don't accept it. At a talk the instructor attended, models given a plot with deliberately flipped correlations still reported the textbook relationship between horsepower and miles per gallon, because their training data said so. Tell the model to confirm every claim against your actual table and plot. *(01:58:23)*

- **Q:** An AI caption for the NHANES BMI summary never mentions weighting. Is it ready for your report?
    - **A:** No. National longitudinal surveys like NHANES always come with survey weights. Readers must not assume the summary is weighted when it isn't, because that changes how it is interpreted. The caption must say explicitly that it is unweighted. *(01:59:47)*

- **Q:** An AI caption describes mean BMI trends "among U.S. adults" based on the classroom NHANES file. Critique this.
    - **A:** It overclaims. The file is a preprocessed version of NHANES, so you can't make claims about the U.S. population, and certainly not the Canadian one. Prompt the model to stay descriptive and not to call anything "significant". *(02:00:51)*

- **Q:** You add "keep the wording simple" to your caption prompt and accept whatever simplified sentence comes back. Assess this.
    - **A:** Be careful. Small changes in wording can change how a result is interpreted, which is why statistics classes insist on precise, sometimes clunky sentences. Check that the simplified caption doesn't overstate anything, such as claiming cause or correlation without reporting a correlation number. *(02:03:13)*

---

- prompt: prompt-recall-5-evaluate.md @ a4a33f4
- prompt-hash: 2db01fac3469
- model: claude-opus-5-5 (requested: opus)
- backend: claude
- inputs: transcript-plaud.md, materials.md
- notes-input: notes-class-main--claude-opus-5-5.md @ 80e3bfab5191
- generated: 2026-12-02
