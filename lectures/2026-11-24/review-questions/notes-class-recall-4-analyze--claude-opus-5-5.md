# Turning an analysis into a reproducible Quarto report: review questions, tier 4 — Analyze

Date: 2026-11-24

Instructor: Daniel Chen

*Tier 4 of 5: Analyze. Take each one apart yourself before you read the answer; tiers 1 to 3 cover the facts, reasons and steps it relies on.*

## 1. The cost of running AI models

*00:00:00–00:05:13*

- **Q:** Break down the instructor's argument that a class-wide AI server would need almost one machine per student. What does each link in the chain contribute, and which costs keep piling up after the machines are bought?
    - **A:** The chain starts with how students work: in the hours before a deadline. So compute can't be assumed to spread across the week, and it has to cover everyone using it at the same time. His own machine adds the next link: with one GPU, running two things at once slows it down, so keeping the same speed means a separate machine per student. At almost ten thousand Canadian dollars per machine for a class of 200, that is very expensive, and the costs don't stop there: someone has to maintain the hardware, it goes obsolete and needs upgrading, and a server rack draws power. Together these are why he says not to expect UBC to give you tokens, and why the course depends on Codespaces. *(00:01:25)*

## 2. Working with smaller models: prompting matters more

*00:05:13–00:07:20*

- **Q:** Distinguish how the instructor said you would work with the frontier model in Codespaces and with a small model running on your own computer. How do the request, the effort and the first result differ?
    - **A:** The Codespaces model can guide its own thinking, so a vague request like "do an EDA analysis" will probably give you something reasonable. A small local model can probably still do the work, but you have to put much more effort into guiding it, and you should be prepared that it won't give runnable code immediately. The way around this is to talk to it more. Name the package, the plot type, the function and the variables, for example "use ggplot, make a scatter plot using `geom_point` with these two variables, and colour it by this." In other words, the specificity of your prompt makes up for the thinking the smaller model can't do. *(00:06:10)*

## 3. Case study: the instructor's lecture-notes prompt

*00:07:20–00:17:02*

- **Q:** Break down how the instructor's prompt for turning lecture transcripts into question-and-answer study guides was built. Which parts came from Claude, which from his own knowledge, and which from looking at the output?
    - **A:** Claude wrote the first pass, and he says he didn't write any of the text himself. The five tiers and the list of question verbs came from his own knowledge of Bloom's taxonomy and teaching. He added them after a single question sheet turned out to ask only basic knowledge questions. The later rules, such as the exact output format including indentation, were added because the output wasn't what he wanted. The "before you answer" section was added because Qwen 3.6 kept missing things. What ties these together is the course's core loop: analyse the output, know what you want, and guide the model towards it. *(00:12:41)*

- **Q:** Differentiate Qwen 3.6 and Qwen 3.8 as the instructor weighed them, and relate this to how he used the biggest models to decide how much prompt work 3.6 was worth.
    - **A:** Qwen 3.6 runs about four times faster than 3.8 on his machine, but it is "not that great," so it needs many more words in the prompt. He treats the output of OpenAI or Claude as the best possible answer, because those are the biggest and most expensive models. He then compares the smaller models against that answer and writes whatever is missing into the prompt. This works only up to a limit, and he thinks he is close to the limit of what 3.6 can do. He accepts the trade-off for a study guide, because missing a couple of questions still leaves enough to study from. *(00:15:10)*

## 4. Cherry blossoms: thought process over code

*00:19:37–00:25:43*

- **Q:** Break down the instructor's first pass at finding cherry blossoms in Vancouver. What did the data, the code and his own knowledge each contribute, and at which step was the result only a guess?
    - **A:** The data came from the City of Vancouver's open data portal: every tree the city has planted, with its species and location (UBC is not part of the city). The code was simple: tidyverse's `filter()` keeps the cherry blossom trees, and their locations are then plotted. The weak step was his own knowledge. The trees aren't called "cherry blossoms" in the data: some are flowering cherries, some Japanese cherries, some Japanese flowering cherries, and they have to be separated from trees with "plum" in their name. His filter was therefore his best guess of ten species, and he noted that nearly every intro student would stop at this map as "good enough." *(00:22:41)*

## 5. Iterating the cherry blossom question: density, streets, routes

*00:25:43–00:32:10*

- **Q:** Trace why the neighbourhood density map highlighted Mount Pleasant rather than David Lam Park, while David Lam Park came out first in the street ranking. Which step of the analysis produces each result?
    - **A:** The neighbourhood map used the city's neighbourhood polygons and plotted density, not the raw number of trees. David Lam Park's cherry trees sit in one small part of the large downtown area, so they are diluted at the neighbourhood level, and Mount Pleasant comes out highest. The street step changed the unit. Each tree was attached to its nearest OpenStreetMap street, the streets were already broken up at intersections, and segments were ranked by trees per hundred metres, keeping the top thirty. At that finer scale, David Lam Park's concentration of trees ranks first, which fits with it hosting the cherry blossom festival. *(00:27:59)*

- **Q:** Break down how the cherry blossom question was reframed, from "where are the trees?" to a walking map. What did each reframing change about the analysis or its output?
    - **A:** The real question was where to take his visiting mother to photograph a street flanked by cherry blossoms. That shifted the focus from individual tree locations to density, because a map of dots only lets you eyeball a street. Wanting a whole street then made streets the unit of analysis, which meant combining tree points with OpenStreetMap street data. Once he had the thirty densest streets, the next question was how to route between them, which gave walking, running and biking paths. Finally, the audience shaped the output: for a tourist, the downtown walking map from the West End to Granville Island is what matters, not the analysis underneath. *(00:29:10)*

## 6. Follow-up questions and telling a story with images

*00:32:17–00:34:30*

- **Q:** Break down how the cherry blossom blog post's images could become a short talk. Which step of the story does each image carry, and what part did the instructor say was still weak?
    - **A:** Shown in order, the images tell the story by themselves: all the cherry blossoms in the city, then "I care about density," then the neighbourhoods, then the streets, then a walking or running path. Each image is one step in the reasoning, so he could build a five- to ten-minute talk from those images alone. The weak part was the captions: he said he tried but didn't do a great job with them. Students will be asked to do better. *(00:33:53)*

## 7. The technical talk: verifying the code and naming limitations

*00:34:30–00:41:48*

- **Q:** Break down the tree-to-street step of the cherry blossom analysis into the data problem, the tool that solved it, and the check that proved it worked. How does each part depend on the one before?
    - **A:** The problem came from the data: trees aren't plotted on a street, but counting trees per street needs every tree assigned to its closest street. The tool already existed as geospatial "snap to nearest" or nearest-feature functions, so the key step was learning that such a function exists, not writing it. Because a running function doesn't prove it does what you think, he asked Claude to mock up a small example. The example drew a gray dashed line showing where each tree was snapped, so he could see the result. His warning was that code working is not the problem: you have to convince yourself and your audience that the result is correct, and ideally test it in more than one way. *(00:36:52)*

- **Q:** Trace the dead cherry trees the instructor found in East Van back through his analysis. Which step allowed them onto the route, how would a better analysis change that step, and what did he do about it?
    - **A:** The analysis ranked the thirty densest streets by number of trees and ignored when each tree blooms. So streets whose trees had already finished could still make the route. Running part of the route, he found Queen Elizabeth Park in bloom, while East Van trees on the same day looked dead. A better analysis would find which trees are blooming at a given time and rank the thirty blooming streets, not just the thirty densest. After a week of work he stopped and reported it as a limitation, because there is always a limitation, and part of the job is deciding how much to report now. *(00:40:28)*

## 8. Slides versus report: two audiences ([Where This Fits](https://ehsanx.github.io/HDSx/weeks/week10-reporting-publishing/report01-overview-and-goals.html#where-this-fits))

*00:42:01–00:44:37*

- **Q:** Set the slide deck and the written report side by side on audience, time, content, and the role each plays when someone asks a question after your presentation.
    - **A:** The slide deck is high-level, for a general audience, and limited to about five minutes, so you talk through the images and tables from your analysis and get the main points across. The report holds all the proof, code and EDA that back up the slide deck. The difference shows in the Q&A. A colleague who works on the same data may ask detailed questions, such as how you mapped a tree to a street. The report lets you answer that instead of saying "I don't know." Quarto suits the report because it shows code and its output while telling a story. *(00:42:16)*

## 9. Report components: plots, captions, tables and speaker notes

*00:59:06–01:04:00*

- **Q:** Follow a figure caption from your homework into the slide deck and the report. Where does each version of the caption live, and why does it differ?
    - **A:** Your homework already has a plot with a full caption written with all its parts. On a slide, the caption should be much shorter, because the audience should look at the figure, not read text while you present. The full caption can move into the speaker notes, written as three colons, a curly brace and `.notes`. These notes appear only in presenter view, and you shouldn't read them off robotically. In the report, the same information becomes full prose, while slides stay as bullet points and short sentences that fit on a screen. *(01:01:24)*

## 10. Walking through the report template ([Report Template: NHANES Equity Summary](https://ehsanx.github.io/HDSx/weeks/week10-reporting-publishing/report-template.html))

*01:06:29–01:10:55*

- **Q:** Break down how a results sentence drafted with an LLM can turn into an overclaim. Where does the risk come from, which words carry it, and what does grading check for?
    - **A:** The starting point is that nothing in the report is causal: you are only describing relationships between variables, so you must not say one causes the other. Using an LLM to structure a sentence is fine, but these models word things for normal, non-data readers, and some everyday words have technical meanings. The biggest example is "significant," which makes a statistical claim you haven't tested. Grading looks at what you say and whether it could be misread as a technical claim, so check every AI-drafted sentence for this and don't overclaim. *(01:10:29)*

## 11. YAML metadata: format, subtitle, authors, date ([Standalone YAML](https://ehsanx.github.io/HDSx/weeks/week10-reporting-publishing/report-template.html#standalone-yaml))

*01:10:57–01:13:26*

- **Q:** Follow `subtitle`, `author` and `date: today` from the YAML header into a rendered report and a Reveal.js deck. Where does each appear, and what does the `format` field change?
    - **A:** These are metadata fields at the top of the document: `subtitle` gives your analysis in a few words, and `author` lists you and your teammates. In the rendered report, they appear in the header at the very top. In a Reveal.js deck, the same metadata fills the first slide (title, subtitle and authors). `date: today` stamps whatever date the document was rendered, a reproducible way to date it. The `format` field decides the output: homework rendered to HTML and PDF, while `revealjs` is still an HTML file shown as slides. *(01:12:47)*

## 12. Bibliography and folder layout ([Citation Workflow](https://ehsanx.github.io/HDSx/weeks/week10-reporting-publishing/report03-citations-and-grounding.html#citation-workflow))

*01:13:26–01:15:00*

- **Q:** Relate where `references.bib` sits to what you write in the `bibliography:` field. How does the class's one-folder setup compare with the textbook's example, and what ends up in the file?
    - **A:** In class, the report, slides and references file all sit in one folder. Because the `.bib` file is in the same location as the report, the header can say `bibliography: references.bib` without "the sequence of dots." The textbook's Citation Workflow example writes `bibliography: ../../references.bib`, a relative path for a file kept elsewhere in the project. The file should hold at least your data source, plus a reference for any claim from outside your analysis, such as an existing correlation between life expectancy and blood pressure. These entries appear in the reference section of the rendered report. *(01:13:57)*

## 13. `execute: echo: true` and chunk options

*01:15:06–01:20:09*

- **Q:** Break down the levels at which the report controls what its code chunks display: the document-wide setting, a single chunk's override, and the setup chunk. What does each do, and what warning came with hiding output?
    - **A:** `execute:` in the YAML header sets options for every code chunk, and `echo: true` means "give me back the code I typed," so every output appears with its code. Any single chunk can override this with `echo: false`, though the instructor said there is little reason to in this class. The setup chunk sets message and warning to false to hide the red text that `library(tidyverse)` prints, which is messages, not output. He warned to use that sparingly, because it hides information. Code display belongs in the report, which is for a technical audience, not in the slides. *(01:17:24)*

- **Q:** Trace a reviewer's question, "What ages did your histogram cover?", through the report to its answer. Which features of the report make the answer findable?
    - **A:** The report is meant as the proof document behind your presentation, so questions like "where did that number come from?" or "who did you filter out?" should be answerable from it. Because `echo: true` displays every chunk's code, the filtering code sits right before its output, even when the age range isn't in the caption or your notes. Reading that line, `filter(Age >= 20, Age <= 80)`, shows the analysis covered people aged twenty to eighty inclusive. The visible code is the evidence, alongside the results of who was filtered out. *(01:18:20)*

## 14. Citation keys, Google Scholar and reference managers ([Citations and Grounding](https://ehsanx.github.io/HDSx/weeks/week10-reporting-publishing/report03-citations-and-grounding.html))

*01:20:14–01:22:20*

- **Q:** Follow a reference from Google Scholar or Zotero to the citation in your rendered report. What role does the citation key play at each step?
    - **A:** Google Scholar's Cite button has a BibTeX export that gives you the exact text to paste into `references.bib`. A reference manager such as Zotero can export a `.bib` file too, but in this class you edit the file by hand. Each entry has a key, here `cdc-nhanes`. It can be any name ("pizza for all I care"), and you can rename one that comes from Scholar, though it usually combines the author and a keyword. The data source section refers to the entry by that key, and the full reference then appears in the reference section at the bottom of the rendered report. *(01:21:02)*

## 15. Copy-paste pitfalls, `[@key]` and the references section ([Citations and Grounding](https://ehsanx.github.io/HDSx/weeks/week10-reporting-publishing/report03-citations-and-grounding.html))

*01:28:38–01:32:28*

- **Q:** Point out where the copy-and-paste citation workflow can break, from pasting a BibTeX entry to the rendered references, and what catches the problem at each point.
    - **A:** When pasting, the curly braces and commas are what break, so be careful. You can ask your coding agent to check the file and fix syntax problems, though code that runs is a separate question from code that works the way you want. When citing in the text, you use a square bracket and the `@` sign, and the key must match the reference exactly for them to link up. At the end of the document, the HTML report added a horizontal line and a references heading automatically. Slides needed a special references heading last week, so scroll to the last slide to check the references aren't running off it. *(01:28:56)*

## 16. Cross-referencing figures

*01:32:35–01:36:38*

- **Q:** Set Quarto's figure cross-references beside numbering figures by hand in a Word or Google document. How do labelling, referring, renumbering and errors work in each?
    - **A:** In Quarto, options at the top of the code chunk give the figure a label and a caption, and the caption appears below the figure when it's generated. In the text you refer to the label with `@`, the same way you cite a reference, and Quarto inserts the figure number. In HTML, hovering over the reference shows a preview. Numbers follow the order the figures appear and are recalculated on the fly, so moving figures needs no manual work, whereas in Word or Google Docs you would have to renumber everything. The catch is that labels must be unique: a duplicate label makes the render fail with an error about multiple reference labels with the same name. *(01:35:00)*

## 17. Documenting your AI use ([Reproducibility and AI Use](https://ehsanx.github.io/HDSx/weeks/week10-reporting-publishing/report02-report-structure.html#reproducibility-and-ai-use))

*01:36:58–01:41:18*

- **Q:** Break down what a complete record of AI use should contain, using the report template's `library()` calls as the example. What does each part let a reviewer see?
    - **A:** First, name the tool: most likely GitHub Copilot in ask mode or the default mode. Naming the exact model isn't required, because auto mode switches between models. Next, record how you used it and how you proved the result worked, in the report, commit messages or code comments, ideally for almost every code chunk. A reviewer also needs the original code and how it was modified. In the template, separate `library()` calls for packages such as dplyr and readr went through an AI pass plus manual cleanup to become the tidyverse load. Finally, record how you checked that the logic is sound: the time saved by cheap code should now go into confirming it is correct, the work a senior reviewer used to do. *(01:39:20)*

---

- prompt: prompt-recall-4-analyze.md @ a4a33f4
- prompt-hash: 1fe17cd65a6c
- model: claude-opus-5-5 (requested: opus)
- backend: claude
- inputs: transcript-plaud.md, materials.md
- notes-input: notes-class-main--claude-opus-5-5.md @ 198986c3a90a
- generated: 2026-12-02
