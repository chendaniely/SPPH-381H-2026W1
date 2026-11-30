# Scientific Communication with Quarto Presentations and GitHub Pages

Date: 2026-11-17

Instructor: Daniel Chen

## Summary

This session introduced Quarto as a scientific publishing system specifically for creating audience-facing knowledge translation (KT) products: slide presentations. The instructor emphasized that effective communication in public health requires tailoring content to a specific audience, clearly stating a claim, providing visual evidence, and explicitly noting limitations. Students learned how to transform a standard Quarto document into a reveal.js slide deck by modifying the YAML header, embedding resources to create a self-contained HTML file, and managing bibliographic references.

The practical component covered the mechanics of building a presentation in Quarto, including inserting images with captions, adjusting slide-specific font sizes, using markdown features like automatic numbering, and writing hidden speaker notes. The session concluded with a complete walkthrough of how to publish a Quarto presentation to the web using GitHub Pages. By renaming the rendered output to `index.html` and configuring repository settings, students can turn their slide decks into live, shareable websites hosted on GitHub.

## Knowledge Points

### 1. Scientific Communication Principles

- **Knowledge Translation (KT)**: The process of turning evidence into a form that helps a specific person understand it, question it, or act on it. In this course, it means converting one audited health data finding into a short, plain-language message.
- **Claim-Evidence-Limitation**: The core pattern for every scientific communication product. The claim states what the audience should understand, the evidence provides the supporting plot or table, and the limitation explains what the evidence cannot prove.
- **Plain-language takeaway**: A single sentence meant for a non-expert, written without jargon. Technical drafts (e.g., "heterogeneity across income strata") should be revised into simpler terms (e.g., "average BMI is not the same across income groups").
- **Data limitations in public health**: Always be upfront about limitations. For example, BMI does not accurately reflect fitness levels for athletic populations, so findings using BMI cannot be generalized to athletic subgroups.

### 2. Quarto Presentations (reveal.js)

- **YAML format conversion**: Changing `format: html` to `format: revealjs` in the YAML header transforms a linear document into a slide deck.
- **`slide-number: true`**: A YAML setting that adds slide numbers to the deck. This is highly recommended so audiences can reference specific slides easily during Q&A or note-taking.
- **`embed-resources: true`**: Bundles all external assets (images, fonts, color palettes) into a single HTML output file. This prevents broken links when sharing the file via email or uploading it to the web.
- **Speaker notes**: Notes specific to a slide that do not appear in the rendered presentation but are visible to the presenter. Accessed via the "Speaker View" (menu or pressing `S`).

### 3. Markdown & Reveal.js Syntax

- **Creating slides**: In Quarto reveal.js, a new slide is created by starting a section with a level-2 header (`##`).
- **Image captions**: In markdown, the text inside the square brackets can contain both alternative text and a caption: `![caption here](path/to/image.png)`.
- **Font size adjustment**: Adding `.smaller` to a header (e.g., `## Slide Title {.smaller}`) reduces the font size for that specific slide. Use sparingly, as overly small text becomes unreadable in large presentation rooms.
- **Automatic numbering**: Markdown will automatically renumber list items even if you manually type incorrect numbers, making it easier to reorder bullet points without breaking the sequence.

### 4. Publishing to GitHub Pages

- **`index.html`**: The internet always looks for a file named `index.html` to serve as the homepage of a website. Renaming a rendered Quarto HTML file to `index.html` prepares it for web deployment.
- **GitHub Pages deployment**: Enabling GitHub Pages in repository settings and selecting the `main` branch and `/root` folder tells GitHub to automatically serve the `index.html` file as a live website. The URL will follow the pattern `https://<username>.github.io/<repository-name>`.

## Code from class

### Setting up the YAML header

The instructor demonstrated how the YAML header dictates the output format and behavior of a reveal.js deck.

```yaml
format: 
  revealjs:
    slide-number: true
    embed-resources: true
```

The `embed-resources: true` setting ensures all images and styling are saved inside the single HTML file, which is essential for reliable sharing and GitHub Pages deployment.

### Inserting images and captions

Using markdown syntax to embed an image with a caption directly in the slide.

```markdown
![Average BMI differs across income groups in the dataset](../../assignment05-visualization/submission/corrected-plot.png)
```

Quarto treats the content inside the brackets as the caption. Always use relative paths (e.g., `../../folder/`) when referencing images stored outside the current submission directory.

### Creating a new slide

Using a level-2 header to split the document into a new slide.

```markdown
## Limitations and Next Steps {.smaller}

- This is a descriptive, unweighted comparison.
- It does not show that income causes BMI differences.
```

Quarto automatically parses each `##` header as a new slide. The `.smaller` modifier is applied directly to the header syntax to reduce font size for that specific slide only.

### Adding speaker notes

Enclosing notes in a specific markdown block that renders invisibly on the slide but appears in the presenter view.

```markdown
## Evidence {.notes}

::: {.notes}
Remember to mention that the data comes from NHANES and that BMI may not accurately reflect fitness levels for athletic populations.
:::

Here is the plot showing the results.
```

The `::: {.notes}` block keeps script details or cohort definitions off the main slide while keeping them accessible during delivery.

### What went wrong live

- **Broken image links after copying URLs**: The instructor initially tried to insert an image by right-clicking a file in the GitHub interface and selecting "Copy Image Address," but the resulting URL was malformed (automatically appending incorrect extensions or parameters), breaking the render. He resolved this by manually verifying the URL ends in the correct extension or by downloading the image and using a local relative path (`../../path/to/image.png`).
- **Speaker notes not rendering in-browser**: When testing the notes block, the text did not appear on the slide itself (as intended), but accessing the speaker view required downloading the HTML file locally because the in-browser environment didn't fully trigger the two-monitor speaker view layout immediately.

## Questions

- **Q:** A student asked if they could just ask AI to make the presentation pretty without knowing the underlying tools or documentation.
  **A:** The instructor cautioned that while you can, it often results in overcomplicated "Rube Goldberg" solutions where the AI rewrites entire export pipelines for a simple fix. Knowing the actual documentation and terminology (like `.{smaller}` for font size) allows you to guide the AI efficiently rather than letting it generate unnecessary code.
- **Q:** A student asked how to handle speaker notes if the presentation is being recorded or shared, and whether the notes would be visible to the audience.
  **A:** The instructor clarified that speaker notes are strictly for the presenter and will never appear on the rendered slide deck. When recording or presenting live, you can use a second screen or device to view the speaker notes via the "Speaker View" (accessed via the menu or pressing `S`), allowing you to read your script while the audience only sees the main slides.

## Assignments

- [ ] Assignment 8: Scientific Communication (`slides.qmd`, `slides.html`, `plain-language-summary.md`, `peer-feedback.md`, `source-note.md`, `ai-use-note.md`) due Monday, 4:00 PM.

## Textbook

- [Week 9: Communication of Scientific Findings](https://ehsanx.github.io/HDSx/weeks/week09-science-communication/): Provided the overall framework for KT, audience targeting, and the claim-evidence-limitation pattern.
- [Claim, Evidence, Limitation](https://ehsanx.github.io/HDSx/weeks/week09-science-communication/comm02-claim-evidence-limitation.html): Explained how to draft plain-language summaries, revise technical jargon, and avoid overclaiming.
- [Revealjs Starter](https://ehsanx.github.io/HDSx/weeks/week09-science-communication/comm03-revealjs-starter.html): Provided the instructions for copying the starter file, setting up the three-slide story, and using relative paths for images.
- [Assignment 8 Walkthrough](https://ehsanx.github.io/HDSx/weeks/week09-science-communication/comm05-assignment-a8-and-reference.html): Outlined the six required submission files and the reproducibility/accessibility checks for the final product.

---

- prompt: prompt-notes.md @ fae1d38
- prompt-hash: 6b9690e1e746
- model: qwen3.6-35b-a3b (requested: qwen3.6-35b-a3b)
- backend: local (llama-swap)
- inputs: transcript-plaud.md, materials.md
- generated: 2026-11-26
