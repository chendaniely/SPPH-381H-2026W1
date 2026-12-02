# Codespaces, Quarto reports and Git checkpoints: review questions, tier 2 — Understand

Date: 2026-09-22

Instructor: Daniel Chen

*Tier 2 of 5: Understand. Explain each answer in your own words before you read it; tier 1 (Remember) covers the facts, tiers 3 to 5 put them to use.*

## 1. Session goals and the lecture-summary repository

*00:00:02–00:03:20*

- **Q:** In each lecture folder of the lecture-summary repository, what is the difference between the console file and the history file?
    - **A:** The console file holds what was actually dumped on the screen: the commands together with their outputs. The history file holds only the commands that were run, on their own. *(00:01:00)*

- **Q:** Explain why the instructor says to treat the lecture summary documents with some caution.
    - **A:** The summaries are produced by AI from a transcript of the audio recording, so parts of them can be transcribed or summarized incorrectly. In another course they have even gotten due dates wrong. Follow what the syllabus says, not what the summary says. *(00:02:53)*

- **Q:** Why is the lecture summary meant as a reference rather than something to study for a test?
    - **A:** There are no exams in this course, and it is a very practical course. You do not need to know everything that went on in class. The summary is there so you can look up a concept, topic or name when you need it. *(00:02:53)*

## 2. Review of last week: paths, the data intake card, and fake datasets

*00:03:20–00:08:55*

- **Q:** What problem was last week's discussion of relative and absolute paths meant to solve?
    - **A:** When you have a dataset on your computer, you need some way for a programming language, or your computer, to find that particular file. Relative and absolute paths are the ways of pointing to where the file lives. *(00:03:50)*

- **Q:** Explain the purpose of the data intake card from last week's assignment.
    - **A:** It is meant to make you assess the quality of a dataset. In this course you will look for data for a health analysis. The card makes you ask whether a dataset or data source is reliable and correct for the purpose you intend to use it for. *(00:04:46)*

- **Q:** Why does a dataset hosted on a general data hub such as Kaggle not show that the data are real?
    - **A:** People publish their own datasets to Kaggle as a general data hub. A dataset can seem to meet all your goals and still be completely synthetic and made up, hosted only so someone could do a data science example. *(00:07:15)*

- **Q:** Why should you hunt down the original source of any non-government dataset before using it?
    - **A:** Many such datasets sound really good but are completely fake. Any claims you make from them are not real. Students in the instructor's other classes have made claims from fake data. Tracing the source lets you check the original data, and it may turn out to come from a government source anyway. *(00:08:13)*

## 3. The compute environment: GitHub Codespaces

*00:08:55–00:11:31*

- **Q:** Why does this course have students work in a browser-based environment instead of installing software on their own laptops?
    - **A:** Using a compute environment that runs in the browser, hosted by GitHub, makes things a little easier in terms of compute and in terms of grading. Students who want a local setup can still get help in office hours or before class. *(00:09:07)*

- **Q:** Summarize how this week's work builds on last week's.
    - **A:** Last week was about making sure you know where your dataset is and that it is okay to use. This week you actually load it. Then you write a small report with it, using all the tools needed to create a report. *(00:10:06)*

- **Q:** Explain what role GitHub Codespaces plays in the course.
    - **A:** Codespaces provides the compute environment. It is where the class does its computing and where you work on your homework assignments. The GitHub username and education pack from week zero should give you what you need to use it. *(00:10:06)*

## 4. Repositories: GitHub as a "Google Drive for code"

*00:11:49–00:17:19*

- **Q:** How is a GitHub repository like a Google Drive folder, and how is it different?
    - **A:** Like Google Drive, it is a place in the cloud where your work is stored, and you interact with it online. The differences are that it is a special place for handling code, and you have to do an extra step to do a save. *(00:12:30)*

- **Q:** Why might you keep a private repository for each of your other courses, and what is the catch?
    - **A:** A repository is free and roughly unlimited storage. If anything happens to your computer, your work is still on the internet and you can bring it back down. The catch is that it takes a bit more technical work. Keep these repositories private, because instructors usually don't want homework published publicly. *(00:14:25)*

- **Q:** Explain what happens when you put a non-code file such as a PowerPoint in a repository.
    - **A:** Word docs, PDFs and PowerPoint slides can all be tracked in the system. The web interface won't open a PowerPoint for you. You still have the original file and can download it when you need it. *(00:15:24)*

- **Q:** Why should you treat the copy of your work on the GitHub website as the master copy?
    - **A:** What is on the web is what gets graded. If your work is only on your computer or in your working space and doesn't show up on the site, it cannot be graded. The instructor compared this to his lecture recording: until he puts it on the website, it doesn't exist for students. *(00:16:21)*

## 5. Two saves: saving vs Git checkpoints (commits)

*00:17:19–00:21:24*

- **Q:** How does the Codespace button let you work in the course without installing anything on your computer?
    - **A:** The Codespace takes the repository's folder and loads it in a coding environment. That environment runs on Microsoft's resources, not on your laptop. It is like double-clicking a document in Google Drive to open it, except the view you get lets you type, run code, write prose and load data. *(00:17:19)*

- **Q:** Explain the difference between saving a file with Control S in the coding environment and making a Git checkpoint.
    - **A:** Saving a file does not create a snapshot in the web view. A checkpoint, called a commit, is a separate step that you must take on purpose. Only committed work can be seen by the instructors. That is why you have to save things twice. *(00:21:24)*

- **Q:** Compare a Git checkpoint with pressing Control Z in a document.
    - **A:** Control Z stops working once you close the tab. A checkpoint is like the restore option in Google Docs or Dropbox that brings back the document as it was some time ago. Git works by making checkpoints of that kind. *(00:19:12)*

- **Q:** How do Git's checkpoints differ from the ones Google Drive and Dropbox make?
    - **A:** Google Drive and Dropbox checkpoint for you on a schedule, usually every ten to fifteen minutes. In Git, checkpoints are completely manual, and nothing is checkpointed automatically. You have to be explicit every time. *(00:20:04)*

- **Q:** Why are checkpoints worth the effort?
    - **A:** If something happens to your laptop, or your code suddenly stops working, you can in theory roll back to a previous checkpoint and start over. The same idea works for other schoolwork. For example, you could checkpoint the original slides and then keep the annotated version as a separate copy. *(00:20:04)*

- **Q:** Why does the instructor warn that working code and a saved file are not enough?
    - **A:** Hitting Control S, seeing the file and having the code work does not mean anything has been checkpointed. The instructors can only see what has been checkpointed, or committed. The checkpoint process is completely manual, so it is easy to forget. *(00:20:55)*

## 6. Forking the HDSx workspace

*00:21:24–00:25:57*

- **Q:** Why does each student need to fork the HDSx workspace instead of working in the course's copy?
    - **A:** The course's copy belongs to the instructor account. Having all students do their work in the same spot causes all sorts of problems. The assignments are individual, so each student needs their own copy in their own account. *(00:22:20)*

- **Q:** Explain where the name "fork" comes from.
    - **A:** Picture a main road, which is the homework template. A fork is where you branch off to make your own copy and do your own thing. In this class, your fork is your own work for your homework assignments. *(00:23:13)*

- **Q:** Why might the instructor change the name of his demo forks when he reviews things?
    - **A:** You can only have one copy with a given name. You cannot fork the same repository several times under the same name. *(00:24:07)*

- **Q:** Why should you check that the repository you are working in shows your own username?
    - **A:** Your fork still keeps a reference back to the original course repository. You need to be working on the code in the version under your username. *(00:25:06)*

- **Q:** What does the fork counter on the course repository tell the instructors?
    - **A:** The number should go up as more students fork the repository. That gives the instructors a way to see that people are not stuck somewhere. *(00:25:06)*

## 7. README files and documenting your project

*00:25:57–00:30:50*

- **Q:** Explain how GitHub treats a file named `README`, and what such a file is for.
    - **A:** When GitHub sees a file whose name begins with README, it renders that file in a prettier form below the files. As the name says, it is the file you should read. It typically documents the project, such as its folder structure. *(00:26:33)*

- **Q:** Under what condition is it acceptable to let an AI tool such as ChatGPT or Claude generate a README?
    - **A:** Generating documentation can be largely automated, but only if you actually read the output. Giving the tool the raw source does not mean it does the right things. The instructor has seen AI summaries of his own lectures get due dates wrong. *(00:28:27)*

- **Q:** Why does the instructor suggest keeping your notes in the README rather than in a separate folder on your computer?
    - **A:** Notes in the README travel with the project. On a different laptop, when sharing with someone, or six months later on a new laptop, the documentation is there wherever the project is. You don't have to search two different places for the project and its notes. *(00:29:23)*

- **Q:** Why is deleting a password that you accidentally committed not enough to protect it?
    - **A:** Repositories are public by default, and the snapshots stay in the history. Deleting something from the main view does not remove it from the history. This is one of the ways passwords and keys get leaked. If it happens, tell the instructors, because there are ways to remove things from history. *(00:30:23)*

## 8. The data folder and relative paths

*00:30:50–00:32:40*

- **Q:** Explain how the practice report finds `patients.csv` in the Codespace.
    - **A:** The starting point is wherever the project folder is. The file sits in a subfolder called `data`. To reach it you go into `data`, and `patients.csv` is there. *(00:32:13)*

- **Q:** Why does working online, rather than on your own computer, make loading the data simpler?
    - **A:** Last class showed that the right relative path depends on your starting point. On a personal computer that can change if you move things around. The online environment gives everyone the same starting point. *(00:31:20)*

- **Q:** Compare finding the data file in the Codespace with finding a file on your own laptop.
    - **A:** In the Codespace there is no Desktop, and no Downloads folder where the file might be hiding. You simply open the `data` folder in the project, and the CSV is there. *(00:32:13)*

## 9. Anatomy of a Quarto document

*00:32:40–00:36:57*

- **Q:** What does the format setting at the top of the practice report control, and why would you change it?
    - **A:** It sets what the source document is turned into: HTML, PDF or a Word document. You choose it based on the output you need and how you are trying to share the document. *(00:33:12)*

- **Q:** Compare PDF and HTML reports as the instructor described them.
    - **A:** A PDF is almost "what you see is what you get" and needs no special tooling, but it is static. Data scientists often share HTML reports because they open in a browser. That means a report can include interactive figures, which a PDF or Word doc cannot. *(00:34:10)*

- **Q:** How does making a word bold in the source document differ from doing it in Google Docs?
    - **A:** In Google Docs, Control or Command B makes the text look bold right away. In the source document you put two stars around the term. It becomes bold only when the document is rendered. *(00:35:08)*

- **Q:** Explain the main benefit of writing the source document instead of formatting text with buttons.
    - **A:** Because you have the original source document, it can be converted into anything else. The same document can become slides, PowerPoint, a Word doc, a PDF or HTML. *(00:36:04)*

## 10. Line breaks in source files

*00:36:57–00:39:49*

- **Q:** Why does the instructor put a new line after each sentence in a source file?
    - **A:** When you make changes to a file, the changes are marked line by line. Every line also has a line number. Short lines make it easy to say "line fifteen" and both look at the same text. That stops working if line fifteen holds five hundred words. *(00:37:54)*

- **Q:** Explain why a paragraph written on a single line and the same paragraph split across many lines look the same in the final document.
    - **A:** A single line break in the source does not create a visual space in the rendered output. Either way the paragraph looks the same in the PDF or Word document. The difference only shows in the source view, where a single long line runs off the screen. *(00:38:51)*

- **Q:** Why do many lines in source files end around eighty characters?
    - **A:** It is like the page width of a printed book. Line breaks mean your eyes move left to right less. People add them to the source format to make many things easier. *(00:38:51)*

## 11. Code chunks: mixing prose and code

*00:39:49–00:44:15*

- **Q:** Why does a Quarto document need special syntax around code?
    - **A:** The document has to separate regular prose from text that is code to be run. Three backticks followed by `{r}` start a chunk. Everything between that line and the closing backticks is run using the language specified. *(00:40:47)*

- **Q:** Explain how mixing prose and code in one document helps you tell a data story.
    - **A:** You can write regular prose, include the code you want to talk about, and have the document generate the code's output. The instructor's example used R to make a map of where cherry blossom trees are planted in the city. The map sat next to the explanatory text. *(00:42:24)*

- **Q:** Give an example of how a code chunk can be displayed, and explain why you would choose one display over another.
    - **A:** You can show both code and output, hide the code and show only the output (as in the cherry blossom map), or show the code and hide the output. Which you pick depends on how you are trying to tell your story. *(00:43:15)*

## 12. Launching the Codespace

*00:44:15–00:51:37*

- **Q:** Why did the instructor ask students to start creating their Codespace before the break?
    - **A:** Creating the Codespace does all the installation and setup needed to load the dataset and render the document. That takes time, about seven minutes in class. If it is still ticking, it is loading, so let it load. *(00:51:37)*

- **Q:** What is the difference between viewing the practice report on the GitHub page and opening it in the Codespace?
    - **A:** Viewing a file on the GitHub page shows the raw source. Clicking through to the Codespace opens the computational environment, which installs everything needed to run the code. *(00:46:21)*

- **Q:** Why does this week's practice report get edited in place rather than copied into the assignments folder?
    - **A:** It keeps things simple for now. Later reports will be done in the assignments folder. *(00:45:44)*

## 13. Navigating VS Code: files, the command palette and Markdown preview

*00:51:37–00:58:45*

- **Q:** How are the files in the Codespace's left-hand panel related to the files on your repository's web page?
    - **A:** They should be the exact same files. You do your work and save it in the Codespace, then do the checkpoint step. When you refresh the web page, what you saved should show up there. *(00:52:32)*

- **Q:** If you open the command palette but the commands you expect don't appear, what has probably happened, and how do you fix it?
    - **A:** You probably forgot the Shift in Control/Command Shift P and opened a different box. Press Escape and use the correct key combination. Or type the greater-than symbol at the start of the box, which gives you the same command palette. *(00:53:57)*

- **Q:** What does the Markdown preview of `README.md` show you about the source file?
    - **A:** It shows the file in its prettier form: headings look like headings, and the word "your" appears bold. In the source, that bold word is just "your" with two asterisks around it. *(00:54:55)*

- **Q:** Explain why the instructor turns word wrapping off in the editor.
    - **A:** With word wrap on, a long line is wrapped visually and looks like a paragraph, but it is still a single line. With wrap off, a 500-word line runs off the edge of the screen, which makes the problem obvious. That is why he uses line breaks instead. *(00:56:48)*

- **Q:** Why do many people in data science like rendering Quarto documents to HTML?
    - **A:** HTML means you can put the output on a website. GitHub gives free hosting for things that are websites, so you can put your work on the internet for free. *(00:57:47)*

## 14. Rendering the report to HTML and PDF

*00:58:45–01:10:00*

- **Q:** Why should you trust the folder if VS Code opens in Restricted Mode?
    - **A:** In Restricted Mode, features such as colour highlighting are missing. Clicking Manage and Trust Folder brings them back. *(00:58:45)*

- **Q:** What does it mean if ordinary text in a Quarto document suddenly gets a code chunk's background colour?
    - **A:** The editor gives code chunks a different background so you can see what is code. If text that isn't meant to be code gets that background, the IDE is telling you that you have probably forgotten a backtick somewhere. *(00:59:41)*

- **Q:** Explain what "rendering" a Quarto document means, using the instructor's analogy.
    - **A:** In video work you edit on a timeline and then create the final video; that last step is called rendering. Rendering a Quarto document takes the source and produces the final document in a chosen format, such as HTML. *(01:00:38)*

- **Q:** How does the rendered report differ from the `.qmd` source, and why is that useful?
    - **A:** The source contains only the code. In the rendered version the R code has actually been run, so its output appears beneath it: the first six rows from `head()` and the histogram from `hist()`. The result is an actual file you can send to anyone. *(01:07:46)*

- **Q:** Compare the PDF and HTML renderings of the same practice report.
    - **A:** Both come from the one QMD source and show the code with its output, but the default PDF template looks slightly different. PDFs have pages, which makes them easier for printing and handouts. A PDF also suits people who don't know how to open an HTML document. HTML suits interactive components. *(01:08:16)*

- **Q:** Why do the rendered files not appear on your fork's web page right after rendering?
    - **A:** Rendering, saving and seeing that the code works all happen only in the coding environment. Getting them onto the site is the separate second step of the two-step process. The site is what gets graded, not the coding view. *(01:10:12)*

## 15. Staging, committing and pushing

*01:10:00–01:22:11*

- **Q:** How does the Source Control panel help you review your own work?
    - **A:** It keeps track of every file you have created or changed in the coding environment. When you click a file, it shows the lines you added or removed. That quickly tells you which files changed and where. *(01:12:36)*

- **Q:** Why does having one sentence per line matter when you read a diff?
    - **A:** Changes are shown line by line. If a 500-word paragraph sits on one line, any edit shows the whole paragraph as a giant red block, and you can't tell what actually changed. Small changes are much easier to review. *(01:13:07)*

- **Q:** Why did the instructor raise AI tools when talking about diffs?
    - **A:** LLMs and AI tools often make massive changes, and nobody reviews them. Changes that large are really hard to review. Keeping changes small is what makes it possible to check your work. *(01:13:07)*

- **Q:** Explain why a file disappears from the Source Control list after you undo your edits to it.
    - **A:** The panel lists only files that have changes. Once the instructor deleted his added line and restored the line he had removed, the file matched its last snapshot again. With no changes, it no longer showed up. *(01:14:35)*

- **Q:** Why is staging files with the plus button useful, rather than snapshotting everything at once?
    - **A:** It lets you separate what you actually want to save from things you are only testing, such as scratch files or the failed PDF output. You choose exactly which files go into the snapshot. If you add something by accident, the minus button takes it back out. *(01:15:33)*

- **Q:** Why should a commit message describe what you did?
    - **A:** The message becomes the text in the project's history. A descriptive history helps you find things later. For example, after a cleanup in which you deleted something by accident, you know which snapshot to jump back to. Messages like "snapshot one, snapshot two" tell you nothing. *(01:17:29)*

- **Q:** How do the commit messages in the instructor's textbook repository help him work with a co-instructor?
    - **A:** They make it clear who did what. A robot emoji marks work done with AI. His co-instructor's messages show, for example, that he worked on the week one review. That gives the instructor context on what has changed and whether it touches his own work. *(01:19:12)*

- **Q:** Explain the difference between committing and pushing.
    - **A:** Committing creates the snapshot in your coding environment's history. Refreshing the web page shows the files are still not there. Pushing sends your snapshots to the actual repository on GitHub, which is what gets graded. *(01:20:06)*

## 16. Assignment 1 tasks and discarding changes

*01:22:52–01:27:00*

- **Q:** Why does the assignment ask for a small R calculation, even something like three plus three?
    - **A:** The point is not the calculation. It is to get you to hand-write a piece of R code as an R chunk in the document. *(01:23:52)*

- **Q:** Explain what "Discard Changes" in the Source Control panel does and when you would use it.
    - **A:** If edits appear that you don't want, for example a younger brother typing in your document, right-click the file and choose discard changes. All of those changes are reverted, and the file goes back to how it was before. *(01:25:49)*

- **Q:** Why does the instructor recommend making a commit whenever you are happy with some code?
    - **A:** Each commit is a point you can return to. If something goes wrong later, you can always undo that piece. *(01:26:46)*

- **Q:** If you edit the `.qmd` file after rendering it, what happens to the HTML file?
    - **A:** The HTML does not update automatically when you edit the QMD document. When you render again and the HTML already exists, it is overwritten. *(01:27:25)*

## 17. Viewing the HTML and self-contained reports

*01:34:36–01:38:19*

- **Q:** Why do you have to download the rendered HTML file to check your report?
    - **A:** The Codespace runs in a browser, and it won't open a website inside a website. Right-click the file, download it, and double-click it in your Downloads folder to see the actual report. *(01:35:17)*

- **Q:** Explain what the YAML header line that sets embed resources to true does in the practice report.
    - **A:** It makes the HTML file self-contained. The code generates a figure, and that figure is saved inside the HTML file itself. In the file's source, the PNG is turned into a large block of text encoded for the web, which your browser renders as the figure. *(01:36:15)*

- **Q:** What is the trade-off of a self-contained HTML report?
    - **A:** You get a single file to share with other people, even with interactive figures. In exchange the file is larger, 1.2 megabytes here, because everything has to be packed into that one document. *(01:37:12)*

## 18. Running code interactively in VS Code

*01:38:26–01:44:55*

- **Q:** Why does the course set up R and Python in the Codespace in advance?
    - **A:** Installing Python in particular is a bit more complicated, because your computer has to be able to find everything. Setting up the environment beforehand avoids that problem. *(01:39:13)*

- **Q:** What does `summary(patients)` produce?
    - **A:** Given a dataset, `summary()` goes through every column and tries its best to give a sequence of summary statistics for each one. *(01:42:33)*

- **Q:** Interpret the error that `patients` was not found when `summary(patients)` was run on its own.
    - **A:** R had just started up, and only that one command had been run. The chunk that reads in the dataset had not run yet, so `patients` did not exist. The fix is to run the cells from the top, one at a time. *(01:41:07)*

- **Q:** Why is "run all cells" a convenient way to run your document?
    - **A:** It runs all the cells in the current document from top to bottom. That is a convenient way to make sure all your code executes from beginning to end. *(01:41:07)*

- **Q:** Why might a plot not appear when you run its chunk interactively in the Codespace?
    - **A:** The code does run and the plot is created, but in the browser-within-a-browser setup it doesn't pop out. A pop-up blocker may also be involved. To see the figure, render the document and download the file. *(01:44:55)*

## 19. Re-rendering and pushing your edits; the other assignments

*01:44:02–01:47:47*

- **Q:** Why should you render the document before committing your edits to the `.qmd` file?
    - **A:** Changing the QMD file does not change the HTML. The HTML only updates when you render. Nothing stops you rendering right before you save the checkpoint, so you can add the source and the HTML together. *(01:44:55)*

- **Q:** After pushing, what does it mean if the timestamp on the GitHub page still says "five minutes ago"?
    - **A:** It is a visual cue that your latest work may not have arrived. Double-check your files: what you see on the site should match what is in your coding environment. *(01:45:51)*

- **Q:** Why might rendering Assignment 2 require committing more files than the practice report did?
    - **A:** Assignment 2's format is HTML without the embedded-resources setting. Rendering it creates a separate folder with the figures instead of putting them in the document. You may need to add more files to get it all working on the other end. *(01:46:48)*

## 20. Terminal vs R console, and restarting R

*01:47:47–01:52:43*

- **Q:** Explain the difference between the terminal and the R console at the bottom of VS Code.
    - **A:** The terminal is how you type commands to the remote computer itself; its prompt shows your username, the folder name and more. The R console is where R code runs; its prompt is just a greater-than symbol. The prompt is your visual cue for which one you are in. *(01:48:45)*

- **Q:** Why does code that works in the R console fail when pasted into the terminal?
    - **A:** You are using two almost different languages to talk to the computer. Terminal commands go to the computer directly, and R code goes to R. Pasting R code where terminal commands are expected is not going to work. *(01:49:42)*

- **Q:** Why does clicking the trash can and rerunning your code help when nothing seems to work?
    - **A:** If you have been running and copy-pasting code out of order, R can end up in a state you don't fully understand. Trashing the terminals turns R off. When you run your R code again, R starts from the very beginning, so you can run everything from top to bottom. *(01:50:38)*

- **Q:** Explain the instructor's example of setting `patients` to the number three.
    - **A:** If, while testing code, you set `patients` to 3, it is no longer a dataset, and later code will fail. You may not know that this happened, because you don't always keep everything you typed. Restarting by trashing the terminals and rerunning from the top fixes the state. *(01:51:33)*

- **Q:** Why should you mention that you trashed the terminals and reran everything when you ask for help with an error?
    - **A:** It tells the instructors that the error is not left over from code run out of order. It shows that this is the current error you get after a clean run from top to bottom. *(01:50:38)*

## 21. Wrap-up, submission and next week

*01:52:52–01:56:04*

- **Q:** Why should you close the Codespace tab when you finish your homework?
    - **A:** Closing it lets everything shut down, so the Codespace isn't running all the time. It shuts itself down after a few minutes of inactivity. There is also a way to formally shut down the server, but then it has to boot up again. *(01:54:07)*

- **Q:** Why is the URL of your fork all you need to submit?
    - **A:** The instructors grade what is in the online Git repository. From your fork's URL they can see everything you have committed and pushed. *(01:55:03)*

- **Q:** Explain how next week's use of Copilot follows from this week's work.
    - **A:** First you get a handle on how to run and use R code. Then the class starts asking Copilot to generate R code. The output is talked through piece by piece, so you can recognize what it is trying to do and confirm the output. *(01:55:03)*

---

- prompt: prompt-recall-2-understand.md @ a4a33f4
- prompt-hash: 11fa82d241b9
- model: claude-opus-5-5 (requested: opus)
- backend: claude
- inputs: transcript-plaud.md
- notes-input: notes-class-main--claude-opus-5-5.md @ 24bc99fc55b8
- generated: 2026-12-02
