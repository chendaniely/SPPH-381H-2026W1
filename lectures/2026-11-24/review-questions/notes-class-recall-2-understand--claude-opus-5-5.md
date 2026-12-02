# Turning an analysis into a reproducible Quarto report: review questions, tier 2 — Understand

Date: 2026-11-24

Instructor: Daniel Chen

*Tier 2 of 5: Understand. Explain each answer in your own words before you read it; tier 1 (Remember) covers the facts, tiers 3 to 5 put them to use.*

## 1. The cost of running AI models

*00:00:00–00:05:13*

- **Q:** Why would a university need almost one machine per student to offer AI compute to a class, even if the work is spread across a week?
    - **A:** Students tend to work in the five hours before a deadline. So the school has to plan for maximum compute, with everyone using the machines at the same time. If the service is going to be fast, that comes out to almost one machine per student. *(00:01:30)*

- **Q:** Explain why running two models at once on the instructor's home machine slows both of them down.
    - **A:** The machine has only one GPU, so two jobs at the same time share it and each runs slower. To get the same speed for both, he would have to buy another machine. This is the same reason a class would need a separate machine per student. *(00:02:02)*

- **Q:** Apart from the purchase price, why is AI hardware a burden for a department or school?
    - **A:** Someone has to maintain the hardware, so people have to be hired to do it. Hardware goes obsolete, which raises the question of who upgrades it. A rack of machines for 200 students also uses a lot of power, and that power has to come from somewhere. *(00:02:23)*

- **Q:** Why can the instructor deploy a Qwen model on his own machine at all?
    - **A:** Qwen is an open-weight model from China. Open-weight models can be deployed locally, which he described as a benefit of China's approach to AI compared with North America's. The biggest Qwen models still need several expensive machines just to hold the model. *(00:03:29)*

- **Q:** Why did the instructor say the course's access to frontier models through Codespaces is not guaranteed?
    - **A:** The class is built on Codespaces giving students a model to work with. Nothing stops Microsoft from deciding this is too expensive and ending it. If that happened, he would not know how to run the class. *(00:04:49)*

## 2. Working with smaller models: prompting matters more

*00:05:13–00:07:20*

- **Q:** If UBC does give you access to an AI model, why is it likely to be a smaller model, and what is the trade-off?
    - **A:** It would probably come from a computer science cluster shared by many users. A smaller model works better when multiple people need to run on one machine, but it will not perform as well as a large one. *(00:05:36)*

- **Q:** Why does the way you talk to a model matter more when the model is a weaker one?
    - **A:** A weaker model cannot think as well on its own. It can probably still do the work, but you have to give it rules and put in much more effort to guide its thinking. A model like the one in Codespaces can guide itself to a pretty decent answer. *(00:06:10)*

- **Q:** Compare what happens when you ask the Codespaces model to "do an EDA analysis" with what you should expect from a tiny model running on your own computer.
    - **A:** The Codespaces model will probably give you something reasonable from that vague request. A tiny local model has a good chance of not giving you runnable code right away. *(00:06:31)*

- **Q:** How can you work around a lesser model that is not giving you usable code?
    - **A:** You talk to it more, and more specifically. For example, ask it to use ggplot and make a scatter plot with `geom_point` using these two variables, coloured by this one. You spell out what a stronger model would have worked out for itself. *(00:06:55)*

## 3. Case study: the instructor's lecture-notes prompt

*00:07:20–00:17:02*

- **Q:** Why did the instructor have the model turn lecture transcripts into questions and answers instead of only a summary?
    - **A:** Answering questions is active studying. Reading notes is passive: you just try to absorb the content. *(00:08:41)*

- **Q:** Why did the instructor move from one question-and-answer sheet to questions split into five levels?
    - **A:** The first single sheet was fine, but its questions were all basic knowledge questions. He knew about levels of learning from teaching, so he broke the questions into five levels. Higher levels ask for higher-level thinking, such as differentiating between things. *(00:16:09)*

- **Q:** Why does the highest level of questions have far fewer questions than the others?
    - **A:** Those questions are very dense, so they are harder to make. This is especially true when the topic is new. *(00:16:26)*

- **Q:** Claude wrote the first draft of the prompt. Why did the instructor still add a list of words to frame each question level around?
    - **A:** He wanted more specific, better results. He knew about Bloom's taxonomy from teaching pedagogy and used that knowledge to feed the prompt. The model had not come up with it. *(00:12:23)*

- **Q:** Why did the instructor's prompt keep gaining rules, including an exact output format with indentation?
    - **A:** Each rule was added because the output was not what he wanted. Many rules were also scaffolding to get the smaller Qwen 3.6 model to give better results. *(00:12:41)*

- **Q:** Why does the "before you answer" section of the instructor's prompt exist?
    - **A:** Claude and OpenAI models did not need it. He added it because Qwen 3.6 was missing so much. *(00:14:39)*

- **Q:** Why did the instructor put extra work into the prompt for Qwen 3.6 instead of just using the stronger 3.8 model?
    - **A:** Qwen 3.6 runs about four times faster than 3.8 on his machine. If he cares about speed, he would want the lesser model. More work on the prompt can bring the smaller model closer to the behaviour he wants. *(00:13:04)*

- **Q:** How does the instructor judge how far the smaller model is from good output?
    - **A:** He treats the OpenAI or Claude output as the best this can be, because those are the biggest and most expensive models. He compares the other models' output against it. Then he writes whatever is missing into the prompt to bring the smaller model as close as possible. *(00:15:10)*

- **Q:** Why did the instructor accept that the smaller model's study guide might miss a couple of questions?
    - **A:** It is only a study guide. It probably covers enough to help you understand what is going on, especially with tiered questions. For that use, he judged the speed trade-off to be worth it. *(00:15:37)*

- **Q:** Why is it useful to open a new chat window when asking a model to analyse its own output, and what should you do first?
    - **A:** In a new window it does not read from the old conversation. You should still make your own guess about what you expect, or know what you prefer to see, before you ask. *(00:10:51)*

- **Q:** The instructor wrote none of the prompt by hand. How, then, did he improve it?
    - **A:** To write a better prompt, he had to analyse the output and know what he wanted. He talked to the model, told it what updates to make, and watched the parts it added. He said this is the structure of the whole class: look at the output and guide it. *(00:13:27)*

## 5. Cherry blossoms: thought process over code

*00:19:37–00:25:43*

- **Q:** The limitations in this class's projects may not be very serious. Why does the instructor still want students to be upfront about them?
    - **A:** Being upfront about limitations is what the class is training you to do, especially when presenting findings from health data. He wants that habit in almost every step of your work. *(00:20:57)*

- **Q:** Why couldn't the instructor simply `filter` the City of Vancouver tree dataset for "cherry blossom"?
    - **A:** The trees are not called cherry blossoms in the data. They have actual species names, such as flowering cherries, Japanese cherries and Japanese flowering cherries. He did not know enough about trees to tell them apart, so he made a best guess of ten species and excluded trees named as plums. *(00:22:49)*

- **Q:** Why did the instructor say most intro students would stop at the first cherry blossom map, and why did he keep going?
    - **A:** For "where should I go to find cherry blossoms," that first map is good enough, so nearly every student would stop there. He kept going to show how far you can take something very simple. *(00:23:35)*

- **Q:** Why do technical interviewers now pay attention to what you type into the chat, more than to whether your code works?
    - **A:** Code used to be hard to write, so working code showed you knew what you were doing. Now code is easy, and interviewers assume you can get working code. To have confidence in a future colleague, they track your thought process: what you ask and how you follow up. *(00:25:37)*

- **Q:** If you work in a hospital without ChatGPT, how does the same principle still apply?
    - **A:** You can still ask questions when you don't know something, or look it up, for example on Stack Overflow. What is being judged is the same: your thought process and how you ask questions. *(00:24:58)*

## 6. Iterating the cherry blossom question: density, streets, routes

*00:25:43–00:32:10*

- **Q:** Why didn't the map of individual cherry tree locations answer the instructor's real question?
    - **A:** His real question was where to take a photo down a road flanked by cherry blossoms. For that he cared about density, not individual locations. With a map of dots, you can only eyeball which street looks good. *(00:26:57)*

- **Q:** Explain why David Lam Park was not highlighted on the neighbourhood density map, even though it hosts the cherry blossom festival.
    - **A:** The map shows density, not the raw number of trees. Its cherry trees are all in one small part of downtown, and downtown is a big area, so the neighbourhood's density stays low. Mount Pleasant came out on top instead. *(00:27:59)*

- **Q:** How did the instructor turn tree points and street data into a ranking of streets?
    - **A:** He connected each tree point to its nearest street from OpenStreetMap. The streets were already broken up at each intersection. That gave trees per hundred metres for each segment, which he sorted to keep the top thirty densest streets. *(00:29:37)*

- **Q:** Why was it reassuring that David Lam Park came out as number one in the street ranking?
    - **A:** It made sense: that is where the cherry blossom festival is held. *(00:30:00)*

- **Q:** For a tourist visiting Vancouver, why is the final walking map what matters rather than the analysis behind it?
    - **A:** That audience does not care about the analysis happening under the hood. The walking map from the West End down to Granville Island hits the top parts of the city for cherry blossoms. That is the thing that matters to them. *(00:31:49)*

## 7. Follow-up questions and telling a story with images

*00:32:17–00:34:30*

- **Q:** What did the instructor give as the main takeaway for the course from the cherry blossom project?
    - **A:** After any piece of analysis, ask what the next follow-up question is and what else you can look into more deeply. Something as simple as "plot cherry blossoms in the city" can get very complicated. *(00:32:17)*

- **Q:** What was the five-year burrito project meant to illustrate?
    - **A:** It shows a simple, even funny, question being answered with complicated statistics: what makes a good or cost-effective burrito. The point is the thought process, not one required analysis. *(00:33:30)*

- **Q:** How could the blog post's handful of images become a five-to-ten-minute talk?
    - **A:** The images already tell a story in order: all the cherry blossoms, the focus on density, the neighbourhoods, the streets, and a walking or running path. Presenting is then a matter of scrolling through them. He admitted his captions were not great. *(00:34:19)*

## 8. The technical talk: verifying the code and naming limitations

*00:34:30–00:41:48*

- **Q:** Why did the instructor have to map each tree to a street before he could count trees per street?
    - **A:** Trees are not planted on the actual street line, so a tree point does not sit on a street. To count trees per street, each tree had to be assigned to its closest street. He called this the core piece of data cleaning. *(00:36:05)*

- **Q:** Why did the instructor say the key step in mapping trees to streets was learning that a function existed?
    - **A:** He didn't have to write the snapping from scratch, because geospatial "snap to nearest" or nearest-feature functions already exist. Learning that the function exists, then implementing it, was the core of that step. *(00:36:33)*

- **Q:** Why did the instructor have Claude mock up a small example with dashed grey lines showing where each tree was snapped?
    - **A:** Working code was not the problem. He needed to convince himself and his audience that the code was doing what he thought it was doing. The lines let him see the snapping and prove to himself that it worked. Students need to do the same with their own code. *(00:37:58)*

- **Q:** Why should you test your results in multiple ways, according to the instructor?
    - **A:** Writing code is no longer the problem, so you have the capacity to test your results regularly. One way is to approach the same problem differently and check that you get the same result. *(00:38:24)*

- **Q:** Why does knowing about techniques like the travelling salesman problem matter when you work with an AI model?
    - **A:** If you don't know a technique exists, you can never prompt the model to use it. He could route between the densest streets only because he knew about the travelling salesman problem from other data work. *(00:39:10)*

- **Q:** What limitation did the instructor find in his cherry blossom route, and how would a better analysis handle it?
    - **A:** Trees bloom at different times. On the same day, trees in Queen Elizabeth Park were in bloom while trees in East Van looked dead. A better analysis would find the 30 streets that are blooming at a given time, not just the 30 densest streets. *(00:40:28)*

- **Q:** Why does the course have you write about limitations, even for a simple homework analysis?
    - **A:** There is always going to be a limitation somewhere. Part of the problem is deciding how much you can report now and what you will iterate on later. He had already spent a week on the cherry blossom project, so he reported the limitation rather than keep going. *(00:41:31)*

## 9. Slides versus report: two audiences ([Report Goals](https://ehsanx.github.io/HDSx/weeks/week10-reporting-publishing/report01-overview-and-goals.html))

*00:42:01–00:44:37*

- **Q:** Compare the slide deck from last week with this week's written report.
    - **A:** The slide deck is very high level and time-bound to five minutes, for a general audience. You talk through the images and tables from your analysis. The written report includes all the proof, code and EDA that back up the slides. *(00:42:29)*

- **Q:** If the slides already present your results, why do you still need a written proof document?
    - **A:** People will have questions about the results you presented. A colleague who works on the same data may ask something specific, such as how you mapped a tree to a street. You should be able to back up your results, because "I don't know" is not a good answer. *(00:44:14)*

- **Q:** Why does the class use Quarto for this kind of presentation and report?
    - **A:** Sometimes you need to show code and code output while telling a story at the same time. That is what Quarto is good for. *(00:43:45)*

## 10. One-on-one meetings replace the M3 peer review

*00:44:44–00:52:31*

- **Q:** Why does booking a 30-minute one-on-one with the instructor count as the peer review?
    - **A:** The peer-review discussion was never set up in Canvas, so there is no other team for you to review. The instructor will act as your peer and review your project with you. Everyone gets the peer-review points. *(00:50:36)*

- **Q:** Why should your group be ready to answer the orienting question at the start of the one-on-one meeting?
    - **A:** It lets you catch the instructor up on your context quickly, which is all he needs to orient himself. It also gives you a target: if you can't answer it yet, that is what you should work on. *(00:47:07)*

- **Q:** Why did the instructor suggest two group members attend the one-on-one rather than just one?
    - **A:** At least one person must be there, and everyone would be ideal. With two, one person can fill in notes for the other. *(00:47:38)*

## 11. Report components: plots, captions, tables and speaker notes

*00:59:06–01:04:00*

- **Q:** Why should figure captions be shorter on slides than in a report?
    - **A:** You want the audience to look at the content of the figure or table, not a block of text. No one reads a lot of text while you are presenting. *(01:01:35)*

- **Q:** How can Reveal.js speaker notes help with long captions, and what caution did the instructor give?
    - **A:** A `::: {.notes}` block on a slide holds notes that appear only in your speaker view. You can move the full caption there and use it while presenting. He said not to read it off robotically. *(01:03:09)*

- **Q:** How does the text on a slide differ from the text in a report?
    - **A:** Slides use bullet points and short sentences so they fit on a screen, not a giant wall of text. The report holds the full prose version of the same information. *(01:03:33)*

## 12. Six-section structure ([Report Structure](https://ehsanx.github.io/HDSx/weeks/week10-reporting-publishing/report02-report-structure.html))

*01:04:00–01:05:37*

- **Q:** Why did the instructor say the report has no very strict structure, even though it follows six sections?
    - **A:** The sections are a minimum: be clear about your question, your data source, what you did and your results. As long as you tell a story that covers these parts, the exact arrangement is flexible. *(01:04:37)*

- **Q:** Where do descriptive statistics fit among the six sections?
    - **A:** They are part of the results. They may also feed into the methods, for example if checking a relationship led to the analysis you ended up doing. *(01:04:11)*

- **Q:** Why does the instructor skip a table-of-contents slide, and when is it still fine to use one?
    - **A:** He thinks it is better to just start talking. He uses a motivation slide and large section cards instead. Some people find the structure helpful when they start working, and adding one and deleting it later is fine. *(01:05:33)*

## 13. Walking through the report template ([Report Template: NHANES Equity Summary](https://ehsanx.github.io/HDSx/weeks/week10-reporting-publishing/report-template.html))

*01:06:29–01:10:55*

- **Q:** How does the report differ from the individual code you wrote across your homework assignments?
    - **A:** In homework, your code and output were scattered across assignments. The report combines everything into fluid sentences and runs from top to bottom, with all your code and tables in one place. That makes it a good checkpoint assignment. *(01:07:17)*

- **Q:** Why does raw R output look fine to the person who wrote the code, and why is that a problem in a more formal presentation?
    - **A:** If you look at code all the time, raw output looks normal to you, and it is fine among teammates. Many non-technical people stop listening when something looks technical, because it seems too hard to understand. That is why `kable()`, which prints a prettier version of a data frame, goes a long way. *(01:08:43)*

- **Q:** Why must you avoid saying that one variable causes another in your report?
    - **A:** Nothing you are presenting is causal. You are only looking at relationships between variables, so how you state the information matters. Don't overclaim. *(01:09:54)*

- **Q:** Why is it risky to let an AI model word your findings, especially with a word like "significant"?
    - **A:** These models write for non-data readers, but some everyday words have technical meanings. "Significant" carries a big technical meaning. Grading checks whether anything you say could be misread as a technical claim, so this can get you into a lot of trouble. *(01:10:29)*

## 14. YAML metadata: format, subtitle, authors, date ([Report Template: NHANES Equity Summary](https://ehsanx.github.io/HDSx/weeks/week10-reporting-publishing/report-template.html))

*01:10:57–01:13:26*

- **Q:** How does the Reveal.js format differ from the HTML format your homework already produced?
    - **A:** Reveal.js output is still an HTML file. It shows everything as slides instead of as a document. *(01:11:59)*

- **Q:** How does metadata such as `subtitle` and `author` show up differently in a report and in a Reveal.js deck?
    - **A:** In the rendered report, it appears in the header at the very top. In the Reveal.js version, it fills in your first slide with the title, subtitle and authors. *(01:12:51)*

- **Q:** Why is setting `date` to `today` useful?
    - **A:** It stamps the date the report was rendered. That gives you a reproducible way to tag the date in your report. *(01:13:22)*

## 15. Bibliography and folder layout ([Citations and Grounding](https://ehsanx.github.io/HDSx/weeks/week10-reporting-publishing/report03-citations-and-grounding.html))

*01:13:26–01:15:00*

- **Q:** Why can the report's YAML say just `bibliography: references.bib`, with no other path?
    - **A:** The report, slides and `references.bib` are all in the same folder. The bib file is in the same location as the report, so you don't need to say where it is. *(01:13:57)*

- **Q:** The instructor said you don't need "the sequence of dots" when everything is in one folder. What does that imply if `references.bib` is somewhere else?
    - **A:** You would then have to tell Quarto where the file is relative to the report, which is what the dots in a path do. The Citations and Grounding page shows this with `bibliography: ../../references.bib`. Keeping everything in one folder avoids it. *(01:14:13)*

- **Q:** Why does a claim like "there is already a correlation between life expectancy and blood pressure" need its own reference?
    - **A:** That information does not come from your own analysis, so you have to show where you got it. You find a reference that makes the claim, and it ends up in your reference section. *(01:14:48)*

## 16. `execute: echo: true` and chunk options

*01:15:06–01:20:09*

- **Q:** Why should the report show every piece of code alongside its output?
    - **A:** The report is the proof document behind your presentation. Someone may ask where a number came from or who you filtered out. You want to point quickly to the code that did it and the result it produced. *(01:16:17)*

- **Q:** Explain what `echo: true` does and why it has that name.
    - **A:** "Echo" is the technical term for saying something back to you, like an echo in a room. `echo: true` tells Quarto to give back the code you typed. Each chunk's code then appears with its output in the rendered report. *(01:17:08)*

- **Q:** What is the difference between setting `echo: true` under `execute` at the top of the document and setting `echo` in one code chunk?
    - **A:** Under `execute` at the top, it is the default for every code block in the document. You can still turn it off for an individual chunk with `echo: false`. In this class there isn't really a reason to do that. *(01:17:32)*

- **Q:** How does showing the code answer a question like "what ages did your histogram cover?"
    - **A:** If the answer is not in the caption or your notes, the visible `filter()` line shows it directly. Here it keeps people between 20 and 80 inclusive. *(01:18:20)*

- **Q:** Why is showing code for the report but not for the presentation?
    - **A:** The presentation is for a non-technical audience. The report is for a technical audience, so it is the one where every code block is displayed. *(01:18:53)*

- **Q:** Why does the template's `library(tidyverse)` chunk set `message` and `warning` to false, and what caution did the instructor give?
    - **A:** Loading tidyverse dumps a lot of red text, made of messages and warnings rather than real output, so the template turns it off. He warned to use these settings sparingly, even though there are valid reasons for them. *(01:19:41)*

## 17. Citation keys, Google Scholar and reference managers ([Citations and Grounding](https://ehsanx.github.io/HDSx/weeks/week10-reporting-publishing/report03-citations-and-grounding.html))

*01:20:14–01:22:20*

- **Q:** Why could a citation key such as `cdc-nhanes` be called "pizza" instead?
    - **A:** The key is just the keyword you give an entry in the bib file, and you refer to the entry by that word. It can be whatever you name it. Usually it follows a pattern of the author plus a keyword about the work. *(01:20:54)*

- **Q:** How does Google Scholar help you add a reference to `references.bib`?
    - **A:** The cite option has an export to BibTeX button. It gives you the exact text to paste into the file. The entry may come with its own key, which you can rename. *(01:21:02)*

- **Q:** Compare how this class manages `references.bib` with what you would do in actual practice.
    - **A:** In this class you edit the file manually. In practice you would probably use a reference manager such as Zotero, which can export your references into a bib file. There are many ways to create the file. *(01:22:20)*

## 18. Copy-paste pitfalls, `[@key]` and the references section ([Citations and Grounding](https://ehsanx.github.io/HDSx/weeks/week10-reporting-publishing/report03-citations-and-grounding.html))

*01:28:38–01:32:28*

- **Q:** Why do you need to be careful when copying and pasting BibTeX entries into `references.bib`?
    - **A:** The curly braces ("squiggly lines") and commas in an entry are really important. Copy-pasting can break them. You can ask your coding agent to look at the file and fix syntax problems. *(01:28:56)*

- **Q:** When a coding agent fixes your file's syntax, why is that only half the job?
    - **A:** It is now pretty much given that things will work. Whether they are working the way you want is a totally separate problem, and that part is still yours to check. *(01:29:32)*

- **Q:** Why might you ask a coding agent to create reasonable citation keys for your references?
    - **A:** Keys from Google Scholar come in a format you may or may not like. An agent can make consistent names, similar to what a reference manager does automatically. The instructor's Zotero uses the first author's last name, the year, and a word for the project. *(01:30:39)*

- **Q:** How does a citation like `[@cdc-nhanes]` in the text link to the bibliography?
    - **A:** You use square brackets and the at sign, with a keyword that matches the entry in the bib file. The citation then links up to the reference. When the document renders, a reference section is created automatically. *(01:30:58)*

- **Q:** Why should you scroll to the end of both your report and your slide deck after rendering?
    - **A:** References are assumed to be the last thing in the document. They are sometimes added automatically, but not always with the right header. The HTML report got a horizontal line and a references heading automatically, but last week's slides needed a special references heading. Checking makes sure references don't run off a slide. *(01:31:41)*

## 19. Cross-referencing figures

*01:32:35–01:36:38*

- **Q:** How do the options at the top of a code chunk give a figure its label and caption?
    - **A:** A section at the top of the chunk provides the figure's label and its caption. When the figure is generated, the caption appears right below it. *(01:33:33)*

- **Q:** Why is it good practice to split a report into multiple code chunks instead of one giant chunk?
    - **A:** One giant chunk is hard to run in pieces. When you need to fix something, you want to look at an intermediate result. Smaller chunks, such as saving a plot to a variable and then printing it, also keep the figure, caption and label together. *(01:34:13)*

- **Q:** How do you refer to a figure in your text, and how does that compare with citing a reference?
    - **A:** You use the at symbol with the figure's label, the same way you cite a bibliography entry. Quarto then renders the figure number in that spot. *(01:34:49)*

- **Q:** Why is referring to figures by label better than numbering them by hand, as in Word or Google Docs?
    - **A:** The number is recalculated on the fly, in the order the figures appear. If you move figures around, nothing has to be renumbered manually. Because the tool is built for code and reporting together, you are not copying, pasting and numbering figures yourself. *(01:35:44)*

- **Q:** Why must every figure label in your document be unique?
    - **A:** Duplicate labels make rendering fail. The error says something like "multiple reference labels with the same name," so you can't do that. *(01:35:21)*

## 20. Documenting your AI use ([Reproducibility and AI Use](https://ehsanx.github.io/HDSx/weeks/week10-reporting-publishing/report02-report-structure.html#reproducibility-and-ai-use))

*01:36:58–01:41:18*

- **Q:** Why aren't you required to name the exact AI model you used?
    - **A:** Copilot's auto mode switches between models, such as Haiku or a GPT model. It may even switch as you type, so the model is hard to document. *(01:37:28)*

- **Q:** Why does the course ask for a note about AI use in almost every code chunk?
    - **A:** The course assumes none of the code is typed by hand, so it asks you to be explicit about how you used AI. A note should cover what you did with it and how you proved the result was working. It is also a check on yourself: do you understand what is happening in the code? *(01:40:10)*

- **Q:** Why does a reviewer need to see both the original AI-written code and how you modified it?
    - **A:** To figure out your code, the instructor needs the original and the changes you made to it. For example, the template's separate `library()` calls were cleaned up into tidyverse through an AI pass plus manual cleanup. *(01:39:20)*

- **Q:** How has the coding cycle changed now that AI generates code?
    - **A:** It used to be that you got the code working and a more senior person reviewed it. Code is now much easier to produce, which should free up your own mental bandwidth. You should use that bandwidth to confirm that the generated code is correct. *(01:41:18)*

---

- prompt: prompt-recall-2-understand.md @ a4a33f4
- prompt-hash: 11fa82d241b9
- model: claude-opus-5-5 (requested: opus)
- backend: claude
- inputs: transcript-plaud.md, materials.md
- notes-input: notes-class-main--claude-opus-5-5.md @ 198986c3a90a
- generated: 2026-12-02
