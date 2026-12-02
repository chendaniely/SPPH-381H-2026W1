# Week 2: Codespaces, Quarto Reports and Git Checkpoints (Assignment 1 Walk-through)

Date: 2026-09-22

Instructor: Daniel Chen

## Summary

This session walked through the whole of Assignment 1 together in class. Last week was about checking that a dataset is trustworthy and telling R where a file lives. This week was about getting that dataset into a working compute environment and producing a small report from it. Students forked the course's HDSx workspace repository on GitHub and opened it in GitHub Codespaces, a coding environment that runs in the browser, so nothing had to be installed on their laptops. The instructor then took apart `practice-report.qmd`, a Quarto document that mixes ordinary prose with R code chunks. He showed how it renders into an HTML or PDF report that includes the code's output: a preview of the first rows of `data/patients.csv` and a histogram.

The biggest conceptual shift was the "two saves" idea. Saving a file with Ctrl/Cmd+S only changes your working copy. Nothing reaches GitHub, and nothing can be graded, until you stage the changed files, commit them with a descriptive message, and push them. The instructor demonstrated the Source Control panel: reading a diff (the list of what changed), staging with the plus button, discarding unwanted changes, committing and pushing. He then showed how to check on the GitHub website that the push worked. He also explained why people working in source files put a line break after each sentence: it keeps diffs readable, which matters even more when AI tools make large edits.

Several things went wrong live. Viewing the rendered HTML inside the browser-based Codespace didn't work, and a PDF render failed. The workaround for viewing the HTML is to right-click the file and download it. This led to an explanation of `embed-resources: true`, which packs figures into a single self-contained HTML file. The session closed with more of the VS Code interface: running code cells one at a time, why `summary(patients)` fails if the data hasn't been loaded yet, the difference between the terminal and the R console, and restarting R by trashing the terminals. The rest of class was work time on the assignment. Next week the class starts using Copilot inside Codespaces.

## Key takeaways

- Before using a non-government dataset (for example from Kaggle), trace it back to its original source, because many hosted datasets are synthetic and any claims made from them are not real.
- Saving a file is not the same as committing it: only work that has been staged, committed and pushed to your GitHub fork exists for grading.
- Fork the HDSx workspace into your own account, and always check that you are working in the copy under your own username.
- A Quarto (`.qmd`) document combines prose and R code chunks and can be rendered to HTML, PDF or Word from the same source file.
- Editing the `.qmd` does not update the HTML: re-render, then stage and commit both the source and the rendered file.
- Run code from the top of the document, because R cannot use `patients` until the chunk that reads the data has run; if you get into a confusing state, trash the terminals and rerun everything from the top.
- Never put passwords in a repository, because deleted content stays in the Git history.

## Knowledge Points

### 1. Session goals and the lecture-summary repository

*00:00:02–00:03:20*

- **Goal for today**: complete Assignment 1 together in class, so that by the end of the lecture most or all of it is done. A Canvas announcement listed the four links used in class.
- **Lecture-summary repository**: a GitHub repository the instructor maintains with one folder per lecture date. Each folder holds:
  - a **summary** document generated from the audio transcript;
  - the **console** capture: commands and the output that appeared on screen;
  - the **history**: just the commands that were run, on their own.
- **How to use it**: past students mostly skim the main headings, check whether they understand each one, and cross-reference the textbook, *Health Data Science: AI and Knowledge Translation* (HDSx): <https://ehsanx.github.io/HDSx/>. There are no exams in the course, so the summary is a practical reference, not something to memorise.

> [!WARNING]
>
> The summaries are AI-generated and can be wrong. The instructor has seen them get due dates wrong in another course. Follow what the syllabus says, not what a summary says.

### 2. Review of last week: paths, the data intake card, and fake datasets

*00:03:20–00:08:55*

- **Relative vs absolute paths**: last week covered how to tell R (or any program) where a data file lives on a computer.
- **Data intake card**: last week's assignment. It made students formally assess whether a dataset is reliable and suitable for its intended purpose. The course points students to government data sources first.
- **Kaggle**: a popular data-science site. It runs paid competitions (one advertised $850,000) and also hosts learning datasets that anyone can publish.
- **Why that matters**: a dataset on a general data hub can look perfect for your question and still be completely synthetic, made up just to demonstrate an analysis.

> [!WARNING]
>
> If you use a non-government data source, hunt down exactly where the data came from. It may turn out to come from a government source anyway. Many datasets on sites like Kaggle are completely fake. Students have made claims from them, and nothing they claimed was real.

### 3. The compute environment: GitHub Codespaces

*00:08:55–00:11:31*

- **No local installation**: students do not install anything on their own laptops for this course. It simplifies setup and grading. If you want a local setup, the instructor offers help in office hours or about half an hour before class.
- **GitHub Codespaces**: a computing environment that runs in the browser and is hosted by GitHub (on Microsoft's servers). It is where all homework is done.
- **This week's arc**: you already know where your dataset is and that it is fit for use. Now you load it and write a small report with it, using all the tools needed to create a report.
- **Prerequisite from week 0**: a registered GitHub username and the GitHub Student/Education pack, which provides what is needed for Codespaces.

### 4. Repositories: GitHub as a "Google Drive for code"

*00:11:49–00:17:19*

- **Repository**: a place on the internet where a project's code and files are stored. Think of it like a Google Drive or Dropbox folder, but built for code.
- **HDSx workspace**: the starting template repository the course set up. It has templates for all the assignments.
- **Beyond this course**: you can create a private repository for each of your courses and back up all your work there, including Word docs, PDFs and slides. It's free and roughly unlimited, but needs a bit more technical work. The web view won't open a PowerPoint, but you can always download the original.
- **The web copy is the master copy**: what is on the GitHub website is the final result and the only thing that gets graded. The instructor's analogy: a recording sitting on his laptop doesn't exist for students until he publishes it online.

> [!WARNING]
>
> If your work is only on your computer or in your Codespace and does not appear on the GitHub website, it cannot be graded.

### 5. Two saves: saving vs Git checkpoints (commits)

*00:17:19–00:21:24*

- **Opening a Codespace**: on the repository page, the green **Code** button has a **Codespaces** tab. It opens the repository's folder in a coding environment where you can write prose, run code and load data. The analogy: double-clicking a file in Google Drive opens it.
- **Git**: the *version control system* the course uses. It records checkpoints of your project, like Google Docs' or Dropbox's "restore from earlier version". This is different from Ctrl+Z, which disappears when you close the tab.
- **Manual checkpoints**: Google Drive and Dropbox checkpoint automatically every 10–15 minutes. Git never does. A checkpoint is called a **commit**, and you have to make every one yourself.
- **Why bother**: if your laptop breaks or your code stops working, you can roll back to an earlier commit. The same works for regular schoolwork, for example keeping both the original and the annotated version of a set of slides.

> [!WARNING]
>
> Just because you hit Ctrl/Cmd+S, see the file, and your code works does **not** mean it has been committed. The instructors can only see what has been committed and pushed. You have to save twice.

### 6. Forking the HDSx workspace

*00:21:24–00:25:57*

- **Fork**: your own copy of someone else's repository. Picture a main road (the course template) and a fork in it where you go your own way. You fork so that students aren't all working in the instructors' copy.
- **How**: while logged into GitHub, open the HDSx workspace link (link 2 in the Canvas announcement) and click **Fork** at the top of the page.
  - Keep the name `HDSx-workspace`.
  - Make sure the owner is **your** username.
  - Leave the other fields at their defaults and click **Create fork**.
- **Check**: the account name at the top of the page changes from the course account to yours. The fork counter on the original repository goes up as students fork it.
- **One fork per name**: you can't fork the same repository twice under the same name. A classroom organization might be set up later for the group assignment.
- The steps are in the textbook if you lose track.

> [!WARNING]
>
> When you work on code, make sure you are in the copy that shows **your** username, not the course's original.

### 7. README files and documenting your project

*00:25:57–00:30:50*

- **The assignment file**: there is no folder literally named "assignment one". Assignment 1 is the **practice report**.
- **README**: if GitHub sees a file named `README` (here `README.md`), it renders it nicely below the file list. It is "the file you should read": it documents the project and its folder structure.
- **AI-written documentation**: ChatGPT or Claude can draft much of a README, especially from a public repository URL, but only if you actually read and check the output.
- **Document generously**: write down even the sequence of buttons you click. Notes in the README travel with the project, so they're there on a new laptop, six months later, or when you share the project.

> [!WARNING]
>
> Never put a password or key in your repository. Repositories are public by default, and deleting the line later does not remove it from the Git history. This is one of the ways passwords and keys get leaked. If it happens, tell the instructors; there are ways to remove things from history.

### 8. The data folder and relative paths

*00:30:50–00:32:40*

- **Dataset location**: the data for this assignment is at `data/patients.csv` inside the repository.
- **Starting point**: in the Codespace, the starting point for any relative path is the project folder itself. To reach the data you go into `data` and find `patients.csv`.
- **Why the online setup helps**: there's no Desktop or Downloads folder to dig through, and moving files around a personal laptop can't break the path.
- **Link to last week**: this is where the relative/absolute path discussion pays off. The report loads this file by its relative path.

### 9. Anatomy of a Quarto document

*00:32:40–00:36:57*

- **`practice-report.qmd`**: the most important file for today. If you ignore the code-looking parts, it reads like an ordinary document.
- **YAML header**: the settings block at the top of the file.
  - `title` ("My first report");
  - `author` (replace it with your name);
  - `format`, for example HTML. The same document can also be rendered to PDF or a Word document.
- **HTML vs PDF**: PDFs are "what you see is what you get" and have pages, which is good for printing and handouts. Data scientists often share HTML reports because they open in a browser and can hold interactive figures.
- **Markdown syntax**: a line starting with `#` becomes a heading, and `**word**` makes a word bold. Writing the source instead of clicking buttons means one source document can be turned into slides, Word, PDF or HTML.

### 10. Line breaks in source files

*00:36:57–00:39:49*

- **One sentence per line**: the instructor puts a line break after each sentence. In Markdown, a single line break does not create visible space; you need a blank line to start a new paragraph.
- **Line numbers**: every line in a source file has a number. "Line 15" is a precise reference, unless line 15 holds a 500-word paragraph.
- **Tracking changes**: Git marks changes line by line, so short lines make it much easier to see exactly what changed (see theme 14).
- **Convention**: many people keep lines to around 80 characters, much like the page width of a printed book, so your eyes move left and right less.

### 11. Code chunks: mixing prose and code

*00:39:49–00:44:15*

- **Last week's code**: the only code seen last week was the line that reads the CSV file into a variable called `patients` (around line 24 of the report). The instructor noted in passing that this function is technically not the tidyverse one.
- **Code chunk syntax**: three backticks followed by `{r}` start a chunk, and three backticks end it. On a US keyboard the backtick key is to the left of the 1. Everything in between is run in the named language.
- **Data storytelling**: prose, code and the code's output live in one document. The instructor's example was a map, generated with R, of where the city's cherry blossom trees are planted.
- **Display options**: a chunk can show both code and output, hide the code and show only the output, or show the code and hide the output, depending on the story you're telling.

### 12. Launching the Codespace

*00:44:15–00:51:37*

- **Steps**: in your fork, click **Code** → **Codespaces** → **Create codespace on main**.
- **It takes time**: the first launch installs everything needed to render the report. It took about seven minutes in class, so start it early.
- **Raw source vs computing environment**: viewing a file on GitHub shows its raw source. The Codespace is where code can actually run.
- Students launched their Codespaces during a five-minute break, and the instructor answered questions (see Questions).

### 13. Navigating VS Code: files, the command palette and Markdown preview

*00:51:37–00:58:45*

- **VS Code**: the editor the Codespace runs. The **Explorer** (file icon) on the left lists exactly the same files as the repository's web page.
- **Command palette**: View → Command Palette, or Cmd+Shift+P (Mac) / Ctrl+Shift+P (Windows/Linux). It is a search box for every command in the editor.
  - If you forget Shift and get a different box, press Escape and try again, or type `>` at the start of the box.
- **Markdown preview**: type "preview" and choose **Markdown: Open Preview** to see `README.md` rendered, with bold text and headings.
- **Word wrap**: the editor can wrap a long line visually, but it is still one line. Turning wrap off shows how a 500-word line runs off the screen, which is why the instructor uses line breaks.
- **Quarto**: `.qmd` means Quarto Markdown. Quarto is a technical-writing tool that weaves together prose, code and code output, and it can build whole websites; the instructor's website is one. GitHub offers free hosting for websites.

### 14. Rendering the report to HTML and PDF

*00:58:45–01:10:00*

- **Restricted Mode**: if VS Code shows "Restricted Mode", click **Manage** → **Trust Folder**. Colour highlighting and other features then come back.
- **Visual cues**: code chunks get a different background colour. If ordinary text suddenly gets a chunk background, you have probably forgotten or misplaced a backtick.
- **Rendering**: turning the source into the final document, like exporting a video from its timeline. Open the command palette, type "Quarto", choose **Quarto: Render Document**, and pick a format (for example HTML, or "all formats").
  - The output panel shows each chunk running, then a line saying the output file was created; `practice-report.html` appears in the file panel.
- **What the rendered report shows**: the title and author from the YAML header, the headings, the prose, each R chunk, and its output under it.
  - `head()` shows the first six rows of `patients`.
  - `hist()` draws a histogram.
- **One source, two outputs**: the instructor rendered the same `.qmd` to PDF on his own machine and compared it side by side with the HTML. The default PDF template looks a bit different. To make a PDF, Quarto first converts the document to a `.tex` (TeX) file. The instructor prefers HTML, but not everyone knows how to open it.
- **Not yet on GitHub**: after rendering, refreshing the fork's web page shows that the new HTML file isn't there. This is the two-save problem again.

### 15. Staging, committing and pushing

*01:10:00–01:22:11*

- **Source Control panel**: the left-sidebar icon that looks like a graph with circles. It lists every file you have created or changed in the Codespace.
- **Diff**: click a file to see what changed. Added lines are green and removed lines are red. With one-sentence lines you can see exactly what changed; a 500-word line turns into one giant red block.
  - The instructor noted that AI tools often make massive changes that nobody reviews, and small diffs are what make review possible.
- **Staging**: click the **+** next to a file to mark it for the next commit, and **−** to unstage a file you added by accident. This lets you leave scratch files or failed outputs out of your homework.
  - For this week you only need to stage the rendered HTML, plus the `.qmd` once you've edited it. You can ignore other files Quarto creates.
- **Commit message**: type a short message that describes what you did, such as "quarto render practice report to HTML", then click **Commit**.
  - Messages build the project history. "snapshot one, snapshot two" tells you nothing when you need to find the commit before you accidentally deleted something.
  - The instructor showed the history of one of his textbooks: his messages, a robot emoji marking work done with AI, and a co-instructor's commits, which show at a glance who changed what.
- **Push**: committing is still not enough. Click the **⋯** (three dots) menu and choose **Push** to send your commits to GitHub.
- **Check it worked**: refresh your fork's web page. The file should be there with a recent timestamp ("a minute ago").

> [!WARNING]
>
> Don't forget to commit **and** push at the end. Work that hasn't been pushed to your repository is not what gets graded. Make commits more often than you think you need to.

### 16. Assignment 1 tasks and discarding changes

*01:22:52–01:27:00*

- **Tasks in the practice report**:
  - change the author to your actual name;
  - render and submit the HTML report, as just demonstrated;
  - edit the `.qmd` to add a section called "My Notes" (what you learned in class), then re-render;
  - add a small R calculation in a code chunk; even `3 + 3` is fine.
- **Two files this time**: after adding notes, you should stage two files, the changed `.qmd` source and the re-rendered HTML.
- **Discarding changes**: if unwanted edits appear (the instructor's example: a younger sibling typing in your file), right-click the file in Source Control and choose **Discard Changes**. The file returns to its last committed state.
- **Habit**: when you have written code you're happy with, run through the commit cycle, so you can always undo later mistakes.

### 17. Viewing the HTML and self-contained reports

*01:34:36–01:38:19*

- **The workaround**: the browser-based Codespace won't open a website inside a website. Right-click `practice-report.html` in the file panel, choose **Download**, and open it from your Downloads folder. The textbook has a video walkthrough of this.
- **`embed-resources: true`**: a setting in the report's YAML header. It packs the figures and styling into the single HTML file.
- **Under the hood**: open the HTML source and the figure appears as a huge block of encoded text, the PNG converted for the web.
- **Trade-off**: you get one file you can share, but a larger one (1.2 MB here, and bigger with interactive figures).

### 18. Running code interactively in VS Code

*01:38:26–01:44:55*

- **Pre-installed languages**: the Codespace already has R and Python. Python will be used in a couple of weeks for a small assignment, and setting it up locally is harder, which is part of why the environment is provided.
- **Running chunks**: each code chunk has a **Run Cell** button. You can also select code and press Cmd/Ctrl+Enter or Shift+Enter to send it to the R console.
- **`summary()`**: given a data frame, it reports summary statistics for every column. The instructor added `summary(patients)` at the bottom of the report.
- **Order matters**: running `summary(patients)` in a freshly started R gave an error that the object `patients` was not found, because the chunk that reads the data hadn't run yet. Run the chunks from the top, or use **Run All Cells** from the command palette.
- **Figures**: when chunks run interactively in the browser, plots may not pop up. Render the document and download the HTML to see them.

### 19. Re-rendering and pushing your edits; the other assignments

*01:44:02–01:47:47*

- **Re-render after editing**: changing the `.qmd` does not change the HTML. Render again, then stage both files together. Nothing stops you rendering right before you commit, so the source and output stay in step.
- **Final cycle**: stage, commit (for example "do assignment one"), push, and refresh GitHub to check the timestamp.
- **Timestamp check**: if the page still says "five minutes ago" when you know you just pushed, look at your files again. What is on GitHub should match your Codespace.
- **Later assignments**: the other non-project assignments already have folders in the workspace, and you work in those folders directly. Assignment 2's YAML says `format: html` without embedded resources, so rendering creates a separate folder of figures. You may need to commit more files; more on this in Assignment 2.

### 20. Terminal vs R console, and restarting R

*01:47:47–01:52:43*

- **Two consoles**: the bottom panel can be in either of two modes.
  - The **terminal**: its prompt shows your username and the folder name. Here you type commands to the operating system of the remote computer.
  - The **R console**: its prompt is just `>`. Here you run R code.
- **Common confusion**: R code pasted into the terminal won't work, and terminal commands won't work in R.
- **Restarting R**: if you have been running code out of order (for example you accidentally set `patients` to the number `3`), click the **trash can** to kill the terminals. Then run your R code again from the top; R starts fresh.
- **When asking for help**: say that you trashed the terminals, reran everything from the top, and what error you got.

### 21. Wrap-up, submission and next week

*01:52:52–01:56:04*

- **Submission**: submit the URL of your fork. The instructors grade what is in the online Git repository.
- **Shut down your Codespace**: close the Codespace tab when you're done. It shuts itself down after a few minutes of inactivity. There is also a way to shut down the server formally, but then it has to boot up again.
- **Next week**: the class starts using Copilot inside Codespaces to generate R code, and goes through its output piece by piece to understand and check it.
- **Work time**: the rest of class (about an hour) was for finishing the assignment, with the instructor walking around to help.

## Code from class

### Running R in the practice report

```r
summary(patients)   # summary statistics for every column; only works after the chunk that reads data/patients.csv has run
3 + 3               # the kind of small R calculation the assignment asks you to add in a chunk
```

The report's existing chunks read `data/patients.csv` into `patients`, show the first six rows with `head()`, and draw a histogram with `hist()`. Their exact arguments weren't shown clearly enough to reproduce here; see the file in your fork.

### What went wrong live

- **The HTML wouldn't open in the browser Codespace**: double-clicking, "open with", and VS Code's built-in Simple Browser all failed. A pop-up blocker may also have been involved. Fix: right-click `practice-report.html`, download it, and open it locally.
- **The PDF render failed**: the instructor had added a `pdf: default` line to the YAML header, and the render produced a `.tex` file but no PDF. He used the Source Control diff to spot the added line and deleted it rather than commit it. He left the failed output unstaged.
- **`patients` not found**: running `summary(patients)` before the data-loading chunk. Fix: run the cells from the top, or use **Run All Cells**.

## Questions

- **Q:** Should we copy the practice report into the assignments folder, or edit it where it is?
  **A:** For now, edit the practice report directly to keep things simple. Later reports will be done in the assignments folder.
- **Q:** A student had opened their fork but was still looking at the raw files rather than a working environment.
  **A:** On GitHub, clicking **Code** and viewing files shows the raw source. Going through **Code → Codespaces** opens the computing environment, which installs everything needed.
- **Q:** If we edit the source `.qmd` after rendering, does the HTML update automatically?
  **A:** No. You have to render again, and re-rendering overwrites the existing HTML. The instructor suggested `quarto preview` might give a live-updating view, but didn't confirm it.
- **Q:** (question inaudible) How can we see the rendered HTML if it won't open inside the Codespace?
  **A:** Right-click the HTML file in the file panel and download it, then open it from your Downloads folder. This is how the course has you check your work, and the textbook has a video walkthrough.

## Assignments

- [ ] Assignment 1 (practice report), due this week (no date stated in class): fork the HDSx workspace, put your name in the author field of `practice-report.qmd`, add a "My Notes" section and a small R calculation, render to HTML, then stage, commit and push both the `.qmd` and `.html`. Submit your fork's URL.

---

- prompt: prompt-notes.md @ 47ff9ea
- prompt-hash: d3f96f95a529
- model: claude-opus-5-5 (requested: opus)
- backend: claude
- inputs: transcript-plaud.md
- generated: 2026-12-02
