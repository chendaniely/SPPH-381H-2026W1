# Codespaces, Quarto reports and Git checkpoints: review questions, tier 5 — Evaluate

Date: 2026-09-22

Instructor: Daniel Chen

*Tier 5 of 5: Evaluate. Decide and justify your verdict before you read the answer; the criteria are the ones given in class.*

## 1. Session goals and the lecture-summary repository

*00:00:02–00:03:20*

- **Q:** A student plans to treat the AI-generated lecture summary in the course's lecture-summary repository as an exact record of everything said in class. Judge that plan.
    - **A:** It is not a sound plan. The instructor warned that the summaries are AI summarized from the transcript, so parts may be wrong. Use the summary as a reference: skim its main headings, check that you understand each one, and cross-reference the textbook. *(00:02:53)*

## 2. Review of last week: paths, the data intake card, and fake datasets

*00:03:20–00:08:55*

- **Q:** You find a Kaggle dataset on exactly the disease you want to study, and it looks complete and clean. A teammate wants to start making claims from it right away. Is that acceptable?
    - **A:** No. Many datasets hosted on general data hubs like Kaggle are completely synthetic, published only to demonstrate an analysis. The class rule is to hunt down exactly where a non-government dataset came from, which may turn out to be a government source, before relying on it. Otherwise, as the instructor saw students do in other classes, "nothing you claim is actually real." *(00:08:13)*

## 3. Repositories: GitHub as a "Google Drive for code"

*00:11:49–00:17:19*

- **Q:** A student's Google Drive is full, and they consider keeping a private GitHub repository for each of their other courses as a backup. Is that a reasonable use of GitHub?
    - **A:** Yes, with one caveat. The instructor recommended this himself: it is free and roughly unlimited, works for Word docs, PDFs and slides as well as code, and your work survives if your computer fails. The caveat is that it takes a bit more technical work than Drive or Dropbox. *(00:14:25)*

- **Q:** A student finished the practice report in their Codespace and says, "It's done, it's on my machine." Can it be graded?
    - **A:** No. The copy on the GitHub website is the master copy and the only thing that is graded. Work that is only on your computer or in your Codespace doesn't exist for grading. The instructor's analogy: a recording sitting on his laptop doesn't exist for students until he publishes it. *(00:16:21)*

## 4. Two saves: saving vs Git checkpoints (commits)

*00:17:19–00:21:24*

- **Q:** A student pressed Ctrl/Cmd+S, the code runs, and the output looks right. They assume Git has checkpointed their work, the way Google Drive does. Are they right?
    - **A:** No. Git checkpoints are completely manual. Unlike Google Drive or Dropbox, nothing is checkpointed automatically. Saving and committing are two different saves, and the instructors can only see what has been committed. *(00:20:55)*

## 5. Forking the HDSx workspace

*00:21:24–00:25:57*

- **Q:** To skip a step, a student proposes doing their homework directly in the course's original HDSx workspace instead of forking it. Judge the shortcut.
    - **A:** Reject it. Everyone working in the instructors' copy "causes all sorts of other problems." Each student forks the workspace into their own account and works there. Check that the page shows your own username before you work on the code. *(00:22:20)*

## 6. README files and documenting your project

*00:25:57–00:30:50*

- **Q:** A student pastes their public repository URL into ChatGPT, gets a full README back, and commits it without reading it. Does that meet the course's standard?
    - **A:** No. Generating documentation with AI is acceptable only "as long as you promise yourself and us that you actually read the output." Giving an AI the raw source doesn't mean it does the right thing. The instructor has seen AI summaries get due dates wrong, and the rule there was to follow the syllabus, not the summary. *(00:27:31)*

- **Q:** A student accidentally committed a password to their README, then deleted the line and committed again. They now consider the password safe. Are they right?
    - **A:** No. Commits are formal snapshots, and repositories are public by default. Deleting the line removes it from the current view but not from the history, and this is one of the ways passwords and keys get leaked. Never put passwords in the repository, and if it happens, tell the instructors, because there are ways to remove things from the history. *(00:30:23)*

## 7. Anatomy of a Quarto document

*00:32:40–00:36:57*

- **Q:** Your report has an interactive figure, and you are sharing it with other data scientists. A teammate suggests rendering it to PDF instead of HTML. Which format is better here?
    - **A:** HTML. HTML reports open in the browser and can keep an interactive figure, while a PDF is static. PDF is the better choice when you need pages for printing or handouts, or when the reader doesn't know how to open an HTML file. *(00:34:10)*

## 8. Line breaks in source files

*00:36:57–00:39:49*

- **Q:** A student writes each paragraph of their `.qmd` as a single long line, since it looks the same once rendered. Judge this habit.
    - **A:** It is a poor habit in source files. A reference like "the word on line twelve" stops being useful when line twelve holds 500 words. The instructor puts a line break after each sentence so that he can point to a precise line and so that text doesn't run off the screen. *(00:38:51)*

## 9. Staging, committing and pushing

*01:10:00–01:22:11*

- **Q:** An AI tool rewrites a large part of your `.qmd`, and the Source Control diff shows one giant red block. Is it fine to commit without working out what changed?
    - **A:** No. The diff exists so you can review what changed, and a giant block makes that very hard. The instructor named this as the problem with AI tools: they make massive changes "and no one's reviewing that." Small, line-by-line changes are what make your own work reviewable. *(01:13:07)*

- **Q:** A student writes "snapshot one", "snapshot two" and "next" as their commit messages. Is that acceptable?
    - **A:** No. The messages become the project's history. They should roughly describe what you did, so that you can later find the right snapshot, for example the one before you accidentally deleted files. "Snapshot one" tells you nothing. *(01:17:29)*

- **Q:** After a failed PDF render, the Source Control panel lists leftover files next to the rendered HTML. A student plans to stage everything listed. Judge the plan.
    - **A:** Stage only what belongs in the homework. Staging lets you separate the files you actually want to save from temporary or failed output. The instructor left his failed PDF attempt unstaged and staged only the HTML. *(01:15:33)*

- **Q:** A student staged their files and clicked **Commit**, then submitted their fork's URL. Is the work ready to be graded?
    - **A:** Not yet. Committing records the snapshot only in the Codespace, and refreshing GitHub still won't show the files. You also have to **Push**, then refresh the page and check for a recent timestamp, because what is in the repository is what gets graded. *(01:21:05)*

## 10. Assignment 1 tasks and discarding changes

*01:22:52–01:27:00*

- **Q:** Someone typed random text into your `practice-report.qmd` and saved it. You are tempted to commit it anyway and "fix it later". Is that the right call?
    - **A:** No. Changes you don't want don't belong in a snapshot. Right-click the file in Source Control and choose **Discard Changes** to return it to its last committed state. This is why the instructor recommends committing whenever you are happy with your code: you can always undo later mistakes. *(01:25:49)*

## 11. Viewing the HTML and self-contained reports

*01:34:36–01:38:19*

- **Q:** A teammate objects that `embed-resources: true` made the practice report's HTML file 1.2 MB. Is keeping it a sound choice?
    - **A:** Yes, for a report you want to share. Embedding packs the figures into one self-contained file you can pass around. The cost is a larger download, especially with interactive figures. The instructor presented this as a deliberate trade: larger file size in exchange for a single shareable file. *(01:37:12)*

## 12. Running code interactively in VS Code

*01:38:26–01:44:55*

- **Q:** In a freshly started R session, a student runs only the `summary(patients)` chunk and gets "object `patients` not found". They conclude that `summary()` is broken. Judge the conclusion.
    - **A:** The conclusion is wrong. R had just started, and the chunk that reads `data/patients.csv` into `patients` had not run yet. Run the cells from the top, or use **Run All Cells**, so that all the code executes from beginning to end. *(01:41:07)*

## 13. Re-rendering and pushing your edits

*01:44:02–01:47:47*

- **Q:** A student added the "My Notes" section to `practice-report.qmd`, then staged, committed and pushed only the `.qmd`. Is their submission complete?
    - **A:** No. Editing the `.qmd` does not update the HTML, so the HTML on GitHub is out of date. Re-render the document, then stage the source and the rendered HTML together. The instructor said to "do those two steps together." *(01:44:55)*

- **Q:** You pushed a minute ago, but your fork on GitHub still says the file changed "five minutes ago". Can you assume the push went through?
    - **A:** No. A stale timestamp is the visual cue to double-check your files. What is on GitHub should match your coding environment, and GitHub is what gets graded. *(01:45:51)*

## 14. Terminal vs R console, and restarting R

*01:47:47–01:52:43*

- **Q:** A student has been running and pasting R code out of order, nothing works, and they ask for help straight away. What would be a better approach?
    - **A:** First restart cleanly: click the trash can to kill the terminals, then rerun the R code from top to bottom. That clears confusing states, such as `patients` having been set to `3`. Then you can tell the instructors you restarted and reran everything, and give them the current error message. *(01:50:38)*

- **Q:** A student pastes R code at a prompt that shows their username and folder name, and it fails. They decide the code is wrong. Is that judgment justified?
    - **A:** No. That prompt is the terminal, where you type commands to the remote computer, not to R. R code runs at the R console, whose prompt is just `>`. The two "languages" are not interchangeable. *(01:49:42)*

---

- prompt: prompt-recall-5-evaluate.md @ a4a33f4
- prompt-hash: 2db01fac3469
- model: claude-opus-5-5 (requested: opus)
- backend: claude
- inputs: transcript-plaud.md
- notes-input: notes-class-main--claude-opus-5-5.md @ 24bc99fc55b8
- generated: 2026-12-02
