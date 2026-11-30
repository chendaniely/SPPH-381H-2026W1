> Date Time: 2026-11-17 10:05:16  
>
> Location: [Insert Location]  
>
> Instructor: Daniel Chen

## Summary

The lectures introduce Quarto and Reveal.js as tools for turning data-science work into accessible, shareable documents, presentations, websites, and portfolio material. Students practiced setting up and rendering Reveal.js slides, adding images and captions, managing citations and file paths, and publishing self-contained HTML through GitHub Pages. The sessions also emphasized audience-focused research communication: explaining visuals, identifying data sources and limitations, writing clearly, and considering accessibility. Additional topics included responsible AI use, troubleshooting, project coordination, and preparing group work for peer review and presentation.

## Knowledge Points

### 1. Quarto, Reveal.js, and AI-assisted coding

* **Quarto documents and publishing**
  - Quarto is a scientific and technical publishing system used for documents, presentations, websites, books, dashboards, and blogs. A Quarto document can combine prose, R or Python code, and code output, helping authors explain both their methods and results.
  - Quarto files use the `.qmd` extension and can be rendered into formats such as HTML, PDF, Word, and PowerPoint. The YAML header specifies the output format and other settings. The course textbook and homework files are examples of Quarto publishing.
  - Quarto presentations use Reveal.js, a JavaScript slide library. Markdown and Quarto syntax can be used to create slides, and the output-format setting determines whether the source renders as a slide deck or a regular document.
  - The same source can be rendered as Reveal.js slides, regular HTML, or a document PDF. Reveal.js also has a print-to-PDF option. Choose a format for its audience and purpose: a long document does not automatically become an effective presentation just because it is rendered as slides.
  - Quarto is useful for technical talks that combine code and output, since slides can be regenerated when the code changes instead of repeatedly copying material into PowerPoint. It is less focused on elaborate animation than some presentation tools, but supports clear, practical presentations and relatively simple websites.
* **Using AI coding agents effectively**
  - CodeSpaces provides a way to experience agentic coding without requiring every student to buy a paid AI subscription, which could cost roughly US$20 plus tax per month. Subscriptions and the models available through tools such as Copilot change over time. Local models are another option, but their feasibility depends on a student’s computer and available resources.
  - Coding agents can inspect and modify project files, provide code, and answer follow-up questions with project context. Students should be aware of which files and information an agent can access and remain responsible for the work they submit.
  - Effective AI use depends on knowing the tools, technical terms, and documentation involved. Rather than asking an agent vaguely to “fix it,” specify the context—for example, that the task is to create Quarto Reveal.js slides—and provide relevant documentation or a project repository.
  - Knowing a tool’s features can lead to simpler solutions. For example, `{.smaller}` on a slide title can reduce text size; without that terminology, an agent may attempt a more complicated workaround.
  - Tools and providers may change, so students should learn the underlying concepts and how to consult documentation rather than relying on one particular service.

### 2. Audience-focused and accessible research communication

* **Focus the communication**
  - Make the work useful to a defined audience and answer one specific question. Choose a visual component—such as a table, figure, or dashboard—and explain what it shows and why it matters.
  - For this class, write for a general public audience that may not know the dataset or topic. Clear explanations demonstrate understanding; unnecessary jargon can obscure uncertainty or reveal misunderstandings.
  - Lead with the key findings, as when writing for a policymaker or executive. Important limitations can also be stated up front, followed by further detail.
* **Explain visuals and provide context**
  - Figures, tables, and captions should be as self-contained as practical because readers often look at them without reading the full paper, and visuals may be shared independently or out of context.
  - Describe what is happening in a table or figure and point out notable results. Annotations can clarify a figure, but explanatory text or a caption is still useful.
  - Identify data sources when presenting data and make clear what is being shown. Consider whether a screenshot or figure would remain understandable if shared on social media or viewed separately from its original context.
  - State research limitations plainly and avoid overstating findings. For example, BMI does not work equally well for all bodies and population subgroups; it may be a poor indicator of fitness for athletes. Limitations affect interpretation and how far findings can be generalized.
* **Accessibility**
  - A visual may contain information that a screen reader cannot access. Include alternative text (alt text) that describes the figure for someone who cannot see it; Quarto supports alt text for online material.
  - A caption or blurb can help sighted readers understand the visual, while more detailed alt text serves screen-reader users. The appropriate descriptions depend on the audience and where the material will appear.
  - Accessibility requires deliberate attention; it should not be assumed that an example or existing visual already meets accessibility standards.

### 3. Assignment 8: creating and rendering Reveal.js slides

* **Set up and render the starter file**
  - Copy the `starter slides` Quarto file into the submission folder and use it for the in-class Assignment 8 work. Its YAML header configures Reveal.js and includes settings such as the bibliography path.
  - In VS Code, open the Command Palette with Command+Shift+P, search for Quarto, and select the render command. VS Code runs the underlying `quarto render` command; it can also be entered in the terminal. Quarto reads the YAML header to determine the output format. The command may use `--to reveal.js` to specify the format.
  - Rendering may take a little while. The result is an HTML file that opens in a browser as a slide deck rather than a conventional scrolling document. Reveal.js provides slide numbers, an overview, a menu, tools, and speaker view.
  - In a Reveal.js deck, a line beginning with `##` creates a new slide. Markdown lists can use dashes or asterisks, support indentation for nested items, and can be numbered. Ordered lists are automatically renumbered when rendered.
* **Slide settings and readability**
  - `slide-number: true` adds slide numbers, making it easier for presenters and audiences to refer to slides, take notes, and navigate.
  - `embed-resources: true` bundles resources such as images, fonts, colors, and code-related components into one self-contained HTML file. Without this setting, the output may depend on a separate folder of resources and may appear incomplete if only the HTML file is shared.
  - To reduce text size on one slide, add `{.smaller}` to the slide’s main header; the instructor described the result as approximately 80% of the original size. A broader setting can reduce text throughout the deck.
  - Use smaller text sparingly. Text that looks readable on a laptop may be difficult to see from the back of a room or on a reference monitor. If text needs to be made substantially smaller, consider whether it belongs on the slide at all. CSS or HTML can reduce it further, but this is rarely a good presentation solution.
  - The hamburger menu provides a slide overview and other tools. A PDF export option is available, though it did not work during the demonstration.
* **Images, paths, captions, and citations**
  - To add an image, identify the file in the repository and use its path. Markdown image notation is `![alt text](image-url)`. The exclamation mark distinguishes an embedded image from a normal link.
  - Quarto resolves a relative path from the folder containing the file being rendered, not necessarily from the repository root. Construct paths from the slide deck’s folder, counting parent folders and then navigating to the image’s folder as needed. Repository tools may offer “Copy path” or “Copy relative path,” but check what folder the path is relative to.
  - An image already in GitHub can be referenced using its direct image URL, typically one ending in the image extension, such as `.png`; a repository page URL may not render as an image. A local relative path is another option. Placekitten.com can supply temporary images for layout testing by appending dimensions, such as `300 by 200`.
  - After changing image paths or content, render again and reopen or refresh the deck to verify the result. If an image does not update, ensure rendering has finished and that the displayed file is current.
  - A straightforward caption can be placed in the square-bracket portion of the image notation; more complex captions may require additional formatting. Tables can also be saved as images and inserted.
  - Quarto uses bibliography files to generate citations in both documents and slide decks. A reference file stores metadata such as author, title, and year; Quarto can format citations in styles such as APA, Chicago, or MLA. Citation links in slides may display author and year, with details available on hover. References appear at the end of the presentation, sometimes requiring a dedicated final slide.
  - Zotero can export bibliography information in a plain-text format; BibLaTeX was also mentioned. Automated formatting can prevent manual punctuation and style errors, but missing or incorrect metadata must still be corrected. By default, the bibliography generally includes cited works; an option can force-add all entries.
  - Relative bibliography paths must match the folder structure. A “bibliography file not found” error may mean the path has the wrong number of parent-folder steps. Read the full error message, and treat AI-generated path suggestions as opportunities to understand how the path works.
* **Analyze a previous homework image**
  - Select an image from a previous homework assignment and build a slide analysis around it. Identify the audience, the question or issue, why it matters, supporting evidence, the information source, and a relevant limitation.
  - The activity included time to complete the main analysis and render the deck, with further instruction planned on creating slides and adding information.

### 4. Speaker notes, exports, and online presentation tools

* **PDF and HTML presentations**
  - A PDF places each slide on a page and is useful as a static copy. HTML presentations run in a browser and can support interactive elements such as drop-downs and scrollable maps; these do not work in a static PDF.
  - A self-contained Reveal.js file can be downloaded, opened locally, emailed, or shared as a single file. If resources are not embedded, the HTML may depend on a separate folder containing images and other files.
* **Speaker notes**
  - Add private notes within a slide using Reveal.js notes syntax: a `div` with a `notes` class, written with three-colon notation and a `{.notes}` section. The notes do not appear on the rendered slide.
  - Open speaker view from the Reveal.js menu or by pressing **S**. It can show a clock, the current slide, its notes, and a preview of the next slide. This can help with timing and is useful with two monitors; downloading the presentation may be necessary if speaker view does not work in the current environment.

### 5. Publishing with GitHub Pages and building a portfolio

* **Publish a self-contained presentation**
  - GitHub Pages can serve HTML files in a repository as a website. For a presentation, confirm the self-contained HTML works, rename it to `index.html`, and upload it to a GitHub repository. Without website publishing configured, GitHub may show the file’s source instead of rendering it as a website.
  - Create a repository through GitHub’s plus button or `github.com/new`. A README is recommended. The instructor suggested using a date in teaching-demo repository names to make them unique and identifiable.
  - In repository **Settings**, open **Pages**, select deployment from a branch, choose the `main` branch and repository root, and save. GitHub looks for `index.html` and may take a few minutes to deploy the site. The website address follows `username.github.io/repository-name`, not the repository’s `github.com` address.
  - The repository generally needs to be public for this workflow unless the user pays for private publishing. A license clarifies how others may use material: MIT is commonly used for code, while Creative Commons licenses can apply to non-code content such as prose and images.
  - The basic workflow is to create HTML in Quarto, embed the required resources, rename the file to `index.html`, upload it, enable GitHub Pages, and allow deployment to finish.
* **Share work and develop a portfolio**
  - A presentation or report provides a communication artifact and a stable URL that can be shared directly, added to a QR code, or included on a résumé. It can be easier to access than an emailed PowerPoint or PDF.
  - GitHub repositories can make projects discoverable, while individual website links let viewers go directly to particular work. Quarto, Jupyter, and GitHub provide building blocks for a computational portfolio, including presentations, websites, documents, and blogs.
  - A project can be valuable as a shareable presentation or report even when it begins with a small analysis. The final project requires students to record themselves giving a presentation, so practicing the process supports that deliverable.

### 6. Project coordination, submissions, and AI disclosure

* **Coordinate group work**
  - Group membership and attendance patterns can vary, so make the project’s ownership, current status, and working version clear to everyone.
  - Treat the submitted work as the group’s current project version and final product, while continuing to work on it as needed. After submitting, message the TAs through Canvas so they know to review it.
  - Add, commit, and push homework work to GitHub so it is available for review.
* **Disclose AI assistance**
  - Be transparent about where AI was used, such as code support, copyediting, or typo correction. Students should explain their own reasoning and choices rather than leave the audience to guess how AI contributed.
  - The instructor characterized AI-use disclosure as an increasingly expected practice, comparable to routinely stating whether there are conflicts of interest.
  - Some problems originate in generated files or source material and may not be controllable at the student’s stage of work. Do not spend time trying to fix issues that cannot be changed; minor formatting or scaling issues on small screens were not expected to automatically cost points.

### 7. Guided movement break

The class included shoulder circles, gentle torso twists, side stretches with optional steps to deepen the hip-flexor stretch, arm swings, chest and shoulder opening, neck and trapezius stretches, and shaking out the wrists and legs. Participants were reminded to breathe throughout.

## Questions

- [Insert Question/Confusion]

## Assignments

- [ ] 1. During the week of November 17, 2026, begin setting up the group project’s slide-presentation format as a foundation for peer review.
- [ ] 2. Choose one specific question and audience; communicate the result with a table, figure, or dashboard and explanatory text. State relevant data sources and limitations.
- [ ] 3. Add an appropriate caption or blurb to visuals and consider detailed alt text for online and screen-reader accessibility.
- [ ] 4. Copy the `starter slides` file into the submission folder and work through the Quarto Reveal.js example, including slide numbers and embedded resources.
- [ ] 5. Select an image from a previous homework assignment and complete the slide analysis: audience, question or issue, significance, evidence, source, and limitation. Render the deck and verify that images and citations appear correctly.
- [ ] 6. Check bibliography and image paths relative to the rendered document. Use complete error messages and suggested fixes to understand and troubleshoot path problems.
- [ ] 7. Review slide text for readability at presentation scale; use `{.smaller}` only when needed. Use H2 headers to separate slides and choose an output format appropriate to the audience and purpose.
- [ ] 8. Check the rendered list numbering and bibliography. Add speaker notes if useful for presentation practice.
- [ ] 9. Submit the group’s current project version and message the TAs through Canvas after submission. Make the project’s status clear to group members, and add, commit, and push homework work to GitHub.
- [ ] 10. Disclose AI assistance and describe where it was used.
- [ ] 11. Optionally, make the presentation self-contained, rename the HTML file to `index.html`, publish it through GitHub Pages, and seek help troubleshooting deployment.
