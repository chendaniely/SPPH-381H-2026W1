# Turning an analysis into a reproducible Quarto report: review questions, tier 3 — Apply

Date: 2026-11-24

Instructor: Daniel Chen

*Tier 3 of 5: Apply. Work each situation through before you read the answer; tiers 1 (Remember) and 2 (Understand) cover the facts and reasons it relies on.*

## 1. Working with smaller models: prompting matters more

*00:05:13–00:07:20*

- **Q:** You are working in GitHub Codespaces with its frontier model, and you type only "do an EDA analysis" on your dataset. What do you predict you will get back?
    - **A:** You will probably get something reasonable. A frontier model's own reasoning can guide it to a decent answer from a vague request. You still need to check the result. *(00:06:31)*

- **Q:** You run a tiny model on your own computer and ask it for a plot. The code it returns doesn't run. What do you change about how you ask?
    - **A:** Expect this from a small local model, and talk to it much more specifically. For example: "use ggplot, make a scatter plot using `geom_point()` with these two variables, and colour it by this one." Smaller models can often still do the work, but only when you guide their thinking with far more detail. *(00:06:55)*

- **Q:** You get access to a smaller AI model on a shared university cluster instead of the model in Codespaces. Where do you expect to put more of your effort to get usable results?
    - **A:** Put it into the prompt. A smaller model needs you to spell out rules it can't work out for itself. How you talk to these models matters much more when the model is weaker, so you have to know what output you want. *(00:05:44)*

## 2. Case study: the instructor's lecture-notes prompt

*00:07:20–00:17:02*

- **Q:** You have a lecture transcript and want to study actively instead of just rereading a summary. What do you ask an AI model to produce from it?
    - **A:** Ask it to convert the lecture into a series of questions and answers. Answering questions is active studying. Reading a summary is mostly absorbing content. *(00:08:32)*

- **Q:** Your AI-generated study questions all turn out to be basic knowledge questions. How do you modify your prompt to get higher-level questions?
    - **A:** Split the questions into levels, using Bloom's taxonomy. Give the model a list of verbs to frame each level's questions around, such as "differentiate between" for harder ones. Expect the highest level to have fewer questions, because dense high-level questions are harder to make. *(00:12:11)*

- **Q:** A model keeps returning output that is close, but not in the format or indentation you want. What do you do with your prompt?
    - **A:** Add rules that state the exact format you want, including indentation, each time you see output that isn't what you wanted. Prompts grow through these iterations. Each new rule answers a specific shortcoming you found by reading the output. *(00:12:41)*

- **Q:** You want a faster, cheaper model to approach the quality of an expensive one on the same task. In what order do you work?
    - **A:** First, treat the biggest, most expensive model's output as the reference answer. Then compare the smaller model's output against it and find what is missing. Then write that into the prompt and repeat, until you reach the limit of what the smaller model can do. *(00:15:10)*

- **Q:** You want an AI model to critique results it produced earlier in a long chat. How do you set this up, and what do you do before reading its critique?
    - **A:** Open a new chat window and paste in the results, so it doesn't read from the earlier conversation. Before reading what it says, make your own guess about what you expect or would prefer to see. *(00:10:35)*

- **Q:** A faster model's study guide is missing a couple of questions compared with a slower, better model. Is the faster model acceptable for this use?
    - **A:** For a study guide, probably yes. It likely still covers enough to help you understand the material, especially with tiered questions. Judging whether the trade-off between speed and completeness is worth it is part of using these tools. *(00:15:37)*

## 3. Cherry blossoms: thought process over code ([Report Goals](https://ehsanx.github.io/HDSx/weeks/week10-reporting-publishing/report01-overview-and-goals.html))

*00:19:37–00:25:43*

- **Q:** You `filter()` the City of Vancouver tree dataset for "cherry blossom", and it doesn't give you the trees you expected. What do you check, and what do you do?
    - **A:** Check the actual species names. "Cherry blossom" isn't a species name: the trees are listed as flowering cherries, Japanese cherries, Japanese flowering cherries and so on. Filter on your best-guess list of cherry species, and leave out look-alikes such as trees with "plum" in the name. *(00:22:49)*

- **Q:** You've mapped every cherry tree in the city, and the map looks "good enough" to hand in. What do you do before calling the analysis finished?
    - **A:** Ask whether the map actually answers the question for the person you're answering it for, and push the simple question further. Most people would stop at this map. A thought process that keeps going is what makes the analysis useful. *(00:23:35)*

- **Q:** In a technical interview, you're allowed to use ChatGPT to implement an analysis. What should you pay most attention to?
    - **A:** Pay attention to what you write in the chat, your follow-up questions and how you reason about the results, not just getting the code to work. Interviewers now assume working code is easy, so they track your thought process to judge whether you know what you're doing. *(00:24:41)*

- **Q:** You work in a hospital without access to ChatGPT, and you hit something you don't understand during an analysis. What do you do?
    - **A:** Ask a question, of a colleague or interviewer, or look it up, for example on Stack Overflow. Saying "I don't know what that means" and finding out is fine. How you ask questions shows your thought process. *(00:24:58)*

- **Q:** You're about to present findings from a health dataset. Besides choosing the key results for your audience, what must you make sure appears?
    - **A:** Be upfront about limitations. Even when they aren't serious, as in a class project, stating them should be part of almost every step of your work. *(00:20:46)*

## 4. Iterating the cherry blossom question: density, streets, routes

*00:25:43–00:32:10*

- **Q:** Your question is "which street should I photograph that is lined with cherry blossoms?", and you have a map with a dot for every tree. Does the map answer the question? What do you compute instead?
    - **A:** No. A map of dots makes you eyeball which street looks good. Your question is about density, not the location of individual trees, so compute trees per unit of street length. *(00:26:57)*

- **Q:** You rank neighbourhoods by cherry-tree density, and the small park known for its cherry blossom festival doesn't stand out. What explains this, and what level of detail do you switch to?
    - **A:** The park's trees are packed into one small spot inside a large neighbourhood (downtown), so the neighbourhood-level density dilutes them. Switch to a finer unit, such as street segments, where David Lam Park then comes out first. *(00:27:59)*

- **Q:** You have tree locations as points and streets from OpenStreetMap. Put the steps in order to find the 30 densest cherry-blossom streets.
    - **A:** First, connect each tree point to its nearest street. Second, break streets into segments at each intersection, which the OpenStreetMap data already does. Third, calculate trees per 100 metres for each segment. Finally, sort and keep the top 30. *(00:29:10)*

- **Q:** Your audience is tourists visiting the city for the first time. Of your outputs (the tree map, the density map, the street ranking, the walking route), which do you lead with?
    - **A:** Lead with the walking route map. A tourist doesn't care about the analysis under the hood, only where to walk to see the top cherry-blossom spots. The other maps are useful starting points, but not what this audience needs. *(00:31:24)*

## 5. Follow-up questions and telling a story with images

*00:32:17–00:34:30*

- **Q:** You've finished an analysis that answers your first question. What do you do next?
    - **A:** Ask what the next follow-up question is, and what you could look into more deeply. A very simple question, such as plotting cherry blossoms, can grow into a much more complicated and useful analysis. *(00:32:17)*

- **Q:** You have five images from your cherry-blossom analysis: a street ranking, all the trees, a walking route, neighbourhood densities and a density idea. Put them in order to build a short talk.
    - **A:** All the cherry trees, then why density matters, then the neighbourhoods, then the streets, then a walking or running route. Following the thought process lets five images carry a 5–10 minute talk. *(00:33:53)*

- **Q:** You're building a talk from just your figures, but each figure's caption is thin. What do you fix before presenting?
    - **A:** Write better captions. The figures carry the story, so a weak caption leaves the audience without the key message. Expect to be asked to write good captions in your own work. *(00:34:15)*

## 6. The technical talk: verifying the code and naming limitations

*00:34:30–00:41:48*

- **Q:** Your trees and your streets are separate geometries, and no tree sits exactly on a street line. How do you count trees per street?
    - **A:** Use an existing geospatial "snap to nearest" or nearest-feature function to assign each tree to its closest street. You don't write it from scratch. The key step is learning that such a function exists. *(00:36:33)*

- **Q:** You've used a nearest-feature function to snap trees to streets, and the code runs. How do you convince yourself and your audience that it does what you think?
    - **A:** Ask the AI to mock up a small example and draw a dotted grey line from each tree to the street it was snapped to. Then you can see the assignment and check it. Code that runs isn't proof that it's correct. *(00:37:23)*

- **Q:** An AI wrote analysis code that runs and gives a result. Code is now cheap to produce. What extra check do you build in?
    - **A:** Test the result in more than one way. Try another approach to the same problem and confirm you get the same result. Do this regularly, not just once at the end. *(00:38:13)*

- **Q:** You have your 30 densest streets and want a single route connecting them all. What do you tell the model you're solving?
    - **A:** Name it as the travelling salesman problem: connect all these points with the shortest route. If you don't know a technique exists, you can't prompt the model towards it. That's why exposure to other kinds of analysis matters. *(00:38:49)*

- **Q:** You walk your planned route and find the trees in one part of the city already finished blooming. How do you improve the analysis, and what do you do if you're out of time?
    - **A:** A better version would find which trees are blooming at a given time, then rank the 30 densest blooming streets, not just the 30 densest streets. If you can't do more now, report this as a limitation and leave it as the next step. There is always a limitation somewhere. *(00:40:28)*

## 7. Slides versus report: two audiences ([Report Goals](https://ehsanx.github.io/HDSx/weeks/week10-reporting-publishing/report01-overview-and-goals.html))

*00:42:01–00:44:37*

- **Q:** You have a five-minute presentation to a general audience. What goes on your slides, and where does the rest go?
    - **A:** The slides carry the main points: the images and tables from your analysis, explained at a high level. All the proof, code and EDA go in the written report that backs up the slide deck. *(00:42:16)*

- **Q:** During Q&A, a colleague who works on similar data asks how you mapped trees to streets when they aren't on top of each other. How should you be able to answer?
    - **A:** Point to your report, the document with the code and output that prove how the method works. "I don't know" isn't a good answer once you've presented results. *(00:43:51)*

- **Q:** You need a document that shows code and its output while telling a story at the same time. What tool do you choose?
    - **A:** Use Quarto. It makes it easy to show code and code output alongside the narrative, for both the report and Reveal.js slides. *(00:43:16)*

## 8. Report components: plots, captions, tables and speaker notes

*00:59:06–01:04:00*

- **Q:** You want a data frame from your analysis to appear in your report, but printing it gives raw R output. What do you use?
    - **A:** Pass it to `kable()`. It prints a prettier, formatted version of the data frame object instead of raw output. *(01:00:47)*

- **Q:** Your figure's full caption is several sentences long, and you're putting the figure on a slide. What do you do with the caption?
    - **A:** Keep the on-slide caption short so the audience looks at the figure, not the text. If the full caption helps you present, move it into a speaker-notes block. Use it as a prompt, not something to read robotically. *(01:01:24)*

- **Q:** You want notes that appear only in presenter view for one Reveal.js slide. What do you type on that slide?
    - **A:** A notes block: three colons and `{.notes}` on one line, your notes, then three colons to close it (`::: {.notes}` … `:::`). The notes show in speaker view when you present. *(01:02:20)*

- **Q:** You're turning a paragraph from your report into slide content. How do you change it?
    - **A:** Turn it into bullet points and short sentences that fit on a screen, not a wall of text. The report keeps the full prose version. *(01:03:09)*

## 9. Six-section structure ([Report Structure](https://ehsanx.github.io/HDSx/weeks/week10-reporting-publishing/report02-report-structure.html))

*01:04:00–01:05:37*

- **Q:** You're outlining both your report and your slide deck. What sections do you put in, at minimum?
    - **A:** At least six: question, data source, methods, results, limitations, and a reproducibility and AI-use note. That gives at least six slides. Be clear about your question, where the data come from, what you did and what you found. *(01:04:07)*

- **Q:** You've made a descriptive statistics table. Which section of your report does it go in?
    - **A:** Results. The order can flex as long as the story covers all the sections, for example with descriptive results feeding into later methods. *(01:04:11)*

- **Q:** You're unsure whether slide two should be a table of contents. What do you decide?
    - **A:** It's optional. Use one if it helps you start, and delete it later if you want. You can also skip it and open with a motivation slide, then use large section cards. *(01:04:45)*

## 10. Walking through the report template ([Report Template: NHANES Equity Summary](https://ehsanx.github.io/HDSx/weeks/week10-reporting-publishing/report-template.html))

*01:06:29–01:10:55*

- **Q:** You're turning code from several homework assignments into your report. What must the finished document do, and which chunk must work above all?
    - **A:** It must run from top to bottom, with your code, tables and figures together in one place. Extra data checks are optional, but reading in your dataset must work. *(01:07:29)*

- **Q:** An AI-drafted sentence in your report says lower income "significantly causes" higher mean BMI. How do you rewrite it?
    - **A:** Describe a relationship, for example that mean BMI differs across income groups. Remove both the causal claim and the word "significant". Nothing in your descriptive analysis is causal. "Significant" has a technical statistical meaning that grading checks for. AI tools write for non-data readers and often slip these words in. *(01:10:29)*

- **Q:** In a later biostatistics course, you fit a regression model and need to present the results to non-technical people. What do you do with the R output?
    - **A:** Turn it into a table using `kable()` instead of showing raw output. Many non-technical people stop listening when something looks technical, so making it look less like code output goes a long way. *(01:09:05)*

## 11. YAML metadata: format, subtitle, authors, date ([Report Template: NHANES Equity Summary](https://ehsanx.github.io/HDSx/weeks/week10-reporting-publishing/report-template.html#standalone-yaml))

*01:10:57–01:13:26*

- **Q:** You want your report's header to list all your teammates and a short description of the analysis. What do you add to the YAML?
    - **A:** Add `author` with each teammate and a `subtitle` that says what the analysis is about in a few words. Both are metadata that show up at the top of the rendered report. In a Reveal.js deck they fill the title slide. *(01:12:23)*

- **Q:** You want the report to show the date it was rendered, without editing the date each time. What do you set?
    - **A:** Set `date: today` in the YAML. It stamps whatever date the report was rendered, a reproducible way to date it. *(01:12:47)*

- **Q:** You change a document's format to `revealjs` and render it. What kind of file do you predict you'll get?
    - **A:** Still an HTML file, but displayed as slides. The `format` setting controls the output type. Earlier homework rendered to both HTML and PDF from the same file. *(01:11:59)*

## 12. Bibliography and folder layout ([Citations and Grounding](https://ehsanx.github.io/HDSx/weeks/week10-reporting-publishing/report03-citations-and-grounding.html#citation-workflow))

*01:13:26–01:15:00*

- **Q:** Your `report.qmd`, your slides and `references.bib` are all in the same folder. What do you write in the report's YAML to use the bibliography?
    - **A:** `bibliography: references.bib`. The file sits next to the report, so you don't need any `../` sequence of dots to find it. *(01:13:57)*

- **Q:** Your report says there is already a known correlation between life expectancy and blood pressure. Your analysis didn't establish this. What do you add?
    - **A:** Add a reference that makes that claim, and cite it. Any claim that doesn't come from your own analysis needs a source. It then appears in your reference section. *(01:14:41)*

- **Q:** You're deciding which references your report needs at a minimum. What must you cite?
    - **A:** At least your data source: where the data came from. Add other references for any outside claims you make. *(01:14:21)*

## 13. `execute: echo: true` and chunk options

*01:15:06–01:20:09*

- **Q:** You want every code chunk in your report to show its code above its output, without setting it chunk by chunk. What do you put in the YAML?
    - **A:** Set `execute` with `echo: true`. `execute` applies the option to every code block, and `echo` means "give me back the code I typed". The report then always shows the code with its output. *(01:16:17)*

- **Q:** A reader asks which ages your BMI summary and histogram covered, and it's not in the caption. Your report shows `filter(Age >= 20, Age <= 80)`. What do you answer?
    - **A:** Adults aged 20 to 80 inclusive, since `>=` and `<=` keep both endpoints. Showing code next to output lets you answer detailed questions, like who was filtered out, straight from the report. *(01:18:20)*

- **Q:** Your `library(tidyverse)` chunk dumps red start-up text into the rendered report. What do you change, and what caution applies?
    - **A:** Set `message` and `warning` to false for that chunk, as the template does. This hides package start-up text that isn't real output. Use it sparingly, because turning off messages and warnings can also hide information you need. *(01:19:41)*

- **Q:** You set `echo: true` at the top of the document, but one chunk's code really doesn't need to be seen. What can you do?
    - **A:** Set `echo: false` for that individual chunk, which overrides the document setting. In a report meant as a proof document, there is rarely a reason to. *(01:17:24)*

- **Q:** You're building both a slide deck and a report from the same analysis. Where should the code be displayed?
    - **A:** In the report. The report is for a technical audience who may need the code. The presentation is for a non-technical audience. *(01:18:53)*

## 14. Citation keys, Google Scholar and reference managers ([Citations and Grounding](https://ehsanx.github.io/HDSx/weeks/week10-reporting-publishing/report03-citations-and-grounding.html))

*01:20:14–01:22:20*

- **Q:** You need a BibTeX entry for a paper you found on Google Scholar. How do you get it into `references.bib`?
    - **A:** Use the Cite button's BibTeX export. It gives you the exact text to paste into `references.bib`. You can rename the entry's key if you don't like it. *(01:21:02)*

- **Q:** You're naming the key for a new entry in `references.bib`. What can you call it, and what is the usual pattern?
    - **A:** Any name works, even "pizza", as long as you cite it by that same key. The usual pattern is the author plus a keyword about the work, for example `cdc-nhanes`. *(01:20:54)*

- **Q:** In a larger research project, such as a thesis, you'll have many references. How do you produce your `.bib` file instead of editing it by hand?
    - **A:** Use a reference manager such as Zotero and export your references to a `.bib` file. In this course, editing `references.bib` manually is fine. *(01:21:33)*

## 15. Copy-paste pitfalls, `[@key]` and the references section ([Citations and Grounding](https://ehsanx.github.io/HDSx/weeks/week10-reporting-publishing/report03-citations-and-grounding.html#citation-workflow))

*01:28:38–01:32:28*

- **Q:** You paste a BibTeX entry into `references.bib`, and your citations stop working when you render. What do you check, and how can AI help?
    - **A:** Check the curly braces and commas. A missing one breaks the entry. Ask your coding agent to look at the file and fix the syntax problems, one of the easiest jobs to hand it. *(01:28:56)*

- **Q:** Your data source entry in `references.bib` has the key `cdc-nhanes`. How do you cite it in a sentence of your report?
    - **A:** Write `[@cdc-nhanes]`: square brackets, the `@` sign, and a key that exactly matches the `.bib` entry. Quarto then links the citation and builds the reference list. *(01:30:58)*

- **Q:** Your pasted BibTeX keys are inconsistent and hard to remember. What can you ask your coding agent to do?
    - **A:** Ask it to create reasonable, consistent citation keys, for example first author's last name, year and a keyword, as a reference manager would. Then update your `[@key]` citations to match. *(01:29:42)*

- **Q:** You've rendered both your report and your slide deck with citations. What do you check at the end of each?
    - **A:** Scroll to the bottom of the report and the last slide. Make sure the references are on their own, with a proper header, and don't run off the slide. The HTML report added the rule and the references heading automatically. Slides may need a special references heading added. *(01:32:06)*

## 16. Cross-referencing figures

*01:32:35–01:36:38*

- **Q:** You want a figure produced by a code chunk to have a caption beneath it and a label you can refer to. Where do you put these?
    - **A:** Put the label and figure caption in the options at the top of that code chunk. When the figure is generated, the caption appears right below it. *(01:33:15)*

- **Q:** You write "there is a positive relationship between these two variables (Figure …)". How do you fill in the figure number?
    - **A:** Refer to the figure's label with `@`, the same way you cite a reference. Quarto inserts the figure number at render time. *(01:34:36)*

- **Q:** You move a figure from late in your report to near the top. What happens to the figure numbers and your in-text references?
    - **A:** They update automatically. Numbers follow the order figures appear, and references point to labels, not fixed numbers. Unlike in Word or Google Docs, you never renumber anything by hand. *(01:35:00)*

- **Q:** Your report fails to render, with an error about multiple reference labels having the same name. What do you fix?
    - **A:** Give every figure a unique label. Two figures share a label, and Quarto refuses to render until each label is unique. *(01:35:21)*

- **Q:** All your code is in one giant chunk, and you need to inspect an intermediate result to fix a problem. How do you restructure it?
    - **A:** Split it into several smaller chunks. For example, save a plot to a variable in one chunk and print it in another, or put a table's code with its output. Smaller chunks are easier to run in pieces, and they keep each figure, caption and label together. *(01:34:13)*

## 17. Documenting your AI use ([Report Structure](https://ehsanx.github.io/HDSx/weeks/week10-reporting-publishing/report02-report-structure.html#reproducibility-and-ai-use))

*01:36:58–01:41:18*

- **Q:** You used GitHub Copilot in auto mode, and it may have switched models while you worked. What do you record about the tool?
    - **A:** Record that you used GitHub Copilot and in which mode. Naming the exact model isn't required, since auto mode can switch between models. Then focus on how you used it. *(01:37:28)*

- **Q:** Copilot wrote a code chunk, and you then edited it. What do you document in your comments, commit messages or report?
    - **A:** Document what the AI originally produced, how you modified it, and how you checked that it works. A reviewer needs to see the original code and your changes. Aim for a note on almost every code chunk. *(01:38:52)*

- **Q:** AI-generated code in your report runs and produces a result. Before keeping it, what do you confirm and record?
    - **A:** Confirm that the code is readable and its logic is sound. Then document how you checked that the output is actually correct. The time saved by AI writing code should go into confirming that it is right. *(01:40:28)*

---

- prompt: prompt-recall-3-apply.md @ a4a33f4
- prompt-hash: c587751add14
- model: claude-opus-5-5 (requested: opus)
- backend: claude
- inputs: transcript-plaud.md, materials.md
- notes-input: notes-class-main--claude-opus-5-5.md @ 198986c3a90a
- generated: 2026-12-02
