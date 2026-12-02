# Quarto Reveal.js slides for communicating a health data finding: review questions, tier 1 — Remember

Date: 2026-11-17

Instructor: Daniel Chen

*Tier 1 of 5: Remember. Answer each question before you read its answer; tiers 2 to 5 build on these.*

## 1. Why the course uses Codespaces and Copilot

*00:00:32–00:04:47*

- **Q:** What form does the course's final project take, according to the instructor?
    - **A:** Recording yourself giving a presentation. This week's slide work feeds into it. *(00:00:36)*

- **Q:** What reason did the instructor give for running the course in GitHub Codespaces with Copilot?
    - **A:** It is really the only way the class can get free credits to use the actual frontier models, such as Claude or GPT/ChatGPT, without everyone paying for a subscription. *(00:01:39)*

- **Q:** How much did the instructor say a coding-assistant subscription costs per month?
    - **A:** About twenty US dollars plus tax, which is close to thirty Canadian dollars a month. *(00:02:13)*

- **Q:** What did the instructor say he would not be surprised to see happen by this time next year?
    - **A:** He would not be surprised if CodeSpaces shut down. *(00:02:01)*

- **Q:** What can an agentic coding harness do beyond telling you what code to write?
    - **A:** It can modify your work directly, and you can ask follow-up questions while you code that already have the context of the code you are working with. *(00:03:10)*

- **Q:** What warning did the instructor give about working with a coding agent in your workspace?
    - **A:** Be careful about the code you have and what the agent could potentially read. *(00:03:50)*

- **Q:** What did the instructor say a demo of a "local-ish" model would show?
    - **A:** How really bad models perform. He added that running a model locally depends heavily on your computer, and that some students come to campus with only an iPad. *(00:04:16)*

## 2. Quarto as a scientific and technical publishing system

*00:04:47–00:09:51*

- **Q:** How did the instructor define Quarto?
    - **A:** As a scientific and technical publishing system. *(00:05:07)*

- **Q:** What tool is the course textbook, *Health Data Science: AI and Knowledge Translation*, written in?
    - **A:** Quarto, which creates the website that is the textbook. *(00:05:18)*

- **Q:** What three kinds of content can a Quarto document hold together?
    - **A:** Regular prose text, actual R code, and the actual R output. *(00:06:03)*

- **Q:** What type of file are the homework assignments written in?
    - **A:** A QMD document (`.qmd`). *(00:06:03)*

- **Q:** Which two document formats has the class rendered its homework to so far?
    - **A:** HTML and PDF. *(00:07:55)*

- **Q:** Besides HTML and PDF, what other document format can Quarto export, and why might you need it?
    - **A:** Microsoft Word. Some publishers only accept Word documents. *(00:08:10)*

- **Q:** What can template files do for a Quarto Word document?
    - **A:** They can enforce requirements such as a certain font and a certain colour for headers. *(00:08:20)*

- **Q:** What does a formal Quarto dashboard add to the "fake dashboard" the class built earlier?
    - **A:** Actual buttons and widgets. *(00:08:47)*

- **Q:** Which Quarto output format was this session's topic?
    - **A:** Presentations. *(00:09:13)*

- **Q:** What did the instructor say not to expect if you make a PowerPoint file with Quarto?
    - **A:** All of the fun, crazy animations. *(00:09:25)*

## 3. Portfolios and why presentations should live online

*00:09:51–00:13:51*

- **Q:** Which Quarto pieces did the instructor list as building blocks for a personal portfolio?
    - **A:** Websites, presentations, and documents. *(00:10:07)*

- **Q:** What non-data-science example did the instructor give of something you could build from these pieces?
    - **A:** A cooking blog. *(00:10:07)*

- **Q:** Where did much of the styling on the instructor's personal website, such as its little animation, come from?
    - **A:** He asked an AI to make the site look a little less boring. *(00:11:16)*

- **Q:** Which two sections of his website did the instructor point out?
    - **A:** A projects section showing his main projects, and a section of other resources such as talks. *(00:11:36)*

- **Q:** What infrastructure did the instructor say serves his online talks, so that anyone can open them from a link?
    - **A:** GitHub. You can send the link to someone, who can view it on a phone. *(00:12:21)*

- **Q:** What was the name of the example talk the instructor showed that had R code and R output on its slides?
    - **A:** His "cherry blossom" talk. *(00:12:46)*

- **Q:** What did the instructor say goes wrong if you build a code-heavy talk in PowerPoint?
    - **A:** Every update requires so much copying and pasting that it is not a feasible way to work. *(00:13:17)*

## 4. Know the right words: giving AI the documentation

*00:13:51–00:19:49*

- **Q:** What did the instructor suggest telling an AI assistant about the slides the class is making?
    - **A:** "I am making a Quarto Reveal JS presentation", together with the link to the documentation. *(00:14:24)*

- **Q:** When students ask the instructor to teach more about coding with agents, what did he say the question usually comes down to?
    - **A:** "Do you know the right words to type in?" *(00:14:50)*

- **Q:** What did the instructor say you are still responsible for when you use AI?
    - **A:** The work that you are presenting. The AI layer does not change that, so knowing the jargon and where the documentation is matters. *(00:15:21)*

- **Q:** What fix did a student need to make slide text a little smaller?
    - **A:** Adding a dot smaller tag (`.smaller`) to the slide title, which is less than ten characters. *(00:16:24)*

- **Q:** What did the AI do instead, because the student didn't know about the `.smaller` tag?
    - **A:** It wrote a whole rework of how Quarto exports and builds a slide deck. *(00:16:32)*

- **Q:** What is the first way the instructor said to combat AI producing over-complicated solutions?
    - **A:** Know where the documentation for your tool is, and give the AI that URL when you ask your question. *(00:17:05)*

- **Q:** If a tool's documentation website is blocked, what can you point the AI to instead?
    - **A:** The tool's GitHub repository of code. *(00:17:23)*

- **Q:** What is Reveal.js?
    - **A:** A JavaScript library for slide presentations. It is not a Quarto thing; Quarto builds on top of it. *(00:17:57)*

- **Q:** How big a change did the instructor say turns a Quarto document into a slide deck?
    - **A:** About a two-word change. *(00:18:37)*

- **Q:** Which course event this week did the instructor give as a reason to set up the slide format in class?
    - **A:** There is a peer review happening this week. *(00:18:50)*

## 5. One audience, one question: captions and alt text ([The Week 9 Task](https://ehsanx.github.io/HDSx/weeks/week09-science-communication/comm01-overview-and-goals.html#the-week-9-task))

*00:19:49–00:24:02*

- **Q:** What is the whole premise of a dashboard, as restated in this session?
    - **A:** To make it useful for one person to answer one really specific question. *(00:19:49)*

- **Q:** Quote the question the instructor asked about work that isn't useful to you.
    - **A:** "If it's not useful to anything you care about, why would it be useful to anyone else?" *(00:20:08)*

- **Q:** Which kinds of visual component can this week's task use to answer its one question?
    - **A:** A table, a figure, or a dashboard output. *(00:20:40)*

- **Q:** What must a caption for a table or figure say?
    - **A:** What is happening in the table or figure, pointing out anything interesting. *(00:20:59)*

- **Q:** What is alt text (alternative text)?
    - **A:** The text that gets read aloud when a screen reader is navigating a website. It describes the figure in detail for someone who can't see it. *(00:21:49)*

- **Q:** In the instructor's blog post defining vibecoding, what did he ask Claude to do with the screenshot?
    - **A:** Take the text from the image and turn it into alt text, so a screen reader could read it. *(00:23:25)*

## 6. Limitations, source notes, and self-contained figures ([Claim, Evidence, Limitation](https://ehsanx.github.io/HDSx/weeks/week09-science-communication/comm02-claim-evidence-limitation.html))

*00:24:02–00:28:51*

- **Q:** What did the instructor warn against when you present a result that has a caveat?
    - **A:** Don't hide it behind fancy wording, saying something true while leaving out a giant caveat. Be really upfront about caveats. *(00:24:14)*

- **Q:** Which dataset and which variable did the instructor name as the class's main examples?
    - **A:** The NHANES dataset and BMI. *(00:24:34)*

- **Q:** What limitation of BMI did the instructor give?
    - **A:** It doesn't work for all bodies. Athletic people weigh more, so their BMI says little about their actual fitness. *(00:24:46)*

- **Q:** What does a limitation affect when you present findings to a larger population?
    - **A:** How much you can actually generalize your findings. *(00:25:13)*

- **Q:** What source note did the instructor give for the screenshot in his vibecoding blog post?
    - **A:** That it came from Karpathy's X post. *(00:25:57)*

- **Q:** If someone screenshots your figure and shares it on social media, what context should the image still carry?
    - **A:** What is happening, any limitation, and where the data came from. *(00:26:31)*

- **Q:** In journal clubs, which parts of a paper did the instructor say people go straight to?
    - **A:** The figures and tables and their captions, often skipping the prose. *(00:27:45)*

## 7. Writing for the general public: most important finding first ([Match the Message to the Audience](https://ehsanx.github.io/HDSx/weeks/week09-science-communication/comm01-overview-and-goals.html#match-the-message-to-the-audience))

*00:28:51–00:31:49*

- **Q:** What audience is the class writing for?
    - **A:** For the most part, the general public. *(00:28:51)*

- **Q:** What first reason did the instructor give for writing for the general public?
    - **A:** Not everyone has worked with NHANES or with the dataset in their group project, so you are essentially the general public for your own project. *(00:29:15)*

- **Q:** What second reason did the instructor give for writing for the general public?
    - **A:** It forces you to simplify so you can describe the work to other people, which shows your understanding. *(00:29:15)*

- **Q:** According to the instructor, what reveals that a newcomer probably doesn't understand the jargon they are using?
    - **A:** Using a word incorrectly. *(00:29:51)*

- **Q:** Who does the instructor write for, even in blog posts for the general public?
    - **A:** As if everyone is a policymaker or high-level executive, so the most important findings come first. *(00:30:09)*

- **Q:** What reason did the instructor give for recipe websites burying the recipe under text?
    - **A:** Copyright. They need enough text to claim copyright. *(00:30:44)*

- **Q:** Besides the most important findings, what else did the instructor say to put at the top?
    - **A:** Potential limitations. The details come afterwards. *(00:31:28)*

## 8. The starter slides and the YAML header ([Copy the Starter into Your A8 Folder](https://ehsanx.github.io/HDSx/weeks/week09-science-communication/comm03-revealjs-starter.html#copy-the-starter-into-your-a8-folder))

*00:31:49–00:40:09*

- **Q:** Which assignment is the class on this week?
    - **A:** Assignment eight. *(00:32:16)*

- **Q:** Which example file did students copy, and where did they copy it to?
    - **A:** The starter slides file, copied into their submission folder. *(00:32:26)*

- **Q:** Which fields in the YAML header did the instructor say the class has mostly used so far?
    - **A:** A title and maybe an author. *(00:32:58)*

- **Q:** Which formats has the `format` line in the homework YAML headers usually been set to?
    - **A:** HTML, typst, or PDF. *(00:32:58)*

- **Q:** What is the one change that turns a Quarto document into a Reveal.js slide deck?
    - **A:** Change the `format` line in the YAML header to Reveal.js (`revealjs`). *(00:33:29)*

- **Q:** Which setting in the starter puts a number on every slide, and what is it set to?
    - **A:** The slide number setting, set to true. The instructor said to always put slide numbers in your decks. *(00:34:07)*

- **Q:** In a full-screen slide deck, how do you jump straight to slide 43?
    - **A:** Type 43 and press Enter. *(00:35:37)*

- **Q:** What does the instructor print before a very important talk?
    - **A:** Small thumbnails of all his slides, with the slide numbers listed on them. *(00:36:34)*

- **Q:** Which setting in the starter stores the deck's resources in the output file?
    - **A:** Embed resources set to true. *(00:36:34)*

- **Q:** Which resources does embedding store in the single output file?
    - **A:** Things like the font and colour palette, the code that makes the slide view work, and any images your code generates. *(00:37:57)*

- **Q:** What is the main benefit of rendering with embed resources set to true?
    - **A:** You get one file back, a single HTML file that you can email and that opens complete in a browser. *(00:38:18)*

- **Q:** What comparison did the instructor make for a deck without embedded resources?
    - **A:** A PowerPoint that is really a zip file you have to unzip, because its images sit in a separate folder. *(00:38:33)*

## 9. Bibliographies and citation formats ([Add a Source Note](https://ehsanx.github.io/HDSx/weeks/week09-science-communication/comm03-revealjs-starter.html#add-a-source-note))

*00:40:09–00:44:22*

- **Q:** Because Quarto is a scientific publishing system, what kind of file can it also support?
    - **A:** Bibliographies, also called reference files. *(00:40:23)*

- **Q:** Which citation manager does the instructor use, and which other format did he mention?
    - **A:** He uses Zotero; he also mentioned BibLaTeX. *(00:40:38)*

- **Q:** Which citation formats did the instructor name as ones a publisher might require?
    - **A:** APA, Chicago, and MLA. *(00:41:11)*

- **Q:** In the instructor's experience with thesis reviewers, which format invited nitpicking of citations?
    - **A:** A Word document, because reviewers assume the citations were typed by hand. *(00:42:04)*

- **Q:** In the instructor's experience, which thesis format made reviewers stop worrying about citations?
    - **A:** The LaTeX PDF version, because the citation format is clearly handled for you. *(00:42:38)*

- **Q:** What problem with references does the citation system not fix for you?
    - **A:** A missing value, such as a year that was never entered. You have to go fix the entry. *(00:42:54)*

- **Q:** What two forms of in-text citation did the instructor mention?
    - **A:** Sometimes a short code, sometimes the author's last name. *(00:43:52)*

- **Q:** Where in the Quarto file is the bibliography set up?
    - **A:** In the YAML header at the very top. *(00:43:52)*

## 10. Relative paths and the bibliography file

*00:50:33–00:53:18*

- **Q:** Which folder was the starter slides `.qmd` copied from, and into which folder?
    - **A:** From the assignment eight communications folder into the submissions folder. *(00:50:37)*

- **Q:** What did the instructor call the most important line in the starter's YAML header?
    - **A:** The format, which says Reveal Js. *(00:50:52)*

- **Q:** In the starter's bibliography path, what does each set of dots mean?
    - **A:** One folder up. *(00:51:15)*

- **Q:** Starting from the submissions folder, list the folders you pass through to reach the bibliography file.
    - **A:** Up to the assignment eight communications folder, up to the assignments folder, and up to the main project folder, where the bibliography file is. *(00:51:48)*

- **Q:** What error message usually means the combination of dots in the bibliography path is wrong?
    - **A:** "Bibliography file not found". *(00:51:48)*

- **Q:** What warning did the instructor give about accepting a fix that Copilot proposes for a path error?
    - **A:** Even if it works, treat it as a learning opportunity. You still have to know enough about what's happening to navigate your way out when things go wrong. *(00:53:03)*

- **Q:** What did the instructor say an error message often contains?
    - **A:** A lot of context about how to fix the problem. *(00:53:08)*

## 11. Rendering a Reveal.js deck ([Copy the Starter into Your A8 Folder](https://ehsanx.github.io/HDSx/weeks/week09-science-communication/comm03-revealjs-starter.html#copy-the-starter-into-your-a8-folder))

*00:53:18–00:57:37*

- **Q:** Which keyboard shortcut opens the command palette, and which command renders the deck?
    - **A:** Command+Shift+P, then the command **Quarto: Render Document**. *(00:53:49)*

- **Q:** Which render options did the homework assignments usually offer?
    - **A:** Render to HTML, render to Typst for PDF, and a button that said "render all". *(00:54:02)*

- **Q:** What does the render option say once the format is Reveal.js?
    - **A:** "Render to Reveal.js". *(00:54:20)*

- **Q:** What terminal command does VS Code type for you when it renders?
    - **A:** `quarto render`, followed by the full path to the starter slides `.qmd`. *(00:55:00)*

- **Q:** Which option at the end of the render command forces the slide deck format?
    - **A:** `--to revealjs`, compared with `--to pdf`, `--to typst` or `--to html`. *(00:55:33)*

- **Q:** What kind of file is the Reveal.js output?
    - **A:** Still an HTML file, though very different from the ordinary HTML report output. *(00:56:05)*

- **Q:** Where do the slide numbers appear on the rendered deck?
    - **A:** In the bottom right. *(00:56:57)*

- **Q:** Which Reveal.js features are in the rendered deck's options menu?
    - **A:** A list of all your slides, tools, a speaker view, and a slide overview mode. *(00:57:11)*

## 12. In-class task: fill in the starter deck ([The Three-Slide Story](https://ehsanx.github.io/HDSx/weeks/week09-science-communication/comm03-revealjs-starter.html#the-three-slide-story))

*00:57:37–01:01:01*

- **Q:** Where were students told to get the image for their starter deck?
    - **A:** From one of their previous homework assignments. *(00:58:07)*

- **Q:** Which questions does the starter deck ask you to work through?
    - **A:** What is the audience? What is the question? Why does it matter? Here is the evidence. *(00:58:15)*

- **Q:** How does the bibliography citation appear on the rendered slide?
    - **A:** As a small link showing the author and year; hovering over it shows the full citation. *(00:58:29)*

- **Q:** Did the instructor type the full citation into the starter's raw code?
    - **A:** No. It references the bibliography file, and that is how Quarto inserts the citation. *(00:59:04)*

- **Q:** What is the last thing to write about the image in the starter deck?
    - **A:** Its actual limitation. *(00:59:22)*

- **Q:** How long did the instructor give the class to fill in and render the deck?
    - **A:** Five to ten minutes. *(00:59:29)*

## 13. Work time: group submissions and AI-use disclosure

*01:01:01–01:09:49*

- **Q:** After a group submits its work, how should it tell the teaching team?
    - **A:** Message the TA through Canvas, so they know to go back and look. *(01:03:47)*

- **Q:** For a group whose membership shifted, which work did the instructor say would count?
    - **A:** Whatever the group submits is treated as its final product. *(01:05:03)*

- **Q:** What should you do about problems VS Code reports from the generated output file?
    - **A:** Just ignore them. There is almost nothing you can fix there, because everything comes from your source file. *(01:05:53)*

- **Q:** What examples of AI use did the instructor give as things to disclose?
    - **A:** Help with the code, while your own brain works out the variables, and using AI to copy-edit and fix typos. *(01:08:38)*

- **Q:** What did the instructor say people assume if you leave out an AI-use statement?
    - **A:** That you clearly used AI anyway; "I don't believe you." *(01:08:38)*

- **Q:** Which public health practice did the instructor compare the AI-use statement to?
    - **A:** The conflict-of-interest disclosure that presenters give even when the answer is no. *(01:09:20)*

## 14. Inserting an image: paths and URLs ([Add Evidence](https://ehsanx.github.io/HDSx/weeks/week09-science-communication/comm03-revealjs-starter.html#add-evidence))

*01:10:43–01:21:01*

- **Q:** Which website did the instructor use to get a placeholder image of chosen dimensions?
    - **A:** placekitten.com. *(01:11:49)*

- **Q:** Which placeholder dimensions did the instructor pick to match the shape of a slide?
    - **A:** 300 by 200. *(01:12:19)*

- **Q:** Which two options appear when you right-click a file in the VS Code sidebar?
    - **A:** **Copy Path** and **Copy Relative Path**. *(01:12:37)*

- **Q:** What is **Copy Relative Path** relative to?
    - **A:** The project folder, not the folder where the slide deck is. *(01:14:12)*

- **Q:** Starting from the submissions folder, which route did the instructor describe to reach an Assignment 6 image?
    - **A:** Up to the assignment eight coms folder, up to the assignments folder, then down into the assignment six folder and to the file. *(01:13:47)*

- **Q:** On GitHub, how do you get the URL of an image in your repository?
    - **A:** Right-click the image and choose **Copy image address**. *(01:16:12)*

- **Q:** What should the end of a copied image URL look like?
    - **A:** It should end in the image extension, such as `.png`. *(01:20:21)*

- **Q:** Reproduce the Markdown syntax for inserting an image.
    - **A:** An exclamation mark, empty square brackets, then the link in round parentheses: `![](<link>)`. *(01:17:04)*

- **Q:** What does the leading exclamation mark in Markdown image syntax mean?
    - **A:** It is not just a link; it is an image to display. *(01:17:07)*

- **Q:** How can you put a table into a slide using the same image syntax?
    - **A:** Save the table out as an image. *(01:16:34)*

## 15. Troubleshooting a broken image (and a movement break)

*01:21:01–01:29:46*

- **Q:** Why did the instructor say the first image address he tried did not work?
    - **A:** It was a bad example, because it was trying to put a PNG at the end. *(01:18:54)*

- **Q:** What did the instructor ask Copilot when the image was broken?
    - **A:** "Can you fix my image to show up when we're rendering?" *(01:21:19)*

- **Q:** What did the instructor think Copilot's reply about the broken image was saying?
    - **A:** That Copilot might not have access to the internet. *(01:24:16)*

- **Q:** How did the instructor say to treat the broken-image problem?
    - **A:** As a teaching-learning moment. *(01:24:37)*

## 16. The fix, local images, and figure captions ([Add Evidence](https://ehsanx.github.io/HDSx/weeks/week09-science-communication/comm03-revealjs-starter.html#add-evidence))

*01:29:46–01:33:42*

- **Q:** What was the instructor's guess for why the image wasn't showing?
    - **A:** He forgot to close the rendered document before reopening it, so he wasn't seeing a new copy. *(01:29:58)*

- **Q:** What was the name of the local image file the instructor put in the main project folder?
    - **A:** `nhis1.png`. *(01:31:20)*

- **Q:** When Quarto renders a single file, where does it start looking for other files?
    - **A:** In the folder where that file actually is. *(01:31:20)*

- **Q:** Starting from the submissions folder, list the folders the path to `nhis1.png` goes up through.
    - **A:** Up into the coms folder, up into assignments, and up into the main project, where `nhis1.png` is. *(01:31:20)*

- **Q:** Where in the Markdown image syntax do you write a simple figure caption?
    - **A:** Inside the square brackets. *(01:32:08)*

- **Q:** After adding a caption, which steps did the instructor follow to see it?
    - **A:** Close the existing file, re-render, then reopen the slide deck. *(01:32:35)*

- **Q:** When you ask an AI to insert an image from outside the current folder, what might you need to tell it?
    - **A:** To use the starter slides QMD as the working directory, or starting point. *(01:33:26)*

## 17. Shrinking slide text with `.smaller` ([Accessibility Check](https://ehsanx.github.io/HDSx/weeks/week09-science-communication/comm05-assignment-a8-and-reference.html#accessibility-check))

*01:33:42–01:37:02*

- **Q:** Where do you add `{.smaller}` to shrink the text on one slide?
    - **A:** On the slide's main header: curly brace, dot smaller. *(01:34:22)*

- **Q:** Roughly how much does `.smaller` shrink the text, by the instructor's estimate?
    - **A:** He thought it takes the text to about eighty percent. *(01:34:47)*

- **Q:** When does the instructor make all of a deck's text smaller?
    - **A:** When presenting code-heavy material, because code takes up a lot of space. *(01:34:47)*

- **Q:** What warning did the instructor give about using `.smaller`?
    - **A:** Try not to use it if you can help it. From the back of a larger room it looks smaller and is harder to read. *(01:35:19)*

- **Q:** How did the instructor describe the size of `.smaller` text?
    - **A:** As really the smallest limit you should think about presenting. *(01:36:50)*

- **Q:** If you need text smaller than `.smaller`, what would you have to write?
    - **A:** Custom CSS or HTML code, perhaps with Copilot's help. The instructor rarely does this. *(01:35:38)*

## 18. Making new slides and rendering one file to several formats

*01:37:02–01:41:16*

- **Q:** How do you create a new slide in a Quarto Reveal.js deck?
    - **A:** Write two hashes (`##`) and a heading. *(01:37:02)*

- **Q:** What does Markdown call the two-hash header, and what is the one-hash header?
    - **A:** The two-hash header is an H2 header. The H1 header is the big one, the title. *(01:37:18)*

- **Q:** Which slide did the instructor create with a new `##` heading?
    - **A:** A slide for AI usage. *(01:37:58)*

- **Q:** When the instructor rendered the same file to regular HTML, what did he get?
    - **A:** The normal report you've been submitting homework in, with each H2 header as a section heading. *(01:38:36)*

- **Q:** What did the instructor say about whether one source works as both a document and a slide deck?
    - **A:** You can do it, but your mileage will vary, because slide decks and documents present to different audiences. *(01:39:07)*

- **Q:** Which note-taking app did the instructor mention for students who want one linear version of a deck?
    - **A:** OneNote. *(01:40:02)*

- **Q:** What did rendering the same file to Typst produce?
    - **A:** A PDF of the normal document, not the slide deck view. *(01:40:35)*

## 19. Markdown extras and the references slide

*01:41:16–01:44:24*

- **Q:** Which characters can start a bullet in Markdown, and which does the instructor use?
    - **A:** Dashes or stars. The instructor uses a dash. *(01:41:29)*

- **Q:** How do you make a nested bullet?
    - **A:** Indent it. *(01:41:37)*

- **Q:** What did the rendered list show for an item numbered 5 in the source?
    - **A:** It was renumbered: the list rendered as one, two, three. *(01:43:06)*

- **Q:** By default, which references does Quarto list in the bibliography?
    - **A:** Only the citations you actually used. Another option forces all of them in. *(01:43:16)*

- **Q:** Why did the instructor add a nearly empty slide at the very end?
    - **A:** So the reference list, which Quarto adds at the end, gets its own dedicated slide. *(01:43:48)*

## 20. Navigating the deck and PDF export

*01:44:24–01:47:05*

- **Q:** Where is the menu that gives a quick overview of all your slides?
    - **A:** The little hamburger menu in the bottom left-hand corner. *(01:44:24)*

- **Q:** Did PDF export mode work inside Codespaces, and what did the instructor do instead?
    - **A:** No. He downloaded the file and opened it locally. *(01:45:08)*

- **Q:** What does PDF export mode produce when you print to PDF?
    - **A:** A PDF that goes slide by slide. *(01:45:24)*

- **Q:** Who did the instructor mention giving students PDFs of Quarto slides this way?
    - **A:** One of the stats instructors. *(01:45:41)*

- **Q:** Which interactive elements did the instructor say only work in HTML mode, not in a PDF?
    - **A:** Things like drop boxes or a scrollable map. A PDF is static. *(01:46:10)*

- **Q:** Why do many data science talks use HTML slides such as Reveal.js?
    - **A:** It's essentially a browser, so it can run interactive visualizations. *(01:46:51)*

## 21. Speaker notes and speaker view ([Speaker Notes](https://ehsanx.github.io/HDSx/weeks/week09-science-communication/comm03-revealjs-starter.html#speaker-notes))

*01:47:05–01:53:47*

- **Q:** How does the instructor use his own slides as cues while presenting?
    - **A:** He keeps a minimum of text and sometimes bolds the word he needs to say to tie to the next topic. *(01:47:19)*

- **Q:** How do you write speaker notes inside a slide?
    - **A:** Open a section with three colons and a curly brace naming the special section `notes`, write the notes, and close it with three colons. *(01:48:57)*

- **Q:** What is a three-colon `notes` block, in HTML terms?
    - **A:** A div with the class `notes`. *(01:48:57)*

- **Q:** Quote what the instructor said about Copilot while he typed the notes block.
    - **A:** "This is why I don't like copilot. It's like the worst for teaching because it just does it for you." *(01:48:34)*

- **Q:** Do speaker notes appear on the rendered slide?
    - **A:** No. That is the intended behaviour, so the audience doesn't see your notes. *(01:49:58)*

- **Q:** How do you open speaker view?
    - **A:** Click the hamburger menu and choose speaker view, or press the letter S. *(01:51:46)*

- **Q:** What does speaker view show you?
    - **A:** A clock, the current slide, a section for your notes, and, in the instructor's chosen layout, the slide coming next. *(01:52:36)*

- **Q:** What happens if you delete the embed resources line and then download only the HTML file?
    - **A:** You get a separate folder of images and other pieces. The HTML alone shows a very basic webpage with no styling. *(01:51:06)*

- **Q:** Where did the instructor suggest recording your final presentation so you can use speaker view?
    - **A:** In a room you can book, plugging in your laptop. *(01:52:55)*

## 22. Publishing a deck with GitHub Pages

*01:53:47–02:04:16*

- **Q:** How long did the instructor say it would take to teach all the components of making a website?
    - **A:** A full hour-and-a-half class. *(01:54:09)*

- **Q:** Which URL opens GitHub's page for creating a new repository?
    - **A:** `github.com/new`; you can also click the plus button. *(01:55:28)*

- **Q:** What does the instructor always start a demo repository's name with?
    - **A:** A date. *(01:55:41)*

- **Q:** Why does the instructor start demo repository names with a date?
    - **A:** Every repository needs a unique name, and a date lets you practise on different days without inventing new names. *(01:55:55)*

- **Q:** Why must the repository be public?
    - **A:** Because you're not paying for the private version. *(01:56:40)*

- **Q:** What file did the instructor suggest adding so the repository isn't completely empty?
    - **A:** A README file. *(01:56:40)*

- **Q:** What does the MIT license say?
    - **A:** You can copy and paste the code, but it's not the author's fault if it breaks something. *(01:57:11)*

- **Q:** Which licenses did the instructor name for prose, text and images?
    - **A:** Creative Commons licenses. *(01:57:11)*

- **Q:** What is the file name of every website's home page?
    - **A:** `index.html`. *(01:59:44)*

- **Q:** List the steps the instructor gave for getting your slides into a GitHub repository.
    - **A:** Make sure the slides are self-contained and open correctly, rename the file `index.html`, create a GitHub repository, and upload `index.html` to it. *(02:00:17)*

- **Q:** What is GitHub's website publishing system called, and where do you find it?
    - **A:** GitHub Pages, under the repository's Settings. *(02:01:01)*

- **Q:** Which Pages settings did the instructor choose before saving?
    - **A:** Deploy from a branch, branch `main`, and the root of the repository, not `docs`. *(02:01:10)*

- **Q:** Before GitHub finishes building the site, what do you see if you click the HTML file?
    - **A:** The text that makes the website, not the actual website. *(02:02:14)*

- **Q:** What is the format of a GitHub Pages website URL?
    - **A:** Your username, then `github.io`, then a slash and the repository name: `username.github.io/repository-name`. *(02:02:56)*

- **Q:** How do you add the website URL as a shortcut on the repository page?
    - **A:** Click the little gear and check the option to use the website URL. *(02:02:48)*

- **Q:** Which of the instructor's own talks did he say is published this way?
    - **A:** His PyData Global 2025 LLM talk, from a repository he named as "pi data global twenty twenty five dash LLM". *(02:04:33)*

## 23. Why share by URL, and work time

*02:04:16–02:09:34*

- **Q:** How did the instructor define literate programming?
    - **A:** Interweaving code, prose, and code output all together. *(02:05:10)*

- **Q:** List the instructor's bare-minimum steps from a Quarto file to a published website.
    - **A:** Write it in Quarto, render to HTML or Reveal.js, make sure it's self-contained, rename it `index.html`, put it on GitHub, and tell GitHub to make it a website. *(02:05:36)*

- **Q:** Once your presentation has a URL, what did the instructor suggest putting that URL on?
    - **A:** A QR code, so people at your presentation can get to it. *(02:07:44)*

- **Q:** How did the instructor describe building a computational or tech portfolio?
    - **A:** Having repositories of things you've done, some with a website view. *(02:08:37)*

- **Q:** How much work time did the instructor build into the end of class?
    - **A:** About 30 minutes to work on the slide assignment. *(02:06:02)*

---

- prompt: prompt-recall-1-remember.md @ a4a33f4
- prompt-hash: 01819167624a
- model: claude-opus-5-5 (requested: opus)
- backend: claude
- inputs: transcript-plaud.md, materials.md
- notes-input: notes-class-main--claude-opus-5-5.md @ 2e18c4556154
- generated: 2026-12-02
