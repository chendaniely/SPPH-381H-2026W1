# Quarto Reveal.js slides for communicating a health data finding: review questions, tier 5 — Evaluate

Date: 2026-11-17

Instructor: Daniel Chen

*Tier 5 of 5: Evaluate. Decide and justify your verdict before you read the answer; the criteria are the ones given in class.*

## 1. Why the course uses Codespaces and Copilot

*00:00:32–00:04:47*

- **Q:** Your Codespace holds a file of identifiable participant records that has nothing to do with your current task. You plan to leave it there and ask a Copilot agent about your plot code. Is that a sound plan?
    - **A:** No. A coding agent has the context of the code you are working with, and it can go and modify your work. The instructor warned you to be careful about what you have in the workspace and what the agent could potentially read. *(00:03:50)*

## 2. Portfolios and why presentations should live online

*00:09:51–00:13:51*

- **Q:** A teammate plans to build the group's talk, which shows R code and its output, in PowerPoint by pasting in screenshots of the code and results. Assess that plan.
    - **A:** It is a poor fit. For a technical talk that has to show R code and its output, PowerPoint will not work well: every change means more copying and pasting, which is not feasible. Writing the talk in Quarto keeps the code and its output together. *(00:13:17)*

- **Q:** You plan to share your presentation by emailing the file to anyone who asks for it, rather than posting it at a URL. Judge that choice.
    - **A:** A URL is the better choice. With a URL, the talk can be linked from a résumé and opened by anyone, even on a phone, instead of existing only in a file you have to email back and forth. Knowing how to put a presentation online is becoming the standard expected in data science communication. *(00:12:46)*

## 3. Know the right words: giving AI the documentation

*00:13:51–00:19:49*

- **Q:** To get slides for your NHANES BMI finding, you type only "Make me a presentation" into Copilot. Is this a good prompt for this course?
    - **A:** No. The AI may build the deck with a whole tool stack you don't know how to navigate, and you are still responsible for the work you present. Name the tool, for example "a Quarto Reveal.js presentation", and give the AI the documentation URL. *(00:15:01)*

- **Q:** You ask an AI to make the text on one slide slightly smaller. It rewrites how Quarto builds the entire slide deck, and the result works. Should you keep that solution?
    - **A:** No. This is the "Rube Goldberg" outcome the instructor warned about: the actual fix is adding `{.smaller}` to the slide title, which is fewer than ten characters. Knowing the tool and its documentation lets you guide the AI to the simple fix rather than accept a convoluted one. *(00:16:45)*

- **Q:** When the AI's first attempt fails, a teammate just types "fix it" again. Critique this approach.
    - **A:** It is weak prompting. The instructor's definition of prompting is giving the model the context it needs: paste the documentation URL, or point it to the tool's GitHub repository if the website is blocked. Don't assume the AI knows what you are talking about. *(00:17:47)*

## 4. One audience, one question: captions and alt text ([The Week 9 Task](https://ehsanx.github.io/HDSx/weeks/week09-science-communication/comm01-overview-and-goals.html#the-week-9-task))

*00:19:49–00:24:02*

- **Q:** A group puts a table on its evidence slide with no caption, reasoning that the audience can read the table for themselves. Is that acceptable?
    - **A:** No. In this research-oriented public health course, every table or figure needs a caption or blurb that says what is happening and points out anything interesting. *(00:20:59)*

- **Q:** A blog post shows a screenshot of a block of text, with only a short caption underneath. Is that adequate for readers who use a screen reader?
    - **A:** No. A screenshot is a picture, so a screen reader cannot read the text inside it. The post needs alt text that describes the image in detail. In the class example, the screenshot's text was transcribed into the alt text. *(00:23:25)*

## 5. Limitations, source notes, and self-contained figures ([Claim, Evidence, Limitation](https://ehsanx.github.io/HDSx/weeks/week09-science-communication/comm02-claim-evidence-limitation.html))

*00:24:02–00:28:51*

- **Q:** A slide compares mean BMI between a highly athletic NHANES subgroup and everyone else, and presents the difference as a difference in fitness, with no caveat. Defend or reject it.
    - **A:** Reject it. BMI doesn't work for all bodies: athletic people weigh more, so their BMI says little about their fitness. This limitation has to be stated, because it limits how far the finding can be generalised. *(00:24:46)*

- **Q:** A summary sentence is technically true but uses careful wording to step around a large caveat. Is that acceptable?
    - **A:** No. The instructor warned against hiding caveats behind fancy wording, where what you say is true but a giant caveat goes unmentioned. Be upfront about limitations. *(00:24:14)*

- **Q:** A figure's data source and limitation appear only in the surrounding paragraphs, not on the figure or in its caption. Is that good enough?
    - **A:** No. It fails the screenshot test: if someone screenshots the figure and shares it on social media, the context goes missing and the finding can be misconstrued. Readers, such as people in journal clubs, often go straight to the figures and captions, so these need to be self-contained. *(00:26:31)*

## 6. Writing for the general public: most important finding first ([Match the Message to the Audience](https://ehsanx.github.io/HDSx/weeks/week09-science-communication/comm01-overview-and-goals.html#match-the-message-to-the-audience))

*00:28:51–00:31:49*

- **Q:** A group fills its class summary with technical terms so that it sounds expert. Is that the right choice for this course?
    - **A:** No. In this course the audience is the general public, and most classmates haven't worked with your dataset. Jargon also hides whether you actually understand the material, and using a term incorrectly shows that you don't. *(00:29:35)*

- **Q:** A draft walks through the methods first and saves the main finding and its limitation for the final paragraph. Recommend whether to keep this order.
    - **A:** Reorder it. Write as if for a policymaker or executive: put the most important findings at the top, including potential limitations, and give the details afterwards. *(00:31:10)*

## 7. The starter slides and the YAML header ([Copy the Starter into Your A8 Folder](https://ehsanx.github.io/HDSx/weeks/week09-science-communication/comm03-revealjs-starter.html#copy-the-starter-into-your-a8-folder))

*00:31:49–00:40:09*

- **Q:** A teammate deletes `slide-number: true` from the YAML header because the numbers clutter the slides. Judge that decision.
    - **A:** Keep the slide numbers. They let audience members ask about a specific slide, such as "slide 43", instead of describing it. They also let you jump straight to that slide by typing its number and pressing Enter, rather than scrolling through the deck. *(00:34:42)*

- **Q:** You remove `embed-resources: true` and then email only the rendered HTML file to a colleague. Will that work?
    - **A:** No. With `embed-resources: true`, the images, fonts, colour palette and Reveal.js code are all stored in one file you can email. Without it, those resources sit in a separate folder, so the HTML file alone arrives incomplete. *(00:38:18)*

## 8. Bibliographies and citation formats ([Add a Source Note](https://ehsanx.github.io/HDSx/weeks/week09-science-communication/comm03-revealjs-starter.html#add-a-source-note))

*00:40:09–00:44:22*

- **Q:** For a thesis, you plan to type every reference by hand in a Word document. Assess that plan.
    - **A:** It is risky. In the instructor's experience, committee reviewers assume hand-typed citations contain mistakes and pick at them. A bibliography file lets Quarto format every citation in whatever style is required. *(00:42:04)*

- **Q:** One bibliography entry is missing its year, and you trust Quarto to sort it out when it formats the references. Is that justified?
    - **A:** No. The system handles formatting, such as periods, spacing and initials. A value that isn't in the entry is a problem you have to go and fix yourself. *(00:42:54)*

## 9. Relative paths and the bibliography file

*00:50:33–00:53:18*

- **Q:** Copilot fixes a "bibliography file not found" error, the deck renders, and you move on without looking at what changed. Is that acceptable?
    - **A:** No. A working fix should still be a learning opportunity: you should be able to recognise what changed and why. When things go wrong, you need to know enough about what's happening to navigate your way out. *(00:52:37)*

- **Q:** Whenever a render fails, a teammate pastes the whole error message into the AI without reading it first. Critique this habit.
    - **A:** It skips a useful step. The error message itself often has a lot of context about how to fix the problem. *(00:53:08)*

## 10. Work time: group submissions and AI-use disclosure

*01:01:01–01:09:49*

- **Q:** A student leaves out any mention of AI use because AI only copy-edited and fixed typos. Is that acceptable?
    - **A:** No. Being upfront about where you used AI is almost expected, even for help with code or typos; just write it somewhere. Leaving it out makes people assume you used AI anyway. The instructor compared it to the conflict-of-interest disclosures presenters give even when the answer is "no". *(01:08:38)*

- **Q:** To clear the warnings in the Problems panel, a teammate starts editing the generated output file. Is that worth doing?
    - **A:** No. Problems that come from the generated file can be ignored: there is almost nothing you can fix there, because everything in it comes from the source file. *(01:05:53)*

## 11. Inserting an image: paths and URLs ([Add Evidence](https://ehsanx.github.io/HDSx/weeks/week09-science-communication/comm03-revealjs-starter.html#add-evidence))

*01:10:43–01:21:01*

- **Q:** You right-click an Assignment 6 image, choose **Copy Relative Path**, and paste the result directly into the image link in `starter-slides.qmd`. Will that link work as written?
    - **A:** Probably not. **Copy Relative Path** gives the path from the project folder, not from the slide deck. You need to rewrite it from the `submission` folder, going up with `../` and then back down to the image. *(01:14:12)*

- **Q:** For an image on GitHub, you copy a link that does not end in `.png`. Is that link reliable?
    - **A:** No. You need the actual, full URL to the image itself, which ends in the image extension, such as `.png`. Use **Copy image address** on the image to get it. *(01:20:21)*

## 12. The fix, local images, and figure captions ([Add Evidence](https://ehsanx.github.io/HDSx/weeks/week09-science-communication/comm03-revealjs-starter.html#add-evidence))

*01:29:46–01:33:42*

- **Q:** After re-rendering, the image still looks broken in the deck that was already open in your browser, so you decide the path must be wrong and rewrite it. Is that conclusion justified?
    - **A:** Not yet. In class, the broken image was most likely an old copy: the rendered file hadn't been closed and reopened after re-rendering. Close the deck, re-render, and reopen it before you change the path. *(01:29:58)*

- **Q:** You ask an AI to "insert this image" in your slides, where the image is outside the current folder, without saying where paths should start from. Is that prompt good enough?
    - **A:** It may not be. Quarto looks for files starting from the folder the file being rendered is in. You may need to tell the AI to use the `starter-slides.qmd` file's folder as the starting point. *(01:33:26)*

## 13. Shrinking slide text with `.smaller` ([Accessibility Check](https://ehsanx.github.io/HDSx/weeks/week09-science-communication/comm05-assignment-a8-and-reference.html#accessibility-check))

*01:33:42–01:37:02*

- **Q:** For a talk in a large room, you add `{.smaller}` to every slide so that more text fits. Defend or reject this.
    - **A:** Reject it as a default. Try to avoid `.smaller` if you can help it, because from the back of a large room even `.smaller` text is hard to read. Use it only when you truly can't avoid it. *(01:35:19)*

- **Q:** A slide still overflows with `.smaller`, so you ask Copilot for custom CSS to shrink the text further, since it reads fine on your laptop. Is this a good fix?
    - **A:** No. Your laptop is misleading because you sit so close to it, and text smaller than `.smaller` probably won't be readable for your audience. Quarto's defaults are chosen to be reasonable, and `.smaller` is the smallest text you should think about presenting. *(01:36:50)*

## 14. Making new slides and rendering one file to several formats

*01:37:02–01:41:16*

- **Q:** A teammate plans to turn a long report, with many paragraphs under each `##` heading, into the group's slides just by changing the format to `revealjs`. Assess the plan.
    - **A:** It is unlikely to work well. Slide decks and documents are presented to different audiences, and a lot of text under each heading won't fit on a slide. Think about the format you are presenting in. *(01:39:07)*

## 15. Markdown extras and the references slide

*01:41:16–01:44:24*

- **Q:** Your deck uses a bibliography, and its last slide is your content-heavy conclusion. Is that a sound layout?
    - **A:** No. Quarto adds the formatted reference list at the very end of the presentation. Give the references their own dedicated, mostly empty final slide. *(01:43:48)*

## 16. Navigating the deck and PDF export

*01:44:24–01:47:05*

- **Q:** Your deck's key evidence is a scrollable map, and you plan to present from the PDF-export version. Judge this choice.
    - **A:** It is a poor choice. A PDF is a static document, so interactive elements like drop-down boxes or a scrollable map only work in HTML mode. Present from the HTML deck instead. *(01:46:10)*

## 17. Speaker notes and speaker view ([Speaker Notes](https://ehsanx.github.io/HDSx/weeks/week09-science-communication/comm03-revealjs-starter.html#speaker-notes))

*01:47:05–01:53:47*

- **Q:** A student puts the evidence slide's data source and limitation only inside a `::: {.notes}` block. Does the audience get that information?
    - **A:** No. The notes section deliberately doesn't show up on the rendered slide; it appears only in speaker view. Anything the audience must see has to be on the slide itself. *(01:49:58)*

## 18. Publishing a deck with GitHub Pages

*01:53:47–02:04:16*

- **Q:** You upload `starter-slides.html`, rendered without `embed-resources`, to a new public repository and turn on Pages. Is it ready to serve as your presentation website?
    - **A:** No. First make sure the slides are self-contained and open correctly. Then rename the file `index.html`, because a website's home page is always `index.html`. *(02:00:02)*

- **Q:** You skip adding a license to the public repository because "it's only slides". Is that advisable?
    - **A:** No. A license lets other people know what they are allowed to do with what they find in your repository. A Creative Commons licence covers prose, text and images. *(01:57:50)*

## 19. Why share by URL, and work time

*02:04:16–02:09:34*

- **Q:** Your analysis is strong and its limitations are carefully written, but it exists only as a file on your laptop. Is the work finished as communication?
    - **A:** No. Even a really good report is of little use if you have no mechanism to convey it, because no one will be able to look at it. A stable URL is the easiest way to share it, and it can go on a résumé, a website or a QR code. *(02:07:07)*

---

- prompt: prompt-recall-5-evaluate.md @ a4a33f4
- prompt-hash: 2db01fac3469
- model: claude-opus-5-5 (requested: opus)
- backend: claude
- inputs: transcript-plaud.md, materials.md
- notes-input: notes-class-main--claude-opus-5-5.md @ 2e18c4556154
- generated: 2026-12-02
