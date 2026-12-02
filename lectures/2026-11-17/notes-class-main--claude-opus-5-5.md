# Quarto Reveal.js Slides: Communicating a Health Data Finding and Publishing It Online

Date: 2026-11-17

Instructor: Daniel Chen

## Summary

This Week 9 session moved from analysis to communication. Daniel Chen first explained why the course runs on GitHub Codespaces with Copilot. He then showed Quarto as a "scientific and technical publishing system": one tool that can turn the same source file into documents, websites, books, dashboards and slide presentations. A recurring theme was knowing the correct name of the tool you are using, such as Quarto or Reveal.js, so that you can give an AI assistant the right documentation instead of letting it build a convoluted workaround.

The middle of the session covered how to write about a result. Pick one audience and one question. Present one figure or table with a caption that stands on its own. State the limitation up front, for example that BMI is a poor marker for athletes, and say where the data came from. Put the most important finding first. In this class the audience is the general public. Students then copied the starter slide file for Assignment 8 into their submission folder. The class walked through its YAML header (`format: revealjs`, slide numbers, embedded resources, and a bibliography) and rendered it to a Reveal.js slide deck.

The rest of the session was hands-on Reveal.js features: inserting an image using a relative path or a GitHub URL, adding captions, shrinking text with `{.smaller}`, making a new slide with `##`, Markdown bullets and numbered lists, an automatic references slide, PDF export mode, and speaker notes with speaker view. The live demo hit a broken image that turned out to be a stale browser tab. The session ended with publishing a self-contained slide deck as a website on GitHub Pages, followed by work time on the slide assignment.

As a result, students now have a renderable slide deck in their Assignment 8 submission folder. They also have a route to put any HTML report or deck online as part of a personal portfolio.

## Key takeaways

- To turn a Quarto document into a slide deck, change its YAML header to `format: revealjs`; each `##` heading then becomes a new slide.
- Always set `slide-number: true` so audiences can refer to a specific slide and you can jump to it by typing its number and pressing Enter.
- Set `embed-resources: true` so the whole deck, including images, fonts and the Reveal.js code, is saved in one HTML file you can email or publish.
- Relative paths are read from the folder of the file being rendered, so a "bibliography file not found" or broken-image error usually means the wrong number of `../` steps.
- Every figure or table needs a self-contained caption, a visible limitation, and a source note, so it still makes sense if someone screenshots it out of context.
- When you ask an AI for help, name the exact tool and paste its documentation URL; knowing the right words is most of good prompting.
- A self-contained HTML file renamed `index.html` and uploaded to a public GitHub repository with Pages turned on becomes a website at `username.github.io/repository-name`.

## Knowledge Points

### 1. Why the course uses Codespaces and Copilot

*00:00:32–00:04:47*

- **Where this week leads**: the session is about presenting your work. It feeds directly into the final project, which is a recorded presentation.
- **GitHub Codespaces**: a cloud computer you open from a GitHub repository, so everyone has the same setup in a browser. The course uses it because of what AI tokens cost.
  - It is the only practical way for students to get free credits for "frontier" models (Claude, GPT) through GitHub Copilot.
  - The alternative was asking every student to pay for a subscription: about US$20 a month, or close to CA$30 a month, for three months. The instructor did not want to require that.
  - The list of available models changes weekly, and he would not be surprised if this free access ends within a year.
- **Agentic coding harness**: a coding assistant that does more than suggest code. It can edit your files directly, and you can ask follow-up questions that already have the context of the code you are working on.
- **Local models**: there are instructions for running a model on your own computer, but it depends heavily on your hardware; some students only have an iPad. The instructor may later demo a "local-ish" model to show how much worse weak models perform.

> [!WARNING]
>
> An agent can read the files in your workspace. Be careful about what code and data is in there and what the agent could potentially read.

### 2. Quarto as a scientific and technical publishing system

*00:04:47–00:09:51*

- **Quarto**: a system that combines prose, code (R or Python) and the code's output in one source file (`.qmd`). It then renders that file into different formats. The course textbook and the instructor's personal website are both built with Quarto; each textbook chapter is a Quarto document placed inside a book-website layout.
- **Why it matters for data work**: you need to write in English, run code, and talk about the output together. Your homework `.qmd` files are already doing this.
- **Formats Quarto can produce**:
  - **Documents**: HTML and PDF, which is what your homework has used. It can also produce Microsoft Word, which some publishers require, and template files can enforce fonts and header colours.
  - **Dashboards**: a formal version of last class's "fake dashboard", with real buttons and widgets.
  - **Websites and books**: like the textbook and the instructor's site.
  - **Presentations**: today's topic. Quarto can even produce PowerPoint, but don't expect fancy animations.
- **Data science talks**: these are technical and somewhat plain, but Quarto lets you make them look a bit nicer while still showing real code and output.

### 3. Portfolios and why presentations should live online

*00:09:51–00:13:51*

- **Portfolio building blocks**: websites, presentations and documents made with Quarto and hosted on GitHub can be combined into a personal portfolio. This is useful even outside data science, for example a cooking blog.
- **The instructor's own site**: much of its styling, such as a small animation, came from asking an AI to "make it look a little less boring". It has a projects section and a talks/resources section.
- **Why put talks online**: a résumé can link straight to a talk you gave. Instead of a PowerPoint file you have to email around, it is "just a thing that exists at this URL", and anyone can open it on a phone.
- **A growing expectation**: knowing how to put a presentation online is becoming standard in data science communication. This week covers the presentation; publishing was shown at the end of the session (theme 22).
- **Example talk**: a "cherry blossom" talk showing R code and its output on slides. Keeping that up to date in PowerPoint would mean endless copy-pasting.

### 4. Know the right words: giving AI the documentation

*00:13:51–00:19:49*

- **Why jargon matters with AI**: if you know you are making "Quarto Reveal.js HTML slides", you can tell ChatGPT, Claude or Copilot exactly that and give it the documentation URL. "Make me a presentation" may produce a whole tool stack you can't navigate.
- **You are responsible for the work**: the AI layer doesn't change who answers for the result. Knowing the terms and where the documentation lives is "almost the entire problem" these days.
- **The `.smaller` anecdote**: a student needed slightly smaller slide text. The fix is adding `{.smaller}` to the slide title, under ten characters. Because the student didn't know that, the AI rewrote how Quarto builds the whole slide deck, a "Rube Goldberg" solution.
- **This is what prompting is**: give the model context. Paste the documentation URL. If the website is blocked, point it at the tool's GitHub repository. Don't assume it knows what you mean.
- **Reveal.js**: a JavaScript library for HTML slide presentations. It is not a Quarto creation; Quarto builds on top of it, so you write slides in the same Markdown you've used for documents. Switching a document to a slide deck is about a two-word change.
- **Plan for the day**: review communicating results, then set up the slide format in your group project, because there is a peer review this week.

> [!WARNING]
>
> AI can reach the end result in a needlessly complicated way if you can't guide it. Find the documentation for the tool you're using and give the AI its URL with your question, rather than saying "fix it".

### 5. One audience, one question: captions and alt text ([The Week 9 Task](https://ehsanx.github.io/HDSx/weeks/week09-science-communication/comm01-overview-and-goals.html#the-week-9-task))

*00:19:49–00:24:02*

- **Recap of the dashboard idea**: a dashboard should help one person answer one specific question. "If it's not useful to anything you care about, why would it be useful to anyone else?"
- **This week's task**: write for one audience to answer one question, using one visual component: a table, figure or dashboard output.
- **Captions**: because this is a research-oriented public health programme, every table or figure needs a caption or blurb saying what is happening and pointing out anything interesting. Annotations on a figure can make it even clearer.
- **Alt text (alternative text)**: the text a screen reader reads aloud to someone who can't see the image. Online you may write two descriptions: a caption for sighted readers and a detailed alt-text description. Quarto supports alt text.
- **Example shown**: on a blog post defining "vibecoding", the instructor's screenshot had a normal caption plus a long alt-text attribute. He had asked Claude to transcribe the screenshot's text so a screen reader could read it.
- **For now**: focus on describing the figure. Alt text depends on where your audience is.

### 6. Limitations, source notes, and self-contained figures ([Claim, Evidence, Limitation](https://ehsanx.github.io/HDSx/weeks/week09-science-communication/comm02-claim-evidence-limitation.html))

*00:24:02–00:28:51*

- **Limitation**: what your evidence cannot show. Everything you work with has one.
- **BMI example (NHANES)**: BMI doesn't work for all bodies. Athletic people weigh more, so their BMI says little about their fitness. If you compare subgroups, BMI may not be the right marker.
- **Limitations and generalising**: the limitation determines how far you can generalise your findings to a larger population.
- **Source note**: if you use data, say where it came from. On a blog post this can be as simple as "this is from Karpathy's X post".
- **The screenshot test**: imagine someone screenshots your figure and posts it on social media, or talks over it in front of a green screen. Is there enough context in the image alone: what it shows, the limitation, and the data source? Self-contained figures are less likely to be misconstrued.
- **Journal clubs**: people often skip the prose and go straight to Figure 1 and Table 1. Readers in the field rely on figures, tables and their captions, and only go to the text for more detail. Much of your prose may never be read, but your captions will be.

> [!WARNING]
>
> Don't hide caveats behind fancy wording. Presenting something that is technically true while leaving out a giant caveat is misleading. Be upfront about limitations.

### 7. Writing for the general public: most important finding first ([Match the Message to the Audience](https://ehsanx.github.io/HDSx/weeks/week09-science-communication/comm01-overview-and-goals.html#match-the-message-to-the-audience))

*00:28:51–00:31:49*

- **The class audience**: in this course you write for the general public.
- **Reason 1**: most of the class hasn't worked with NHANES or your group's dataset, so classmates really are the general public for your project.
- **Reason 2**: simple writing shows understanding. Newcomers who jump into jargon may not understand the words they use, and misusing a term reveals it.
- **Write for a policymaker or executive**: put the most important findings first, including potential limitations, and give the details afterwards.
- **The recipe-blog analogy**: online recipes bury the recipe under text, partly for copyright reasons. Without that incentive, the recipe itself belongs at the top.

### 8. The starter slides and the YAML header ([Copy the Starter into Your A8 Folder](https://ehsanx.github.io/HDSx/weeks/week09-science-communication/comm03-revealjs-starter.html#copy-the-starter-into-your-a8-folder))

*00:31:49–00:40:09*

- **Setup**: the class is on Assignment 8. Copy the starter slides file from the Assignment 8 communication folder into its `submission/` folder.
  - The textbook also says to rename the copy `slides.qmd` and not to edit the original template. In class the copy kept the name `starter-slides.qmd`.
- **YAML header**: the block at the top of a `.qmd` file holding settings such as `title` and `author`. Its `format:` line decides what gets produced when you render. Until now that has been HTML, Typst or PDF.
- **Switching to slides**: change the format to `revealjs`. That one line is the whole switch.
- **`slide-number: true`**: puts the slide number on every slide. The instructor's advice is to always do this.
  - Audience members can ask "can you go to slide 43?" instead of describing "the slide with the pink circle".
  - In full-screen mode, in Reveal.js, PowerPoint or Google Slides, typing `43` then Enter jumps straight to slide 43. This avoids flashing through slides.
  - For very important talks, he prints a page of numbered slide thumbnails so he can jump to the right slide when answering questions.
- **`embed-resources: true`**: stores everything the deck needs inside the one output HTML file. That includes the Reveal.js code, fonts, colour palette, and images your code generates.
  - Without it you get an HTML file plus a folder of extra files, like a PowerPoint you'd have to unzip. With it you can email a single HTML file that opens complete in any browser.
  - It also makes publishing to GitHub easiest (theme 22).

### 9. Bibliographies and citation formats ([Add a Source Note](https://ehsanx.github.io/HDSx/weeks/week09-science-communication/comm03-revealjs-starter.html#add-a-source-note))

*00:40:09–00:44:22*

- **Bibliography/reference file**: a plain-text file holding each reference's authors, title and year. Citation managers such as Zotero can export to it; BibLaTeX is one such format. Quarto supports these files.
- **Changing citation style on the fly**: because the metadata is stored separately, you tell Quarto which style to use, such as APA, Chicago or MLA. It formats every citation for you, including the in-text form, whether that is a short code or the author's last name.
- **Thesis reviewers**: in the instructor's experience, committees nitpick citations in Word documents they assume were typed by hand. They pick at them less when citations are clearly generated, as in a LaTeX PDF.
- **What it can't fix**: missing data. If an entry has no year, fix the entry. The system handles formatting such as periods, spacing and initials.
- **Setup is one line in the YAML header** pointing at the bibliography file.
- Followed by a five-minute break (00:44:11).

### 10. Relative paths and the bibliography file

*00:50:33–00:53:18*

- **Starter header recap**: `format: revealjs` and a link to the bibliography file.
- **Relative path**: a file location written relative to a starting folder. `..` means "one folder up".
  - From the `submission/` folder, one up is the Assignment 8 communication folder, two up is `assignments/`, and three up is the main project folder, where the bibliography file lives. That is three `../` steps.
- **The common error**: "bibliography file not found" almost always means the wrong combination of dots, so Quarto is looking in the wrong place.
- **Using Copilot on errors**: Copilot may diagnose it as a relative-path problem and propose a working fix. Treat a working fix as a learning opportunity and understand what changed and why.
- **Read the error message**: copying the whole error to the AI is common, but the message itself often already says how to fix the problem.

> [!WARNING]
>
> You still need to know enough about what's happening to navigate your way out when things go wrong. Don't just accept a fix you can't explain.

### 11. Rendering a Reveal.js deck ([Copy the Starter into Your A8 Folder](https://ehsanx.github.io/HDSx/weeks/week09-science-communication/comm03-revealjs-starter.html#copy-the-starter-into-your-a8-folder))

*00:53:18–00:57:37*

- **Render from VS Code**: press Command+Shift+P to open the command palette, then choose **Quarto: Render Document**. The render button now says "Render Reveal.js" because it reads the YAML header. Homework files previously offered HTML, Typst/PDF and "Render All".
- **What actually runs**: VS Code types the `quarto render` command in the terminal for you. It shows the full path to the `.qmd` file followed by `--to revealjs`. You could type this yourself.
  - Compare `--to html`, `--to pdf` and `--to typst`.
- **A common confusion**: the output is still an `.html` file, but it is very different from an ordinary HTML report. It is the same kind of file presented in a different way.
- **Reveal.js features in the rendered deck**: slide numbers at the bottom right, and a menu (bottom left) with a slide list, tools, speaker view, and a slide overview mode.

### 12. In-class task: fill in the starter deck ([The Three-Slide Story](https://ehsanx.github.io/HDSx/weeks/week09-science-communication/comm03-revealjs-starter.html#the-three-slide-story))

*00:57:37–01:01:01*

- **Task**: take an image from one of your previous homework assignments and work through the starter's questions: Who is the audience? What is the question? Why does it matter? What is the evidence?
- **Source note with a citation**: the starter cites the data source through the bibliography. On the rendered slide it appears as an author–year link, and hovering shows the full citation. You didn't type the full reference; Quarto pulled it from the bibliography file. This works in ordinary documents too.
- **Limitation slide**: for the same image, write the limitation.
- **Then render**: 5–10 minutes of work time to check that rendering worked for everyone.

### 13. Work time: group submissions and AI-use disclosure

*01:01:01–01:09:49*

- **Group confusion**: some groups had shifting membership and were unsure whose project they were working on. Whatever a group submits is treated as its current work. Make sure every member knows where the project stands (see Questions).
- **Tell the TAs**: after submitting, message the TA through Canvas so the teaching team knows to go back and look.
- **Problems panel noise**: warnings from the generated output file can be ignored, as can spell-checker flags.
- **AI-use disclosure**: being upfront about where you used AI is expected. Examples are help with code, or copy-editing and typo-fixing, while you still worked out the variables yourself. The instructor compared it to the conflict-of-interest statement presenters give in public health even when the answer is "none" (see Questions).

### 14. Inserting an image: paths and URLs ([Add Evidence](https://ehsanx.github.io/HDSx/weeks/week09-science-communication/comm03-revealjs-starter.html#add-evidence))

*01:10:43–01:21:01*

- **First, know where the image is.**
- **Placeholder trick**: if you need a temporary image of known size, a site such as placekitten.com returns an image at the dimensions you request, e.g. 300 by 200 for a slide shape.
- **Option 1: a path in the repository**: right-click a file in the Explorer and choose **Copy Path** or **Copy Relative Path**.
  - **Copy Relative Path** gives the path from the project root, not from the slide deck, so you must rewrite it from the deck's point of view.
  - Example: to reach an Assignment 6 image from `submission/`, go up to the Assignment 8 folder, up to `assignments/`, then down into the Assignment 6 folder and to the file.
- **Option 2: a GitHub URL**: because your work is committed and pushed, the image is on GitHub. Open it there, right-click the image and choose **Copy image address**. The URL should end in the image extension, e.g. `.png`.
- **Markdown image syntax**: `![](url-or-path)`. The leading `!` tells Markdown this is an image to display, not just a link. Tables can be saved as images and inserted the same way.

### 15. Troubleshooting a broken image (and a movement break)

*01:21:01–01:29:46*

- **What happened**: after inserting a GitHub image URL and rendering, the image showed as broken. One URL first failed because a `.png` had been appended to it incorrectly.
- **Asking Copilot**: the instructor asked Copilot to "fix my image to show up when we're rendering". Copilot didn't respond at first. Its reply suggested it might not have internet access to check the URL.
- **Treat it as a learning moment**: working out why something isn't showing is part of the process.
- **Movement break** (01:25:03): a guest led a short stretch (shoulder circles, twists, side stretches, neck stretches) while the instructor debugged.

### 16. The fix, local images, and figure captions ([Add Evidence](https://ehsanx.github.io/HDSx/weeks/week09-science-communication/comm03-revealjs-starter.html#add-evidence))

*01:29:46–01:33:42*

- **Likely cause**: the rendered deck was already open in the browser, and it wasn't closed and reopened after re-rendering, so an old copy was shown. Close the file, re-render, then reopen it.
- **Local image with a relative path**: the instructor downloaded the image into the main project folder as `nhis1.png` and referred to it as `../../../nhis1.png`: up from `submission/`, up from the communication folder, up from `assignments/`.
- **Key rule**: when Quarto renders a single file, it looks for other files starting from **the folder that file is in**.
- **Captions**: put the caption text inside the square brackets: `![Caption text](path)`. Re-render and reopen to see it under the image.
- **Asking AI to insert images**: you may need to tell it to use the slide `.qmd` file's folder as the starting point when the image is outside the current folder.

### 17. Shrinking slide text with `.smaller` ([Accessibility Check](https://ehsanx.github.io/HDSx/weeks/week09-science-communication/comm05-assignment-a8-and-reference.html#accessibility-check))

*01:33:42–01:37:02*

- **The problem**: a limitations and next-steps slide with too much text overflows the slide.
- **The fix**: add `{.smaller}` after the slide's heading. Text on that slide becomes smaller, roughly 80%, the instructor believed. A deck-wide setting also exists, which he uses for code-heavy talks.
- **Going smaller still**: for anything beyond `.smaller` you'd need custom CSS or HTML, perhaps written with Copilot. He rarely does this; Quarto's defaults are chosen to be readable.
- **Readability check**: from the back of the room, even `.smaller` text is hard to read. Your laptop screen is misleading because you sit close to it.

> [!WARNING]
>
> Avoid `.smaller` if you can. It looks fine on your laptop but is hard to read from the back of a room. Treat it as the smallest text you should ever present.

### 18. Making new slides and rendering one file to several formats

*01:37:02–01:41:16*

- **New slide = `##`**: Quarto splits slides at level-2 (H2) headings. `#` (H1) is the large title level. There is no "new slide" button; you write `##` and a heading. Example: a `## AI usage` heading created a new slide.
- **Same source, other formats**: the render menu still offered the other formats. Rendering the same file to ordinary HTML gave a normal scrolling report with the H2 headings as section titles. Rendering to Typst gave a PDF of the normal document, not the slides.
- **Your mileage will vary**: slides and documents serve different audiences. A textbook chapter with lots of text under each heading won't fit on slides. Think about the format you are presenting in.
- **When it helps**: a linear version of a deck is handy for note-takers, e.g. students who import notes into OneNote.

### 19. Markdown extras and the references slide

*01:41:16–01:44:24*

- **Bullets**: start lines with `-` or `*`; the instructor uses dashes. Indent a line to nest it.
- **Numbered lists**: Markdown renumbers automatically. A list written `1.`, `2.`, `5.` rendered as 1, 2, 3, so you can cut and paste items freely. The instructor still renumbers the source.
- **Automatic bibliography**: when you use a bibliography, Quarto prints the formatted reference list at the end. By default only references you actually cited are listed; an option forces all of them in.
- **Give references their own slide**: the list is added at the very end, so create a final, nearly empty slide to hold it.

### 20. Navigating the deck and PDF export

*01:44:24–01:47:05*

- **Menu (bottom left)**: quick overview of all slides, which is more useful when slides have good headings.
- **PDF export mode** (under Tools): this didn't work inside Codespaces. After downloading the HTML file it worked: enter the mode, print to PDF, and you get one slide per page. A statistics instructor at UBC hands out his Quarto slides this way.
- **Trade-off**: PDFs are static. Interactive elements such as drop-down boxes or a scrollable map only work in HTML.
- **Why data science talks use HTML slides**: a browser can run interactive visualisations, which is why many external data science talks use Reveal.js or similar HTML slides.

### 21. Speaker notes and speaker view ([Speaker Notes](https://ehsanx.github.io/HDSx/weeks/week09-science-communication/comm03-revealjs-starter.html#speaker-notes))

*01:47:05–01:53:47*

- **Styles of presenting**: the instructor keeps slide text minimal and uses bold words on the slide as his own cues. Others need full notes or a script, and Reveal.js supports that.
- **Writing notes**: inside a slide (after its `##` heading), open a block with `::: {.notes}`, write your notes, and close it with `:::`.
  - A student pointed out that this is a **div**, an HTML container element. Technically it is a div with the class `notes`.
  - Copilot kept auto-completing the instructor's typing here, which he called "the worst for teaching because it just does it for you".
- **Notes don't show on the slide**: that is deliberate, since the audience shouldn't see your notes.
- **Speaker view**: open it from the menu or press **S**. In Codespaces you may need to download the HTML first. It shows a clock and timer, the current and upcoming slide, and your notes, and the layout can be changed. On two screens you move it to your own monitor. This suits recording the final presentation, e.g. in a booked room.
- **`embed-resources` revisited**: the downloaded deck is one file with everything inside. If you remove `embed-resources`, you get an extra folder. The HTML alone then shows a basic unstyled webpage with no styling.

### 22. Publishing a deck with GitHub Pages

*01:53:47–02:04:16*

- **Idea**: the web runs on HTML files, so any HTML file, whether a report or a Reveal.js deck, can be served by GitHub as a real website. This was a bare-minimum version; the full topic would take a whole class.
- **Create a new repository**: use the `+` button or go to `github.com/new`.
  - The instructor starts demo repository names with a date. Names must be unique, the date lets you practise repeatedly, and the name becomes part of the website URL.
  - It must be **public** (private Pages requires payment). Add a **README** so the repository isn't empty.
  - Add a **license** so others know what they may do. MIT is for code: copy it freely, no warranty. Creative Commons licences are for prose and images.
- **Prepare the file**: make sure the slides are self-contained and open correctly, then rename the file `index.html`. A website's home page is always `index.html`.
- **Upload** `index.html` to the repository; the web upload avoids most Git commands.
- **Turn on Pages**: open Settings, then **Pages**, choose **Deploy from a branch**, branch `main`, folder root (not `docs`), and Save. Wait a few minutes while GitHub builds the site. Before that, clicking the file shows its source text, not the website.
- **Website URL**: `username.github.io/repository-name`, with `github.io` instead of `github.com`. Using the gear icon on the repository page, tick the option to show the Pages URL as a shortcut. The instructor's PyData Global 2025 LLM talk is published the same way.

### 23. Why share by URL, and work time

*02:04:16–02:09:34*

- **The full pipeline**: write in Quarto, interweaving code, prose and output (literate programming). Render to HTML or Reveal.js, make it self-contained, rename it `index.html`, put it on GitHub, and turn on Pages.
- **Why it matters**: a strong analysis with honest limitations is useless if you have no way to share it. A stable URL can go on a résumé, another website, or a QR code at a talk.
- **Building a portfolio**: over time, a GitHub profile full of repositories, some with website views, is how a computational portfolio grows.
- **Remaining ~30 minutes**: finish the slide assignment. Check the bibliography works, add an image with a caption, use bullets, and try speaker notes. Optionally, try deploying the deck as a website, with help available.

## Not reached in class

- [Peer Feedback](https://ehsanx.github.io/HDSx/weeks/week09-science-communication/comm04-peer-feedback.html)

## Code from class

No R command history or console capture was provided for this session. The code below is either spoken clearly in class or taken from the textbook where the class used it.

### Switching the starter to Reveal.js slides

Textbook: [Copy the Starter into Your A8 Folder](https://ehsanx.github.io/HDSx/weeks/week09-science-communication/comm03-revealjs-starter.html#copy-the-starter-into-your-a8-folder)

```yaml
format: revealjs          # the one change that turns a document into slides
slide-number: true        # show slide numbers
embed-resources: true     # put images, fonts and Reveal.js code inside one HTML file
```

The starter file already has these settings, plus a `bibliography:` line pointing three folders up (`../../../`) to the project root. Check the starter itself for the exact layout of the header.

### Rendering the deck from the terminal

Textbook: [Copy the Starter into Your A8 Folder](https://ehsanx.github.io/HDSx/weeks/week09-science-communication/comm03-revealjs-starter.html#copy-the-starter-into-your-a8-folder)

```bash
quarto render assignments/assignment08-communication/submission/slides.qmd
```

This is the textbook's command for the renamed `slides.qmd`. In class the copied file kept the name `starter-slides.qmd` and was rendered from VS Code (**Quarto: Render Document**). VS Code ran `quarto render` on the file's full path with `--to revealjs` added to force the slide format.

### Inserting images and captions

Textbook: [Add Evidence](https://ehsanx.github.io/HDSx/weeks/week09-science-communication/comm03-revealjs-starter.html#add-evidence)

```markdown
![](https://...image-address-copied-from-GitHub....png)   <!-- URL must end in the image extension -->

![This is the caption for the figure](../../../nhis1.png)  <!-- 3 folders up from submission/ to the project root -->
```

The textbook's example path is `![](../../assignment05-visualization/submission/corrected-plot.png)`, also relative to the A8 `submission/` folder.

### Smaller text, new slides, and lists

```markdown
## Limitations and next steps {.smaller}

- This is a bullet
- Here's another bullet
  - This is an indented bullet

1. Number one
2. Number two
5. Renders as 3. Markdown renumbers the list

## AI usage
```

Each `##` heading starts a new slide; `{.smaller}` shrinks the text on that slide only.

### Speaker notes

Textbook: [Speaker Notes](https://ehsanx.github.io/HDSx/weeks/week09-science-communication/comm03-revealjs-starter.html#speaker-notes)

```markdown
## Evidence

Slide content the audience sees.

::: {.notes}
Notes only you see in speaker view (press S).
:::
```

### What went wrong live

- **Broken image from a GitHub URL**: the first image address had a `.png` wrongly appended. After that was fixed, the rendered deck still showed a broken image. The cause was most likely that the already-open rendered file wasn't closed and reopened after re-rendering. Fix: close the deck, re-render, reopen. Make sure the copied URL ends in the image extension.
- **Copilot not responding**: when asked to fix the image, Copilot stalled. Its reply suggested it might not have internet access to check the URL, so it couldn't verify an online image.
- **Copilot autocompleting during teaching**: while the instructor typed the `::: {.notes}` div, Copilot kept filling it in, which hides the steps you're trying to learn.
- **PDF export and speaker view inside Codespaces**: neither opened in the Codespaces browser preview. Downloading the self-contained HTML file and opening it locally worked.

## Questions

- **Q:** (question inaudible) A student whose group membership had changed asked which project and submission counted for their group.
  **A:** Whatever the group submits is treated as its current, final work. Make sure every member knows where the project stands, and after submitting, message the TA on Canvas so the teaching team knows to go back and look.
- **Q:** (question inaudible) A student asked about problems or warnings showing up in VS Code after rendering.
  **A:** If the problems come from the generated output file, ignore them; there is almost nothing you can fix there, because everything comes from your source `.qmd`. Spell-checker flags can also be ignored.
- **Q:** (question partly inaudible) A student asked whether, and how much, to disclose AI use, since most people now use it.
  **A:** Be upfront and say where you used it, such as help with code or copy-editing and typos, while the thinking about variables was your own. It is almost expected, and leaving it out makes people assume you used it anyway. He compared it to conflict-of-interest disclosures in public health, which presenters state even when the answer is "none".

## Assignments

- [ ] [Assignment 8: Scientific Communication](https://ehsanx.github.io/HDSx/assignments/assignment08-communication/README.html): due the Monday after the Week 9 class, 4:00 PM. Build a 3–5 slide Reveal.js deck (`slides.qmd` and `slides.html`) or a structured outline, plus `plain-language-summary.md`, `peer-feedback.md`, `source-note.md` and `ai-use-note.md`, all in `assignments/assignment08-communication/submission/`. Submit your repository link on Canvas.
- [ ] Complete this week's peer review, including the Canvas Discussion exchange by the same Monday, 4:00 PM deadline.
- [ ] Final project: a recorded [presentation (narrated deck)](https://ehsanx.github.io/HDSx/milestones/m5-presentation/README.html); this week's slide work feeds into it.

## Textbook

- [Week 9: Communication of Scientific Findings](https://ehsanx.github.io/HDSx/weeks/week09-science-communication/): the week's overview and the starter slides the class worked from.
- [Why Communication Is KT: The Week 9 Task](https://ehsanx.github.io/HDSx/weeks/week09-science-communication/comm01-overview-and-goals.html#the-week-9-task): one audience, one question, one figure or table.
- [Claim, Evidence, Limitation](https://ehsanx.github.io/HDSx/weeks/week09-science-communication/comm02-claim-evidence-limitation.html): keeping limitations and source notes visible.
- [Why Communication Is KT: Match the Message to the Audience](https://ehsanx.github.io/HDSx/weeks/week09-science-communication/comm01-overview-and-goals.html#match-the-message-to-the-audience): writing for the general public.
- [Revealjs Starter: Copy the Starter into Your A8 Folder](https://ehsanx.github.io/HDSx/weeks/week09-science-communication/comm03-revealjs-starter.html#copy-the-starter-into-your-a8-folder): copying the starter and rendering it.
- [Revealjs Starter: Add a Source Note](https://ehsanx.github.io/HDSx/weeks/week09-science-communication/comm03-revealjs-starter.html#add-a-source-note): the bibliography citation on the starter's evidence slide.
- [Revealjs Starter: The Three-Slide Story](https://ehsanx.github.io/HDSx/weeks/week09-science-communication/comm03-revealjs-starter.html#the-three-slide-story): the question, evidence and limitation slides students filled in.
- [Revealjs Starter: Add Evidence](https://ehsanx.github.io/HDSx/weeks/week09-science-communication/comm03-revealjs-starter.html#add-evidence): inserting images with relative paths.
- [Assignment 8 Walkthrough: Accessibility Check](https://ehsanx.github.io/HDSx/weeks/week09-science-communication/comm05-assignment-a8-and-reference.html#accessibility-check): keeping slide text readable (the `.smaller` discussion).
- [Revealjs Starter: Speaker Notes](https://ehsanx.github.io/HDSx/weeks/week09-science-communication/comm03-revealjs-starter.html#speaker-notes): the notes div and speaker view.
- [Assignment 8: Scientific Communication](https://ehsanx.github.io/HDSx/assignments/assignment08-communication/README.html): the assignment the slides are for.

---

- prompt: prompt-notes.md @ 47ff9ea
- prompt-hash: d3f96f95a529
- model: claude-opus-5-5 (requested: opus)
- backend: claude
- inputs: transcript-plaud.md, materials.md
- generated: 2026-12-02
