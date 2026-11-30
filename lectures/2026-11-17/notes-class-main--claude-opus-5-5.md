# Quarto Reveal.js Slides: Communicating a Finding and Publishing It with GitHub Pages

Date: 2026-11-17

Instructor: Daniel Chen

## Summary

This session moved from writing Quarto *documents* to building Quarto *presentations*. It set up Assignment 8, the Week 9 scientific communication assignment, which feeds directly into the final project's recorded presentation. The instructor first explained why the course uses GitHub Codespaces and Copilot. Paying for AI subscriptions would cost each student roughly US$20 a month, and Codespaces with Copilot is currently the only free way to give everyone a real coding agent. He then described Quarto as a scientific and technical publishing system. From the same source it can produce HTML and PDF documents, Word files, dashboards, websites, books and slide decks. The course textbook and his own personal website are both built with Quarto.

The first half covered how to communicate a single finding:

- Pick one audience and one question.
- Show one visual, which can be a table, figure or dashboard output.
- Write a caption, and alt text if the work goes online.
- State the limitation honestly. BMI does not work for all bodies.
- Name the data source.
- Make every figure self-contained, so a screenshot shared out of context still carries its source and caveats.

Writing for the general public, with the most important finding first, is how the class shows it understands its own results. A recurring theme was that to guide an AI well you must know the right words: "Quarto", "Reveal.js", the documentation URL. Without them an AI can build a huge workaround for something a ten-character tag would fix.

The second half was hands-on with the starter slides, copied into the Assignment 8 `submission/` folder:

- Switching a document to slides with `format: revealjs`.
- Why `slide-number` and `embed-resources` matter.
- How the bibliography and relative paths work.
- Inserting images and captions.
- Making a new slide with `##`.
- Shrinking text with `{.smaller}`.
- Bullets and numbered lists.
- Speaker notes and speaker view.
- Rendering the same file to HTML or Typst PDF.

The session ended with the bare minimum for putting a self-contained HTML deck on the internet: rename it `index.html`, upload it to a new public GitHub repository, and turn on GitHub Pages. This is the start of a public portfolio. The last 30 minutes were set aside for groups to work on their Assignment 8 slides.

## Knowledge Points

### 1. Course tooling: Codespaces, Copilot and agents

- **GitHub Codespaces**: a computer in the cloud that runs VS Code in your browser.
  - The course uses it because, with Copilot, it is currently the only way to give every student free credits for "frontier" models such as Claude and GPT.
  - The alternative is asking each student to pay about US$20 (roughly CA$27–30) per month for a term, around $90 in total.
  - The instructor warned that this landscape changes monthly, and Codespaces' free offering may not exist a year from now.
- **Agentic coding harness / coding agent**: an AI tool that can read your files and *modify your work directly*, not just suggest code.
  - You can ask follow-up questions while you code, and it already has the context of your code.
  - **Caution:** be careful what code and files are in your workspace, because the agent can read them.
- **Local models**: you can run a model on your own computer, but results depend heavily on your hardware. Small local models perform noticeably worse.

### 2. Quarto as a publishing system

- **Quarto**: a "scientific and technical publishing system". You write prose, R or Python code, and code output in one file (a `.qmd`, Quarto markdown document), and Quarto renders it into a finished product.
  - The course textbook is a Quarto book, and each chapter is a Quarto document.
  - The instructor's personal website is also built with Quarto.
- **Literate programming**: interweaving prose, code and code output in one document. This is why the course uses Quarto: to talk about results, you need the code and its output together.
- **Output formats Quarto can produce**:
  - Documents: HTML and PDF, which is what homework has used so far. Microsoft Word is also possible, since some publishers only accept Word, and template files can enforce required fonts and header colours.
  - Dashboards, with real buttons and widgets.
  - Websites and books.
  - Presentations: Reveal.js HTML slides, or PowerPoint. Don't expect PowerPoint's fancy animations from Quarto output.
- **Why not PowerPoint for technical talks**: when slides show R code and its output, every change means copying and pasting into PowerPoint again. Quarto regenerates everything from the code.
- **Portfolio**: websites, presentations and documents built this way can live at a public URL. You can put them on a résumé, share them with anyone, or turn them into a QR code. The same tools work for non-data projects, even a cooking blog.

### 3. Prompting well means knowing the right words

- **Know your tool stack's names**: "Make me a presentation" may lead an AI to build with a whole tool stack you don't understand. Saying "I am making a Quarto Reveal.js presentation, here is the link to the documentation" gets far better results.
- **Give the AI the documentation URL**, or the tool's GitHub repository if the website is blocked. Don't assume it knows what you're talking about. This *is* what good prompting looks like.
- **Cautionary example**: a student wanted slightly smaller text on one slide. They didn't know about the `.smaller` class, so the AI rewrote how Quarto exports the whole slide deck. The real fix was fewer than ten characters.
- **You remain responsible for your work**, AI or not. When AI fixes something, treat it as a learning opportunity, and be able to recognise what it changed and why.
- **Read error messages**: they often contain the context needed to fix the problem. Copying the entire message to the AI is a good start.

### 4. Communicating one finding

Textbook: [Why Communication Is KT](https://ehsanx.github.io/HDSx/weeks/week09-science-communication/comm01-overview-and-goals.html), [Claim, Evidence, Limitation](https://ehsanx.github.io/HDSx/weeks/week09-science-communication/comm02-claim-evidence-limitation.html)

- **One thing, done well**: identify one audience and one question, and answer it with one visual component: a table, figure or dashboard output.
  - This extends the dashboard idea from earlier weeks: make it useful to *one* person for *one* specific question.
- **Caption / blurb**: in research writing every table or figure needs text saying what it shows and pointing out anything interesting. Annotations on a figure can make it even clearer.
- **Alt text (alternative text)**: the description a screen reader reads aloud to someone who cannot see the image.
  - For web communication you may write two descriptions: a caption for sighted readers, and a detailed alt text.
  - Quarto supports alt text.
  - The instructor's example was a screenshot of text. He asked Claude to transcribe the image text into the alt text so a screen reader could read it.
- **Limitations, stated up front**: don't hide a big caveat behind fancy wording, even if what you say is technically true.
  - **Example:** BMI doesn't work for all bodies. Athletes weigh more, so their BMI says little about their fitness.
  - Limitations also decide how far you can generalise to a larger population.
- **Source note**: always say where the data came from.
- **The screenshot test**: if someone screenshots your figure and posts it on social media, perhaps with themselves green-screened over it, does the image alone carry the context? That means what it shows, where the data came from, and its limitation. Self-contained figures are harder to misconstrue.
- **Figures and tables get read; prose often doesn't**: in journal clubs people often go straight to Figure 1 and Table 1, and only search the text for more detail. Put your effort into self-contained figures and captions.
- **Audience for this course: the general public**.
  - You are effectively the general public for your own dataset, since most students hadn't used NHANES before.
  - Explaining simply shows understanding. Jargon from someone new to a topic hides whether they understand it, and misused jargon shows they don't.
- **Most important finding first**: write as if every reader is a policymaker or busy executive. Put the key findings, *including limitations*, at the top, with detail afterwards. Recipe websites are the counter-example: they bury the recipe because they need text to claim copyright.

### 5. From document to Reveal.js slide deck

Textbook: [Revealjs Starter](https://ehsanx.github.io/HDSx/weeks/week09-science-communication/comm03-revealjs-starter.html)

- **Reveal.js**: a JavaScript library for HTML slide presentations. It is not part of Quarto itself; Quarto builds on top of it, so you write slides in the same Markdown you already use.
- **YAML header**: the settings block at the top of a `.qmd` file, holding things like title, author and format.
- **`format:` line**: decides the output. Changing it to `revealjs` turns a document into slides, about a two-word change.
- **`slide-number: true`**: always put slide numbers on your slides.
  - Audiences can ask "can you go to slide 23?"
  - In full-screen mode you can type a number and press Enter to jump to that slide, in Reveal.js and also in PowerPoint and Google Slides.
  - For high-stakes talks, the instructor prints numbered thumbnails of all slides so he can jump straight to the right one when answering questions.
- **`embed-resources: true`**: stores everything in *one* output HTML file. That includes the Reveal.js JavaScript, fonts, colour palette and generated images.
  - You can email that single file and it opens correctly in a browser.
  - Without it, you get a separate folder of supporting files. The HTML file alone then shows a plain, unstyled webpage, a bit like a PowerPoint that has to be unzipped with a separate images folder.
  - A single file also makes publishing to GitHub Pages easy.
- **Reveal.js output is still an `.html` file**, but it differs from the regular HTML document format. It is the same content shown a different way.
- **Rendering**: Command Palette (Cmd+Shift+P), then **Quarto: Render Document**. The button now offers "Render to Reveal.js" because it reads the `format:` in the YAML header.
  - Behind the scenes VS Code runs `quarto render <path-to-file> --to revealjs` in the terminal, and you can type it yourself.
  - Compare `--to html`, `--to pdf` and `--to typst`.
- **Slide-deck viewer features**, from the hamburger menu at the bottom left:
  - Slide overview of all slides.
  - Tools, including speaker view and PDF export mode.
  - Slide numbers appear at the bottom right.

### 6. Bibliographies and citations

- **Reference / bibliography file**: a plain-text file of citation metadata (authors, title, year…), for example as exported from Zotero, a citation manager.
- **The YAML header links to the bibliography file**. In the starter it sits in the main project folder, reached with a relative path (see section 7).
- **Cite in the text with a short key**. The starter cites `@cdc-nhanes`.
  - It renders as an author–year link, and hovering shows the full citation.
  - You don't type the full reference yourself.
- **Switch citation styles on the fly** (APA, Chicago, MLA…) by pointing Quarto at a citation style file. Formatting is handled for you, including periods, initials and spacing. Content errors are still yours, such as a missing year.
- **Why it matters**: thesis committees often nitpick hand-typed citations in Word documents. Generated bibliographies avoid that whole class of errors.
- **Reference list placement**: Quarto prints the references at the end. By default it lists only the works you actually cited, and an option forces all entries. In slides, add a mostly empty final slide so the references have somewhere to go.

### 7. Relative paths

- **Working directory / starting point**: when Quarto renders a file, it looks for other files starting from *the folder that file is in*.
- **`../`**: means "go one folder up". From the Assignment 8 `submission/` folder:
  - `../` is the `assignment08-communication` folder.
  - `../../` is the `assignments` folder.
  - `../../../` is the main project folder, where the bibliography file and the instructor's `nhis1.png` live.
- **"Bibliography file not found"** (or a missing image) almost always means the combination of dots is wrong for where the file actually is.
- **VS Code "Copy Relative Path"** gives the path *from the project root*, not from your slide file. Convert it by adding the right number of `../` at the front. **Copy Path** gives the full absolute path.
- **When asking an AI**: you may need to tell it to use the `.qmd` file's folder as the starting point for paths.

### 8. Images, captions and slide formatting

- **Markdown image syntax**: `![caption](path-or-URL)`.
  - The `!` marks it as an image rather than a link.
  - Text in the square brackets becomes the figure caption.
- **Three ways to point to an image**:
  1. A relative path from your slide file.
  2. A full path.
  3. A URL to an image already pushed to GitHub. On GitHub, open the image, right-click it, and choose **Copy image address**. The URL should end in the image extension, such as `.png`.
- **Placeholder images**: placekitten.com returns an image of any size you request, for example 300×200. In class this did not work as a Markdown image (see below).
- **Tables can be saved as images**: table packages produce output that ends up as an image.
- **New slide = `##`**: a level-2 Markdown heading starts a new slide. `#` is the biggest heading level. There is no "new slide" button.
- **`{.smaller}`**: added after a slide's `##` title, it shrinks that slide's text (the instructor's recollection: to about 80%). It can also be set for the whole deck in the YAML.
  - **Avoid it when you can**: it is hard to read from the back of a large room.
  - Going smaller still needs custom CSS, which is rarely a good idea. Quarto's defaults are chosen to stay readable.
- **Bullets**: use `-` or `*`, indent for sub-bullets.
- **Numbered lists**: Markdown renumbers automatically. Items typed as 1, 2, 5 render as 1, 2, 3, which makes rearranging easy. The instructor still tidies the numbers himself.

### 9. Speaker notes and speaker view

- **Speaker notes**: put a `::: {.notes}` … `:::` block inside a slide.
  - Technically this is a Markdown "div" with the class `notes`.
  - The notes do *not* appear on the rendered slide.
- **Speaker view**: open it with **S** or from the hamburger menu. It shows:
  - The current and next slide.
  - A clock and timer.
  - Your notes.
  - Several layouts.
  - Useful with two screens, or when recording the final presentation.
- **Codespaces limitation**: speaker view and PDF export may not work inside Codespaces. Download the HTML file and open it locally.
- **Instructor's style**: he keeps minimal text on slides and uses the slide itself as his cue. Writing full notes or scripts is fine if you need them.
- The textbook adds that speaker notes are not a place to hide essential limitations. Keep those on the slide or in a visible caption ([Speaker Notes](https://ehsanx.github.io/HDSx/weeks/week09-science-communication/comm03-revealjs-starter.html#speaker-notes)).

### 10. One source, many outputs

- **Same `.qmd`, different format**: rendering the slide file as HTML gives a normal scrolling report, where each `##` slide title becomes a section heading. Rendering as Typst gives a PDF document.
- **Your mileage will vary**: slides and documents serve different audiences. A textbook chapter with long sections won't fit on slides.
- **PDF of slides**: Reveal.js PDF export mode, then print to PDF, gives one slide per page. One statistics instructor shares his slides with students this way.
- **Trade-off**: interactive elements (drop-downs, scrollable maps) only work in HTML, because a browser can run them. A PDF is static. This is a big reason data science talks use HTML slide decks.

### 11. Publishing an HTML file with GitHub Pages

- **Any HTML file can become a website**, whether a report or a Reveal.js deck.
- **`index.html`**: the file a web server looks for as a site's home page. Every site's front page is an `index.html`.
- **Steps**:
  1. Check the deck is self-contained (`embed-resources: true`), and open it to confirm it looks right.
  2. Rename it to `index.html`.
  3. Create a new repository: the **+** button on GitHub, or go straight to github.com/new.
     - The instructor starts demo repository names with a date, so each is unique and he can repeat a practice on different days without inventing new names.
     - The name becomes part of the website URL.
     - The repository must be **public**, since private Pages requires a paid account.
     - Add a README so it isn't empty.
     - Add a license.
  4. Upload `index.html`. Uploading through the website avoids most Git commands.
  5. **Settings → Pages**: choose "Deploy from a branch", branch `main`, folder `/ (root)`, not `docs`. Then **Save**.
  6. Wait a few minutes while GitHub builds the site. Before that, clicking the file shows the code that makes the website, not the website itself.
  7. Optional: in the repository's **About** section (gear icon), tick the option to use the GitHub Pages website, which puts a shortcut link on the repo page.
- **Site URL format**: `<username>.github.io/<repository-name>`, which is `github.io` rather than `github.com`.
- **Licenses**:
  - **MIT**: for code. Anyone may copy and use it, and you aren't liable if it breaks something.
  - **Creative Commons**: for prose, text and images. A public licence anyone can use.
  - A license tells visitors what they may do with your public work.
- **Portfolio**: each repository can be its own website. The instructor hosts his conference talks this way.

### 12. Disclosing AI use

- Be upfront about where you used AI, for example "help with the code" or "copy-editing and typos". It is now almost expected. If you don't mention it at all, the instructor will assume you used it anyway.
- Treat it like the conflict-of-interest disclosure at the start of public health talks: you state it even when the answer is "none".

## Code from class

No R was run this session. The code below is Quarto YAML and Markdown spoken through in class, plus the render command shown in the terminal.

### Turning the document into a Reveal.js deck

Textbook: [Copy the Starter into Your A8 Folder](https://ehsanx.github.io/HDSx/weeks/week09-science-communication/comm03-revealjs-starter.html#copy-the-starter-into-your-a8-folder)

The class copied `starter-slides.qmd` from `assignments/assignment08-communication/` into `assignments/assignment08-communication/submission/`. In class the instructor kept the name `starter-slides.qmd`. The textbook says to **rename the copy `slides.qmd`**, which is the file name Assignment 8 requires, and never to edit or render the original template.

Key YAML settings discussed (the starter also links a bibliography file in the main project folder):

```yaml
format:
  revealjs:
    slide-number: true      # show slide numbers so people can refer to and jump to slides
    embed-resources: true   # put fonts, JS, CSS and images into ONE html file
```

Rendering. The VS Code "Quarto: Render Document" command runs a command of this form, and the textbook gives this one for the renamed file:

```bash
quarto render assignments/assignment08-communication/submission/slides.qmd
```

In class the terminal also showed `--to revealjs` appended. That forces Reveal.js output; compare `--to html`, `--to typst`, `--to pdf`.

### Citing the data source

Textbook: [Add a Source Note](https://ehsanx.github.io/HDSx/weeks/week09-science-communication/comm03-revealjs-starter.html#add-a-source-note)

```markdown
@cdc-nhanes   <!-- citation key from the bibliography file; renders as an author–year link -->
```

### Inserting an image with a caption

Textbook: [Add Evidence](https://ehsanx.github.io/HDSx/weeks/week09-science-communication/comm03-revealjs-starter.html#add-evidence)

```markdown
![Caption text goes here](../../../nhis1.png)   <!-- from submission/ up 3 folders to the project root -->
```

The image can also be given as a full URL copied with **Copy image address** from GitHub. The URL must end in the image extension, such as `.png`. The textbook's own example points at an Assignment 5 figure:

```markdown
![](../../assignment05-visualization/submission/corrected-plot.png)
```

### New slides, smaller text, lists

```markdown
## Limitations and next steps {.smaller}   <!-- ## starts a new slide; .smaller shrinks its text -->

- This is a bullet
- Here's another bullet
  - This is an indented bullet

1. One
2. Two
5. Five   <!-- renders as 3: Markdown renumbers automatically -->
```

### Speaker notes

```markdown
## Evidence

::: {.notes}
These notes appear only in speaker view (press S), not on the slide.
:::
```

### What went wrong live

- **Placeholder image wouldn't display**: the placekitten.com link did not work as a Markdown image. The instructor's diagnosis was that the URL needs to end in an image extension such as `.png`. He switched to a real image already in a GitHub repository, copied with **Copy image address**, and also downloaded the image into the project root as `nhis1.png` and referenced it with `../../../`.
- **Image still "missing" after fixing the path**: the old rendered deck was still open in the browser, so the instructor was looking at a stale copy, not the new render. **Fix:** close the rendered file, re-render, then reopen it.
- **Copilot chat wouldn't send**: Copilot stopped responding mid-demo and later seemed to suggest it had no internet access. It started working again without a clear cause.
- **Copilot autocompleting during teaching**: while the instructor typed the `::: {.notes}` block, Copilot kept inserting suggestions. He noted this is why autocomplete is bad for learning: it does the work for you.
- **PDF export and speaker view inside Codespaces**: these didn't work in the Codespaces preview. **Fix:** download the self-contained HTML file and open it locally.

## Questions

- **Q:** A student explained that their group membership had shifted and they only had their old groups' work. Whose project should they submit?
  **A:** Whatever you submit is treated as the group's final product. Make sure everyone in the group knows where the project is. After submitting, message the TAs through Canvas so they know to go back and look.
- **Q:** VS Code's Problems panel shows warnings from the generated output file. Should these be fixed?
  **A:** Ignore problems reported in the generated file. You can't fix them there, because everything comes from your `.qmd` source. Spell-checker flags can also be ignored.
- **Q:** How do I put my figure into the slide? (asked while filling in the starter)
  **A:** For now, just write the wording on the slide. The instructor showed how to insert images right afterwards (see Knowledge Point 8).
- **Q:** A student asked about the AI-use note: is it a problem to say you used AI?
  **A:** You won't lose points for using it. Be upfront about where you used it, for example help with code or copy-editing typos. It's almost expected, like the conflict-of-interest disclosure at public health talks.
- **Q:** Is the image showing up for anyone else, or is it broken for everyone? (the instructor checking with the class during the image demo)
  **A:** The cause turned out to be the stale, still-open rendered file. Close it, re-render and reopen.

## Assignments

- [ ] **Assignment 8: Scientific Communication**, due the Monday after the Week 9 class, 4:00 PM (per the textbook). Put all files in `assignments/assignment08-communication/submission/`.
  - `slides.qmd`, a copy of the starter renamed, or `slide-outline.qmd`.
  - The rendered `slides.html` or `slide-outline.html`.
  - `plain-language-summary.md`, 150–250 words.
  - `peer-feedback.md`.
  - `source-note.md`.
  - `ai-use-note.md`.
  - Submit your GitHub repository link on Canvas after committing and syncing.
- [ ] In class: fill out the starter slides for your group project.
  - Audience, question, why it matters.
  - Evidence: one image from a previous homework, with a caption.
  - Source note and bibliography, rendering correctly.
  - Limitation.
  - Optionally, speaker notes.
- [ ] Peer review / feedback exchange this week. Per the textbook, the Canvas Discussion exchange is also due the Monday after the Week 9 class, 4:00 PM.
- [ ] Optional: publish your deck as a GitHub Pages site (rename it to `index.html`). The instructor offered help debugging this in class.

## Textbook

- [Week 9: Why Communication Is KT](https://ehsanx.github.io/HDSx/weeks/week09-science-communication/comm01-overview-and-goals.html): the one-audience, one-question, one-visual task and writing for the audience.
- [Week 9: Claim, Evidence, Limitation](https://ehsanx.github.io/HDSx/weeks/week09-science-communication/comm02-claim-evidence-limitation.html): the BMI limitation and stating caveats and source notes up front.
- [Week 9: Revealjs Starter](https://ehsanx.github.io/HDSx/weeks/week09-science-communication/comm03-revealjs-starter.html): copying the starter into `submission/`, rendering, adding images with relative paths, the `@cdc-nhanes` source note, and speaker notes.
- [Assignment 8: Scientific Communication](https://ehsanx.github.io/HDSx/assignments/assignment08-communication/README.html): the assignment the in-class slide work feeds into.

---

- prompt: prompt-notes.md @ fae1d38
- prompt-hash: 6b9690e1e746
- model: claude-opus-5-5 (requested: opus)
- backend: claude
- inputs: transcript-plaud.md, materials.md
- generated: 2026-11-26
