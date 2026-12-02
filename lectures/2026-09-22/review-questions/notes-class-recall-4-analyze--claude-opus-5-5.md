# Codespaces, Quarto reports and Git checkpoints: review questions, tier 4 — Analyze

Date: 2026-09-22

Instructor: Daniel Chen

*Tier 4 of 5: Analyze. Take each one apart yourself before you read the answer; tiers 1 to 3 cover the facts, reasons and steps it relies on.*

## 1. Review of last week: paths, the data intake card, and fake datasets

*00:03:20–00:08:55*

- **Q:** Break down how a dataset found on a general data hub like Kaggle can lead a student to make claims that are not real. At which step does the data intake card's question about the source break that chain?
    - **A:** First, Kaggle hosts competition datasets and also learning datasets that anyone can publish. Second, a dataset found there can seem to meet all of a project's goals while being completely synthetic, made up only to demonstrate an analysis. Third, any claim drawn from such data is not real, which the instructor has seen happen in other classes. The break comes before any analysis: hunt down exactly where the dataset came from, which may lead back to a government source you can check. That source check is the point of last week's data intake card. *(00:07:15)*

## 2. Two saves: saving versus Git checkpoints

*00:17:19–00:21:24*

- **Q:** Distinguish Google Drive or Dropbox checkpoints, Ctrl+Z, and Git checkpoints on three points: who makes the checkpoint, when it is made, and whether it survives closing the tab.
    - **A:** Ctrl+Z is an undo that stops existing once you close the tab. Google Drive and Dropbox make restorable checkpoints for you, on a schedule of roughly every ten to fifteen minutes. Git also makes checkpoints you can roll back to, but every one is manual: Git never checkpoints automatically. That is why saving with Ctrl+S, and even seeing your code work, does not mean anything has been checkpointed, or committed. *(00:20:04)*

## 3. README files and documenting your project

*00:25:57–00:30:50*

- **Q:** Follow a password from being typed into the README of a public repository, through being committed, to being deleted from the file. At which point does it stop being visible, and where does it still exist?
    - **A:** Once the password is committed, it becomes part of a formal snapshot, and repositories are public by default. Deleting the line later removes it from the main view of the file, but not from the snapshots stored in the Git history. The instructor warned that this is one of the ways passwords and keys get leaked: people assume that what they can't see is gone. If it happens, tell the instructors, because there are ways to remove things from history. *(00:30:23)*

## 4. Line breaks in source files

*00:36:57–00:39:49*

- **Q:** Relate the habit of putting one sentence per line to three things the class did with source files: pointing someone to a line, reading a Git diff, and reviewing changes made by an AI tool.
    - **A:** Every line in a source file has a number, so "line fifteen" points to one exact place, unless line fifteen holds a 500-word paragraph. Git marks changes line by line, so with short lines the diff shows exactly which sentence changed. With one giant line, the whole paragraph shows up as a single red block. The instructor connected this to AI tools, which tend to make massive changes that nobody reviews; small diffs are what make review possible. *(01:13:07)*

## 5. Code chunks: mixing prose and code

*00:39:49–00:44:15*

- **Q:** Break down how the practice report marks a piece of text as code to run. Which part of the syntax opens the chunk, which part names the language, and how does the editor show you when a chunk is broken?
    - **A:** A chunk opens with three backticks, the key to the left of 1 on a US keyboard. The `{r}` right after the backticks says which language runs the code, and three more backticks close the chunk. Everything between them is run, and everything outside is prose. In VS Code, chunks get a different background colour. If ordinary text suddenly takes on that background, the editor is telling you that you probably forgot or misplaced a backtick. *(00:40:47)*

## 6. Rendering the report to HTML and PDF

*00:58:45–01:10:00*

- **Q:** Relate each part of the practice report's source to what appears in the rendered HTML: the YAML header, the Markdown text, and the R chunks that use `head()` and `hist()`.
    - **A:** The YAML header gives the rendered title ("My first report") and the author line ("your name"). The Markdown heading and plain text appear as a formatted heading and ordinary paragraphs. Each R chunk shows its code with the output it produced underneath. `head()` prints the first six rows of the `patients` data, and `hist()` draws a histogram. Without rendering, the source has only the code; the output exists only after the chunks have actually run. *(01:06:49)*

- **Q:** Set the HTML and PDF versions of the same practice report side by side. On what points do they differ, and what do they share?
    - **A:** Both come from the one source file and both show code followed by its output. The PDF uses a different default template, so it looks a bit different, and to make it Quarto first converts the source to a TeX file. PDFs have pages, which suits printing and handouts, and anyone can open them. The HTML can hold interactive components and is the instructor's preference, but not everyone knows how to open an HTML file. *(01:08:16)*

## 7. Staging, committing and pushing

*01:10:00–01:22:11*

- **Q:** Break down the path from a freshly rendered HTML file in the Codespace to a file the instructors can grade on GitHub. What does each step add, and after which step does refreshing the fork's page first show the file?
    - **A:** Rendering creates the HTML in the Codespace, but refreshing the fork's page shows it isn't there yet. Staging with the plus button picks exactly which files go into the next snapshot, which lets you leave out scratch files or failed outputs. Committing with a descriptive message creates the snapshot in the history, but the web page still doesn't show it. Only pushing, from the three-dots menu, sends the snapshot to the repository. After that, a refresh shows the file with a recent timestamp, and only that web copy is graded. *(01:20:06)*

- **Q:** Examine the episode where the instructor's PDF render failed. How did the Source Control diff and staging together keep the failed attempt out of the snapshot?
    - **A:** He had added a `pdf: default` line to the document, and the PDF render produced only a TeX file, not a PDF. Clicking the changed file in Source Control showed exactly that added line. He went back and deleted it, and once the file had no changes it disappeared from the list. He then staged only the HTML output and left the failed TeX output unstaged. It never became part of the snapshot. *(01:14:03)*

- **Q:** Relate what you type in the commit message box to how useful the project history is later. What does the class's example from the instructor's textbook history show?
    - **A:** Whatever you type as the message becomes the text shown for that snapshot in the history. Descriptive messages, such as noting that you were cleaning up by deleting files, tell you which snapshot to jump back to if something was deleted by accident. Messages like "snapshot one, snapshot two" tell you nothing. In the instructor's textbook history, messages, a robot emoji marking work done with AI, and a co-instructor's entries showed at a glance who changed what. *(01:18:21)*

## 8. Assignment 1 tasks and discarding changes

*01:22:52–01:27:00*

- **Q:** Separate the files that change when you add a "My Notes" section to the practice report and re-render, and point out why the first submission involved only one of them.
    - **A:** Adding the notes changes the source `.qmd` file. Re-rendering then changes the rendered HTML, which now includes the notes section. So this time you should stage two files. In the first submission only the rendered HTML had to be staged, because the source had not been edited. *(01:23:52)*

- **Q:** Break down what happens when unwanted edits appear in the practice report, as in the example of a younger sibling typing in it. How do the diff, Discard Changes, and frequent commits work together?
    - **A:** The Source Control diff shows the unwanted edit: red for the text that was deleted and green for what replaced it. If you want the change, you take it through the snapshot process. If you don't, you right-click the file and choose Discard Changes, which reverts the file to its state before the edits. Committing whenever you have code you're happy with keeps that restore point recent, so you can always undo a later mistake. *(01:25:49)*

## 9. Viewing the HTML and self-contained reports

*01:34:36–01:38:19*

- **Q:** Break down what the embed-resources setting in the practice report's YAML header does to the figure from `hist()`. What does it gain, and what does it cost?
    - **A:** With resources embedded, the figure is not saved as a separate image. Instead, the image is converted into a huge block of encoded text inside the HTML file. Your computer can read that block and display it as the figure. The gain is a single self-contained file you can share. The cost is size: this report was 1.2 MB, which is large for text, and interactive figures make it bigger. *(01:36:15)*

## 10. Running code interactively in VS Code

*01:38:26–01:44:55*

- **Q:** Follow the sequence that made `summary()` on `patients` fail when the instructor ran it in the console. Which missing step caused the error, and how do the two fixes shown in class each deal with it?
    - **A:** R had just started up, and the instructor ran only the new `summary()` line at the bottom of the report. The chunk at the top that reads the `patients.csv` file into `patients` had never run, so R reported that `patients` was not found. One fix is to go to the top of the file and run the cells one at a time, in order. The other is Run All Cells from the command palette, which runs every cell from top to bottom. *(01:41:07)*

## 11. Re-rendering and pushing your edits; the other assignments

*01:44:02–01:47:47*

- **Q:** Point out where the HTML on GitHub falls out of step with the report if you edit the source, commit and push, but skip re-rendering. Which pairing of steps prevents this?
    - **A:** Editing the `.qmd` does not change the HTML. If you commit and push without re-rendering, GitHub gets the new source but the old HTML, and the HTML is what you are submitting. Re-rendering overwrites the existing HTML with the edits included. The instructor's advice was to do the two steps together: render right before you commit, then stage both files. *(01:44:55)*

- **Q:** Differentiate the practice report, which embeds its resources, from Assignment 2, whose YAML says only HTML format. What does each produce when rendered, and what does that change about what you stage?
    - **A:** The practice report embeds its figures, so rendering produces one HTML file that holds everything. Assignment 2 has no embed setting, so rendering creates the HTML plus a separate folder containing the figures. For Assignment 2 you may need to stage and push more files for the report to work on the other end. The instructor said this would be covered when the class gets to Assignment 2. *(01:46:48)*

## 12. Terminal versus R console, and restarting R

*01:47:47–01:52:43*

- **Q:** Distinguish the terminal from the R console in the Codespace's bottom panel on three points: how each prompt looks, what each one talks to, and what happens if you paste code into the wrong one.
    - **A:** The terminal's prompt shows your username and the folder name; there you type commands to the remote computer itself. The R console's prompt is a simple greater-than symbol, and there you run R code. They are almost two different languages for talking to the same computer. Code pasted into the wrong one won't work. *(01:48:45)*

- **Q:** Break down how R can end up in a state you don't understand, using the class's example of `patients` being changed to the number 3, and how the trash-can restart clears it.
    - **A:** While testing, you may run code out of order or paste lines into the console without keeping them all in the document. In the example, `patients` was changed to the number 3, so it is no longer a dataset, and later code fails with no obvious cause. Clicking the trash can kills the terminals. Running the R code again starts R fresh, and running everything from top to bottom rebuilds the state from the document alone. If an error remains, you can tell the instructors you restarted and reran everything, and what error you got. *(01:51:33)*

---

- prompt: prompt-recall-4-analyze.md @ a4a33f4
- prompt-hash: 1fe17cd65a6c
- model: claude-opus-5-5 (requested: opus)
- backend: claude
- inputs: transcript-plaud.md
- notes-input: notes-class-main--claude-opus-5-5.md @ 24bc99fc55b8
- generated: 2026-12-02
