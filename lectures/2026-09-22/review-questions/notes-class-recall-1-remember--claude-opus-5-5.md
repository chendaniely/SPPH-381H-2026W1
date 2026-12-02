# Codespaces, Quarto reports and Git commits: review questions, tier 1 — Remember

Date: 2026-09-22

Instructor: Daniel Chen

*Tier 1 of 5: Remember. Answer each question before you read its answer; tiers 2 to 5 build on these.*

## 1. Session goals and the lecture-summary repository

*00:00:02–00:03:20*

- **Q:** What did the instructor state was the goal for this session?
    - **A:** To do Assignment 1 together in class, so that by the end of the lecture most or all of it would already be done. *(00:00:02)*

- **Q:** How many links did the Canvas announcement for this session contain?
    - **A:** Four links, which the class worked through during the session. *(00:00:02)*

- **Q:** List the three kinds of material the lecture-summary repository holds for a lecture where code was shown on screen.
    - **A:** A summary document, the console (the commands and the output dumped on screen), and the history (just the commands that were run, on their own). *(00:01:00)*

- **Q:** What source is the summary document in the lecture-summary repository generated from?
    - **A:** The transcript of the lecture's audio recording. *(00:01:56)*

- **Q:** According to the instructor's master's students, how do they mostly use the lecture summaries?
    - **A:** They look at the main headings, check whether they understand each one, and then cross-reference the textbook. *(00:01:56)*

- **Q:** Does SPPH 381H have exams?
    - **A:** No. There are no exams, because it is a very practical course. *(00:01:56)*

- **Q:** What warning did the instructor give about the lecture summaries, and what should you follow if a summary disagrees with the syllabus?
    - **A:** The summaries are AI-generated and can be inaccurate. He has seen them get due dates wrong, so you should follow what the syllabus says, not the summary. *(00:02:53, 00:28:27)*

## 2. Review of last week: paths, the data intake card, and fake datasets

*00:03:20–00:08:55*

- **Q:** Name the two kinds of file path discussed last week for telling a program where a dataset is on your computer.
    - **A:** Relative paths and absolute paths. *(00:03:50)*

- **Q:** What was last week's assignment called, and what was it meant to get students to assess?
    - **A:** The data intake card. It was meant to get students to assess the quality of a dataset, and whether it is reliable and suitable for the purpose they intend to use it for. *(00:03:50, 00:04:46)*

- **Q:** What kind of data source does the course guide students to look at first when they are finding data?
    - **A:** Government-provided data sources. *(00:04:46)*

- **Q:** Name the popular data-science website the instructor showed, which hosts competitions and learning datasets.
    - **A:** Kaggle. *(00:06:19)*

- **Q:** How much prize money did the Kaggle competition shown in class offer?
    - **A:** Eight hundred fifty thousand dollars. *(00:06:19)*

- **Q:** What warning did the instructor give about datasets hosted on general data hubs such as Kaggle?
    - **A:** A dataset may seem to meet all your goals and still be completely synthetic and made up, so you must hunt down exactly where it came from. Students have made claims from fake data, and nothing they claimed was real. *(00:07:15, 00:08:13)*

## 3. The compute environment: GitHub Codespaces

*00:08:55–00:11:31*

- **Q:** Do students install R or other software on their own laptops for this course?
    - **A:** No. The course uses a compute environment that runs in the browser and is hosted by GitHub. *(00:09:07)*

- **Q:** When did the instructor offer to help students who want a local setup on their own computer?
    - **A:** At an office hour, by message, or about half an hour before class, when he tries to be in the room. *(00:09:07)*

- **Q:** Name the GitHub tool that provides the compute environment for class work and homework.
    - **A:** GitHub Codespaces. *(00:10:06)*

- **Q:** What two things from the week 0 setup should students have done on GitHub?
    - **A:** Registered a GitHub username, and gone through the steps that confirm they are a student so they have a GitHub education pack. *(00:10:59)*

## 4. Repositories: GitHub as a "Google Drive for code"

*00:11:49–00:17:19*

- **Q:** Define a repository, as the instructor described it.
    - **A:** A place where code is stored on the internet. He compared it to a Google Drive or Dropbox folder that is built specially for code. *(00:11:49, 00:12:30)*

- **Q:** What is the HDSx workspace?
    - **A:** The repository the course set up as the starting template for all the work in the class, with templates for the assignments. *(00:11:49, 00:21:24)*

- **Q:** Besides code, what kinds of files did the instructor say you can track in a repository?
    - **A:** Word docs, PDFs and PowerPoint slides. The web interface won't open a PowerPoint, but you still have the original to download. *(00:15:24)*

- **Q:** What did the instructor say about the cost and storage limits of keeping files on GitHub?
    - **A:** It is free and roughly unlimited, but it takes a bit more technical work. *(00:14:25)*

- **Q:** Where is a GitHub repository physically stored?
    - **A:** On Microsoft servers somewhere, not on your own computer. *(00:15:24)*

- **Q:** Which copy of your work should you treat as the master copy, and which copy is graded?
    - **A:** The copy on the GitHub website. It is the master copy, and it is what gets graded. Work that is only on your computer or in your workspace cannot be graded. *(00:15:24, 00:16:21)*

## 5. Two saves: saving vs Git checkpoints (commits)

*00:17:19–00:21:24*

- **Q:** On a repository's GitHub page, which button do you click to find the option that loads the folder into a coding environment?
    - **A:** The **Code** button, which has a Codespace option. *(00:17:19)*

- **Q:** Name the version control system the course uses.
    - **A:** Git. *(00:18:17)*

- **Q:** What feature of Google Docs and Dropbox did the instructor compare Git checkpoints to?
    - **A:** The option to restore from the last checkpoint, which is different from Control Z. *(00:19:12)*

- **Q:** How often do Google Drive and Dropbox usually make checkpoints for you, compared with Git?
    - **A:** Google Drive and Dropbox make checkpoints on a schedule, usually every ten or fifteen minutes. Git checkpoints are completely manual, with no automatic checkpointing. *(00:19:12, 00:20:04)*

- **Q:** What is the technical term for a Git checkpoint?
    - **A:** A commit. Something that has been checkpointed has been "committed". *(00:20:55)*

- **Q:** What warning did the instructor give about pressing Control S?
    - **A:** Saving a file, seeing it and having your code work does not mean it has been checkpointed. The instructors can only see what has been committed, so you have to save twice. *(00:20:55, 00:21:24)*

## 6. Forking the HDSx workspace

*00:21:24–00:25:57*

- **Q:** In the Canvas announcement, which link was the HDSx workspace?
    - **A:** Link number two. *(00:21:24)*

- **Q:** Name the GitHub button you click to make your own copy of the HDSx workspace.
    - **A:** **Fork**. *(00:23:13)*

- **Q:** What image did the instructor use to explain the name "fork"?
    - **A:** A main road, which is the course's copy, with a fork in it where you make your own copy and go off to do your own thing. *(00:23:13)*

- **Q:** What name should you give your fork of the HDSx workspace?
    - **A:** Leave it as the default name, HDSx workspace. *(00:23:13)*

- **Q:** Why can't you fork the same repository more than once under the same name?
    - **A:** You can only have one copy with a given name. *(00:24:07)*

- **Q:** What must the owner of the fork be set to, and what should you do with the other fields on the fork page?
    - **A:** The owner must be your own username. Leave everything else at its default and create the fork. *(00:24:07)*

- **Q:** What warning did the instructor give about which copy of the repository you work in?
    - **A:** Make sure you are working in the version that shows your username, not the original course copy. *(00:25:06)*

- **Q:** What happens to the fork count on the original HDSx workspace as students fork it?
    - **A:** It goes up, which also lets the instructors check that students aren't stuck. *(00:25:06)*

## 7. README files and documenting your project

*00:25:57–00:30:50*

- **Q:** Which file in the HDSx workspace is the actual Assignment 1?
    - **A:** The practice report. There isn't a file called assignment one. *(00:25:57)*

- **Q:** What does GitHub do with a file named README when it finds one in a repository?
    - **A:** It renders the file in a pretty form further down the repository page. *(00:26:33)*

- **Q:** What does a README file typically hold?
    - **A:** The information that documents the project, such as what the project is and its folder structure. *(00:27:31)*

- **Q:** Name the AI tools the instructor said can generate much of a project's documentation, and state the condition he attached.
    - **A:** ChatGPT and Claude. You must promise that you actually read the output. *(00:27:31)*

- **Q:** What is the advantage of keeping your notes in the README file?
    - **A:** The documentation travels with the project, so it is there on a different laptop, when you share the project, or six months later. *(00:29:23)*

- **Q:** What did the instructor warn you never to put in a repository, and why?
    - **A:** Your password, because repositories are public by default. Deleting it later does not remove it from the history, and this is one of the ways passwords and keys get leaked. If it happens, tell the instructors. *(00:29:23, 00:30:23)*

## 8. The data folder and relative paths

*00:30:23–00:32:40*

- **Q:** What is the name and folder of the dataset used in the practice report?
    - **A:** `patients.csv`, in the `data` folder. *(00:31:20)*

- **Q:** In the online compute environment, what is the starting point for finding a file?
    - **A:** Wherever the project folder is. To reach the dataset you go into `data`, where `patients.csv` is. *(00:32:13)*

- **Q:** What topic from last class becomes relevant when loading `data/patients.csv`?
    - **A:** How to tell the programming language where a dataset is, using relative and absolute paths and a starting point. *(00:31:20)*

- **Q:** Name the computer folders you do not have to search through to find the data in the online setup.
    - **A:** There is no desktop and no downloads folder to search through. *(00:32:13)*

## 9. Anatomy of a Quarto document

*00:32:40–00:36:57*

- **Q:** Which file did the instructor call the most important file for the session?
    - **A:** The practice report `.qmd` file. *(00:32:13)*

- **Q:** What is the title set in the practice report?
    - **A:** "My first report". *(00:33:12)*

- **Q:** What are you asked to put in the `author` field of the practice report?
    - **A:** Your name. *(00:33:12)*

- **Q:** List the output formats the instructor said a document like the practice report can be rendered to.
    - **A:** HTML, PDF and Word. He also mentioned slides and PowerPoint. *(00:33:12, 00:34:10, 00:36:04)*

- **Q:** What can an HTML report contain that a PDF or Word document cannot?
    - **A:** An interactive figure, because an HTML report uses your browser. A PDF is static. *(00:34:10)*

- **Q:** How do you make a word bold in the source of a Markdown or Quarto document?
    - **A:** Put two stars (asterisks) around it. *(00:35:08)*

- **Q:** What did the instructor name as a main benefit of working with a source document that looks like code?
    - **A:** The same source can be converted to many other formats, including slides, PowerPoint, Word, PDF and HTML. *(00:36:04)*

## 10. Line breaks in source files

*00:36:57–00:39:49*

- **Q:** Where does the instructor always put a new line when writing in a source file?
    - **A:** After every sentence. *(00:36:57)*

- **Q:** How does Git mark changes in a file?
    - **A:** Line by line. *(00:36:57)*

- **Q:** What problem does a 500-word line cause when you point someone to "line fifteen"?
    - **A:** The whole 500 words are still one line to the computer, so it is hard to tell which part of the line you are talking about. *(00:37:54)*

- **Q:** Around how many characters long do many people keep the lines in source files?
    - **A:** Around eighty characters. *(00:38:51)*

- **Q:** What analog example did the instructor give of shorter lines making reading easier?
    - **A:** Printed books, which have page widths so your eyes move left to right less. *(00:38:51)*

## 11. Code chunks: mixing prose and code

*00:39:49–00:44:15*

- **Q:** Which line of the practice report holds the only code students saw last week?
    - **A:** Line 24. *(00:39:49)*

- **Q:** Into what variable does the code on line 24 of the practice report read the CSV file?
    - **A:** A variable called `patients`. *(00:39:49)*

- **Q:** What characters start an R code chunk in a Quarto document?
    - **A:** Three backticks followed by `{r}`. *(00:40:47)*

- **Q:** Where is the backtick key on a US keyboard?
    - **A:** To the left of the number 1. *(00:40:47)*

- **Q:** What example data story did the instructor show from his own work?
    - **A:** A map, generated with R, of where the cherry blossom trees are planted around the city. *(00:42:24)*

- **Q:** List the ways a chunk's code and output can be shown in a rendered document.
    - **A:** Show both the code and the output, hide the code and show only the output, or show the code and hide the output. *(00:43:15)*

## 12. Launching the Codespace

*00:44:15–00:51:37*

- **Q:** List the steps to launch a Codespace from your fork.
    - **A:** Open your fork, click **Code**, click **Codespaces**, then create the codespace on main. *(00:43:15)*

- **Q:** What does the Codespace do on its first launch?
    - **A:** It installs and sets up everything needed to render the report, which takes some time. *(00:44:15)*

- **Q:** Roughly how long did the Codespace take to load in class?
    - **A:** About seven minutes. *(00:51:37)*

- **Q:** For the practice report, should you copy the file into the assignments folder or edit it where it is?
    - **A:** Edit it where it is, to keep things simple. Later reports will be done in the assignments folder. *(00:45:44)*

## 13. Navigating VS Code: files, the command palette and Markdown preview

*00:51:37–00:58:45*

- **Q:** How do the files listed on the left-hand side of the Codespace compare with the files in the repository view on GitHub?
    - **A:** They should be the exact same files. *(00:52:32)*

- **Q:** State the keyboard shortcuts for opening the command palette.
    - **A:** Apple (Cmd) Shift P or Control Shift P, depending on your computer. You can also open it from View → Command Palette. *(00:53:57)*

- **Q:** If you open the box without pressing Shift, what can you type to get to the command palette?
    - **A:** The greater-than symbol `>`. Alternatively, press Escape and use the correct key combination. *(00:53:57)*

- **Q:** What does the `.md` extension of `README.md` stand for?
    - **A:** Markdown. *(00:54:55)*

- **Q:** Name the command palette command that shows a Markdown file in its prettier rendered form.
    - **A:** Markdown Open Preview. You can find it by typing "preview". *(00:54:55)*

- **Q:** Which editor setting does the instructor usually turn off, so that long lines run off the screen instead of wrapping?
    - **A:** Word wrapping. *(00:55:50)*

- **Q:** What does the `.qmd` extension stand for?
    - **A:** Quarto Markdown file. *(00:56:48)*

- **Q:** Define Quarto, as the instructor described it.
    - **A:** A technical writing tool that can interweave prose text with code and code output. It can also build websites, and the instructor's own website is built with it. *(00:56:48)*

- **Q:** What does GitHub provide for things that are websites?
    - **A:** Free hosting. *(00:57:47)*

## 14. Rendering the report to HTML and PDF

*00:58:45–01:10:00*

- **Q:** If VS Code shows Restricted Mode, what should you click?
    - **A:** **Manage**, then **Trust Folder**. Colour highlighting and other features then come back. *(00:58:45)*

- **Q:** What visual cue tells you that you may have forgotten a backtick in a code chunk?
    - **A:** A weird background colour, such as text that isn't meant to be code getting the code-chunk background. *(00:59:41)*

- **Q:** Define rendering, using the instructor's video-editing analogy.
    - **A:** Creating the final product from your source, the way you create a final video from its timeline. *(01:00:38)*

- **Q:** What do you type in the command palette to find the render-document command?
    - **A:** Quarto. The list filters to show the Quarto commands, including render document. *(00:59:41, 01:00:38)*

- **Q:** What output file does rendering the practice report to HTML create?
    - **A:** `practice-report.html`, which appears in the file panel. *(01:01:41)*

- **Q:** What does the `head()` function show for the `patients` dataset in the rendered report?
    - **A:** The first six rows of the dataset. *(01:06:49)*

- **Q:** What does `hist()` produce in the practice report?
    - **A:** A histogram. *(01:07:46)*

- **Q:** What option did the render command offer besides choosing a single format?
    - **A:** Render all formats, which creates both the PDF and the HTML documents. *(01:05:21)*

- **Q:** What file is the source document Quarto creates on the way to a PDF?
    - **A:** A TeX file. Quarto turns the QMD into TeX, then makes the PDF from it. *(01:10:12)*

- **Q:** What does a PDF have that makes it easier to use for printing or handouts?
    - **A:** Pages, so you know where the breaks are. *(01:08:16)*

## 15. Staging, committing and pushing

*01:10:00–01:22:11*

- **Q:** Which icon on the left-hand side of VS Code opens the Git view?
    - **A:** The icon that looks like a graph with two circles coming out of it. *(01:11:09)*

- **Q:** What line had the instructor added to his document that showed up as a change in the Git view?
    - **A:** A line saying PDF colon default. *(01:12:36)*

- **Q:** What does an entire 500-word paragraph on one line look like when it changes in the Git view?
    - **A:** One giant red block, which makes it hard to tell what actually changed. *(01:13:07)*

- **Q:** What problem with LLMs and AI tools did the instructor point out when talking about reviewing changes?
    - **A:** They make massive changes, and no one reviews them, because changes like that are really hard to review. *(01:13:07)*

- **Q:** Which button marks a file as the one you want in a snapshot, and which button removes a file you added by accident?
    - **A:** The plus button stages a file, and the minus button removes it. *(01:14:35, 01:15:33)*

- **Q:** What commit message did the instructor type for his first snapshot?
    - **A:** "quarto render practice report to HTML". *(01:16:30)*

- **Q:** What minimum number of snapshots does the instructor require his master's students to make on every homework assignment?
    - **A:** At least three. *(01:16:30)*

- **Q:** Where does the text you type as a commit message show up?
    - **A:** In the project's history, as the description of that snapshot. *(01:17:29)*

- **Q:** What does the instructor put in a commit message to mark work done with AI?
    - **A:** A little robot emoji. *(01:18:21)*

- **Q:** After you commit, which menu and which command send your snapshots to GitHub?
    - **A:** Click the three buttons (the three-dot menu) and choose **Push**. *(01:20:06)*

- **Q:** How do you check that a push worked?
    - **A:** Refresh the repository page on GitHub. Your file should show up with a recent timestamp, such as a minute ago. *(01:21:05)*

- **Q:** What warning did the instructor give about the end of each homework assignment?
    - **A:** Don't forget to make the commit and push it to the repository, because that is how your work is graded. *(01:21:05)*

## 16. Assignment 1 tasks and discarding changes

*01:22:52–01:27:00*

- **Q:** What should you change the author of the practice report to?
    - **A:** Your actual name. *(01:22:52)*

- **Q:** What is the name of the section you are asked to add to the practice report?
    - **A:** My Notes. You add it to the QMD file and then re-render the document. *(01:22:52)*

- **Q:** How many files should you stage after adding your notes, and which ones?
    - **A:** Two: the changed source QMD file and the re-rendered HTML file. *(01:23:52)*

- **Q:** What example of a small R calculation did the instructor say is fine for the assignment's code chunk?
    - **A:** Three plus three. *(01:23:52)*

- **Q:** How do you throw away unwanted changes to a file in the Source Control view?
    - **A:** Right-click the file and choose the discard changes button. This reverts all those changes. *(01:25:49)*

## 17. Viewing the HTML and self-contained reports

*01:34:36–01:38:19*

- **Q:** How does the course have you double-check the rendered HTML report from the browser-based Codespace?
    - **A:** Right-click the file, download it, and double-click it in your downloads folder. *(01:34:36, 01:35:17)*

- **Q:** Where can you find a video walkthrough of the steps for viewing the HTML report?
    - **A:** In the textbook. *(01:34:36)*

- **Q:** Which setting in the practice report makes the HTML file self-contained?
    - **A:** Embed resources set to true. *(01:35:17)*

- **Q:** In what form is the figure stored inside the self-contained HTML file?
    - **A:** The PNG figure is encoded for the web and stored as a giant block of text within the file. *(01:36:15)*

- **Q:** How big was the self-contained practice report HTML file?
    - **A:** 1.2 megabytes. *(01:37:12)*

## 18. Running code interactively in VS Code

*01:38:26–01:44:55*

- **Q:** Name the programming languages already installed in the course Codespace.
    - **A:** R and Python. *(01:38:26)*

- **Q:** When does the course plan to use Python?
    - **A:** In a couple of weeks, for a really small assignment. *(01:38:26)*

- **Q:** What does the `summary()` function return when you give it a dataset?
    - **A:** A sequence of summary statistics for every column. *(01:40:11, 01:42:33)*

- **Q:** Name two ways to run code from a chunk in the R console without rendering the whole document.
    - **A:** Click the run code cell button on the chunk, or select the code and press Command Enter or Shift Enter. *(01:40:11)*

- **Q:** What error did `summary(patients)` give when run right after R started up?
    - **A:** That the object `patients` was not found, because the dataset had not been read in yet. *(01:41:07)*

- **Q:** Which command palette option runs every cell in the current document from top to bottom?
    - **A:** Run all cells. *(01:41:07)*

## 19. Re-rendering and pushing your edits; the other assignments

*01:27:10–01:47:47*

- **Q:** If you edit the QMD document after rendering it, does the HTML update automatically?
    - **A:** No. You have to render again, and the new render overwrites the existing HTML. *(01:27:17, 01:27:25)*

- **Q:** What commit message did the instructor type for his final snapshot of the assignment?
    - **A:** Finish or "do assignment one". *(01:44:55)*

- **Q:** After pushing, what timestamp cue should make you double-check your files?
    - **A:** The page still says something like five minutes ago when you know you just pushed. *(01:45:51)*

- **Q:** What does Assignment 2's format of HTML without embedded resources produce when rendered?
    - **A:** A separate folder with all the figures in it, instead of figures inside the document. *(01:46:48)*

## 20. Terminal vs R console, and restarting R

*01:47:47–01:52:43*

- **Q:** What does the terminal prompt look like, compared with the R console prompt?
    - **A:** The terminal prompt shows your username, the folder name and more. The R prompt is just a simple greater-than symbol `>`. *(01:48:45)*

- **Q:** What do you use the terminal for, as opposed to the R console?
    - **A:** The terminal is for typing commands to the computer itself, which is somewhere else on the internet. The R console is for running R code. *(01:48:45)*

- **Q:** How do you turn R off and start it again in the Codespace?
    - **A:** Click the trash can to throw away the terminals, then run your R code again. R then starts fresh from the very beginning. *(01:49:42, 01:50:38)*

- **Q:** What example did the instructor give of code run out of order leaving R in a confusing state?
    - **A:** Changing the `patients` variable to the number three, so it was no longer a dataset. *(01:51:33)*

- **Q:** What did the instructor ask you to be able to tell the instructors when your code is stuck?
    - **A:** That you trash-canned all the terminals and reran your code from top to bottom, and the current error message you got. *(01:50:38)*

## 21. Wrap-up, submission and next week

*01:52:52–01:56:04*

- **Q:** What do you submit for Assignment 1?
    - **A:** The URL of your fork of the repository. *(01:54:07, 01:55:03)*

- **Q:** What should you do with your Codespace when you are done with your homework?
    - **A:** Close the Codespace tab, so everything actually shuts down. *(01:53:09)*

- **Q:** What happens to a Codespace that is left inactive?
    - **A:** It automatically shuts itself down after a couple of minutes. *(01:54:07)*

- **Q:** What AI tool will the class start using in Codespaces next week?
    - **A:** Copilot, to generate R code, with its output then checked piece by piece. *(01:55:03)*

---

- prompt: prompt-recall-1-remember.md @ a4a33f4
- prompt-hash: 01819167624a
- model: claude-opus-5-5 (requested: opus)
- backend: claude
- inputs: transcript-plaud.md
- notes-input: notes-class-main--claude-opus-5-5.md @ 24bc99fc55b8
- generated: 2026-12-02
