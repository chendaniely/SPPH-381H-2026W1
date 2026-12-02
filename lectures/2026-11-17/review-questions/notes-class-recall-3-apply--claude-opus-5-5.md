# Quarto Reveal.js slides for communicating a health data finding: review questions, tier 3 — Apply

Date: 2026-11-17

Instructor: Daniel Chen

*Tier 3 of 5: Apply. Work each situation through before you read the answer; tiers 1 (Remember) and 2 (Understand) cover the facts and reasons it relies on.*

## 1. Know the right words: giving AI the documentation

*00:13:51–00:19:49*

- **Q:** You want an AI assistant to help you build slides for your project, and you are about to type "make me a presentation." How do you rewrite the request so you get something you can still work with?
    - **A:** Name the exact tool, for example "I am making a Quarto Reveal.js presentation." Give the AI the documentation URL, then ask your specific question. A bare "make me a presentation" may produce a whole tool stack you don't know how to navigate, and you are still responsible for the work you present. *(00:14:24)*

- **Q:** You ask an AI to make the text on one of your slides slightly smaller. It responds by rewriting how Quarto exports the whole slide deck. What went wrong, and what is the simple fix?
    - **A:** The AI wasn't guided, so it built a "Rube Goldberg" solution to a small problem. The fix is to add `{.smaller}` to that slide's title, which is fewer than ten characters. To avoid this, give the AI the tool's documentation page with your question, so it can find the simple answer. *(00:16:24)*

- **Q:** You want an AI to answer a question about an open-source tool, but the tool's documentation website is blocked. What context can you give it instead?
    - **A:** Point the AI to the tool's GitHub repository and tell it to look at the code there to answer your question. Prompting comes down to giving the model the context it needs, not assuming it knows what you mean. *(00:17:23)*

## 2. One audience, one question: captions and alt text ([The Week 9 Task](https://ehsanx.github.io/HDSx/weeks/week09-science-communication/comm01-overview-and-goals.html#the-week-9-task))

*00:19:49–00:24:02*

- **Q:** Your draft dashboard or slide tries to show every result to every possible reader. How do you narrow it down?
    - **A:** Write for one audience, answering one particular question, with one visual component: a table, a figure or a dashboard output. If the product isn't useful to anything you care about, it won't be useful to anyone else either. *(00:20:40)*

- **Q:** You put a table on your evidence slide with no text around it. What do you add?
    - **A:** Add a caption or blurb that says what is happening in the table and points out anything interesting in it. For a figure, annotations on the figure can make it even clearer. In a research setting, every table or figure needs this. *(00:20:59)*

- **Q:** You are publishing a figure online, and some readers will use a screen reader. What do you write besides the normal caption?
    - **A:** Write alt text (alternative text). This is a detailed description of the figure for someone who can't see it, and the screen reader reads it aloud. Online you may end up with two descriptions: a caption for sighted readers and the alt text. Quarto can handle both. *(00:21:49)*

- **Q:** Your evidence is a screenshot that consists mostly of text. What should its alt text contain, and how can you produce it quickly?
    - **A:** The alt text should contain the text from the image, because a screen reader cannot read a picture. You can ask an AI such as Claude to extract the text from the image and turn it into alt text. *(00:23:25)*

## 3. Limitations, source notes, and self-contained figures ([Claim, Evidence, Limitation](https://ehsanx.github.io/HDSx/weeks/week09-science-communication/comm02-claim-evidence-limitation.html))

*00:24:02–00:28:51*

- **Q:** You present NHANES BMI across subgroups, and one subgroup contains many athletic people. What limitation do you state?
    - **A:** BMI does not work for all bodies. Athletic people weigh more, so their BMI says little about their actual fitness. When you compare subgroups, BMI might not be the best marker, so say so on the slide. *(00:24:46)*

- **Q:** You want to say your finding applies to a larger population than the people in your data. How should your limitation shape that statement?
    - **A:** The limitation determines how far you can generalise your findings. Weigh the caveat before you claim the result for a wider population, and state it alongside the claim. *(00:25:13)*

- **Q:** Your summary sentence is technically true, but it leaves out a large caveat to make the result sound cleaner. What do you change?
    - **A:** Put the caveat in, plainly. Don't hide behind fancy wording that is true but omits a giant caveat. Be upfront about limitations. *(00:24:25)*

- **Q:** Someone might screenshot your figure and post it on social media without the surrounding text. What do you check in the image itself?
    - **A:** Check that the image alone carries enough context: what it shows, where the data came from, and the limitation. Self-contained figures are less likely to be misconstrued when they are shared out of context. *(00:26:31)*

- **Q:** Your readers, like a journal club, will go straight to your figures and tables and skip the prose. Where do you put your effort?
    - **A:** Make each figure or table and its caption self-contained. Readers rely on figures, tables and captions, and only look in the text for extra detail. Much of the prose may never be read, but the captions will be. *(00:28:25)*

## 4. Writing for the general public: most important finding first ([Match the Message to the Audience](https://ehsanx.github.io/HDSx/weeks/week09-science-communication/comm01-overview-and-goals.html#match-the-message-to-the-audience))

*00:28:51–00:31:49*

- **Q:** Your draft starts with background and methods and reaches the main finding in the last paragraph. How do you reorder it?
    - **A:** Put the most important finding at the top, including potential limitations, and give the details afterwards. Write as if your reader were a policymaker or a high-level executive. Think of a recipe page: the recipe itself belongs at the top. *(00:31:28)*

- **Q:** Most classmates reviewing your slides have never worked with your group's dataset. Which audience do you write for?
    - **A:** Write for the general public. Classmates who haven't used NHANES or your project's data really are the general public for your project. *(00:29:15)*

- **Q:** Your draft is full of technical terms you've picked up but couldn't explain in your own words. What do you do?
    - **A:** Rewrite it in simpler language. If you jump into jargon on a new topic, it is hard to tell whether you understand it. Misusing a term shows that you probably don't, while simple writing shows that you do. *(00:29:41)*

## 5. The starter slides and the YAML header ([Copy the Starter into Your A8 Folder](https://ehsanx.github.io/HDSx/weeks/week09-science-communication/comm03-revealjs-starter.html#copy-the-starter-into-your-a8-folder))

*00:31:49–00:40:09*

- **Q:** You are starting the Assignment 8 slides. Where does the starter slides file go before you work on it?
    - **A:** Copy the starter slides file from the Assignment 8 communications folder into its submission folder, and work on the copy there. *(00:32:36)*

- **Q:** You have a `.qmd` homework file whose YAML header renders to HTML, and you want it as a slide deck. What do you change?
    - **A:** Change the `format:` line in the YAML header to `revealjs`. The output format is set entirely by that one line, so rendering now produces a Reveal.js slide deck. *(00:33:51)*

- **Q:** During questions, someone tries to point you back to "the slide with the pink circle," and everyone scrolls around looking for it. What setting prevents this, and how do you then jump to a slide?
    - **A:** Turn slide numbers on in the YAML header (`slide-number: true`). People can then say "go to slide 43." In full-screen mode you type `43` and press Enter to jump straight there instead of flashing through slides. *(00:35:37)*

- **Q:** You email your rendered deck's HTML file to someone, and on their computer the images, fonts or styling are missing. What setting fixes this, and why does it also matter for publishing?
    - **A:** Set embed resources to true (`embed-resources: true`). This stores the Reveal.js code, fonts, colour palette and code-generated images inside the one HTML file, so a single file opens complete in a browser. That same single file is also the easiest thing to hand to GitHub to put on the internet. *(00:38:46)*

## 6. Bibliographies and citation formats ([Add a Source Note](https://ehsanx.github.io/HDSx/weeks/week09-science-communication/comm03-revealjs-starter.html#add-a-source-note))

*00:40:09–00:44:22*

- **Q:** Your references are formatted in APA, but the journal you are submitting to wants Chicago style. What do you do?
    - **A:** Keep your bibliography file as it is and tell Quarto which citation style to use. Quarto reformats every citation to that standard, including how citations appear in the text. As long as the metadata file is correct, you don't touch the formatting by hand. *(00:41:33)*

- **Q:** After rendering, one of your references appears without a year. What do you fix?
    - **A:** Fix the entry in the bibliography file by adding the missing year. The citation system handles formatting, such as periods, spacing and initials, but it cannot supply a value that isn't there. *(00:42:54)*

- **Q:** Your references live in Zotero, and you want Quarto to format them. What do you give Quarto?
    - **A:** Export the bibliography from Zotero into a plain-text bibliography format, such as BibLaTeX, which stores authors, title and year. Then point to that file in the YAML header. *(00:40:51)*

- **Q:** You are about to submit a thesis as a Word document with citations you typed by hand. Based on reviewers' habits, what should you expect, and what is the alternative?
    - **A:** Expect reviewers to assume hand-typed citations contain mistakes and to mark them up, which can delay you. Citations generated from a bibliography file, as in a LaTeX PDF or a Quarto document, signal that the formatting is already handled. *(00:42:04)*

## 7. Relative paths and the bibliography file

*00:50:33–00:53:18*

- **Q:** You render your slides and get "bibliography file not found." What do you check?
    - **A:** Check the relative path to the bibliography file. Each `..` means one folder up from the folder your `.qmd` is in. This error almost always means the combination of dots doesn't match where the file actually is. *(00:51:48)*

- **Q:** Your slide file is in the Assignment 8 `submission` folder, and the bibliography file is in the main project folder. How many folders up does the path go, and through which folders?
    - **A:** It goes three folders up: from `submission` to the Assignment 8 communications folder, then to `assignments`, then to the main project folder. So the path starts with `../../../` followed by the bibliography file's name. *(00:51:48)*

- **Q:** Copilot diagnoses your bibliography error as a relative path problem and proposes a fix that works. What do you do before moving on?
    - **A:** Treat it as a learning opportunity: make sure you can recognise what changed and why it works. When something goes wrong next time, you need to know enough to navigate your way out. *(00:52:37)*

- **Q:** You get a long error message and are about to paste it into the AI without reading it. What should you do first?
    - **A:** Read it. The error message often contains the context you need to fix the problem yourself. *(00:53:08)*

## 8. Rendering a Reveal.js deck ([Copy the Starter into Your A8 Folder](https://ehsanx.github.io/HDSx/weeks/week09-science-communication/comm03-revealjs-starter.html#copy-the-starter-into-your-a8-folder))

*00:53:18–00:57:37*

- **Q:** You want to render your slides `.qmd` from inside VS Code. What steps do you take, and what should the render option say?
    - **A:** Press Command+Shift+P, search for Quarto, and choose **Quarto: Render Document**. The render option says Reveal.js because Quarto reads the `format:` line in the YAML header. *(00:54:20)*

- **Q:** You want to render the deck by typing the command in the terminal yourself. What do you type?
    - **A:** Type `quarto render`, then the path to your `.qmd` file, then `--to revealjs` to force the slide-deck output. This is the same command VS Code types for you when you click render. *(00:55:33)*

- **Q:** You want the same file rendered as an ordinary report instead of slides from the terminal. What do you change in the command?
    - **A:** Replace `--to revealjs` with `--to html`, or with `--to pdf` or `--to typst` for a PDF. *(00:55:33)*

- **Q:** Your rendered deck has a `.html` extension, but it opens as slides with numbers in the corner instead of a scrolling report. Is something wrong?
    - **A:** No, this is expected. Reveal.js output is still an HTML file, but it is very different from the HTML report format. It is a different view of the same kind of file: slides with a menu, overview mode and speaker view. *(00:56:05)*

## 9. Filling in the starter deck ([The Three-Slide Story](https://ehsanx.github.io/HDSx/weeks/week09-science-communication/comm03-revealjs-starter.html#the-three-slide-story))

*00:57:37–01:01:01*

- **Q:** You are filling in the starter deck from one image in a previous homework assignment. In what order do you work through it?
    - **A:**
        1. Pick the image from your prior homework.
        2. Answer the starter's prompts: who the audience is, what the question is, why it matters, and the evidence from that image.
        3. Keep the source note for where the data comes from.
        4. Write the limitation for that same image.
        5. Render the deck to check that it works.

      *(00:59:22)*

- **Q:** Your evidence slide cites the data source through the bibliography. What will you see on the rendered slide, and where does the full reference come from?
    - **A:** The citation appears as a small author–year link, and hovering over it shows the full citation. You don't type the full reference; Quarto pulls it from the bibliography file. *(00:58:29)*

- **Q:** You also want bibliography citations in an ordinary HTML report, not only in slides. Can you use the same approach?
    - **A:** Yes. Citations that reference a bibliography file work the same way in your normal document exports. *(00:59:04)*

## 10. Work time: group submissions and AI-use disclosure

*01:01:01–01:09:49*

- **Q:** Your group's membership has changed, and it's unclear whose project you are now working on. What do you do when you submit?
    - **A:** Make sure everyone in the group knows where the project stands, since whatever you submit is treated as your group's work. After submitting, message the TA through Canvas so the teaching team knows to go back and look. *(01:03:42)*

- **Q:** After rendering, VS Code's problems list shows warnings that come from the generated output file. What do you do about them?
    - **A:** Ignore them. Everything in the generated file comes from your source `.qmd`, so there is almost nothing you can fix there. Spell-checker flags can be ignored as well. *(01:05:53)*

- **Q:** You used AI only to help with code and to fix typos, while you worked out the variables yourself. Do you mention it?
    - **A:** Yes. State where you used AI; disclosure is almost expected, and leaving it out makes people assume you used it anyway. It is like a conflict-of-interest statement in public health, which presenters give even when the answer is "none." *(01:08:38)*

## 11. Inserting an image: paths and URLs ([Add Evidence](https://ehsanx.github.io/HDSx/weeks/week09-science-communication/comm03-revealjs-starter.html#add-evidence))

*01:10:43–01:21:01*

- **Q:** You don't have your figure yet but want a placeholder shaped like a slide, about 300 by 200. Where can you get one?
    - **A:** Use a placeholder image site such as placekitten.com with the dimensions you want, for example 300 by 200. It returns an image of exactly that size. *(01:12:09)*

- **Q:** You right-click an image in the Explorer, choose **Copy Relative Path**, and paste it into your slides, but the image isn't found when you render. Why, and what fixes it?
    - **A:** Copy Relative Path gives the path from the main project folder, not from where your slide deck is. Rewrite the start of the path with the right number of `../` steps from the slide's folder. Alternatively, use **Copy Path**, which gives the full location. *(01:14:12)*

- **Q:** Your slide file is in the Assignment 8 `submission` folder, and your image is in the Assignment 6 folder. How does the relative path go?
    - **A:** Go up from `submission` to the Assignment 8 communications folder. Go up again to `assignments`. Then go down into the Assignment 6 folder and to the image file. *(01:13:47)*

- **Q:** Your image is already committed and pushed to GitHub, and you want to use its web address. How do you get a URL that works, and what should it end with?
    - **A:** Open the image on GitHub, right-click the image itself, and choose **Copy image address**. The URL should end in the image's extension, such as `.png`. A link that ends any other way, or has an extra `.png` tacked on, won't display. *(01:20:21)*

- **Q:** You have the image's URL. What Markdown do you write so it shows as an image rather than a link?
    - **A:** Write `![](URL)`: an exclamation mark, empty square brackets, then the URL in round parentheses. The leading `!` is what tells Markdown to display an image rather than just a link. *(01:17:07)*

- **Q:** Your evidence is a table rather than a plot, and you want to insert it the same way. What do you do?
    - **A:** Save the table out as an image, then insert it with the same image syntax. *(01:16:34)*

## 12. The fix, local images, and figure captions ([Add Evidence](https://ehsanx.github.io/HDSx/weeks/week09-science-communication/comm03-revealjs-starter.html#add-evidence))

*01:29:46–01:33:42*

- **Q:** You fixed your image path and re-rendered, but the deck in your browser still shows a broken image. What is a likely cause, and what do you do?
    - **A:** You may be looking at the old copy that was already open, not the newly rendered file. Close the deck, re-render, then reopen it. *(01:29:58)*

- **Q:** You download your image into the main project folder as `nhis1.png`. Your slides are in the Assignment 8 `submission` folder. What path do you use?
    - **A:** Use `../../../nhis1.png`: up to the communications folder, up to `assignments`, up to the main project folder. When Quarto renders a file, it starts looking for other files in the folder that file is in. *(01:31:20)*

- **Q:** You want a caption under your inserted image. Where does the caption text go, and how do you see the result?
    - **A:** Put the caption text inside the square brackets of the image syntax: `![This is the caption](path)`. Close the open deck, re-render, and reopen it to see the caption. *(01:32:08)*

- **Q:** You ask an AI to insert an image that lives outside your slides' folder, and it keeps writing a path that doesn't work. What do you tell it?
    - **A:** Tell it to use the starter slides `.qmd` file's folder as the working directory, or starting point, when it writes the path. *(01:33:26)*

## 13. Shrinking slide text with `.smaller` ([Accessibility Check](https://ehsanx.github.io/HDSx/weeks/week09-science-communication/comm05-assignment-a8-and-reference.html#accessibility-check))

*01:33:42–01:37:02*

- **Q:** Your limitations and next-steps slide has so much text that it overflows. What quick fix shrinks it, and what does it affect?
    - **A:** Add `{.smaller}` after that slide's heading. Only the text on that one slide becomes smaller, roughly 80% of the normal size. *(01:34:22)*

- **Q:** You are giving a code-heavy talk, and code crowds almost every slide. What can you do instead of tagging each slide?
    - **A:** Use the setting at the top of the file that makes all the text in the deck smaller. This suits code-based talks, because code takes up a lot of space. *(01:34:47)*

- **Q:** Even with `{.smaller}`, you want the text smaller still. What would that take, and should you do it?
    - **A:** You would need custom CSS or HTML, possibly written with Copilot's help. This is rarely a good idea: Quarto's defaults are chosen to be readable, and text smaller than `.smaller` probably won't be viewable by your audience. *(01:35:38)*

- **Q:** Your `.smaller` slide looks perfectly readable on your laptop. How do you check whether it will work in a room?
    - **A:** Judge it from a distance, as someone in the back would see it. Your laptop is misleading because you sit so close to it. Treat `.smaller` as the smallest text you should present, and avoid it when you can. *(01:36:23)*

## 14. Making new slides and rendering one file to several formats

*01:37:02–01:41:16*

- **Q:** You want a separate slide about your AI usage. How do you create it?
    - **A:** Write a level-2 heading, `## AI usage`. Quarto starts a new slide at every `##` (H2) heading; there is no "new slide" button. *(01:37:49)*

- **Q:** You render your Reveal.js source file to ordinary HTML instead. Predict what you get.
    - **A:** You get a normal scrolling report, the kind you submit for homework, not a Reveal.js deck. The `##` headings that started slides become section headings in the document. *(01:38:16)*

- **Q:** You render the same slide source to Typst. Predict the output.
    - **A:** You get a PDF of the normal, linear document, not a slide-by-slide PDF of the deck. Only the format changed. *(01:40:35)*

- **Q:** You plan to turn a long chapter, with lots of text under each heading, into slides just by switching its format. What should you expect?
    - **A:** It probably won't work well. That much content won't fit on slides, and slides and documents serve different audiences, so your mileage will vary. Rework the content for the format you are presenting in. *(01:39:35)*

## 15. Markdown extras and the references slide

*01:41:16–01:44:24*

- **Q:** You write a numbered list as `1.`, `2.`, `5.` and render it. Predict the numbering.
    - **A:** It renders as 1, 2, 3, because Markdown renumbers the list automatically. That lets you cut and paste items freely, though it's tidier to renumber the source. *(01:43:06)*

- **Q:** You want a sub-point under one of your bullets. How do you write it?
    - **A:** Indent the line under the parent bullet. Bullets can start with `-` or `*`. *(01:41:37)*

- **Q:** Your bibliography file has ten entries, but your slides cite only one. Predict what appears in the reference list.
    - **A:** By default, only the references you actually cited are listed, so just the one. There is a separate option that forces all entries into the list. *(01:43:16)*

- **Q:** Quarto's reference list gets dumped at the bottom of your last content slide. How do you fix this?
    - **A:** Create a final, nearly empty slide at the end of the deck. The references are added at the very end, so they land on that dedicated slide. *(01:43:48)*

## 16. Navigating the deck and PDF export

*01:44:24–01:47:05*

- **Q:** You need to hand out your slides as a PDF with one slide per page, and PDF export mode doesn't work in your Codespaces preview. What do you do?
    - **A:**
        1. Download the HTML file.
        2. Open it in your browser.
        3. Choose the PDF export mode from the menu's Tools.
        4. Print to PDF.

      Each slide becomes its own page. *(01:45:24)*

- **Q:** Your deck includes a scrollable map. Should you give the audience a PDF version?
    - **A:** Not if they need the map. A PDF is static, so interactive pieces such as drop boxes or a scrollable map only work in the HTML deck running in a browser. *(01:46:10)*

- **Q:** Your deck has many slides, and you want to find one quickly while presenting. Where do you look?
    - **A:** Click the menu at the bottom left for a quick overview of all your slides. This works better when your slides have good headings. *(01:44:34)*

## 17. Speaker notes and speaker view ([Speaker Notes](https://ehsanx.github.io/HDSx/weeks/week09-science-communication/comm03-revealjs-starter.html#speaker-notes))

*01:47:05–01:53:47*

- **Q:** You want a script for your evidence slide that only you can see. How do you write it?
    - **A:** Inside that slide, after its `##` heading, open a block with `::: {.notes}`, write your notes, and close the block with `:::`. This is a div with the class `notes`. *(01:48:57)*

- **Q:** You render the deck, and your notes don't appear anywhere on the evidence slide. Is something broken?
    - **A:** No. Notes are deliberately hidden from the slide, because it would be bad if everyone in the audience could see them. *(01:49:58)*

- **Q:** You want to see your notes while presenting. How do you open them?
    - **A:** Open speaker view from the menu, or press **S**. In Codespaces you may have to download the HTML file first. Speaker view shows a clock, the current and next slide, and your notes. With two monitors, move it to your own screen. *(01:51:46)*

- **Q:** You delete the embed resources line from the YAML header, re-render, and send someone only the HTML file. Predict what happens.
    - **A:** Rendering creates an extra folder holding the images and other pieces. The HTML file on its own then opens as a very basic webpage with no styling. With embedded resources, the one file has everything. *(01:51:06)*

## 18. Publishing a deck with GitHub Pages

*01:53:47–02:04:16*

- **Q:** You have a finished Reveal.js deck and want it online as a website. In what order do you do the steps?
    - **A:**
        1. Make sure the deck is self-contained, then double-click it to check it is what you want.
        2. Rename it `index.html`.
        3. Create a new public repository with a README.
        4. Upload `index.html` to the repository.
        5. In **Settings → Pages**, choose deploy from a branch, branch `main`, root folder, and Save.
        6. Wait a few minutes for GitHub to build the site.

      *(02:00:02)*

- **Q:** Your rendered deck is called `starter-slides.html`. Do you upload it under that name?
    - **A:** No, rename it `index.html` first. A website's homepage is always the file `index.html`, and GitHub Pages looks for `index.html` in the root of the repository. *(01:59:44)*

- **Q:** You uploaded `index.html`, but clicking it in the repository shows the page's code instead of your slides. What is missing?
    - **A:** GitHub Pages isn't on yet, or hasn't finished building. Turn Pages on in Settings and wait for the build. Until then, GitHub shows the text that makes the website, not the website. *(02:02:14)*

- **Q:** Your GitHub username is your username, and your repository is named after today's date and the topic. Predict the website URL.
    - **A:** The URL is `username.github.io/repository-name`, using `github.io` instead of `github.com`. Because the repository name is part of the URL, the name matters. You can tick an option under the gear icon to show this URL as a shortcut on the repository page. *(02:02:56)*

- **Q:** You plan to practise publishing several times. How do you name the practice repositories?
    - **A:** Start each name with the date. Repository names must be unique, so a date lets you repeat the same exercise on different days without inventing new names. The name also feeds into the website URL. *(01:55:55)*

- **Q:** You are creating the repository and choosing a license. Which kind do you pick for code, and which for prose and images?
    - **A:** Pick MIT for code: others can copy it, and it isn't your fault if something breaks. Pick a Creative Commons license for prose, text or images. A license tells others what they may do with what is in a public repository. *(01:57:11)*

---

- prompt: prompt-recall-3-apply.md @ a4a33f4
- prompt-hash: c587751add14
- model: claude-opus-5-5 (requested: opus)
- backend: claude
- inputs: transcript-plaud.md, materials.md
- notes-input: notes-class-main--claude-opus-5-5.md @ 2e18c4556154
- generated: 2026-12-02
