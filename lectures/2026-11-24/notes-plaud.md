[](plaud://image?type=summaryCard&id=c_01a210902812755ebbe2929bcb17e2fa)

[](plaud://highlight-card?title=Highlight%20Summary&detail=Detail)

Daniel Chen used the session to connect the course’s AI and prompting work to the final project. He explained why access to large models is costly, showed how iterative reasoning shaped a cherry-blossom analysis, and walked through the Quarto report requirements that will support each group’s final presentation. The central message was that **working code is no longer enough; students need to show their reasoning, validate outputs, state limitations, and document AI use.**

## AI compute — expensive, limited, and shared unevenly

Large models require expensive hardware. Daniel said Qwen is an open-weight model from China, which makes local deployment possible. However, some large Qwen models require five machines merely to hold the model. He put that cost at **$50,000 to fit one large model**, before any training occurs. The latest model he referenced requires at least three machines.

- **Local hardware costs**: Daniel bought a machine specifically for AI work. He said it consumed his entire summer paycheck. A machine capable of this work costs almost **$10,000 Canadian**.
- **Concurrent student use**: A department cannot plan for average use across a week. Students tend to work in the five hours before a deadline. If 200 students need AI access at once, the school needs close to 200 machines or equivalent capacity.
- **One GPU creates contention**: Daniel can run two models on his own machine, but both slow down because they share one GPU. Matching the original speed would require another machine.
- **Institutional burden**: Hardware requires staff to maintain it, power to run it, and replacement when it becomes obsolete. The demand extends beyond one classroom to cloud providers, data centers, and the infrastructure required to give many users the same fast experience.
- **UBC access**: Students should not expect UBC to provide free compute or tokens for large models. If UBC provides model access, Daniel expects it would likely come through a computer science cluster and use a smaller model than the one he runs.

The class is using CodeSpaces to provide access to frontier models. Daniel called this the first time the course has run that way. He was glad CodeSpaces had continued to work through the four-month course, but said Microsoft could stop providing the service if it became too expensive. The course currently depends on CodeSpaces supplying a model for students to use.

### Smaller models require stronger prompting

Daniel said smaller local models can still complete work, but they need more detailed direction. A frontier model may produce a reasonable exploratory data analysis after a broad request. A smaller model may need instructions that specify the plotting library, chart type, variables, and aesthetic mappings.

For example, instead of asking generally for an exploratory analysis, a student might need to request a `ggplot` scatter plot with `geom_point`, name the two variables, and specify what should control the color. **The weaker the model, the more the quality of prompting matters.**

He said this is why the class focuses less on hand-writing every line of code and more on telling a model what result is needed. Students must still understand the output and decide whether it meets the need.

## Prompting example — turning lecture transcripts into study questions

Daniel described his own workflow for recording lectures and processing the transcripts with language models. He provides the transcript to a model and asks it to create other materials. He has tested Qwen 3.6 and 3.8, among other models.

He prefers 3.6 for speed, although he said it is less capable and needs more detailed prompts. On his machine, **Qwen 3.6 runs four times faster than Qwen 3.8**. His goal has been to add enough scaffolding that the smaller model produces output closer to the stronger model’s output.

Instead of asking for a conventional lecture summary, he asks the model to turn a lecture into question-and-answer material for active study. The questions are organized at different levels. Higher-level prompts ask learners to differentiate concepts or use more complex thinking. Daniel tied this approach to Bloom’s taxonomy.

- **Prompt design**: His prompts specify the desired output, levels of questions, wording to use, formatting, and even indentation.
- **Iterative revision**: Claude wrote an early version, but Daniel repeatedly changed it after reviewing what the output failed to include.
- **Model comparison**: He treated OpenAI or Claude output as a high-quality reference point because those systems are larger and more expensive. He then examined what smaller models missed and added rules to the prompt.
- **Limits of improvement**: Daniel said he may be nearing the limit of what Qwen 3.6 can do. He was running out of ways to prompt it into better performance.
- **Acceptable trade-offs**: For a study guide, a smaller model missing a few questions may be acceptable if it still covers enough material to help a student learn.

The course version of this workflow may include transcripts, code output, links to course material, summaries, and question-and-answer study material. Daniel said he will post the material in the class repository. He had recently converted the lecture material into the Q&A format and had no special attachment to the generated text because he did not write it himself.

**The key skill is evaluating output against a desired result.** Daniel said students can open a separate chat and ask a model to analyze earlier output. A fresh chat can help prevent the model from relying too heavily on prior context. Students should also form their own expectation of what they want to see before relying on the model’s evaluation.

## Course direction — final submission, report, and presentation

The class is nearing its end. Daniel said there were likely only two more lectures: the current week and perhaps the following week. The remaining work is meant to prepare students for the final project submission.

Late individual or milestone work can still be addressed. Students should notify Daniel, and he will contact the TA so the work can be regraded.

The course has already covered the components needed for the presentation. The prior class covered Quarto Reveal JS slide decks. This session focused on the written report and on the separation between the two deliverables.

Daniel framed the deliverables as serving different audiences:

- **Presentation**: A short, high-level account for a general or nontechnical audience. It should communicate the main results within about five minutes.
- **Written report**: A technical proof document. It should show the code, output, data choices, exploratory work, tables, figures, and reasoning needed to support the claims made in the presentation.

Students should be ready to explain their project context quickly during the final-review meeting. Daniel said that explanation should orient him to the project before the group discusses its presentation, its technical issues, and the pieces still needed.

## Cherry-blossom analysis — a model for iterative reasoning

Daniel used a blog post about Vancouver cherry blossoms to demonstrate how a simple question can become a deeper analysis. The original question came from a practical need: his mother was visiting Vancouver during cherry-blossom season, and he wanted to know where to take her.

The City of Vancouver has an open-data portal with records for trees, species, and locations. Daniel began by filtering the dataset for what he believed were cherry-blossom species. He said this was not straightforward because the relevant trees use different names, including flowering cherries, Japanese cherries, and Japanese flowering cherries. He made his best estimate of ten cherry-blossom species and tried to exclude plum trees.

A basic answer could stop after plotting the tree locations. Daniel said many students could reasonably stop there if the question were simply where to find cherry blossoms. But the plot did not answer his actual question. He wanted a street lined with blossoms so he could take a particular kind of photograph.

### Density changes the question

The first map plotted individual trees. That showed locations, but not where someone would have the best walking or photography experience. Daniel shifted from asking where trees were located to asking where they were dense.

The City of Vancouver provides neighborhood polygons. Mapping tree density by neighborhood showed Mount Pleasant as a strong area for cherry blossoms. However, Daniel explained that the map represented density rather than total tree count.

David Lam Park, where the cherry blossom festival takes place, did not dominate the neighborhood-density map because the trees were concentrated in a small area within a much larger downtown neighborhood. Daniel said someone who wants one highly concentrated location could go to David Lam Park. Someone who wants to wander among blossoms would likely have a better experience in Mount Pleasant.

### Mapping trees to streets

Daniel then refined the question again. Rather than asking which neighborhood had the most trees, he asked which streets had the highest density of cherry blossoms.

He used street data from OpenStreetMap and point data for the trees. He connected each tree to its nearest street, then calculated tree density for each street segment. Streets were already broken at intersections, which allowed him to calculate trees per 100 meters and rank the results.

**The analysis identified the top 30 densest streets for cherry blossoms.** David Lam Park ranked first as a particular destination. Daniel also noted another high-ranking location in the West End. He selected 30 streets because it seemed like a useful citywide set.

The analysis could continue further. Daniel said the mapped points could support walking, running, or cycling routes. He showed a route of roughly 34 kilometers for someone who wanted to bike or run through the areas.

### Technical validation matters more than code generation

A tree is not plotted directly on a street line, so Daniel had to decide how to assign each tree to a street. He used geospatial functions such as “snap to nearest” or “nearest feature” to associate each tree point with the nearest street line.

He said that function was the central data-cleaning step. The important work was not writing the function from scratch. It was understanding the problem, finding the appropriate geospatial method, implementing it, and proving that it worked as intended.

Daniel asked Claude to create a small example with dotted lines that visually showed how points were snapping to street lines. The visual example helped him verify the operation and explain it to an audience.

**Students should not treat runnable code as proof that the analysis is correct.** They should test results in more than one way and build small examples where needed. The report should make it possible for a reader to understand how a transformation or analytic step works.

### Limitations must be stated plainly

The cherry-blossom analysis had a major limitation: different trees bloom at different times. Finding the 30 densest streets does not guarantee that those streets are blooming on the same day.

Daniel showed one location that matched what he wanted and another location in East Vancouver that did not. The trees were supposed to be cherry blossoms, but he thought they appeared dead on that day.

A better analysis would identify which trees are blooming at a particular time and then rank the 30 blooming streets rather than the 30 densest streets overall. Daniel did not continue that work because he had already spent about a week on the analysis.

He used this example to stress that **every analysis has a limitation and a possible next step.** Students do not need to solve every limitation. They need to report what they can support now and identify what they would improve later.

### Public presentation versus technical presentation

Daniel used the same cherry-blossom analysis in two formats:

- A public-facing version could use a few maps and images to tell a five- to ten-minute story about where to walk, run, or take photographs.
- A technical version ran to 99 slides and almost two hours. It showed the pipeline, code, data files, geospatial reasoning, and the methods used to produce the public-facing maps.

Both versions used the same Reveal JS tool students are using. The public audience needs the useful result, such as a walking map. A technical audience may need to know how a tree was mapped to a street or why a specific result can be trusted.

Daniel also cited a long-term burrito dataset as another example of iterative analysis. A person had documented burritos over five years, including tortilla type, ingredients, and size, then used complicated statistics to ask what made a good or cost-effective burrito. The dataset was unusual, but the analytical thought process was serious.

## Peer review replaced by a one-on-one project consultation

Daniel said the Canvas peer-review discussion was not set up in time. He had expected groups to review other groups, but there was no peer-review structure available in Canvas. He decided to replace it with a one-on-one consultation.

Students do not need to submit anything for the former peer-review assignment. Daniel said he would remove or change the assignment in the syllabus. It will become a default five points.

Daniel will give everyone the peer-review points. In exchange, each group must have at least one person schedule a 30-minute one-on-one meeting through the link in his announcement. He will send a Zoom link after an appointment appears on his calendar.

The meeting will serve as the peer review. Daniel said he will review the project with the group, help identify what is needed for the final report, discuss presentation choices, and address technical problems.

A full group meeting would be ideal, but it is not required. Daniel said at least one person should attend. He recommended two people when possible so one person can take notes for others. The goal is to ensure each group is on track before the final presentation and final submission.

There is no final exam. Daniel expects the course to end on the last day of classes. He and the TA will grade afterward.

## Presentation structure — concise story, visible artifacts

Students should already have a plot, a table, and written material from earlier homework. The presentation should foreground the key artifacts: figures, tables, and the main findings.

Captions on slides should be shorter than captions in the report. The audience should be able to look at the chart or table rather than read a block of text. Longer explanatory material can go in speaker notes.

Daniel reminded students that Reveal JS can include speaker notes through a `.notes` section. Notes can contain full captions or other supporting points. He advised against reading notes robotically, but said they can help during presentation.

The slide deck should use larger text and shorter sentences. It should not become a wall of text.

**The project should have at least six slides or six corresponding sections.** Daniel said the structure does not need to be rigid, but it should clearly communicate:

- The project question or motivation.
- The data source.
- The methods or analytical approach.
- The results.
- Descriptive statistics, where they fit into the story.
- The interpretation, limitations, or other needed conclusion.

A table-of-contents slide is optional. Daniel usually starts with a motivation or goal slide and moves directly into the story. Students may use a table of contents if it helps them build the deck, then remove it later.

## Written report — a reproducible technical record

The report template already contains much of the needed structure. The report should combine work previously scattered across individual homework assignments into a single document that runs from top to bottom.

The report should include the research question, intended audience, data source, code, output, tables, figures, and written explanation. Daniel called it a checkpoint assignment and a document that should support the presentation.

### Tables, figures, and claims

Students should use formatted tables rather than raw R output when presenting results. Daniel mentioned the `kable` function as one way to produce a cleaner table from an R data frame.

Raw output may be understandable to technical teammates, but it can alienate nontechnical audiences. Daniel said many people stop listening when material looks too technical. A formatted table can make results easier to understand.

Students should be careful about how they describe relationships in data:

- **Do not claim causation** from the analyses in this course.
- Describe relationships between variables rather than saying one variable causes another.
- Avoid words with technical meanings that could make a claim stronger than the analysis supports.
- Daniel singled out “significant” as a term that can have a specific technical meaning in data analysis.

Students may ask a language model to help structure a sentence. They must still make sure the wording does not overstate the evidence.

### Metadata, formats, and project files

Quarto metadata can control the report’s title, subtitle, authors, date, and output format. The authors can include all group members. In a Reveal JS presentation, that metadata can populate the title slide.

The date can use a value such as “today,” which will render the date when the document is rendered. Daniel described this as part of a reproducible workflow.

For this course, keeping the report, slide deck, and bibliography file in the same folder is acceptable. In that setup, the report can refer directly to `references.bib` without a more complex relative path.

Students can render Quarto documents in HTML or PDF. Reveal JS produces an HTML presentation rather than a conventional report.

### Show code with output

The report should generally display the code that produced each displayed output. Daniel described the report as the proof document behind the presentation.

Students can set Quarto metadata under `execute` with `echo: true`. That makes code visible by default when the report renders. Individual code blocks can override this setting with `echo: false`.

**Every displayed output should have its code immediately before it in the report.** This allows readers to answer detailed questions, such as which ages were included in a histogram. Daniel’s example filtered people between ages 20 and 80 inclusive.

The presentation does not need to show every code block because it targets a nontechnical audience. The report does.

Warnings and messages can be suppressed where appropriate. Daniel used loading `tidyverse` as an example because it can print a large amount of red warning or message text that does not contribute to the report. He advised students to use suppression sparingly and only when it has a valid purpose.

### References and citations

The report will include a references section. Students should cite data sources and outside claims. For example, if a report says an established relationship exists between life expectancy and blood pressure, the claim needs a supporting reference.

A BibTeX file can hold the citations. The citation key can use a recognizable pattern, such as an author name plus a subject word, although Daniel said it can technically be any label.

Google Scholar can export BibTeX entries that students can paste into the bibliography file. Students may rename citation keys if needed. In this course, Daniel expects students to edit the bibliography file manually.

In professional research, a reference manager such as Zotero can organize citations and export a BibTeX file. Daniel showed Zotero as an example from his dissertation work.

For Quarto citations, students should use the relevant citation syntax with the citation key. Quarto can then generate the reference section automatically. Students should check the bottom of both the report and slide deck to ensure the references appear in the right place and do not run awkwardly across slides.

## Cross-references — labels prevent manual renumbering

Daniel showed how Quarto cross-references can label figures and tables. A code chunk that produces a plot can include a figure label and caption. The resulting figure can then be referenced in the text.

Students may use multiple code chunks. They do not need to place all of their code in one giant block. A separate chunk for a table and its output is valid. Saving a plot to a variable and printing it later is also valid if the figure, caption, and label remain clear.

Once a figure has a unique label, Quarto can render the correct figure number automatically. If figures move, the numbering updates. Duplicate labels will cause a rendering error.

Daniel said this is one of the advantages of a tool that combines code and reporting. Students do not need to copy, paste, and manually renumber figures as they would in a word-processing document. HTML output can also provide hover behavior for figure and citation references.

## AI use — disclose it and verify its output

Daniel said the class assumes students are using GitHub Copilot and an AI model. Copilot may automatically switch models, making it difficult to document the exact model used. Students are not required to identify the exact model when the system chooses it automatically.

They are required to describe how they used AI. Documentation can appear in the final report, commit messages, or code comments.

Students should make clear:

- What tool they used, such as GitHub Copilot in Ask mode or its default mode.
- What the original code or approach was.
- How AI changed or generated the code.
- What manual cleanup or modification the student made.
- How the student checked that the output was correct.

Daniel said students do not need to write an AI-use explanation for every line of code. Still, a useful rule of thumb is to be able to explain, for each code chunk, what AI did and how the result was validated.

He showed an example in which multiple library calls were consolidated into `tidyverse` after an AI pass and manual cleanup. The point was not that machine-written code is inherently bad. The point was that the code must remain clean, readable, logically sound, and understood by the student.

**Students should treat AI-generated code as something to inspect and verify, not something to trust automatically.** Daniel said code is easier to produce now, which should free students to spend more mental effort confirming that the analysis is correct.

## Movement break

Sahi introduced herself as a new member of the movement-break team and led a short optional activity. Participants could stand or use seated variations. The exercises included upper-back movement, side stretches, triceps stretches, arm swings, forearm stretches, and wrist movement. Sahi noted that a QR code would be available for feedback, with each completed feedback form providing another entry toward a chance to win.

## Action Items

**@team**

- [ ] Have at least one group member schedule a 30-minute one-on-one Zoom consultation with Daniel Chen for final project review. Two attendees are recommended when schedules allow. [](plaud://source?type=summary&fileId=f_01a210526fb9782892140a2e98a307ae&start_time=2799200&end_time=2821490&displayLabel=1&transcriptType=polish)
- [ ] Replace the former peer-review submission with the one-on-one project consultation; no separate peer-review submission is required. [](plaud://source?type=summary&fileId=f_01a210526fb9782892140a2e98a307ae&start_time=3104850&end_time=3133870&displayLabel=2&transcriptType=polish)
- [ ] Build the final project presentation around at least six sections covering the question, data source, methods, results, descriptive statistics as appropriate, and the rest of the project story.
- [ ] Complete the Quarto report so it runs from top to bottom and combines the project’s code, output, tables, figures, citations, and written explanation.
- [ ] Document how AI was used and how AI-generated code or output was checked for correctness in the report, commit messages, or code comments.
