# Codespaces, Quarto reports and Git checkpoints: review questions, tier 3 — Apply

Date: 2026-09-22

Instructor: Daniel Chen

*Tier 3 of 5: Apply. Work each situation through before you read the answer; tiers 1 (Remember) and 2 (Understand) cover the facts and reasons it relies on.*

## 1. Review of last week: paths, the data intake card, and fake datasets

*00:03:20–00:08:55*

- **Q:** You find a dataset on Kaggle about the exact disease your health analysis is about. Before you use it, what do you do?
    - **A:** Trace exactly where the dataset came from, back to its original source. Many datasets on general data hubs like Kaggle are synthetic and were made up only to demonstrate an analysis. Even when a dataset looks like it meets all your goals, you have to confirm that it is real data. *(00:07:15)*

- **Q:** You trace a Kaggle dataset back and find that it originally came from a government data source. Which version do you check your analysis against?
    - **A:** Check against the original government source. Tracking the data back lets you verify the original data, not the copy someone re-hosted. *(00:08:13)*

- **Q:** You built a report from a Kaggle dataset, and you later learn that it was synthetic. What happens to the conclusions in your report?
    - **A:** None of them hold. A claim made from fake data is not a real claim, however convincing the dataset looked. This is why you check provenance before you analyse, not afterwards. *(00:08:13)*

## 2. Repositories: GitHub as a "Google Drive for code"

*00:11:49–00:17:19*

- **Q:** Your assignment works in your Codespace, but the file does not appear when you look at your repository on the GitHub website. Can it be graded?
    - **A:** No. The copy on the GitHub website is the master copy and is the only thing that gets graded. Work that exists only on your computer or in your Codespace effectively doesn't exist for the graders, just as a lecture recording doesn't exist for students until it is published online. *(00:16:21)*

- **Q:** Your Google Drive is getting full, and you want a backed-up place for the work from your other courses. How could you use GitHub for this?
    - **A:** Create a private repository for each course and upload your work there. Keep it private, because instructors usually don't want homework published. It is free and roughly unlimited, but it takes a bit more technical work. If anything happens to your computer, you can bring the files back down. *(00:14:25)*

- **Q:** You commit a PowerPoint file to a repository, and GitHub's web view won't display the slides. Have you lost the file?
    - **A:** No. Git tracks Word documents, PDFs and slides as well as code. The web interface just won't open a PowerPoint. You can still download the original file whenever you need it. *(00:15:24)*

## 3. Two saves: saving vs Git checkpoints (commits)

*00:17:19–00:21:24*

- **Q:** You press Ctrl+S on your report in the Codespace, your code runs fine, and then you refresh your repository on GitHub. What do you expect to see, and why?
    - **A:** You won't see your change. Saving and checkpointing are two separate steps, and Git makes no automatic checkpoints. Only work that has been committed (checkpointed) can be seen on the website. You have to save twice. *(00:20:55)*

- **Q:** You worked for an hour without making any Git checkpoints, and your code suddenly stops working. Can you roll back to how it was at the start of the hour?
    - **A:** Not with Git. Google Drive and Dropbox checkpoint on a schedule every ten to fifteen minutes, but Git's checkpoints are completely manual. You can only roll back to a commit you actually made. *(00:20:04)*

- **Q:** You want to keep both the original slides an instructor gave you and your own annotated version, using Git. In what order do you do it?
    - **A:** Save and commit the original slides first. Then annotate them and commit again. Both versions now exist as checkpoints, and you can compare the before and after. *(00:20:55)*

## 4. Forking the HDSx workspace

*00:21:24–00:25:57*

- **Q:** You open the HDSx workspace link while logged into GitHub, ready to start the assignment. What do you do first, and why?
    - **A:** Click **Fork** at the top of the page to make your own copy in your own account. Students should not all work in the instructors' copy, because that causes all sorts of problems. Your individual homework lives in your fork. *(00:22:20)*

- **Q:** You are on the "create fork" page. What do you check before clicking **Create fork**?
    - **A:** Check that the owner is your own username. Leave the name as `HDSx-workspace`, and leave the other fields at their defaults. *(00:24:07)*

- **Q:** You try to fork the HDSx workspace a second time under the same name. What happens?
    - **A:** It won't work. You can only have one copy with a given name, so you can't fork the same repository twice under the same name. *(00:24:07)*

- **Q:** You are about to start editing code and want to be sure you are in the right repository. What do you look for?
    - **A:** Check that the account name at the top of the page is your own username, not the course's account. When you work on the code, you must be in your fork, not the original. *(00:25:06)*

## 5. README files and documenting your project

*00:25:57–00:30:50*

- **Q:** You give Claude the URL of your public repository, and it drafts a `README.md` for you. What must you do before you keep the draft?
    - **A:** Actually read the output and check it. AI can generate a big chunk of the documentation, but having the raw source doesn't mean it got things right. AI summaries have even been seen getting due dates wrong. *(00:27:31)*

- **Q:** You keep forgetting the sequence of buttons you click to finish a task in the Codespace. Where do you record the steps, and why there?
    - **A:** Write them in the project's `README.md`. Notes in the README travel with the project: on a new laptop, six months later, or when you share the project. Notes in a separate folder are one more thing you have to go and find. *(00:29:23)*

- **Q:** You accidentally commit a password in your README, notice it, and delete the line. Is the password safe now? What do you do?
    - **A:** No. Repositories are public by default, and the deleted line is still in the Git history. This is one of the ways passwords and keys get leaked. Tell the instructors, because there are ways to remove things from the history. *(00:30:23)*

## 6. Anatomy of a Quarto document

*00:32:40–00:36:57*

- **Q:** You open `practice-report.qmd` to start Assignment 1. Which field in the header do you change first?
    - **A:** Change the `author` field to your actual name. The header also holds the `title` ("My first report") and the `format`. *(00:33:12)*

- **Q:** You need a version of your report to print as handouts, and another version that holds an interactive figure. Which output formats do you choose?
    - **A:** Choose PDF for the handouts, because PDFs have pages and are "what you see is what you get". Choose HTML for the interactive figure, because HTML opens in a browser, where interactive figures work. A PDF or Word document is static. *(00:34:10)*

- **Q:** You want the word "your" to appear in bold in your rendered report. What do you type in the source file?
    - **A:** Put two asterisks on each side: `**your**`. In the source you don't press Ctrl/Cmd+B as you would in Google Docs. The markup becomes bold when the document is rendered. *(00:35:08)*

- **Q:** A collaborator wants your report as a Word document, and you also need it as HTML. Do you have to rewrite it?
    - **A:** No. Because you work in the source document, the same `.qmd` file can be converted to Word, PDF, HTML or slides. You only change the output format. *(00:36:04)*

## 7. Line breaks in source files

*00:36:57–00:39:49*

- **Q:** You write a whole 500-word paragraph on line 15 of your source file, and someone tells you the typo is "on line 15". What problem do you have?
    - **A:** The reference is useless, because all 500 words are on line 15 and you can't tell where the typo is. Putting a line break after each sentence keeps every line short, so a line number points to a specific place. *(00:37:54)*

- **Q:** You put an entire paragraph on one source line, then render the report to PDF. How does the paragraph look in the output compared with writing it one sentence per line?
    - **A:** It looks the same in the rendered PDF or Word document. The only difference is in the source view, where the long line runs off the screen. The line breaks are there to make work in the source easier. *(00:38:51)*

- **Q:** You are setting a line length for the source files of your report. Roughly how long do you keep each line?
    - **A:** Around 80 characters. Lines of about that length end before they run off the screen. Like the page width of a printed book, they mean your eyes move left and right less. *(00:38:51)*

## 8. Code chunks: mixing prose and code

*00:39:49–00:44:15*

- **Q:** You want to add R code to your Quarto report between two paragraphs of prose. How do you mark it so that it runs as R?
    - **A:** Start the chunk with three backticks followed by `{r}`, and end it with three backticks. Everything between them is run in the language you named. On a US keyboard, the backtick key is to the left of the 1. *(00:40:47)*

- **Q:** You are writing a data story, such as a map of where the city's cherry blossom trees are, for readers who don't care about the code. How do you set up the chunk's display?
    - **A:** Hide the code and show only the output. A chunk can show both code and output, show only the output, or show the code and hide the output. You choose the combination that fits the story you are telling. *(00:43:15)*

- **Q:** You want one document where you explain a result in prose, show the code that produced it, and show the code's output. Which kind of document do you use?
    - **A:** A Quarto document with code chunks. Prose and code live side by side, and when the document is rendered, the output of each chunk appears with it. *(00:41:44)*

## 9. Launching the Codespace

*00:44:15–00:51:37*

- **Q:** You have forked the HDSx workspace and now need a place to run the report. In order, what do you click?
    - **A:**
        1. In your fork, click **Code**.
        2. Click **Codespaces**.
        3. Create the Codespace on main.

      This sets up and installs everything the report needs. *(00:43:15)*

- **Q:** Your new Codespace has been loading for several minutes and shows a ticking progress indicator. Is it broken?
    - **A:** Probably not. If it's ticking, it's loading, so let it load. There is a lot to install, and in class it took about seven minutes. That's why you click the button early. *(00:51:37)*

- **Q:** You click **Code** in your fork and are looking at the files, but you can't run anything. What has gone wrong?
    - **A:** You are viewing the raw source on GitHub. Go through **Code** → **Codespaces** to open the computing environment, where everything gets installed and code can actually run. *(00:46:21)*

- **Q:** You are about to start Assignment 1 and wonder whether to copy the practice report into the assignments folder first. What do you do?
    - **A:** Don't copy it. Edit the practice report directly where it is, which keeps things simple. Later reports are done in the assignments folder. *(00:45:44)*

## 10. Navigating VS Code: files, the command palette and Markdown preview

*00:51:37–00:58:45*

- **Q:** You press Ctrl+P instead of Ctrl+Shift+P, and a box opens, but the commands you expect are missing. How do you get to the command palette?
    - **A:** Either press Escape and use the correct combination (Ctrl+Shift+P, or Cmd+Shift+P on a Mac), or type `>` at the start of the box. Typing `>` turns it into the same command palette. *(00:53:57)*

- **Q:** You want to see `README.md` with its headings and bold text displayed nicely inside the Codespace. What do you do?
    - **A:** Open the command palette, type "preview", and choose **Markdown: Open Preview**. It shows the file you are looking at in its rendered form. *(00:54:55)*

- **Q:** You want to check that the files in your Codespace are the ones in your repository on GitHub. Where do you look?
    - **A:** Look at the file panel on the left side of VS Code. It should list exactly the same files as the repository's web page. After you checkpoint your work and refresh the web page, what you saved should show up there too. *(00:52:32)*

- **Q:** A paragraph in `README.md` looks like several lines in the editor, but it is all on line 3. How do you confirm that it's really one line?
    - **A:** Turn off word wrapping. The paragraph then runs off the edge of the screen. The editor was only wrapping it visually, which is why one-sentence-per-line breaks are worth adding. *(00:55:50)*

## 11. Rendering the report to HTML and PDF

*00:58:45–01:10:00*

- **Q:** You open your report in VS Code, the colour highlighting is missing, and the window says "Restricted Mode". What fixes it?
    - **A:** Click **Manage** and choose **Trust Folder**. The colour highlighting and the other features come back. *(00:58:45)*

- **Q:** In your `.qmd` file, a block of ordinary prose suddenly has the shaded background of a code chunk. What do you check?
    - **A:** Check the backticks: you have probably forgotten or misplaced one, so the editor thinks the prose is code. The background colour is the editor's cue that something isn't the code you meant. *(00:59:41)*

- **Q:** You want to turn `practice-report.qmd` into an HTML report. Which steps do you take?
    - **A:**
        1. Make sure the document is selected.
        2. Open the command palette and type "Quarto".
        3. Choose **Quarto: Render Document**.
        4. When it asks for a format, pick HTML.

      You can also choose to render all formats. *(01:00:38)*

- **Q:** You render your report to HTML, but no browser window opens. How do you tell whether the render worked?
    - **A:** Look at the output. It runs each chunk one at a time and, near the bottom, says it created `practice-report.html`. A matching `practice-report.html` file should then appear in the file panel on the left. *(01:01:41)*

- **Q:** Your report has a chunk that reads `data/patients.csv` into `patients`, then calls `head()` and `hist()`. What do you expect under those chunks in the rendered report?
    - **A:** Under `head()`, the first six rows of the dataset. Under `hist()`, a histogram. Unlike the source, the rendered report shows each chunk's code with its output beneath it. *(01:07:46)*

- **Q:** You try to render to PDF, and you get a `.tex` file but no PDF. Where did the process stop?
    - **A:** Quarto turns the `.qmd` into a TeX file, which is the source document for the PDF, and then makes the PDF from it. A `.tex` file without a PDF means the first step ran and the second did not. *(01:10:12)*

- **Q:** You have just rendered `practice-report.html` in your Codespace, and you refresh your fork on GitHub. Will you see the HTML file?
    - **A:** No. Saving and rendering only change the Codespace. The file reaches GitHub, which is what gets graded, only after the separate checkpoint process: stage, commit and push. *(01:10:12)*

## 12. Staging, committing and pushing

*01:10:00–01:22:11*

- **Q:** You have rendered your report and want it on GitHub. In order, what do you do?
    - **A:**
        1. Open the Source Control panel (the icon that looks like a graph with circles).
        2. Click **+** next to the files you want, to stage them.
        3. Type a descriptive message and click **Commit**.
        4. Open the three-dots menu and choose **Push**.
        5. Refresh your fork's web page to check that the change arrived.

      *(01:20:06)*

- **Q:** The Source Control diff shows a `pdf: default` line you added to the header, and the PDF render with it isn't working. You don't want to keep that change. What do you do?
    - **A:** Go back to the document, delete the line, and save. Look at the diff again: once the file matches its last checkpoint, it no longer appears in the list of changes. *(01:14:35)*

- **Q:** Source Control lists your rendered HTML, plus a leftover file from a PDF render that failed. You only want the HTML in your homework. What do you stage?
    - **A:** Click **+** only next to the HTML file, and leave the failed PDF output unstaged. Staging lets you keep scratch or test files out of the snapshot. If you add something by accident, click **−** to unstage it. *(01:15:33)*

- **Q:** You are about to commit and are tempted to type "snapshot one". What do you write instead, and why?
    - **A:** Write a message that roughly describes what you did, for example "quarto render practice report to HTML". The messages become your project history. If you later delete something by accident, a descriptive history tells you which snapshot to go back to. *(01:17:29)*

- **Q:** You clicked **Commit**, refreshed your fork on GitHub, and the file still isn't there. What is missing?
    - **A:** The push. Committing only creates the snapshot in the Codespace. You still have to open the three-dots menu and click **Push** to send it to the repository. *(01:20:06)*

- **Q:** An AI tool rewrites a large part of your file, and the diff is one giant red block. Why is this a problem, and what makes changes reviewable?
    - **A:** You can't tell what actually changed inside the block, so nobody really reviews it. Keeping changes small and lines short gives you small, readable diffs that you can check line by line. *(01:13:07)*

## 13. Assignment 1 tasks and discarding changes

*01:22:52–01:27:00*

- **Q:** You add a "My Notes" section to `practice-report.qmd` and re-render. How many files do you expect to stage, and which ones?
    - **A:** Two: the edited `.qmd` source and the re-rendered HTML that now contains your notes. The change now lives in two files, not just the one rendered file. *(01:23:52)*

- **Q:** The assignment asks for a small R calculation in your report. What is enough to satisfy it?
    - **A:** A code chunk with something as simple as `3 + 3`. The point is to hand-write a piece of R code inside an R chunk. *(01:23:52)*

- **Q:** Someone typed a lot of random text into your report and saved it. Source Control shows the file as changed. How do you get back to your last checkpoint?
    - **A:** Right-click the file in Source Control and choose **Discard Changes**. The file goes back to its last committed state. *(01:25:49)*

- **Q:** You have just written some R code you're happy with, and you're about to try something riskier. What do you do first?
    - **A:** Go through the commit cycle now. The more often you make snapshots, the easier it is to undo just the part that goes wrong later. *(01:25:49)*

## 14. Viewing the HTML and self-contained reports

*01:34:36–01:38:19*

- **Q:** You try to open `practice-report.html` inside the browser-based Codespace, and nothing displays. How do you check your rendered report?
    - **A:** Right-click the file in the file panel, choose **Download**, and open it from your Downloads folder. The browser Codespace won't display a website inside a website. Downloading is how you double-check your work. *(01:35:17)*

- **Q:** You email a classmate just the single `practice-report.html` file, and the report includes a histogram. Will the figure show up for them?
    - **A:** Yes, as long as the header has `embed-resources: true`. That setting packs the figure into the HTML file itself as a block of encoded text. The single file is all they need. *(01:36:15)*

- **Q:** You add a large interactive figure to a report that embeds its resources. What do you predict happens to the file?
    - **A:** It gets bigger. The practice report was already 1.2 MB, and an interactive figure adds more. You trade a larger download for a single, shareable, self-contained file. *(01:37:12)*

## 15. Running code interactively in VS Code

*01:38:26–01:44:55*

- **Q:** R has just started. You add `summary(patients)` at the bottom of the report and run only that line. You get an error that `patients` was not found. What fixes it?
    - **A:** The data hasn't been read in yet, so R has no `patients` object. Run the cells from the top of the file one at a time. Or use **Run All Cells** from the command palette, which runs every cell from top to bottom. *(01:41:07)*

- **Q:** You want to test one chunk while you work, without rendering the whole report. What are your options?
    - **A:** Click the **Run Cell** button on the chunk, or select the code and press Cmd/Ctrl+Enter or Shift+Enter. The code runs in the R console. *(01:41:07)*

- **Q:** You have loaded `patients` and want a quick overview of every column. What do you run, and what do you expect?
    - **A:** Run `summary(patients)`. Given a dataset, `summary()` does its best to give a set of summary statistics for every column. *(01:42:33)*

- **Q:** You run the histogram chunk interactively in the browser Codespace, and no plot appears. How do you see the figure?
    - **A:** Render the document, then download the HTML. The plot is created, but in the browser-based environment it doesn't pop up, so you see it in the rendered file. *(01:44:55)*

## 16. Re-rendering and pushing your edits; the other assignments

*01:44:02–01:47:47*

- **Q:** You already rendered `practice-report.html`, and then you edit the `.qmd`. Do you expect the HTML to contain your edit?
    - **A:** No. Editing the `.qmd` does not automatically update the HTML. You have to render again, and the new render overwrites the existing HTML file. *(01:27:25)*

- **Q:** You have finished your edits and are about to make a checkpoint. How do you keep the source and the rendered report in step?
    - **A:** Render the document right before you commit, then stage the `.qmd` and the HTML together. If you render only afterwards, the committed HTML won't match your source. *(01:44:55)*

- **Q:** You push your work, refresh your fork, and the file still says "five minutes ago", even though you just pushed. What do you do?
    - **A:** Treat it as a warning sign. Double-check your files and scroll down the page: what is on GitHub should match your coding environment. A recent push should show a timestamp of about a minute ago. *(01:45:51)*

- **Q:** You render Assignment 2, whose header says `format: html` without embedded resources. How will committing it differ from the practice report?
    - **A:** Rendering creates a separate folder containing the figures, instead of putting them inside the HTML. You may need to add and commit more files for the report to work on GitHub. *(01:46:48)*

## 17. Terminal vs R console, and restarting R

*01:47:47–01:52:43*

- **Q:** You paste R code at a prompt in the bottom panel that shows your username and a folder name, and it fails. What went wrong?
    - **A:** You are in the terminal, which takes commands for the computer, not in the R console. The R console's prompt is just `>`. Run a piece of R code from your document to get into R mode. *(01:49:42)*

- **Q:** You have been running code out of order, and at some point `patients` was set to the number `3`. Now your code fails in confusing ways. What do you do?
    - **A:** Click the trash can to throw away all the terminals. Then run your R code again from the top. R starts fresh, so `patients` is read in again from the data. *(01:51:33)*

- **Q:** You trashed the terminals, reran everything from the top, and still get an error. What do you tell the instructor when you ask for help?
    - **A:** Say that you trashed all the terminals and reran your code from the top, and give the error message you get now. That shows the problem isn't left over from running code out of order. *(01:50:38)*

## 18. Wrap-up, submission and next week

*01:52:52–01:56:04*

- **Q:** You have committed and pushed your practice report. What do you submit for grading?
    - **A:** Submit the URL of your fork. The graders look at everything in your online Git repository, so the work has to be pushed there. *(01:55:03)*

- **Q:** You have finished your homework in the Codespace. What do you do before you walk away?
    - **A:** Close the Codespace tab so that everything shuts down. It shuts itself down after a few minutes of inactivity, but you don't want it running all the time. *(01:54:07)*

- **Q:** You formally shut down the Codespace's server, and later you want to work again. What happens?
    - **A:** The server has to boot up again before you can work, so expect to wait for it to start. *(01:54:07)*

---

- prompt: prompt-recall-3-apply.md @ a4a33f4
- prompt-hash: c587751add14
- model: claude-opus-5-5 (requested: opus)
- backend: claude
- inputs: transcript-plaud.md
- notes-input: notes-class-main--claude-opus-5-5.md @ 24bc99fc55b8
- generated: 2026-12-02
