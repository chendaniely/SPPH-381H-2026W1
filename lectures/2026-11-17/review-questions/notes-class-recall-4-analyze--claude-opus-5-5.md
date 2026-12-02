# Quarto Reveal.js slides for a health data finding: review questions, tier 4 — Analyze

Date: 2026-11-17

Instructor: Daniel Chen

*Tier 4 of 5: Analyze. Take each one apart yourself before you read the answer; tiers 1 to 3 cover the facts, reasons and steps it relies on.*

## 1. Why the course uses Codespaces and Copilot

*00:00:32–00:04:47*

- **Q:** Distinguish the agentic coding harness the class uses in Codespaces from an assistant that only tells you what code to write. What can the harness do that the other cannot, and what risk comes with it?
    - **A:** An assistant that only suggests code says "here is the code I think you need to write", and you have to apply it yourself. The harness can go into your files and change your work directly. You can also ask it follow-up questions as you code, and it already has the context of the code you are working on. Because it works inside your workspace, it can read whatever code and data are there, so the instructor warned you to be careful about what it could read. *(00:03:21)*

## 2. Portfolios and why presentations should live online

*00:09:51–00:13:51*

- **Q:** Set a talk published at a URL beside a PowerPoint file that is emailed around. How do they differ in who can reach the talk, how it is shared, and how well each copes with R code and its output?
    - **A:** An emailed PowerPoint exists only as a file, so someone has to email you to ask for it and you have to send it back. A published talk "just exists at this URL" on GitHub's infrastructure. Anyone can open it, even on a phone, and you can link it from a résumé. For a technical talk like the instructor's cherry blossom talk, which shows R code and its output, keeping PowerPoint up to date would mean endless copying and pasting after every change, so PowerPoint is not a feasible tool for that kind of talk. *(00:13:17)*

## 3. Know the right words: giving AI the documentation

*00:13:51–00:19:49*

- **Q:** Break down the story of the student who needed slightly smaller slide text. What fix was actually needed, what did the AI produce instead, and which missing piece caused the difference?
    - **A:** The fix needed was to add the `.smaller` tag to the slide title, which is fewer than ten characters. The student did not know that this feature existed, so they could not guide the LLM toward it. The AI instead rewrote how Quarto builds and exports the whole slide deck, a "Rube Goldberg" route to the same result. The missing piece was knowing the tool's name and its documentation. The instructor's remedy is to name the tool, for example a Quarto Reveal.js presentation, and to paste its documentation URL, or its GitHub repository, into your question. *(00:16:24)*

## 4. One audience, one question: captions and alt text ([The Week 9 Task](https://ehsanx.github.io/HDSx/weeks/week09-science-communication/comm01-overview-and-goals.html#the-week-9-task))

*00:19:49–00:24:02*

- **Q:** Use the instructor's blog post defining vibecoding to separate a figure caption from alt text. Who reads each one, what does each contain, and how was the alt text produced?
    - **A:** The caption is the short blurb a sighted reader reads under the screenshot to understand what is happening. The alt text sits under an `alt` attribute and is the detailed description a screen reader reads aloud to someone who cannot see the image. In that post the alt text was a long transcription of the screenshot's text. The instructor asked Claude to turn the text in the image into text a screen reader could read, because a screenshot is only a picture. *(00:23:03)*

## 5. Limitations, source notes, and self-contained figures ([Claim, Evidence, Limitation](https://ehsanx.github.io/HDSx/weeks/week09-science-communication/comm02-claim-evidence-limitation.html))

*00:24:02–00:28:51*

- **Q:** Follow BMI from the NHANES examples to a finding about a population. At which points does BMI's limitation affect the conclusion, and how?
    - **A:** First, BMI does not work for every body. Athletic people weigh more, so their BMI says little about their fitness. Second, when you compare subgroups of a population, BMI may not be the right marker for some of them. Third, when you try to generalise the finding to a larger population, the limitation decides how far you can generalise at all. That is why the instructor said to state the caveat up front rather than hide it behind fancy wording. *(00:24:46)*

- **Q:** Break down the "screenshot test" for a figure. What must the image carry on its own, and how does this relate to the way journal clubs read papers?
    - **A:** If someone screenshots your figure and posts it, or talks over it in front of a green screen, the image alone should show three things: what is happening, what the limitation is, and where the data came from. This keeps the finding from being misconstrued when it is shared out of context. Journal clubs work the same way. People skip most of the prose, go straight to the figures and tables, and only look in the text for more detail. So the captions are the part that actually gets read, and they must be self-contained. *(00:26:31)*

## 6. Writing for the general public: most important finding first ([Match the Message to the Audience](https://ehsanx.github.io/HDSx/weeks/week09-science-communication/comm01-overview-and-goals.html#match-the-message-to-the-audience))

*00:28:51–00:31:49*

- **Q:** Examine the instructor's recipe-blog analogy. Which part of a recipe post matches the main finding, what pushes recipe blogs to bury it, and how does that map onto ordering a write-up?
    - **A:** The recipe itself matches the most important finding. Recipe blogs bury it under other text because they need enough text to claim copyright. Without that incentive, the recipe would go at the very top. The instructor writes the same way, as if for a policymaker or executive: the most important findings come first, including potential limitations, and the details follow afterwards. *(00:30:44)*

## 7. The starter slides and the YAML header ([Copy the Starter into Your A8 Folder](https://ehsanx.github.io/HDSx/weeks/week09-science-communication/comm03-revealjs-starter.html#copy-the-starter-into-your-a8-folder))

*00:31:49–00:40:09*

- **Q:** Break down the starter slides' YAML header into its settings. What does each of `format: revealjs`, `slide-number: true` and `embed-resources: true` contribute to the deck?
    - **A:** The `format:` line alone decides the output, so changing it to Reveal.js turns the document into a slide deck when you render. `slide-number: true` prints a number on each slide. Audience members can then ask for a specific slide, such as slide 43, and you can type 43 and press Enter to jump there. `embed-resources: true` stores the fonts, colour palette, the code behind the slides, and any images your code generates in the one HTML output file. You can then email that single file, or later publish it on GitHub, without a separate folder of resources. *(00:34:07)*

## 8. Bibliographies and citation formats ([Add a Source Note](https://ehsanx.github.io/HDSx/weeks/week09-science-communication/comm03-revealjs-starter.html#add-a-source-note))

*00:40:09–00:44:22*

- **Q:** Separate what a Quarto bibliography file handles for you from what remains your responsibility when you cite sources.
    - **A:** Quarto handles the formatting. From the stored metadata it can switch the whole document between APA, Chicago and MLA on the fly, and it fixes periods, spacing, initials and the form of in-text citations. The metadata itself is your job. If an entry is missing its year, the formatting will still be correct, but the value isn't there and you must fix the entry. As long as the reference file is correct and complete, you don't have to worry about the citations in the output. *(00:43:28)*

## 9. Relative paths and the bibliography file

*00:50:33–00:53:18*

- **Q:** Trace the bibliography path in the starter slides from the `submission` folder to the reference file. Where does a "bibliography file not found" error come from, and how should you treat a fix Copilot proposes for it?
    - **A:** From the `submission` folder, one folder up is the Assignment 8 communications folder, the next is `assignments`, and the third is the main project folder, where the references file lives. The instructor himself miscounted at first. The error means some combination of dots points Quarto to the wrong location. Copilot may diagnose it as a relative-path problem and propose a fix that works. Even so, you should use that fix as a learning opportunity and recognise what changed and why, because you still need to know enough to navigate your own way out. *(00:51:48)*

## 10. Rendering a Reveal.js deck ([Copy the Starter into Your A8 Folder](https://ehsanx.github.io/HDSx/weeks/week09-science-communication/comm03-revealjs-starter.html#copy-the-starter-into-your-a8-folder))

*00:53:18–00:57:37*

- **Q:** Break down what happens between choosing **Quarto: Render Document** in VS Code and seeing the slides. Which piece chooses the format, what command actually runs, and how does the output differ from an ordinary HTML report?
    - **A:** VS Code reads the YAML header and offers to render to Reveal.js, because that is the format the header names. It then types the `quarto render` command into the terminal for you. The command is followed by the full path through the Codespace's folders to the starter `.qmd` file, plus `--to revealjs` to force the slide format, alongside the other options such as `--to html`, `--to pdf` and `--to typst`. The output is still an HTML file, but it is a different view from an HTML report. It is not a linear scrolling page: it has slide numbers, a menu, speaker view and an overview mode. *(00:55:00)*

## 11. In-class task: fill in the starter deck ([The Three-Slide Story](https://ehsanx.github.io/HDSx/weeks/week09-science-communication/comm03-revealjs-starter.html#the-three-slide-story))

*00:57:37–01:01:01*

- **Q:** Break down the starter slide deck students filled in from a previous homework image. What does each part ask for, and how does the source note get its full citation?
    - **A:** The deck walks through the audience, the question, why it matters, and the evidence, which is the image pulled from a prior assignment. Last comes the limitation for that same image. The source note uses a code that references the bibliography file. On the rendered slide it appears as an author-and-year link, and hovering over it shows the full citation, which you never had to type yourself. *(00:58:29)*

## 12. Inserting an image: paths and URLs ([Add Evidence](https://ehsanx.github.io/HDSx/weeks/week09-science-communication/comm03-revealjs-starter.html#add-evidence))

*01:10:43–01:21:01*

- **Q:** Set the two ways the class referred to an image, a path in the repository and a GitHub URL, side by side. How do you get each one, and what must be true for each to work?
    - **A:** For a path, right-click the file and choose copy path or copy relative path. The relative path the sidebar gives starts at the project folder, not at the slide deck. You therefore have to rewrite it from `submission`: go up to the Assignment 8 folder, up to `assignments`, then down into the Assignment 6 folder to the file. For a URL, the image must already be committed and pushed to GitHub. You open it there, right-click it and choose copy image address, and the link should end in the image extension, such as `.png`. Either one then goes into the Markdown image syntax: an exclamation mark, square brackets, then the location in round parentheses. *(01:14:09)*

## 13. Troubleshooting a broken image

*01:21:01–01:29:46*

- **Q:** Trace the broken image in the live demo back through its causes. What went wrong at each stage, and what finally made the image appear?
    - **A:** The first image address was a bad example, because a `.png` was being added to the end of the link, so it could not work. After switching to an image that really existed in the repository, the deck still showed a broken image. Asked to fix it, Copilot stalled, and its reply suggested it did not have internet access to check the URL. The instructor's eventual diagnosis was that he had not closed the already-open rendered file. He was looking at an old copy, so the fix is to close the deck, re-render, and reopen it. *(01:29:58)*

## 14. Shrinking slide text with `.smaller` ([Accessibility Check](https://ehsanx.github.io/HDSx/weeks/week09-science-communication/comm05-assignment-a8-and-reference.html#accessibility-check))

*01:33:42–01:37:02*

- **Q:** Break down the ways to shrink slide text that the instructor described, in order, and point out where each one stops being readable for an audience.
    - **A:** Adding `.smaller` in curly braces to a slide's main header shrinks the text on that one slide, to about 80% as the instructor thought. A deck-wide setting does the same for every slide, and he uses it for code-heavy talks. Going smaller than that means asking Copilot for custom CSS or HTML, which he rarely does because Quarto's defaults are chosen to be readable. The warning is that `.smaller` already looks fine on your laptop, because you sit close to the screen, but it is hard to read from the back of a room. Treat it as the smallest text you should ever present, and avoid it if you can. *(01:35:19)*

## 15. Making new slides and rendering one file to several formats

*01:37:02–01:41:16*

- **Q:** Follow one Quarto source with `##` headings through renders to Reveal.js, regular HTML and Typst PDF. What does each make of those headings, and why doesn't one source serve all three equally well?
    - **A:** In Reveal.js each `##` (H2) heading starts a new slide; for example, an AI usage heading became its own slide. In regular HTML the same headings become section titles in a normal scrolling report, and Typst produces the PDF view of the normal document, not the slides. Only the format type changes between them. Slides and documents serve different audiences, though. A textbook chapter with lots of text under each heading would not fit on slides, so "your mileage will vary", even if a linear version helps note-takers. *(01:39:07)*

## 16. Markdown extras and the references slide

*01:41:16–01:44:24*

- **Q:** Trace why a slide deck that uses a bibliography needs a nearly empty final slide. What does Quarto add during rendering, which entries does it include, and where does it put them?
    - **A:** When a document uses a bibliography, Quarto prints the formatted reference list as part of rendering. By default it lists only the citations you actually used; another option forces all of them in. The list is placed at the very end of the presentation. To give it room, the instructor created a final slide that is otherwise empty to hold the references. *(01:43:16)*

## 17. Navigating the deck and PDF export

*01:44:24–01:47:05*

- **Q:** Set the Reveal.js PDF export mode beside the HTML deck itself. Where does each work, what does each give the audience, and what is lost in the PDF?
    - **A:** PDF export mode did not work inside Codespaces. After downloading the HTML file, you enter the mode and print to PDF, and you get the slides one per page. A statistics instructor uses this to hand students a PDF of his Quarto slides. The PDF is static, so interactive pieces such as drop-down boxes or a scrollable map only work in the HTML version. Running in a browser is why many data science talks use HTML slides. *(01:46:10)*

## 18. Speaker notes and speaker view ([Speaker Notes](https://ehsanx.github.io/HDSx/weeks/week09-science-communication/comm03-revealjs-starter.html#speaker-notes))

*01:47:05–01:53:47*

- **Q:** Break down how a speaker note gets from the `.qmd` file to the presenter's screen. Where is it written, what happens to it on the slide, and how do you see it?
    - **A:** You write it inside a slide, meaning under that slide's `##` heading. You use three colons with a curly brace for a `notes` section, which is a div with the class `notes`, and close it with three colons. When rendered, the notes do not appear on the slide, which is deliberate so the audience does not see them. To read them, open speaker view from the menu or press `S`, which may require downloading the HTML first in Codespaces. Speaker view shows a clock, the current and next slide, and your notes. *(01:48:00)*

## 19. Publishing a deck with GitHub Pages

*01:53:47–02:04:16*

- **Q:** Break the GitHub Pages publishing workflow into its steps. What does each one contribute to turning a Reveal.js HTML file into a website?
    - **A:** First, make sure the deck is self-contained with embedded resources, so the single file holds everything it needs. Then rename it `index.html`, because a website's home page is always that file. Next, create a public repository, which the instructor starts with a date because names must be unique and the name becomes part of the URL, and upload the file. Finally, in Settings → Pages, choose deploy from a branch, `main`, root, and save. Until GitHub finishes building, clicking the file shows only its source text; afterwards the deck is live at `username.github.io/repository-name`. *(02:00:02)*

---

- prompt: prompt-recall-4-analyze.md @ a4a33f4
- prompt-hash: 1fe17cd65a6c
- model: claude-opus-5-5 (requested: opus)
- backend: claude
- inputs: transcript-plaud.md, materials.md
- notes-input: notes-class-main--claude-opus-5-5.md @ 2e18c4556154
- generated: 2026-12-02
