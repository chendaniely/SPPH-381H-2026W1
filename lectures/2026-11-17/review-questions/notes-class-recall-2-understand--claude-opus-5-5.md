# Quarto Reveal.js slides, communicating a finding, and publishing it online: review questions, tier 2 — Understand

Date: 2026-11-17

Instructor: Daniel Chen

*Tier 2 of 5: Understand. Explain each answer in your own words before you read it; tier 1 (Remember) covers the facts, tiers 3 to 5 put them to use.*

## 1. Why the course uses Codespaces and Copilot

*00:00:32–00:04:47*

- **Q:** Why does the course run on GitHub Codespaces with Copilot, even though many students have a love-hate relationship with Codespaces?
    - **A:** AI tokens are expensive. Copilot through Codespaces is the only way the class can get some free credits for the frontier models, such as Claude or GPT. The alternative was asking every student to pay about twenty US dollars a month for a subscription, which the instructor did not want to require for the course. *(00:01:39)*

- **Q:** How does an agentic coding harness differ from an AI that only suggests code?
    - **A:** An agent can go and modify your work directly, giving you the actual code you should have rather than code it thinks you need to write. You can also ask follow-up questions while you code, and the agent already has the context of the code you are working on. *(00:03:21)*

- **Q:** Why did the instructor warn students to be careful about the code in their workspace when they use a coding agent?
    - **A:** The agent works with all the context of your code, so it can potentially read whatever is in there. You should be aware of what is in your workspace before an agent has access to it. *(00:03:50)*

- **Q:** Why is running a local AI model not the course's main setup, even though instructions exist for it?
    - **A:** Whether a local model works depends heavily on the computer you have. Some students come to campus with only an iPad, so the course has to work around very different compute resources. A local-ish model would also perform much worse. *(00:04:16)*

## 2. Quarto as a scientific and technical publishing system

*00:04:47–00:09:51*

- **Q:** Why does a data science course use Quarto rather than separate tools for writing and for code?
    - **A:** When you write R or Python code, you need the code together with its output in order to talk about it. Quarto lets one document hold regular prose, real R code and real R output, which is what your homework `.qmd` files already do. *(00:07:30)*

- **Q:** How is the course textbook built with Quarto?
    - **A:** Each chapter of the textbook is a Quarto document. The chapters are placed inside a book-website interface, and Quarto produces the whole website that is the textbook. *(00:06:43)*

- **Q:** Why can it be useful that Quarto exports to Microsoft Word even though HTML and PDF are usually easier?
    - **A:** Some publishers only accept Word documents. Template files can also enforce a required font or header colour in the Word output. *(00:08:10)*

- **Q:** What should you expect if you use Quarto to produce a PowerPoint file?
    - **A:** Quarto can produce PowerPoint, but you should not expect all the fun animations. The instructor's view is that a data science talk is technical and somewhat plain, and Quarto still lets you make it look a little nicer. *(00:09:25)*

## 3. Portfolios and why presentations should live online

*00:09:51–00:13:51*

- **Q:** Why is it useful to have a presentation online rather than only as a PowerPoint file?
    - **A:** You can put a link to the talk on a résumé, and anyone can open the presentation at that URL, even on a phone. With a PowerPoint that lives only on your computer, the only way to see it is to email you and have you email it back. *(00:11:44)*

- **Q:** Why does PowerPoint not work well for a technical talk that shows R code and its output?
    - **A:** Every time something changes, you would have to copy and paste the updated code and output into the slides again. That amount of copying is not a feasible way to keep a code-based talk up to date. *(00:13:17)*

- **Q:** Why did the instructor say that knowing how to put a presentation online matters for data science communication now?
    - **A:** Ten years ago, getting something on the internet was impressive. Now it is becoming the standard expectation that you know how to put a presentation online. *(00:12:46)*

## 4. Know the right words: giving AI the documentation

*00:13:51–00:19:49*

- **Q:** Why does knowing the name of your tool, such as "Quarto Reveal.js presentation", matter when you ask an AI for help?
    - **A:** If you know the ecosystem, you can tell the AI exactly what you are making and give it the documentation URL. If you only type "make me a presentation", it may build one with a whole tool stack that you don't know how to navigate. *(00:14:24)*

- **Q:** Why are you still expected to know the jargon and the documentation when an AI writes much of the work?
    - **A:** You are responsible for the work you present, and the AI layer does not change that. Knowing the words, the jargon and where the documentation is helps you stay in control. These days it is almost the entire problem. *(00:15:21)*

- **Q:** Explain what went wrong when a student asked an AI to make the slide text a little smaller.
    - **A:** The fix was to add `.smaller` to the slide title, less than ten characters. The student didn't know that, so they couldn't guide the model, and it rewrote how Quarto exports a slide deck. You may get the end result this way, but through a needless "Rube Goldberg" route. *(00:16:24)*

- **Q:** How does "prompting" relate to giving the AI documentation, and what can you give it if the documentation website is blocked?
    - **A:** Prompting means giving the model the context it needs instead of assuming it knows what you mean, for example by pasting the documentation URL with your question. Many of these tools are open source, so if the website is blocked you can point the AI to the tool's GitHub repository. *(00:17:15)*

- **Q:** What is the relationship between Reveal.js and Quarto?
    - **A:** Reveal.js is a JavaScript library with its own presentation tooling; it is not a Quarto creation. Quarto builds on top of it, so you can write a slide deck with the same Markdown tags and syntax you use for Quarto documents. *(00:17:57)*

## 5. One audience, one question: captions and alt text ([The Week 9 Task](https://ehsanx.github.io/HDSx/weeks/week09-science-communication/comm01-overview-and-goals.html#the-week-9-task))

*00:19:49–00:24:02*

- **Q:** Why should a dashboard or a communication product aim to answer one specific question for one person?
    - **A:** The premise is to make it useful for one person answering one really specific question. As the instructor put it, if it's not useful to anything you care about, why would it be useful to anyone else? *(00:20:08)*

- **Q:** Why must every table or figure in this course come with a caption?
    - **A:** This is a public health programme that guides students toward research, so you need to say what is happening in the table or figure. You should also point out anything interesting in it. Annotations on a figure can make it even clearer. *(00:20:59)*

- **Q:** What is the difference between a figure caption and alt text?
    - **A:** A caption is a blurb for a sighted reader explaining what is happening. Alt text is a detailed description that a screen reader reads aloud to someone who can't see the image. For internet communication you may end up writing both. *(00:21:49)*

- **Q:** Why did the instructor ask Claude to turn a screenshot's text into alt text on a blog post about vibecoding?
    - **A:** The screenshot was a picture of a wall of text, so a screen reader couldn't read it. Putting that text into the alt text lets a screen reader read all of it. *(00:23:25)*

## 6. Limitations, source notes, and self-contained figures ([Claim, Evidence, Limitation](https://ehsanx.github.io/HDSx/weeks/week09-science-communication/comm02-claim-evidence-limitation.html))

*00:24:02–00:28:51*

- **Q:** Why should you be upfront about caveats instead of writing around them?
    - **A:** You can write something that is technically true while leaving out a giant caveat, and fancy wording hides it. The instructor warned against this: be really upfront about limitations, especially in a research-related course. *(00:24:14)*

- **Q:** Explain the limitation of BMI that the class used as an example with NHANES.
    - **A:** BMI doesn't work for all bodies. Athletic people tend to weigh more, so their BMI says little about their actual fitness. If you compare subgroups of a population, BMI might not be the best marker. *(00:24:46)*

- **Q:** How does a limitation affect what you can claim about a larger population?
    - **A:** The limitation determines how far you can generalise your findings. When you present the work and try to extend it to a larger population, the limitation sets how much you can actually generalise. *(00:25:13)*

- **Q:** Why should a figure contain enough context to survive being screenshotted and shared on social media?
    - **A:** People take screenshots of figures and talk over them, for example in front of a green screen. If the data source and the limitation are clear in the image itself, the finding is less likely to be misconstrued when it is shared out of context. *(00:26:47)*

- **Q:** Why do captions on figures and tables often matter more than the main prose of a paper?
    - **A:** In journal clubs, people often go straight to Figure 1 or Table 1 and work through the figures and tables. They only look in the text when they need more detail. There's a good chance nobody reads much of the prose, but they do read the captions, so those must be self-contained. *(00:28:22)*

## 7. Writing for the general public: most important finding first ([Match the Message to the Audience](https://ehsanx.github.io/HDSx/weeks/week09-science-communication/comm01-overview-and-goals.html#match-the-message-to-the-audience))

*00:28:51–00:31:49*

- **Q:** Why are your classmates effectively the general public for your group project?
    - **A:** Not everyone in the class has worked with NHANES or with the dataset your group is using. So for your project, they really are the general public. *(00:28:51)*

- **Q:** Why does the course make you write in simple language rather than technical jargon?
    - **A:** Being able to describe something simply shows that you understand it. A newcomer who jumps straight into jargon may only be repeating the words being thrown at them. Using a term incorrectly reveals that you probably don't know what's happening. *(00:29:35)*

- **Q:** What does it mean to write as if your reader is a policymaker or high-level executive?
    - **A:** You put the most important findings at the very top, including potential limitations. You then write everything in detail afterwards. *(00:31:28)*

- **Q:** How does the instructor use online recipe pages to explain where the main point belongs?
    - **A:** Recipe sites bury the recipe under a lot of text, partly for copyright reasons. Without that incentive, the most important thing, the recipe itself, would go at the top. Your findings should be placed the same way. *(00:30:44)*

## 8. The starter slides and the YAML header ([Copy the Starter into Your A8 Folder](https://ehsanx.github.io/HDSx/weeks/week09-science-communication/comm03-revealjs-starter.html#copy-the-starter-into-your-a8-folder))

*00:31:49–00:40:09*

- **Q:** How do you turn an ordinary Quarto document into a Reveal.js slide deck?
    - **A:** The output is completely dictated by the line in the YAML header that says `format:` followed by a format name. Change that format to Reveal.js, and rendering produces slides instead of a scrolling document. *(00:33:51)*

- **Q:** Why does the instructor say you should always turn on slide numbers?
    - **A:** An audience member can ask "can you go to slide whatever?" instead of describing "the slide with the pink circle" while everyone scrolls looking for it. In full-screen mode you can type the number and press Enter to jump straight there, rather than flashing back and forth through slides. *(00:34:42)*

- **Q:** Why does the instructor print numbered thumbnails of his slides for very important talks?
    - **A:** When someone asks a question, he may know which slide he wants to show. The thumbnail view tells him its number, such as 43, so he can type 43 and Enter and jump there directly. *(00:36:34)*

- **Q:** What does setting embed resources to true actually store in the output file?
    - **A:** It stores everything the deck needs in the one output file: the code that makes the slide view work, the fonts, the colour palette, and any images your code generates. In this case that file is a Reveal.js HTML file. *(00:37:44)*

- **Q:** Why is getting a single file back from embed resources a benefit?
    - **A:** Without it, the presentation is like a PowerPoint you'd have to unzip because its images sit in a separate folder, which adds friction. With it, you can email one HTML file, and it opens in a browser with no missing fonts or images. *(00:38:46)*

- **Q:** Why does embedding resources make it easier to put a presentation on the internet with GitHub?
    - **A:** Everything is already inside the file, so you can tell GitHub that it is a website that happens to behave like a slide deck and ask it to put it online. Your presentation already works as is; it just needs to be online rather than emailed around. *(00:39:39)*

## 9. Bibliographies and citation formats ([Add a Source Note](https://ehsanx.github.io/HDSx/weeks/week09-science-communication/comm03-revealjs-starter.html#add-a-source-note))

*00:40:09–00:44:22*

- **Q:** How does keeping references in a separate bibliography file let you change citation style on the fly?
    - **A:** The file holds each reference's information, such as authors, title and year, in plain text. You tell Quarto which citation format to follow, such as APA, Chicago or MLA, and it reformats all the citations to that standard. *(00:41:11)*

- **Q:** Why are thesis reviewers less likely to nitpick citations in a generated PDF than in a Word document?
    - **A:** With a Word document, reviewers assume you typed the citations by hand and so made mistakes, and they go through with a red pen. When citations come from a LaTeX-style system, it is clear the formatting is handled for you. *(00:42:38)*

- **Q:** What kind of citation error can a bibliography system not fix for you?
    - **A:** It handles formatting, such as periods, spacing and author initials, and how citations appear in the text. It can't fix missing information: if a value such as the year isn't in the entry, that is a problem you have to go and fix. *(00:42:54)*

## 10. Relative paths and the bibliography file

*00:50:33–00:53:18*

- **Q:** How do you read the dots in the starter's path to the bibliography file?
    - **A:** Each step of dots means one folder up. From the `submission` folder, one up is the Assignment 8 communications folder, the next is the assignments folder, and the next is the main project folder, where the bibliography file is. *(00:51:48)*

- **Q:** What does a "bibliography file not found" error usually mean?
    - **A:** It is almost always some combination of the dots being wrong. The file is not where the path tells Quarto to look. *(00:51:48)*

- **Q:** Why should you still understand a fix that Copilot proposes for a path error, even when the fix works?
    - **A:** You should treat a working fix as a learning opportunity and be able to recognise what is happening and why. The instructor warned that when things go wrong, you still need to know enough about what's happening to navigate your way out. *(00:52:37)*

- **Q:** Why is it worth reading an error message yourself rather than only pasting it into an AI?
    - **A:** Copying the whole error message to an AI is common. However, the message itself often has a lot of context about how to fix the problem. *(00:53:08)*

## 11. Rendering a Reveal.js deck ([Copy the Starter into Your A8 Folder](https://ehsanx.github.io/HDSx/weeks/week09-science-communication/comm03-revealjs-starter.html#copy-the-starter-into-your-a8-folder))

*00:53:18–00:57:37*

- **Q:** Why does the render option for the starter slides offer Reveal.js instead of the HTML and PDF options you saw in homework?
    - **A:** VS Code reads the YAML header at the top of the file and points you toward the export that the header specifies. The format there is Reveal.js, so it offers to render to Reveal.js. *(00:54:27)*

- **Q:** What is VS Code actually doing when you choose "Quarto: Render Document"?
    - **A:** It types the `quarto render` command in the terminal for you, with the full path to the `.qmd` file. Nothing stops you from typing that command yourself. *(00:55:00)*

- **Q:** What does `--to revealjs` mean in the render command, compared with `--to html`?
    - **A:** It forces the render output into Reveal.js, which is what Quarto defines as the slide deck format. The other options, such as `--to pdf`, `--to typst` or `--to html`, produce those formats instead. *(00:55:33)*

- **Q:** Explain why a Reveal.js output is an HTML file but is still different from the ordinary HTML report.
    - **A:** Both are HTML files that open in your browser, but the Reveal.js output is rendered as slides. It is a different view of the same thing. It doesn't scroll as one linear document; it has slide numbers, a menu, speaker view and a slide overview mode. *(00:56:57)*

## 12. In-class task: fill in the starter deck ([The Three-Slide Story](https://ehsanx.github.io/HDSx/weeks/week09-science-communication/comm03-revealjs-starter.html#the-three-slide-story))

*00:57:37–01:01:01*

- **Q:** Summarize what the starter slide deck asks you to fill in, using an image from a previous homework assignment.
    - **A:** You work through the starter's questions: who the audience is, what the question is, and why it matters. Then you add the evidence from your prior homework and a note on where it comes from. Finally, you write the limitation for that same image and render the deck. *(00:58:15)*

- **Q:** Interpret the small author-and-year link that appears on the rendered evidence slide.
    - **A:** It is a bibliography citation. By default it shows the author and year. When you hover over it, the full citation appears. *(00:58:29)*

- **Q:** Why didn't the full citation have to be typed into the slide's source code?
    - **A:** The code only references the bibliography file, and Quarto inserts the citation from that file. This works in ordinary document exports too. *(00:59:04)*

## 13. Work time: group submissions and AI-use disclosure

*01:01:01–01:09:49*

- **Q:** Why should a group message the TA on Canvas after submitting when membership has been changing?
    - **A:** There had been confusion about whose project a group was working on. Whatever is submitted is treated as where the group's work is, and messaging the TA lets the teaching team know to go back and look. *(01:03:42)*

- **Q:** Why can you ignore problems that VS Code reports from the generated output file?
    - **A:** There is almost nothing you can do to fix them in the generated file, because everything in it comes from your source file. *(01:05:53)*

- **Q:** Why does the instructor expect you to disclose where you used AI, even for small things like fixing typos?
    - **A:** These days everyone is using it, so being upfront about where you used it is almost expected. If a disclosure is missing, he assumes you used AI anyway and doesn't believe you. You might say AI helped with code or copy-editing while your own brain worked out the variables. *(01:08:38)*

- **Q:** How does an AI-use note compare to a conflict-of-interest disclosure in public health?
    - **A:** In public health, presenters first state their conflicts of interest, even when the answer is no, because it is part of what you have to say. The instructor sees an AI-use note the same way: part of the things you have to say. *(01:09:20)*

## 14. Inserting an image: paths and URLs ([Add Evidence](https://ehsanx.github.io/HDSx/weeks/week09-science-communication/comm03-revealjs-starter.html#add-evidence))

*01:10:43–01:21:01*

- **Q:** Why would you use a placeholder image site such as placekitten.com?
    - **A:** If you need a temporary image and you know the dimensions you want, the site returns an image of exactly that size. For example, it can give a 300 by 200 image shaped like a slide. *(01:12:09)*

- **Q:** What is the difference between "Copy Path" and "Copy Relative Path" in the VS Code Explorer, and why can't you paste the relative path straight into your slides?
    - **A:** "Copy Path" gives the full location of the file. "Copy Relative Path" gives the path from the project folder, not from where the slide deck is. You have to rewrite the start of it as the folders to go up and down from the slide's own folder. *(01:14:12)*

- **Q:** Why can you use a GitHub URL for an image from an earlier assignment?
    - **A:** You have been adding, committing and pushing your work to GitHub, so the image is already in your repository there. Right-clicking it and choosing "Copy image address" gives a URL to the image itself, which ends in the image's extension such as `.png`. *(01:20:21)*

- **Q:** What does the exclamation mark at the start of Markdown image syntax tell Markdown?
    - **A:** The syntax is an exclamation mark, square brackets, then the URL in round parentheses. The exclamation mark says it is not just a link: it is an image to display. *(01:17:07)*

- **Q:** Why did the first GitHub image URL in the demo fail to work?
    - **A:** The copied address had a PNG being put on the end, so it wasn't a working image link. You want an address that actually points at the image file. *(01:18:54)*

## 16. The fix, local images, and figure captions ([Add Evidence](https://ehsanx.github.io/HDSx/weeks/week09-science-communication/comm03-revealjs-starter.html#add-evidence))

*01:29:46–01:33:42*

- **Q:** Why did the image still appear broken after the instructor had corrected the URL?
    - **A:** He hadn't closed the rendered document before opening it again, so the browser was not opening a new copy. The fix is to close the existing file, re-render, then reopen the deck. *(01:29:58)*

- **Q:** Explain how the path `../../../nhis1.png` finds an image saved in the main project folder.
    - **A:** When Quarto renders a single file, it starts looking for files in the folder where that file is. From `submission` the path goes up to the communications folder, up to assignments, and up to the main project, where `nhis1.png` is. *(01:31:20)*

- **Q:** How do you add a simple caption to an image in Quarto's Markdown?
    - **A:** You put the caption text inside the square brackets of the image notation. After closing the old file, re-rendering and reopening, the caption appears with the image. *(01:32:08)*

- **Q:** Why might you need to tell an AI which file to use as the starting point when you ask it to insert an image?
    - **A:** The image may be outside the current folder, and the path has to start from the slide file's location. You may need to tell it to use the starter slides `.qmd` as the working directory or starting point. *(01:33:26)*

## 17. Shrinking slide text with `.smaller` ([Accessibility Check](https://ehsanx.github.io/HDSx/weeks/week09-science-communication/comm05-assignment-a8-and-reference.html#accessibility-check))

*01:33:42–01:37:02*

- **Q:** What does adding `.smaller` in curly braces to a slide's heading do?
    - **A:** It makes the text on that one slide smaller; the instructor thought it was roughly eighty percent. It is useful when a slide, such as a limitations and next-steps slide, has so much text it overflows. *(01:34:47)*

- **Q:** Why does the instructor sometimes make all slide text smaller for a whole deck?
    - **A:** He does it when presenting a lot of code-based material, because code takes up a lot of space on a slide. *(01:34:47)*

- **Q:** Why should you avoid `.smaller` if you can?
    - **A:** In larger rooms, a slide using `.smaller` looks smaller and harder to read from the back. The instructor treats it as the smallest limit you should think about presenting. *(01:35:19)*

- **Q:** Why does the instructor rarely go smaller than `.smaller` with custom CSS or HTML?
    - **A:** The Quarto team sets fairly reasonable defaults. Text smaller than `.smaller` probably won't be viewable for your audience. It may look fine on your laptop only because you sit so close to the screen. *(01:36:09)*

## 18. Making new slides and rendering one file to several formats

*01:37:02–01:41:16*

- **Q:** How does Quarto decide where one slide ends and the next begins?
    - **A:** It separates slides at two hashes, which Markdown treats as a level-two (H2) header; a single hash is the big title level. There is no "create new slide" button: you write two hashes and a heading, and Quarto creates the slide. *(01:37:18)*

- **Q:** What happens when you render the same slide source file to regular HTML instead of Reveal.js?
    - **A:** You get the normal scrolling report that you submit homework as, not a Reveal.js HTML file. What were slide headers appear as H2 section headings. Rendering to Typst similarly gives a PDF of the normal document, not the slide deck. *(01:38:36)*

- **Q:** Why can't you assume a long document will turn easily into a good slide deck?
    - **A:** Slides and documents present material to totally different audiences, so "your mileage will vary". A textbook chapter with lots of material under each H2 header won't fit on slides. Think about the format you are presenting in, because they don't all serve the same purpose. *(01:39:07)*

- **Q:** Why might you want a linear, document version of a slide deck?
    - **A:** It depends on how people take notes. Some students like to import material into OneNote as one giant note, and a linear view lets the same content flow into that format. *(01:40:02)*

## 19. Markdown extras and the references slide

*01:41:16–01:44:24*

- **Q:** Why is it convenient that Markdown renumbers numbered lists for you?
    - **A:** A list whose source says 1, 2, 5 still renders as 1, 2, 3. While you are quickly moving things around, you can cut and paste items without fixing the numbers. The instructor still renumbers the raw source, which is otherwise annoying to look at. *(01:43:06)*

- **Q:** Which references does Quarto list in the bibliography by default?
    - **A:** It prints the properly formatted bibliography of the references you actually used. If the file had ten entries and you cited one, only that one is listed by default. Another option forces all of them in. *(01:43:16)*

- **Q:** Why did the instructor add a nearly empty slide at the end of the deck?
    - **A:** When you use a bibliography, Quarto puts the formatted references at the very end of the presentation. A dedicated final slide gives the reference list its own place. *(01:44:07)*

## 20. Navigating the deck and PDF export

*01:44:24–01:47:05*

- **Q:** How does Reveal.js's PDF export mode produce a PDF of the slides?
    - **A:** You enter the special PDF export mode, then print to PDF, and the output is slide by slide. It didn't work inside Codespaces, but it worked after downloading the file. *(01:45:24)*

- **Q:** What do you lose when you hand out slides as a PDF instead of HTML?
    - **A:** A PDF is a static document, so you can't have an interactive image in it. Interactive pieces such as drop-down boxes or a scrollable map only work in HTML mode. *(01:46:10)*

- **Q:** Why do many data science presentations use HTML slides such as Reveal.js?
    - **A:** An HTML slide deck essentially runs in a browser, so it can run interactive visualisations. Presenters want to show you an interactive visualisation, and HTML formats allow that. *(01:46:51)*

## 21. Speaker notes and speaker view ([Speaker Notes](https://ehsanx.github.io/HDSx/weeks/week09-science-communication/comm03-revealjs-starter.html#speaker-notes))

*01:47:05–01:53:47*

- **Q:** Why are speaker notes useful for some presenters and not others?
    - **A:** The instructor keeps slide text minimal and uses bolded words on the slide as his own cues. Others need all their notes available, or write the whole script and read from it. Quarto and Reveal.js give them a format for that. *(01:47:19)*

- **Q:** How do you write speaker notes in a Quarto Reveal.js slide, and what is that block technically?
    - **A:** Inside a slide, which starts at the double hash, you open a section with three colons and a curly brace giving the special section `notes`. Everything inside it, up to the closing three colons, is your notes. Technically, it is a div with the class `notes`. *(01:48:57)*

- **Q:** Why did the instructor call Copilot "the worst for teaching" while he typed the notes section?
    - **A:** Copilot kept filling in the code as he typed. It just does it for you, which hides the steps he was trying to teach. *(01:48:34)*

- **Q:** Why don't speaker notes appear on the rendered slide, and how do you see them?
    - **A:** That is the behaviour you want: if your notes showed up, everyone would see them. You see them in speaker view, from the menu or by pressing the letter S, which may need the downloaded file. Speaker view shows a clock, the current and next slide, and your notes. *(01:49:58)*

- **Q:** What happens if you delete the embed resources line and then share only the HTML file?
    - **A:** Rendering then creates an extra folder holding the images and other pieces. The HTML file on its own may open as a very basic webpage with no styling at all. With embed resources there is one file you can email. *(01:51:06)*

## 22. Publishing a deck with GitHub Pages

*01:53:47–02:04:16*

- **Q:** Why can GitHub serve your Reveal.js deck or HTML report as a real website?
    - **A:** The internet runs on HTML files. As long as you have an HTML file, GitHub can serve it and render it like a website, rather than just showing a file you can look at. *(01:54:27)*

- **Q:** Why does the instructor start the names of demo repositories with a date?
    - **A:** Every repository name needs to be unique. If you practise on different days, a date lets you repeat the same exercise without inventing new names each time. The name also feeds into the website URL. *(01:56:10)*

- **Q:** Why should a public repository have a license, and how do the MIT and Creative Commons licenses differ?
    - **A:** The work is publicly available, so a license tells others what they are allowed to do with it. MIT is for code: copy and paste it freely, but it's not your fault if it breaks anything. Creative Commons licenses cover prose, text and images. *(01:57:11)*

- **Q:** Why must the slide file be renamed `index.html`?
    - **A:** When you go to any website's front page, it always looks for one particular file, `index.html`. GitHub Pages likewise looks for `index.html` to turn into the website. *(01:59:44)*

- **Q:** Why does clicking `index.html` in the repository not show the slides until Pages has finished building?
    - **A:** Until GitHub sets up the internet infrastructure, clicking the file gives you the text that makes the website, not the website itself. You have to turn on Pages and wait a few minutes for it to build. *(02:02:14)*

- **Q:** How does the GitHub Pages website URL differ from the repository URL, and why does the repository name matter?
    - **A:** The repository URL is on github.com. The website URL is your username, then `github.io`, then a slash and the repository name. That is the format for every GitHub website, so the repository name becomes part of your site's address. *(02:02:56)*

- **Q:** Why does a self-contained Reveal.js file work as-is on GitHub Pages?
    - **A:** GitHub simply renders the index file. Because the Reveal.js HTML document is self-contained, it presents as it is. *(02:03:49)*

## 23. Why share by URL, and work time

*02:04:16–02:09:34*

- **Q:** What does "literate programming" mean in the instructor's summary of the Quarto pipeline?
    - **A:** It means interweaving code, prose and code output together in one document. That is what you write in Quarto before rendering it to HTML or Reveal.js. *(02:05:10)*

- **Q:** Why does having a way to share your work matter even if the analysis itself is excellent?
    - **A:** Even a really good report with all its limitations written is of little use if you have no good mechanism to convey it. Without that, no one is really going to be able to look at it. *(02:07:07)*

- **Q:** Why is a stable URL for your work more useful than a file?
    - **A:** It exists as a fairly static URL, so you can put it on another website or turn it into a QR code at a talk for people to download. Otherwise people have to message you for a link, or you send PDFs, PowerPoint files or Google Slides links. *(02:08:05)*

- **Q:** How does a computational or tech portfolio build up over time, according to the instructor?
    - **A:** It is a collection of repositories of work you've done, some with a website view. You can point people to your GitHub, or say "here's the thing I want you to look at, and here's its website". *(02:08:37)*

---

- prompt: prompt-recall-2-understand.md @ a4a33f4
- prompt-hash: 11fa82d241b9
- model: claude-opus-5-5 (requested: opus)
- backend: claude
- inputs: transcript-plaud.md, materials.md
- notes-input: notes-class-main--claude-opus-5-5.md @ 2e18c4556154
- generated: 2026-12-02
