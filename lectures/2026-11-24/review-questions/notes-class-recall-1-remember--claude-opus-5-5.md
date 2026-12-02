# Turning an analysis into a reproducible Quarto report: review questions, tier 1 — Remember

Date: 2026-11-24

Instructor: Daniel Chen

*Tier 1 of 5: Remember. Answer each question before you read its answer; tiers 2 to 5 build on these.*

## 1. The cost of running AI models

*00:00:00–00:05:13*

- **Q:** Name the open-weight AI model family from China that the instructor deploys on his own machine.
    - **A:** Qwen, an open model from China, which he can deploy locally. *(00:03:29)*

- **Q:** Which two regions did the instructor say have two different approaches to AI?
    - **A:** North America and China. *(00:03:26)*

- **Q:** Roughly how much did the instructor say each machine for running AI models costs?
    - **A:** Almost ten thousand Canadian dollars per machine. *(00:02:02)*

- **Q:** How many machines, and how much money, did the instructor say some of the biggest Qwen models need just to hold the model?
    - **A:** Five machines, about fifty thousand dollars, just to fit one model. *(00:03:41)*

- **Q:** Does that fifty-thousand-dollar figure for a large Qwen model cover training or only using it?
    - **A:** Only using it, not training it. *(00:04:12)*

- **Q:** When did the instructor say students actually do their work?
    - **A:** In the five hours before the deadline. *(00:01:25)*

- **Q:** For a class of two hundred students all working at once, about how many machines did the instructor say would be needed?
    - **A:** Almost two hundred machines, roughly one per student. *(00:00:56)*

- **Q:** Which UBC course did the instructor name as having a shared server where all the students do their work?
    - **A:** DSI 100. *(00:01:09)*

- **Q:** Besides buying them, what other hardware problems did the instructor list for a department that runs its own AI machines?
    - **A:** Someone must maintain the hardware, it goes obsolete and must be upgraded, and it needs power. *(00:02:23)*

- **Q:** What service does this course rely on to give students access to frontier AI models?
    - **A:** GitHub CodeSpaces. *(00:04:27)*

- **Q:** What did the instructor warn students not to expect from UBC?
    - **A:** Don't expect UBC to give you tokens or free AI compute. *(00:04:18)*

- **Q:** If a student does get access to an AI model through UBC, where did the instructor say it will probably come from?
    - **A:** From one of the clusters the computer science department has set up, and probably a smaller model. *(00:05:29)*

## 2. Working with smaller models: prompting matters more

*00:05:13–00:07:20*

- **Q:** When you don't have a very good AI model, what did the instructor say matters a lot more?
    - **A:** The way you talk to the model. *(00:05:44)*

- **Q:** What vague request did the instructor say you can get away with when using the model in CodeSpaces?
    - **A:** Asking it to "do an EDA analysis", which will probably give you something reasonable. *(00:06:31)*

- **Q:** What did the instructor warn you to be prepared for when running a tiny model on your local computer?
    - **A:** It may not give you runnable code immediately. *(00:06:39)*

- **Q:** What example of a more specific prompt did the instructor give for working with a lesser model?
    - **A:** "Use ggplot and make a scatter plot using `geom_point` with these two variables and color it by this." *(00:06:55)*

## 3. Case study: the instructor's lecture-notes prompt

*00:07:20–00:17:02*

- **Q:** What does the instructor do with his lectures this year to produce notes?
    - **A:** He voice-records them and processes the transcripts through an LLM. *(00:07:42)*

- **Q:** Which two Qwen model versions is the instructor trying out for his notes?
    - **A:** Qwen 3.6 and Qwen 3.8. *(00:08:12)*

- **Q:** Into what format does the instructor's prompt ask the model to convert a lecture?
    - **A:** A series of questions and answers. *(00:08:32)*

- **Q:** What kind of studying did the instructor say the question-and-answer format supports, compared with reading notes?
    - **A:** Active studying, rather than just reading notes to absorb content. *(00:08:41)*

- **Q:** What educational framework supplies the list of verbs the instructor's prompt uses to frame questions?
    - **A:** Bloom's taxonomy. *(00:12:23)*

- **Q:** Into how many levels did the instructor break up his questions?
    - **A:** Five levels. *(00:16:09)*

- **Q:** What did the instructor say about the number of questions at the highest level?
    - **A:** There are not many, because those dense questions are harder to make. *(00:16:26)*

- **Q:** Which AI model wrote the first pass of the instructor's notes prompt?
    - **A:** Claude. *(00:11:40)*

- **Q:** How much faster does Qwen 3.6 run than Qwen 3.8 on the instructor's machine?
    - **A:** About four times faster. *(00:13:04)*

- **Q:** Which model needed the "before you answer" section the instructor added to his prompt?
    - **A:** Qwen 3.6, because it was missing so much; Claude and OpenAI did not need it. *(00:14:39)*

- **Q:** Whose output did the instructor treat as the "perfect answer" when comparing models?
    - **A:** OpenAI's or Claude's, as the biggest and most expensive models. *(00:14:39)*

- **Q:** What did the instructor say it is okay to do when you want an AI model to check its own results?
    - **A:** Open a new chat window and ask what it thinks of the results, so it doesn't read from the old conversation. *(00:10:35)*

- **Q:** What did the instructor say is now the baseline about code?
    - **A:** Code is cheap, and getting code to run is no longer the problem. *(00:11:40)*

## 4. Where the course is heading

*00:17:11–00:19:30*

- **Q:** How many more lectures did the instructor say remain?
    - **A:** About two, this week and maybe next week. *(00:17:21)*

- **Q:** What should you do if an individual project or milestone is late?
    - **A:** Let the instructor know; he will message the TA and they will regrade it. *(00:17:47)*

- **Q:** What tool did last week's class cover for presentations?
    - **A:** Quarto Reveal JS presentations. *(00:18:01)*

- **Q:** What is this week's class about?
    - **A:** The written report document and how it is separate from the presentation. *(00:18:14)*

- **Q:** Besides the lecture notes, what version did the instructor say he would also post?
    - **A:** The question-and-answer version, along with the prompts. *(00:19:10)*

## 5. Cherry blossoms: thought process over code ([Report Goals](https://ehsanx.github.io/HDSx/weeks/week10-reporting-publishing/report01-overview-and-goals.html))

*00:19:37–00:25:43*

- **Q:** When presenting findings from health data, what two things did the instructor say are important?
    - **A:** Deciding what results or findings you want the audience to get, and being upfront about limitations. *(00:20:46)*

- **Q:** What did the instructor's cherry-blossom blog post, written last March, set out to answer?
    - **A:** Where to go to find cherry blossoms. *(00:21:19)*

- **Q:** Where did the tree data for the cherry-blossom project come from, and what does it contain?
    - **A:** The City of Vancouver's open data portal, which lists every tree the city has planted, with species and location. *(00:21:55)*

- **Q:** Is UBC part of the City of Vancouver's data?
    - **A:** No, UBC is not part of the City of Vancouver. *(00:21:44)*

- **Q:** Which tidyverse function did the instructor say you could use to find the cherry blossom trees?
    - **A:** `filter`. *(00:22:07)*

- **Q:** What did the instructor quickly realise about the name "cherry blossom" in the tree data?
    - **A:** It isn't an actual species name; the trees have names such as flowering cherries, Japanese cherries and Japanese flowering cherries. *(00:22:49)*

- **Q:** How many species did the instructor guess were cherry blossoms, and which trees did he try to exclude?
    - **A:** Ten species, excluding trees with "plum" in the name. *(00:22:49)*

- **Q:** What did the instructor call the most important thing to learn from the class?
    - **A:** Your thought process matters more than the actual code you write. *(00:23:49)*

- **Q:** In a coding interview where you may use ChatGPT, what did the instructor say the interviewer pays attention to?
    - **A:** What you write in the chat, your follow-ups and your thought process, not just whether the code works. *(00:24:41)*

- **Q:** If you work in a hospital without ChatGPT, what did the instructor say you can still do when you don't know something?
    - **A:** Ask your interviewer or colleague, or look it up, for example on Stack Overflow. *(00:24:58)*

## 6. Iterating the cherry blossom question: density, streets, routes

*00:25:43–00:32:10*

- **Q:** Who was the cherry-blossom analysis really for?
    - **A:** The instructor's mom, visiting Vancouver during cherry blossom season for the first time. *(00:25:43)*

- **Q:** Which service provided the street data for the cherry-blossom project?
    - **A:** OpenStreetMap. *(00:26:16)*

- **Q:** Instead of individual tree locations, what did the instructor say he actually cared about?
    - **A:** Density. *(00:26:37)*

- **Q:** Which street did the instructor eyeball as a good cherry blossom street from the dot map?
    - **A:** Seventh Ave. *(00:26:57)*

- **Q:** What geospatial shapes does the City of Vancouver provide for every neighbourhood?
    - **A:** Polygons. *(00:27:29)*

- **Q:** Which neighbourhood came out as a good place to look for cherry blossoms by density?
    - **A:** Mount Pleasant. *(00:27:43)*

- **Q:** Where is Vancouver's cherry blossom festival held?
    - **A:** David Lam Park. *(00:27:59)*

- **Q:** What measure of street density did the instructor calculate, and how many streets did he keep?
    - **A:** Trees per hundred metres, keeping the top thirty densest streets. *(00:29:37)*

- **Q:** Which location came out number one among the densest streets?
    - **A:** David Lam Park. *(00:30:00)*

- **Q:** How long was the bike or run route the instructor showed through the cherry blossom streets?
    - **A:** About 34k. *(00:30:51)*

- **Q:** Between which two places does the tourist walking path run?
    - **A:** From the West End down to Granville Island. *(00:31:49)*

## 7. Follow-up questions and telling a story with images

*00:32:17–00:34:30*

- **Q:** What did the instructor call the main takeaway for this course after doing a piece of analysis?
    - **A:** Ask what the next follow-up question is and what you can look into more deeply. *(00:32:17)*

- **Q:** For how long did the person in the burrito talk document every burrito he ate?
    - **A:** Five years. *(00:32:17)*

- **Q:** How long was the burrito presentation?
    - **A:** Twenty minutes. *(00:32:52)*

- **Q:** List the details the burrito-talk speaker recorded about each burrito.
    - **A:** The size of the tortilla, whether it was corn or flour, and the ingredients. *(00:33:02)*

- **Q:** How many images from the cherry-blossom blog post did the instructor say he could build a story from?
    - **A:** Five. *(00:33:43)*

- **Q:** How long a talk did the instructor say he could make from those blog images alone?
    - **A:** A five to ten minute talk. *(00:34:19)*

- **Q:** What did the instructor admit about his own captions in the blog post?
    - **A:** He didn't do a great job with them. *(00:34:07)*

## 8. The technical talk: verifying the code and naming limitations

*00:34:30–00:41:48*

- **Q:** How many slides, and how long, was the technical version of the cherry-blossom talk?
    - **A:** Ninety-nine slides, almost two hours. *(00:34:40)*

- **Q:** Which presentation tool was the technical cherry-blossom talk built with?
    - **A:** Reveal JS, the same tool the class is using. *(00:34:51)*

- **Q:** Which geospatial operation assigns each tree to its nearest street?
    - **A:** Snap to nearest: take the tree and assign it to the nearest line. *(00:36:33)*

- **Q:** What was the name of the function that found the nearest street?
    - **A:** Nearest feature. *(00:37:32)*

- **Q:** What did the instructor ask Claude to make to prove the snapping worked?
    - **A:** A small mock-up example with a dotted line showing where the snapping happens. *(00:37:23)*

- **Q:** What line style did the snapping demo use to show each tree's link to its street?
    - **A:** A gray dashed line. *(00:37:58)*

- **Q:** What did the instructor warn about code that works?
    - **A:** Working code is not the problem: you must convince yourself and your audience it is correct, and test results in multiple ways. *(00:38:13)*

- **Q:** What is the name of the problem of finding a route that connects all the points?
    - **A:** The traveling salesman problem. *(00:38:49)*

- **Q:** What statistical technique did the instructor mention from the burrito talk?
    - **A:** A PCA projection. *(00:40:00)*

- **Q:** What limitation did the instructor find when he ran part of his cherry-blossom route?
    - **A:** Trees bloom at different times; a better analysis would find the 30 blooming streets, not the 30 densest streets. *(00:40:28)*

- **Q:** What did the trees look like in QE compared with East Van on the same day?
    - **A:** QE was what he was looking for, but the East Van cherry trees were all dead. *(00:41:00)*

- **Q:** How long had the instructor spent on the cherry-blossom project before he stopped and reported the limitation?
    - **A:** About a week. *(00:41:07)*

## 9. Slides versus report: two audiences ([Report Goals](https://ehsanx.github.io/HDSx/weeks/week10-reporting-publishing/report01-overview-and-goals.html))

*00:42:01–00:44:37*

- **Q:** What does this week's written report include, according to the instructor?
    - **A:** All the proof, all the code and all the EDA that back up your slide deck. *(00:42:16)*

- **Q:** How long is the time limit for the slide presentation?
    - **A:** Five minutes. *(00:42:29)*

- **Q:** Who in a Q&A might ask detailed questions about your data?
    - **A:** A colleague in another department who works on a similar problem or the same data. *(00:42:58)*

- **Q:** What did the instructor say Quarto is good for?
    - **A:** Showing code and code output while telling a story at the same time. *(00:43:16)*

- **Q:** What example question did the instructor give that the report should let you answer about the cherry-blossom work?
    - **A:** How did you map a tree to a street when they're not on top of one another? *(00:43:51)*

- **Q:** What answer did the instructor call not a good one when people question your results?
    - **A:** "I don't know." *(00:44:14)*

## 10. One-on-one meetings replace the M3 peer review

*00:44:44–00:52:31*

- **Q:** How long is the one-on-one meeting each group books with the instructor?
    - **A:** Thirty minutes. *(00:44:46)*

- **Q:** Where is the link for booking the one-on-one?
    - **A:** In the announcement the instructor sent the day before. *(00:44:46)*

- **Q:** Who needs to click the booking link for the one-on-one?
    - **A:** At least one person in the group. *(00:45:07)*

- **Q:** Where does the one-on-one meeting take place?
    - **A:** On Zoom; the instructor sends a Zoom link. *(00:45:39)*

- **Q:** If you want a number, how many group members did the instructor suggest attend?
    - **A:** Two, so one person can fill in notes for the other. *(00:47:38)*

- **Q:** What should a group be able to do at the start of the one-on-one call?
    - **A:** Answer the orienting question shown in the course materials and quickly catch the instructor up on their context. *(00:46:23)*

- **Q:** Is there a final exam in this course?
    - **A:** No; the course ends on the last day of classes and grading is done afterwards with the TA. *(00:48:34)*

- **Q:** Should students post their peer review on a Canvas discussion board?
    - **A:** No; there is no other team to review, and booking the one-on-one counts as the peer review. *(00:50:26)*

- **Q:** Who did the instructor say is your peer for the peer review?
    - **A:** The instructor himself ("I am your peer"). *(00:50:45)*

- **Q:** What do you need to submit for the peer-review assignment?
    - **A:** Nothing; the assignment is thrown away and the meeting replaces it. *(00:51:55)*

- **Q:** How many points does everyone get for the peer review?
    - **A:** A default of five points. *(00:52:10)*

## 11. Report components: plots, captions, tables and speaker notes

*00:59:06–01:04:00*

- **Q:** What should students already have from their existing homework assignments for the report?
    - **A:** A plot with a caption, and a table from the class on descriptive tables and summaries. *(01:00:14)*

- **Q:** What does the function `kable` (spelled K A B L E) do?
    - **A:** It prints a prettier version of the data frame object that comes out of R. *(01:00:14)*

- **Q:** How should a figure caption on a slide differ from one in the report?
    - **A:** It can be a lot shorter, so the audience looks at the figure or table rather than text. *(01:01:10)*

- **Q:** Where can you move a full figure caption in a Reveal JS slide deck?
    - **A:** Into the slide's speaker notes section. *(01:01:46)*

- **Q:** What syntax creates a speaker notes section on a Reveal JS slide?
    - **A:** Three colons, a curly brace and `.notes`, ended with a curly brace and three colons: `::: {.notes}` ... `:::`. *(01:02:20)*

- **Q:** Where do speaker notes appear when you present a Reveal JS slide deck?
    - **A:** In the speaker view of the slide deck. *(01:02:33)*

- **Q:** How should slide text differ from report text?
    - **A:** Slides use bullet points and shorter sentences that fit on a screen, not a wall of text; the report has full prose. *(01:03:09)*

## 12. Six-section structure ([Report Structure](https://ehsanx.github.io/HDSx/weeks/week10-reporting-publishing/report02-report-structure.html))

*01:04:00–01:05:37*

- **Q:** What minimum number of slides and sections did the instructor give for the report and presentation structure?
    - **A:** A minimum of six slides relating to at least six sections. *(01:04:04)*

- **Q:** List the six sections of the textbook's report structure.
    - **A:** Question, data source, methods, results, limitations, and reproducibility and AI-use note. *(01:04:07)*

- **Q:** What four things did the instructor say to be really clear about?
    - **A:** Your question, where your data is coming from, what you're doing, and what the results are. *(01:04:11)*

- **Q:** In which section do descriptive statistics belong?
    - **A:** The results. *(01:04:11)*

- **Q:** What is slide number two usually, and does the instructor use one?
    - **A:** A table of contents slide; the instructor typically doesn't have one. *(01:04:45)*

- **Q:** What does the instructor use instead of a table-of-contents slide?
    - **A:** A motivation slide and large section cards. *(01:05:11)*

## 13. Walking through the report template ([Report Template: NHANES Equity Summary](https://ehsanx.github.io/HDSx/weeks/week10-reporting-publishing/report-template.html))

*01:06:29–01:10:55*

- **Q:** Name the major headings the instructor pointed to in the report template.
    - **A:** Who is this for, the research question, and the data source. *(01:06:49)*

- **Q:** How should the report run, according to the instructor?
    - **A:** From top to bottom, with all the code and tables from your homework now in one place. *(01:07:17)*

- **Q:** What did the instructor call the most important thing a report's code must do?
    - **A:** Read in the data set. *(01:07:29)*

- **Q:** What do you end up with if you don't use the `kable` function on a data frame?
    - **A:** Raw output. *(01:07:58)*

- **Q:** What did the instructor say non-technical people often do when something looks technical?
    - **A:** They stop listening, because it appears too hard to comprehend. *(01:08:43)*

- **Q:** What output from a biostats course did the instructor say to turn into a table?
    - **A:** The R output from fitting regression models. *(01:09:11)*

- **Q:** What warning did the instructor give about causal claims in the report?
    - **A:** Nothing you are presenting is causal: don't say one variable causes the other; you're only looking at relationships. *(01:09:23)*

- **Q:** Which word did the instructor single out as the biggest common word to avoid because of its technical meaning?
    - **A:** "Significant". *(01:10:29)*

## 14. YAML metadata: format, subtitle, authors, date ([Report Template: NHANES Equity Summary](https://ehsanx.github.io/HDSx/weeks/week10-reporting-publishing/report-template.html))

*01:10:57–01:13:26*

- **Q:** Where in the report do you control a lot of what happens?
    - **A:** At the very top of the report. *(01:11:07)*

- **Q:** Which formats did all homework assignments so far render to?
    - **A:** Both HTML and PDF. *(01:11:30)*

- **Q:** What kind of file does the Reveal JS format produce?
    - **A:** Still an HTML file, but in slide view. *(01:11:59)*

- **Q:** Which metadata field holds what your analysis is about in a few words?
    - **A:** `subtitle`. *(01:12:16)*

- **Q:** Which metadata field lists you and your teammates?
    - **A:** `author`. *(01:12:23)*

- **Q:** Where does the metadata show up in a rendered Reveal JS deck?
    - **A:** It populates the very first slide: title, subtitle, all authors and date. *(01:12:51)*

- **Q:** What value can you give the `date` field so it shows the day the report was rendered?
    - **A:** `today`. *(01:12:51)*

## 15. Bibliography and folder layout ([Citations and Grounding](https://ehsanx.github.io/HDSx/weeks/week10-reporting-publishing/report03-citations-and-grounding.html))

*01:13:26–01:15:00*

- **Q:** At this level, where should your report, slides and references file be?
    - **A:** All in the same folder. *(01:13:49)*

- **Q:** What line goes at the top of the report to point to the references file?
    - **A:** `bibliography: references.bib`. *(01:13:57)*

- **Q:** What don't you need in the bibliography path when everything is in the same folder?
    - **A:** The sequence of dots. *(01:14:13)*

- **Q:** What source did the instructor say your references should especially include?
    - **A:** Where your data source is coming from. *(01:14:21)*

- **Q:** What example claim did the instructor say needs its own reference?
    - **A:** That there is already a correlation between life expectancy and blood pressure. *(01:14:21)*

## 16. `execute: echo: true` and chunk options

*01:15:06–01:20:09*

- **Q:** By default, what should the report display for every code chunk?
    - **A:** Both the code and the output. *(01:15:06)*

- **Q:** Name questions the report should let you answer by pointing to the code.
    - **A:** Where did you get that number from, did you think about this, and who did you filter out from your analysis. *(01:15:32)*

- **Q:** Which piece of metadata applies settings to every code block, and which value shows the code?
    - **A:** `execute`, with `echo` set to true. *(01:16:17)*

- **Q:** What tool did the instructor note will try to tab-complete the YAML for you?
    - **A:** Copilot. *(01:16:32)*

- **Q:** What does "echo" mean in `echo: true`?
    - **A:** Give me back the code I typed, like an echo in a room. *(01:16:48)*

- **Q:** Can you turn off showing code for a single code block, and how?
    - **A:** Yes, by setting echo to false at the individual code block level. *(01:17:24)*

- **Q:** What age range does the visible filter line in the template show for the histogram?
    - **A:** People between twenty and eighty, inclusive. *(01:18:20)*

- **Q:** Which audience is the report for, and which is the presentation for?
    - **A:** The report is for a technical audience; the presentation is for a non-technical audience. *(01:18:55)*

- **Q:** What does setting `message` and `warning` to false do in the template's setup chunk?
    - **A:** Turns off the red text dumped to the screen when running `library(tidyverse)`. *(01:19:41)*

- **Q:** What warning did the instructor give about turning messages and warnings off?
    - **A:** Use it sparingly, though there are valid reasons to do it. *(01:19:41)*

## 17. Citation keys, Google Scholar and reference managers ([Citations and Grounding](https://ehsanx.github.io/HDSx/weeks/week10-reporting-publishing/report03-citations-and-grounding.html))

*01:20:14–01:22:20*

- **Q:** Where does the rendered report put its reference section?
    - **A:** At the very bottom. *(01:20:18)*

- **Q:** What citation key does the template's data source section use?
    - **A:** `cdc-nhanes`. *(01:20:36)*

- **Q:** Does a citation key have to follow a set name?
    - **A:** No; it can be whatever you name it, even "pizza". *(01:20:36)*

- **Q:** What pattern does a citation key usually follow?
    - **A:** The author plus a keyword about what you're citing. *(01:20:54)*

- **Q:** What button on Google Scholar gives you the text to paste into your references file?
    - **A:** Export to BibTeX. *(01:21:02)*

- **Q:** How are you expected to edit the references file in this class?
    - **A:** Manually. *(01:21:21)*

- **Q:** Which reference manager did the instructor show from his dissertation work?
    - **A:** Zotero, which can export a `.bib` file. *(01:21:33)*

## 18. Copy-paste pitfalls, `[@key]` and the references section ([Citations and Grounding](https://ehsanx.github.io/HDSx/weeks/week10-reporting-publishing/report03-citations-and-grounding.html))

*01:28:38–01:32:28*

- **Q:** What did the instructor warn can go wrong when copying and pasting BibTeX entries?
    - **A:** The squiggly brackets and commas; they're really important, so be careful with them. *(01:28:56)*

- **Q:** What can you ask your coding agent to do with your references file?
    - **A:** Look at the file and fix syntax problems. *(01:28:56)*

- **Q:** What else did the instructor say a coding agent can do with pasted references?
    - **A:** Create reasonable citation key names for them. *(01:29:42)*

- **Q:** On Google Scholar, which button do you click to get a BibTeX entry?
    - **A:** The Cite button, then the BibTeX entry. *(01:30:01)*

- **Q:** What key pattern did the instructor say his Zotero produces?
    - **A:** First author's last name, the year, and a word for the project. *(01:30:11)*

- **Q:** What syntax cites a reference in the report text?
    - **A:** A square bracket and the at sign with a key that matches the reference, such as `[@cdc-nhanes]`. *(01:30:58)*

- **Q:** What did Quarto automatically add above the references in the rendered HTML report?
    - **A:** A horizontal line and a references heading. *(01:32:01)*

- **Q:** What did the slide deck need last week to place references?
    - **A:** A special hash references heading. *(01:32:06)*

- **Q:** What should you check at the end of the report and the slide deck?
    - **A:** Scroll to the bottom and last slide to make sure the references are on their own and not running off a slide. *(01:30:58)*

## 19. Cross-referencing figures

*01:32:35–01:36:38*

- **Q:** Which documentation did the instructor pull up for cross-referencing figures?
    - **A:** The Quarto documentation page on cross references. *(01:32:51)*

- **Q:** Where do you put a figure's label and caption?
    - **A:** In a section at the top of the code chunk that generates the plot. *(01:33:15)*

- **Q:** Is it okay to have many code chunks rather than one giant chunk?
    - **A:** Yes; multiple code chunks are a pretty good practice in computational documents. *(01:33:33)*

- **Q:** In the documentation example, what was the plot saved to before being printed?
    - **A:** A variable called `cars`. *(01:34:13)*

- **Q:** How do you refer to a figure by its label in your text?
    - **A:** With the at symbol, the same way you refer to a bibliography reference. *(01:34:36)*

- **Q:** What happens to figure numbers when you move figures around?
    - **A:** They are recalculated on the fly in order of appearance, so you never renumber manually. *(01:35:00)*

- **Q:** What happens if two figures share the same label?
    - **A:** Rendering throws an error like "multiple reference labels with the same name"; every label must be unique. *(01:35:21)*

- **Q:** What do you see in the HTML view when you hover over a figure or citation reference?
    - **A:** A little hover-over preview. *(01:36:09)*

## 20. Documenting your AI use ([Report Structure](https://ehsanx.github.io/HDSx/weeks/week10-reporting-publishing/report02-report-structure.html))

*01:36:58–01:41:18*

- **Q:** Which model did the instructor believe Copilot uses by default?
    - **A:** Haiku; in auto mode it jumps between Haiku and a GPT model. *(01:37:07)*

- **Q:** Are you required to document the exact AI model you used?
    - **A:** No, because the model switches automatically. *(01:37:28)*

- **Q:** Where should you document how you used AI?
    - **A:** In the final report, commit messages or code comments. *(01:37:28)*

- **Q:** What rule of thumb did the instructor give for how often to comment on AI use?
    - **A:** Almost every code chunk: how you used AI and how you proved it was working. *(01:37:51)*

- **Q:** Which tool and mode will you most likely be using?
    - **A:** GitHub Copilot in ask mode, which is the default. *(01:38:27)*

- **Q:** What does a reviewer need to see to understand AI-modified code?
    - **A:** The original code and how it was modified. *(01:38:52)*

- **Q:** What did the template's loading code look like before the AI pass and cleanup?
    - **A:** A sequence of separate library calls, such as dplyr and readr, now replaced by tidyverse. *(01:39:20)*

- **Q:** For your results, what must you document about AI output?
    - **A:** How you know, or are checking, that the code or other AI output is actually correct. *(01:40:28)*

- **Q:** Who used to double-check a new coder's work?
    - **A:** A more senior human reviewing the code. *(01:40:48)*

## 21. Starting the assignment ([Assignment 9: Reproducible Report](https://ehsanx.github.io/HDSx/assignments/assignment09-reporting/README.html))

*01:41:21–01:41:56*

- **Q:** At about what point in class did the instructor stop the lecture?
    - **A:** Roughly halfway through, so students could work on the homework. *(01:41:21)*

- **Q:** What is the first step of this week's homework assignment?
    - **A:** Copy over almost all of the template, then go through each section. *(01:41:45)*

- **Q:** In Assignment 9, which two starter files do you copy into the `submission/` folder, and what is the report copy renamed to?
    - **A:** `report-template.qmd` and `references.bib`; the report copy is renamed `report.qmd`. *(01:41:45)*

---

- prompt: prompt-recall-1-remember.md @ a4a33f4
- prompt-hash: 01819167624a
- model: claude-opus-5-5 (requested: opus)
- backend: claude
- inputs: transcript-plaud.md, materials.md
- notes-input: notes-class-main--claude-opus-5-5.md @ 198986c3a90a
- generated: 2026-12-02
