# Quarto Reveal.js slides, scientific communication, and publishing Assignment 8

Date: 2026-11-17

Instructor: Daniel Chen

## Summary

This session connected the course’s data-analysis work to communication: students were expected to turn one prior result into a short audience-facing product. The main assignment was Assignment 8, where students take a figure, table, or dashboard output from earlier work and present it to one audience with one clear question, one piece of evidence, one limitation, and one source note. The instructor framed this as knowledge translation: the same result can be presented in different ways depending on whether the audience is the general public, a policymaker, a patient, or a technical expert.

The technical focus was Quarto and Reveal.js. Quarto is a scientific and technical publishing system that renders a `.qmd` file into different outputs, including HTML documents, PDFs, Word documents, and Reveal.js slide decks. Reveal.js is a JavaScript slide-deck library; Quarto can build slides on top of it. The class worked from the Assignment 8 starter file, changed or checked the YAML header so the document renders as a Reveal.js deck, added slide numbers, embedded resources, inserted images, discussed captions and source notes, and used hidden speaker notes.

The session also covered publishing. Because Reveal.js output is still an HTML file, a self-contained slide deck can be renamed to `index.html`, pushed to a GitHub repository, and served by GitHub Pages. This makes the presentation available at a public URL such as `username.github.io/repository-name`, which is useful for portfolios and for the later narrated final presentation.

By the end, students should be able to render a Quarto slide deck, debug image and path problems, add visible limitations and source notes, keep the deck self-contained, and deploy it as a simple website.

## Knowledge Points

### 1. Quarto, Reveal.js, and rendering slide decks

- **Quarto**: a scientific and technical publishing system. It lets you combine prose, code, code output, figures, and citations in one document and render it to several formats.
- **QMD file**: a Quarto document file. Homework assignments are typically submitted as `.qmd` files plus rendered output.
- **YAML header**: the configuration block at the top of a Quarto document. It controls settings such as the output format, bibliography file, and Reveal.js options.
- **Reveal.js**: a JavaScript library for making slide presentations. Quarto uses Reveal.js when the output format is set to slides.
- **`format: revealjs`**: the Quarto setting that turns a `.qmd` document into a Reveal.js slide deck. The rendered file is still an HTML file, but it behaves like a presentation rather than a scrolling document.
- **`slide-number: true`**: a Reveal.js option that shows slide numbers. The instructor recommended this strongly because it makes it easier for the audience or instructor to say “go to slide 43” during questions.
- **`embed-resources: true`**: a Quarto setting that puts the CSS, JavaScript, fonts, and generated images into one self-contained HTML file. This is important when emailing the deck or publishing it to GitHub Pages, because the single file works without a folder of extra assets.
- **Render command**: the class rendered the slides from VS Code using the command palette, typically `Command + Shift + P` on the instructor’s setup, then searching for the Quarto render command. The underlying terminal command is `quarto render`.
- **Slides are created with Markdown headings**: in the Quarto/Reveal.js workflow discussed in class, each `##` heading becomes a new slide. There is no special “new slide” button; you add a new level-2 heading.
- **Smaller text on a slide**: the instructor described adding a `.smaller` class to a slide title, such as a `{ : .smaller }` attribute on the heading, when a slide has too much text. He cautioned that smaller text can become hard to read in a large room, so it should be used only when necessary.
- **Speaker notes**: Quarto/Reveal.js supports hidden presenter notes using a special notes block, described in class as a “three colon” block labelled `notes`. The notes do not appear on the audience slide, but they appear in speaker view.
- **Speaker view**: a separate view for the presenter that shows the current slide, the next slide, a clock or timer, and the hidden notes. It can be opened from the Reveal.js menu or with the `S` keyboard shortcut.
- **PDF export from Reveal.js**: Reveal.js has a PDF export mode that can print each slide as a PDF page. This is useful when you need a static handout, but interactive HTML visualizations will not remain interactive in a PDF.
- **Same source, different formats**: the same Quarto content can be rendered as a normal HTML document, a PDF, or a Reveal.js slide deck. The instructor noted that slide decks and linear documents are not always interchangeable: a dense document section may not make a good slide.

### 2. Communicating one scientific result

- **One-result communication**: the Week 9 goal is to communicate one finding clearly, not to make a large presentation. The course materials describe the target as one audience, one question, one figure/table/dashboard output, one plain-language takeaway, one limitation, and one source note.
- **Claim-evidence-limitation**: every communication product should keep three pieces together:
  - **Claim**: what you want the audience to understand.
  - **Evidence**: the plot, table, dashboard output, code result, or citation that supports the claim.
  - **Limitation**: what the evidence cannot prove.
- **Audience matters**: the same data can be presented differently for experts, policymakers, patients, or the general public. For this class, the default audience is the general public, partly because students may not already know the dataset and partly because plain writing forces simplification.
- **Plain-language takeaway**: write the main result in language a non-expert can understand. The instructor recommended putting the most important findings, including important limitations, near the top rather than burying them.
- **Visible limitation**: limitations should not be hidden in tiny text or speaker notes only. For the NHANES classroom example, the course materials emphasize that the comparison is descriptive and unweighted, so students should not turn it into a causal claim.
- **BMI limitation example**: the instructor used BMI as an example of a measure that does not work equally well for all bodies. For example, athletic people may have higher body mass for reasons that BMI does not capture, so BMI may be a poor marker for fitness in those subgroups.
- **Source note**: when using data, say where it came from. For the classroom NHANES example, the source note can say the data are a prepared classroom snapshot derived from CDC/NCHS NHANES public-use data and that the results are descriptive and unweighted.
- **Self-contained figures**: figures and captions should contain enough context that someone who only sees a screenshot can understand what is happening, where the data came from, and what important caveats exist. This matters because images are often shared out of context on social media.
- **Figure caption**: a short piece of text explaining the figure for a normally sighted reader.
- **Alt text**: alternative text for a figure, intended for screen readers and accessibility. It may describe the figure in more detail than a normal caption, especially if the figure is a screenshot or complex image.
- **AI use**: AI can help simplify wording, draft speaker notes, or suggest slide order. The instructor warned that AI must not invent sources, make results sound stronger than the code supports, or remove limitations. Students should document AI use and verify that the simplified text still matches the evidence.

### 3. File paths, images, and bibliography files

- **Working directory**: Quarto looks for files relative to the folder where the `.qmd` file is located. This is why paths can break when a file is copied into a new folder.
- **Relative path**: a path written relative to the current file’s location, rather than a full absolute path.
- **`../`**: one folder up from the current folder. For example, from `submission/`, `../` goes to the assignment folder; another `../` goes to `assignments/`.
- **Bibliography path**: the starter deck links to a bibliography file using a relative path. If Quarto says the bibliography file cannot be found, the path usually has the wrong number of `../` steps or points to the wrong folder.
- **Image paths**: an image can be referenced in several ways:
  - a local file next to the slide deck;
  - a relative path back to an earlier assignment folder;
  - a direct GitHub URL to an image that has been committed and pushed.
- **Markdown image syntax**: Markdown displays an image with `![](...)`. The text inside the square brackets can be a caption or alt text.
  - `![](image.png)` inserts the image.
  - `![Caption](image.png)` inserts the image with a caption.
- **Direct image URL**: if the image is already on GitHub, use the direct image address, not a download-page link. The URL should end in the actual image extension, such as `.png` or `.jpg`.
- **Placeholder images**: the instructor mentioned `placekitten.com` as a quick way to get a placeholder image with specific dimensions, useful when checking layout before the real figure is ready.
- **Self-contained HTML**: when `embed-resources: true` is set, images and other resources are embedded in the HTML output. This makes the file easier to email, publish, and share.

### 4. Publishing a slide deck with GitHub Pages

- **GitHub Pages**: GitHub’s static website hosting system. It can serve files from a public repository as a website.
- **`index.html`**: the default home-page file for many web servers and hosting systems. When a browser requests a website, it often looks for `index.html` first.
- **Publishing workflow shown in class**:
  1. Make sure the Quarto HTML output is self-contained.
  2. Open it in a browser and confirm it works.
  3. Rename the file to `index.html`.
  4. Create a public GitHub repository.
  5. Upload `index.html` to the root of the repository.
  6. In GitHub repository settings, go to Pages.
  7. Set Pages to deploy from the `main` branch, `/ (root)`.
  8. Save and wait for GitHub Pages to build.
- **GitHub Pages URL**: the basic format is `username.github.io/repository-name`. The repository name therefore matters because it becomes part of the public URL.
- **Licenses**: when publishing code publicly, the instructor suggested adding a license so others know what they may do. He mentioned the MIT license for code and Creative Commons licenses for non-code material such as text or images.
- **Portfolio use**: each repository can become a small website. Over time, students can build a portfolio of analyses, slides, and reports by linking to public GitHub Pages URLs instead of emailing files.

### 5. Working with AI assistants effectively

- **Know the tool names**: the instructor stressed that knowing the ecosystem matters. For example, instead of asking AI to “make a presentation,” a student can say they are making a Quarto Reveal.js presentation and provide the relevant documentation.
- **Give AI documentation**: when asking Copilot, ChatGPT, or Claude for help, include the relevant documentation page, GitHub repository, or exact error message. This often prevents AI from producing a complicated “Rube Goldberg” workaround when a small setting would solve the problem.
- **Check proposed fixes**: even if Copilot proposes a working fix, students should still understand what is happening. The course goal is to read, check, and guide code, not blindly accept it.
- **AI limitations in the environment**: during the live image debugging, the instructor suspected Copilot might not have internet access to verify an external image URL. This does not mean the image code was wrong; it means the assistant may not be able to check external resources.
- **Document AI use**: Assignment 8 includes an `ai-use-note.md` file. Students should say what AI helped with, what they changed, and how they checked the claim against the evidence.

## Code from class

### Setting up and rendering the Assignment 8 slide starter

Textbook: [Revealjs Starter](https://ehsanx.github.io/HDSx/weeks/week09-science-communication/comm03-revealjs-starter.html)

```bash
quarto render assignments/assignment08-communication/submission/slides.qmd
```

The class started from `starter-slides.qmd`, copied it into the Assignment 8 submission folder, renamed it to `slides.qmd`, and rendered it. In VS Code, this can be done through the Quarto render command in the command palette; in the terminal, the underlying command is `quarto render`.

### YAML settings for the class slide deck

```yaml
format: revealjs
slide-number: true
embed-resources: true
```

These settings were highlighted in the starter deck. `format: revealjs` makes the document render as a slide deck. `slide-number: true` makes it easier to refer to specific slides during discussion. `embed-resources: true` keeps fonts, scripts, and generated images inside one HTML file.

### Referencing a figure in the slide deck

Textbook: [Revealjs Starter](https://ehsanx.github.io/HDSx/weeks/week09-science-communication/comm03-revealjs-starter.html)

```markdown
![](../../assignment05-visualization/submission/corrected-plot.png)
![](corrected-plot.png)
```

The first example shows a relative path from the Assignment 8 submission folder back into an earlier assignment folder. The second example shows a simpler path if the image has been copied next to the slide deck. If the image is already committed to GitHub, it can also be referenced by a direct URL that ends in the image file extension, such as `.png`.

Figure captions go in the square brackets of the Markdown image syntax, for example `![Figure caption](image.png)`.

### What went wrong live

- **Broken image in the rendered slide deck**: the instructor tried to insert an image, but the rendered slide showed a broken link. One problem was using a URL that did not behave as a direct image address. The fix was to use a URL that actually ends in the image extension, such as `.png`, or to use a correct local relative path.
- **Copilot could not verify the external image**: when asked to fix the image, Copilot appeared unable to confirm the external image was reachable. The instructor suggested that Copilot may not have had internet access for that check. The practical fix was to manually obtain the correct image URL from GitHub or use a local file path.
- **Stale rendered HTML preview**: after fixing the image path, the slide deck still did not look right because the instructor had not closed the previously rendered document before reopening it. The rendered output is a new file; opening the old preview can make it look as though the new changes did not work. The fix was to close the old preview and open the newly rendered file.
- **Relative-path confusion for images and bibliography files**: the instructor warned that if Quarto cannot find the bibliography file, the problem is usually the path. Count how many folders up you need to go from the folder containing the `.qmd` file. For example, from a `submission/` folder, one `../` goes to the assignment folder, another `../` goes to `assignments/`, and another may reach the project root where the bibliography file lives.

## Questions

- **Q:** A student described their group project as out of sync, saying they only had old group repositories and a newer one they were unsure about.

  **A:** The instructor said to treat the submitted repository as the current working project and make sure the whole group knows which repository is the official one. When the work is submitted, message the TAs through Canvas so they know to go back and look. Problems in generated files should be traced back to the source files; if the source is correct, the generated output is what matters.

- **Q:** A student asked whether Copilot was broken for everyone because the image still would not show.

  **A:** The instructor first said it might be that Copilot did not have internet access to check the external image, but then realized the immediate issue was that he had not closed the old rendered document before opening the new one. The image issue was resolved by using a correct direct image URL or local relative path and reopening the newly rendered file.

## Assignments

- [ ] **Due Monday after Week 9 class, 4:00 PM — Assignment 8 submission folder**: create or use `assignments/assignment08-communication/submission/` and place the required files there.
- [ ] **Due Monday after Week 9 class, 4:00 PM — slide deck or outline**: copy the starter into the submission folder and rename it to `slides.qmd`, or use the outline option and name the file `slide-outline.qmd`. Include 3–5 slides or sections covering context, evidence, takeaway, limitation, and next step.
- [ ] **Due Monday after Week 9 class, 4:00 PM — evidence and communication**: insert one figure, table, or dashboard output from prior work. Include a visible caption, source note, and limitation. Do not hide the limitation only in speaker notes.
- [ ] **Due Monday after Week 9 class, 4:00 PM — rendered output**: render the slide deck or outline and commit the rendered HTML file, such as `slides.html` or `slide-outline.html`.
- [ ] **Due Monday after Week 9 class, 4:00 PM — plain-language summary**: write `plain-language-summary.md`, 150–250 words, for the intended audience. Include who the audience is, what the main result says, what it does not prove, and what follow-up action or conversation it supports.
- [ ] **Due Monday after Week 9 class, 4:00 PM — peer feedback**: complete the in-studio partner review early enough to make at least one revision, and complete the Canvas discussion exchange by the deadline. Record the feedback and the revision in `peer-feedback.md`.
- [ ] **Due Monday after Week 9 class, 4:00 PM — source note and AI-use note**: add `source-note.md` naming the dataset or source, and `ai-use-note.md` describing what AI helped with, what you changed, and how you checked the claim against the evidence. If AI was not used, say so.
- [ ] **Optional practice — GitHub Pages**: save a self-contained version of the deck as `index.html`, upload it to a public GitHub repository, enable GitHub Pages from the `main` branch root, and share the resulting `username.github.io/repository-name` URL.

## Textbook

- [Week 9: Communication of Scientific Findings](https://ehsanx.github.io/HDSx/weeks/week09-science-communication/): used for the overall week framework: turning one prior result into a short communication product, with required, draft, and optional outputs.
- [Why Communication Is KT](https://ehsanx.github.io/HDSx/weeks/week09-science-communication/comm01-overview-and-goals.html): used for matching the message to the audience, reusing earlier artifacts, keeping claims small, and thinking about AI use.
- [Claim, Evidence, Limitation](https://ehsanx.github.io/HDSx/weeks/week09-science-communication/comm02-claim-evidence-limitation.html): used for the claim-evidence-limitation pattern, plain-language revision, source notes, and visible limitations.
- [Revealjs Starter](https://ehsanx.github.io/HDSx/weeks/week09-science-communication/comm03-revealjs-starter.html): used for copying the starter into the submission folder, rendering the deck, adding evidence images with relative paths, and using speaker notes.
- [Assignment 8 Walkthrough](https://ehsanx.github.io/HDSx/weeks/week09-science-communication/comm05-assignment-a8-and-reference.html): used for the six required Assignment 8 files, the due date, reproducibility checks, and accessibility checks.
- [Assignment 8: Scientific Communication](https://ehsanx.github.io/HDSx/assignments/assignment08-communication/README.html): used for the exact submission folder, required files, AI-use expectations, submission route, and grading checklist.

---

- prompt: prompt-notes.md @ fae1d38
- prompt-hash: 6b9690e1e746
- model: qwen3.8-27b-sglang (requested: qwen3.8-27b-sglang)
- backend: local (SGLang)
- inputs: transcript-plaud.md, materials.md
- generated: 2026-11-26
