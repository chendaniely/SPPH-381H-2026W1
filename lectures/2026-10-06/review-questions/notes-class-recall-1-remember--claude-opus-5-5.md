# Version Control with Git, Branches and Pull Requests: review questions, tier 1 — Remember

Date: 2026-10-06

Instructor: Daniel Chen

*Tier 1 of 5: Remember. Answer each question before you read its answer; tiers 2 to 5 build on these.*

## 1. Session overview and this week's logistics

*00:01:50–00:04:04*

- **Q:** Name the version control system the class has been using all term to save homework and submit it as a GitHub URL.
    - **A:** Git. Students have been committing homework to their GitHub repository and submitting the URL for grading. *(00:01:50)*

- **Q:** Where can students form their own groups for the group project, and what happens to students who are left over?
    - **A:** Students can self-form groups in Canvas. Whoever is left over gets assigned to a group by the instructor. *(00:02:37)*

- **Q:** List the two assignments the instructor said are due next week.
    - **A:** The Git practice assignment and the first group project setup. *(00:03:07)*

- **Q:** For the group project, which button do you click instead of the fork button, and how many people in the group click it?
    - **A:** You click the button to use the repository as a project template instead of fork. Only one person in the group does this and then adds everyone else to that project. *(00:03:07)*

## 2. Why version control: the "final_final" problem

*00:04:04–00:06:59*

- **Q:** Recall how people typically track versions of a document when they are not using version control.
    - **A:** They number or rename the file, for example "final", a second version, or "final 18", and add their name or initials at the end. *(00:05:03)*

- **Q:** What did the instructor say people end up passing around when a project has multiple files, not just one?
    - **A:** Zipped files, which get named with the same messy naming convention. *(00:06:02)*

- **Q:** State what Git was originally designed for.
    - **A:** Git was designed for sharing and working on common code bases. Nothing stops you from using it for files that are not code. *(00:06:02)*

- **Q:** Name the course file type that mixes code and text and that the instructor said you can version control.
    - **A:** QMD (Quarto) files. Their HTML or PDF output and the images they produce can also be version controlled. *(00:06:02)*

## 3. Using Git and GitHub beyond this course

*00:06:59–00:12:36*

- **Q:** What did the instructor suggest you can create for each of your UBC courses, and with what visibility setting?
    - **A:** A Git repository for each course, usually set to private. *(00:09:04)*

- **Q:** Historically, which site offered free unlimited private repositories, and which offered free unlimited public repositories?
    - **A:** Bitbucket offered private repositories and GitHub offered public ones. GitHub now also allows essentially unlimited private repositories. *(00:09:04)*

- **Q:** State the approximate size cap per GitHub repository that the instructor gave.
    - **A:** About two gigabytes. He said not to store things like entire movies there. *(00:11:01)*

- **Q:** Which file type did the instructor suggest using to take notes, so they are easy to save and read on GitHub?
    - **A:** Plain text files such as QMD files. *(00:11:58)*

- **Q:** What two things can you do with a previous version of a file if you have been making commits?
    - **A:** You can look at the previous version or restore it entirely, for example if you deleted something by accident. *(00:11:01)*

## 4. Commits, staging, and why "save" is not "commit"

*00:12:36–00:17:50*

- **Q:** Define a commit.
    - **A:** A commit is a snapshot of your project that you have to actually tell the version control system to make. *(00:13:20)*

- **Q:** Does pressing Control S on a file create a commit?
    - **A:** No. Saving a file does not create the commit, and that is why files sometimes don't show up when you submit your homework URL. *(00:14:03)*

- **Q:** Name the Git command that runs when you click the plus button next to a file in Codespaces.
    - **A:** `add`. The files you add end up in the staging area. *(00:15:29)*

- **Q:** Define the staging area.
    - **A:** The place where files go when you add them: you are staging them, or getting them ready, to be saved. *(00:15:29)*

- **Q:** Name the section of the Codespaces Source Control panel that lists files ready to be committed.
    - **A:** Staged Changes. *(00:15:58)*

- **Q:** How can you visually check that your commits have reached GitHub?
    - **A:** Go to the repository on the GitHub website and hit Refresh. Whatever you did should appear there. *(00:16:55)*

- **Q:** State which version of your work the teaching team grades.
    - **A:** They look at the commits on GitHub and grade the version from before the due date. *(00:16:55)*

## 5. Push, pull, and syncing with GitHub

*00:17:50–00:23:50*

- **Q:** What do push and pull do when you are working on your own laptop?
    - **A:** They synchronize your work with GitHub. Push takes what is on your laptop and sends it to GitHub, and pull brings changes down. *(00:19:57)*

- **Q:** In Codespaces, which button does the push for you?
    - **A:** The button that says Sync Changes. *(00:22:19)*

- **Q:** Match each Codespaces action to what it does in Git: the plus button, typing a message and clicking Commit, and the sync button.
    - **A:** The plus button adds (stages) files, the message plus Commit makes the snapshot, and the sync button syncs (pushes) your changes up to GitHub. *(00:22:19)*

- **Q:** What did the instructor highly recommend against when you work with Git outside this class?
    - **A:** He highly recommended not making edits directly on the GitHub site, because you then have to worry about pulling and things can get out of sync. *(00:19:57)*

- **Q:** If a workplace uses version control for its code, what chance did the instructor give that the system is Git?
    - **A:** About a 98% chance. *(00:23:50)*

## 6. The week 4 example file: spotting code that won't run, and defensive path-checking

*00:23:50–00:32:09*

- **Q:** What was the name of the example file the instructor created, and where did its code come from?
    - **A:** A week four example `.qmd` file. Its code came straight out of the textbook. *(00:24:47)*

- **Q:** State why the pasted textbook code would not run as R code.
    - **A:** It was not in a code chunk: it was missing the three backticks and the R engine. *(00:26:09)*

- **Q:** What visual cue in a Quarto document told the instructor something was wrong with the pasted code?
    - **A:** Code in a Quarto document has a background colour, and the pasted code had none. *(00:26:55)*

- **Q:** Which dataset were the candidate paths in the week 4 example pointing to, and what kind of object held them?
    - **A:** The NHANES equity dataset. The paths were held in a character vector of two items built with `c()`. *(00:28:22)*

- **Q:** What does `..` mean at the start of a relative path, and where would the second candidate path be correct?
    - **A:** It means one folder up. That path would be correct if you were working from one of the homework assignment folders. *(00:29:19)*

- **Q:** Which candidate path did the code keep?
    - **A:** Only the path where the file actually exists. Here that was the first one, relative to the start of the project. *(00:29:19)*

- **Q:** What did the instructor say LLMs typically generate a lot of code to do?
    - **A:** Checking of its own, such as checking that a file exists. A clear "this file doesn't exist" message pinpoints where an error is. *(00:29:19)*

## 7. `summarise()` and the commit-small habit

*00:32:09–00:37:26*

- **Q:** Define a summary statistic and give the examples the instructor named.
    - **A:** A summary statistic takes a bunch of numbers and returns one number back. Examples: a count, a median, a mean. *(00:32:09)*

- **Q:** What does `summarise()` return?
    - **A:** A data frame of the summary statistics you asked it to calculate. *(00:33:07)*

- **Q:** List the summary statistics calculated in the first week 4 example.
    - **A:** The number of rows and the number of missing values for two columns, using the trick from last week. *(00:33:07)*

- **Q:** What commit message did the instructor write for the first week 4 commit?
    - **A:** A message saying it was the first commit for week four, with "summarize" added to be more descriptive. *(00:33:37)*

- **Q:** State the commit habit the instructor recommended.
    - **A:** Once you have completed a small, bite-sized task, write a commit (snapshot) for what you have just done. Commits are not graded, but the habit forces you to work in smaller pieces. *(00:34:33)*

- **Q:** After committing, what button should you not forget to click, since grading uses GitHub?
    - **A:** The sync button. It really does a pull and a push at the same time. *(00:36:27)*

## 8. Reading a diff, `group_by()`, and dropping groups

*00:37:26–00:46:54*

- **Q:** After `group_by()` was added to the week 4 example, how many rows of summary statistics were in the output, and what did they correspond to?
    - **A:** Three rows, one for each level of income group. *(00:37:26)*

- **Q:** In a diff view, what do green and red lines mean?
    - **A:** Green is something you added, and red is something that was taken away. *(00:39:19)*

- **Q:** How does a diff show a changed line?
    - **A:** As a deleted line plus a newly added line. *(00:39:19)*

- **Q:** What is "diff" short for, and how is it spelled in documentation?
    - **A:** Difference. It is spelled D I F F. *(00:44:54)*

- **Q:** List the conditions in the `filter()` step of the grouped week 4 example.
    - **A:** BMI not missing, income group not missing, and age greater than twenty and less than eighty. *(00:40:12)*

- **Q:** What does `filter()` do to a data frame?
    - **A:** It reduces the number of rows, keeping rows based on some criteria. *(00:40:12)*

- **Q:** Which variable did the example group by, and what was calculated for each group?
    - **A:** It grouped by income group, and calculated `n` and mean BMI. *(00:41:09)*

- **Q:** Name the two ways shown in class to remove grouping after a grouped calculation.
    - **A:** Setting `.groups = "drop"` in `summarise()`, or piping into the `ungroup()` function. *(00:43:00)*

- **Q:** What warning did the instructor give about a `group_by()` that is never undone?
    - **A:** A later `summarise()`, even fifty lines down, will automatically calculate per income group when you wanted the whole column. This bites people, so whenever you see `group_by()` you should expect an ungrouping step. *(00:42:06)*

- **Q:** When the cleaning pipeline was printed up to `group_by()`, how many rows did it show, and what indicated that it was grouped?
    - **A:** Fifty thousand rows. A line saying the data frame was grouped by income group, with three groups. *(00:43:58)*

## 9. Breaking code, discarding changes, and using history

*00:46:54–00:54:05*

- **Q:** What change did the instructor make to break the week 4 code, and what happened after restarting R?
    - **A:** He changed a one into a two. After restarting R, the dataset could no longer be found. *(00:46:54)*

- **Q:** List possible causes the instructor gave for a change that breaks working code.
    - **A:** An accidental keystroke, something that just got put in, or a model that thought you were in a different working directory. *(00:47:52)*

- **Q:** Which option do you right-click a file to choose, to return it to its last commit?
    - **A:** Discard changes. It throws the file back to the last commit you made. *(00:48:45)*

- **Q:** Where does Git move the old "final one, final two" naming convention?
    - **A:** Into the commit messages, instead of the file names. *(00:49:40)*

- **Q:** What did the instructor say the main branch represents?
    - **A:** The clean or steady point of your analysis. *(00:51:14)*

- **Q:** State what the instructor said could hurt you with commits.
    - **A:** Doing your entire analysis in one giant commit. That makes it very hard to find which piece of code broke everything. *(00:52:10)*

## 10. Break and assignment due dates

*00:54:05–00:59:22*

- **Q:** How long was the first break?
    - **A:** Five minutes. *(00:54:05)*

- **Q:** When are Canvas due dates?
    - **A:** Always the Monday before class at four o'clock. *(00:55:13)*

- **Q:** Why did a newly released assignment show no due date on Canvas?
    - **A:** It had just been released, and the instructor said he needed to fix it. Students should follow the due date on the assignment itself. *(00:55:13)*

## 11. The `.gitignore` file: not tracking generated outputs

*00:59:22–01:09:49*

- **Q:** Define a conflict in Git.
    - **A:** What happens when two people edit the same file at the same time. *(01:00:15)*

- **Q:** How do you fix a conflict in a PDF file?
    - **A:** You can't really fix it. You delete the PDF and regenerate it from the source document. *(01:00:15)*

- **Q:** Name the special file that tells Git which files not to keep track of, and say where it usually sits.
    - **A:** `.gitignore`, at the very top of the project. *(01:01:14)*

- **Q:** What does the letter M next to a file in Source Control stand for?
    - **A:** Modified: a file Git was already tracking that you have changed. *(01:02:13)*

- **Q:** Why don't you usually see `.gitignore` when browsing files on a normal computer?
    - **A:** Its name begins with a dot, which makes it a hidden file. Coding interfaces do show it. *(01:05:01)*

- **Q:** What pattern did the instructor add to `.gitignore` to ignore the PDFs he created, and what does `*` mean in it?
    - **A:** `file*.pdf`, where `*` stands for any characters. `file1.pdf` and `file2.pdf` then stopped showing up. *(01:06:00)*

- **Q:** Which character un-ignores a specific file in `.gitignore`, and what is it called?
    - **A:** An exclamation mark, called "bang", as in `!file1.pdf`. *(01:08:53)*

- **Q:** Besides using `!`, what other way did the instructor name for tracking a file that matches an ignore pattern?
    - **A:** Force adding the file. *(01:08:53)*

- **Q:** List the two reasons the instructor gave for a changed file not showing up in Source Control.
    - **A:** You didn't save it (Control S), or a pattern in `.gitignore` matches it. *(01:07:56)*

- **Q:** What common mistake did the instructor warn about when writing ignore patterns?
    - **A:** A loose pattern, such as one matching anything with "pdf" in it, can capture too much and ignore files you want. You may need to modify the pattern. *(01:07:56)*

## 12. Ignoring folders, relative paths, and project structure

*01:09:49–01:16:22*

- **Q:** Relative to what location are `.gitignore` patterns read?
    - **A:** Relative to where the ignore file exists, which here is the top (root) of the project. *(01:10:20)*

- **Q:** What does a double star `**` mean in a `.gitignore` pattern?
    - **A:** It matches all the other subfolders. *(01:11:45)*

- **Q:** Which folder did the template's `.gitignore` list twice, and why?
    - **A:** The `.quarto` folder: once at the very beginning of the project, and once in any subfolder. *(01:11:45)*

- **Q:** Name the two folders in the project template that the instructor pointed out.
    - **A:** A data folder and an output folder. *(01:12:39)*

- **Q:** What did the instructor call the most important thing in a project, from which outputs can be regenerated?
    - **A:** Your code. Running it should regenerate the dataset or figure you need. *(01:13:37)*

- **Q:** What example did the instructor give of a large file to ignore and store elsewhere?
    - **A:** A one gigabyte video file from an instructor, which doesn't fit on GitHub. It could be kept in Dropbox instead. *(01:15:30)*

## 13. Working in groups: why branches

*01:16:22–01:27:38*

- **Q:** Define branching as the instructor described it.
    - **A:** Working in a parallel universe of commits, so your changes don't affect other people's work until you are ready. *(01:19:17)*

- **Q:** What does a single branch look like in the history view?
    - **A:** A straight, linear sequence of commits. Only its name is different. *(01:24:12)*

- **Q:** Before branching, what was every commit's branch called?
    - **A:** `main`. *(01:24:12)*

- **Q:** What example schedule did the instructor give for a team to sync all its work?
    - **A:** Every Monday morning. *(01:21:12)*

- **Q:** Will you be tested on branching concepts, and what did the instructor say they are useful for?
    - **A:** No; there is no test or exam in the class. The concepts help with debugging and give you the vocabulary to explain your situation to an LLM. *(01:26:39)*

## 14. Creating a branch in Codespaces

*01:27:38–01:31:05*

- **Q:** Where in Codespaces is the button showing the current branch, and what did it say?
    - **A:** At the bottom of the window. It said `main`. *(01:27:38)*

- **Q:** What does `origin/main` represent in the history view?
    - **A:** The version of the branch on GitHub, the internet version. *(01:28:32)*

- **Q:** What does it mean when `main` and `origin/main` are not on the same commit?
    - **A:** Some of your work is not on GitHub yet. If you submitted now, that work would be missing. *(01:28:32)*

- **Q:** List the options that appear when you click the branch button.
    - **A:** Create new branch, and create new branch from. *(01:28:32)*

- **Q:** What did the instructor name his first branch?
    - **A:** "my first branch" (typed as `my_first_branch`). *(01:36:25)*

## 15. Committing on a branch and publishing it

*01:36:25–01:45:08*

- **Q:** When you make a commit, which branch moves forward?
    - **A:** The branch you are on. You are always tied to a branch and bring it with you each time you commit. *(01:36:25)*

- **Q:** What change did the instructor commit on `my_first_branch`?
    - **A:** He added back the original count-missing summary code as a new code chunk. *(01:38:17)*

- **Q:** When you first publish a branch, which location should you choose?
    - **A:** Origin: the copy with your username, or later your group team name. *(01:39:42)*

- **Q:** Which repository should you not choose when publishing a branch?
    - **A:** The one with the teaching team's name. You most likely don't have access to change it. *(01:39:42)*

- **Q:** On GitHub, how do you see the changes made on `my_first_branch`?
    - **A:** Switch the branch view from `main` to `my_first_branch`. The week four example then shows the new code. *(01:40:39)*

- **Q:** What state should the `main` branch always be in?
    - **A:** A state where the code should just work. New features live on other branches. *(01:42:20)*

- **Q:** Why do Word documents sometimes give usable diffs while PDFs usually don't?
    - **A:** A Word document is a special zip file that some programs can unzip and compare. A PDF is like images of pages, with no meaningful diff. *(01:44:12)*

## 16. In-class exercise: a branch for your README

*01:45:08–01:50:56*

- **Q:** State the in-class branching task.
    - **A:** Create a new branch, add your name and GitHub username at the top of the README, commit on that branch, and push the branch to GitHub. *(01:46:03)*

- **Q:** How long did students get for the README branch exercise?
    - **A:** Three minutes. *(01:46:03)*

- **Q:** What happens to a file in the editor when you switch branches?
    - **A:** The file changes to match that branch's version. On `main`, the two added code chunks were not there. *(01:49:12)*

- **Q:** Which branch should you be on before creating a new branch for a task?
    - **A:** The `main` branch. *(01:49:12)*

- **Q:** What did the instructor name his branch for the README change?
    - **A:** "add name". *(01:50:06)*

## 17. Asking the Copilot agent to explain your changes

*01:50:56–01:56:40*

- **Q:** Which two words in an AI agent's proposed Git commands did the instructor warn you to be wary of?
    - **A:** `restore` and `reset`. These may delete stuff. *(01:51:53)*

- **Q:** Which Git command did the agent run to see what the Source Control panel shows?
    - **A:** `git status`. *(01:51:53)*

- **Q:** After seeing that the README had changed, what did the agent look at next?
    - **A:** The diff of that file. *(01:51:53)*

- **Q:** Recall what the instructor said about what AI models can see.
    - **A:** They don't see anything until it is dumped to the screen as output. *(01:51:53)*

- **Q:** What did the agent report about the instructor's change?
    - **A:** That he had updated the README file. *(01:52:51)*

- **Q:** Where did the instructor suggest asking an agent to summarise changes it has made?
    - **A:** In a separate turn or a new conversation, asking something like "What just happened?" *(01:53:49)*

## 18. Pull requests: merging a branch back into `main`

*01:56:40–02:08:48*

- **Q:** Name the process for merging a branch back into `main`.
    - **A:** Creating a pull request. *(01:58:04)*

- **Q:** What do Bitbucket and GitLab call a pull request?
    - **A:** A merge request. *(02:03:18)*

- **Q:** What did the instructor call a pull request, given that most code in this class is AI assisted?
    - **A:** The final place where a human comes in and reviews the code. *(01:59:03)*

- **Q:** What should be true of a branch's code before you merge it?
    - **A:** It doesn't have to be fully done, but it should run from top to bottom. *(02:00:02)*

- **Q:** If the green compare and pull request button no longer appears, how do you open a new pull request?
    - **A:** Click Branches, click the three dots next to your branch, and choose New pull request. *(02:01:52)*

- **Q:** Which repository must the base branch point to on the pull request page?
    - **A:** The version with your name on it (or your teammates'). Otherwise you are asking to send changes to the original course template project. *(02:02:25)*

- **Q:** Whose work should you review before anyone else reviews it?
    - **A:** Your own. Check the diff before you click Create. *(02:04:11)*

- **Q:** If you spot a typo in a teammate's section, what did the instructor say to do?
    - **A:** Tell the teammate to fix it in their part, rather than editing it yourself. Otherwise your work might collide with theirs. *(02:05:04)*

- **Q:** List what you should fill in before clicking Create Pull Request.
    - **A:** A title and a description of the changes. Simple bullet points are fine in this class. *(02:08:17)*

## 19. Reviewing, updating, and merging a pull request

*02:08:48–02:16:15*

- **Q:** How do you find a pull request again after leaving its page?
    - **A:** Click the Pull requests tab at the top of the repository. *(02:08:48)*

- **Q:** Which tab do you use to see the diff and leave comments on specific lines of a pull request?
    - **A:** Files changed. *(02:09:45)*

- **Q:** How do you update a pull request after a reviewer asks for a change?
    - **A:** Make the change on the same branch, then add, commit and sync. The pull request updates automatically, so you don't need to recreate it. *(02:09:45)*

- **Q:** What change did the instructor make after the review comment on his pull request?
    - **A:** He put backticks around his username in the README so it is code formatted. That is a good habit for anything that should be copied exactly. *(02:12:11)*

- **Q:** After the fix was pushed, how many commits did the pull request show, and what happened to the comment?
    - **A:** It went from one commit to two. The comment was marked outdated and collapsed. *(02:12:42)*

- **Q:** Which button merges a pull request, and what do you do after clicking it?
    - **A:** Merge pull request, then confirm the merge. *(02:14:37)*

- **Q:** Do you need to delete the branch on GitHub after merging in this class?
    - **A:** No. Deleting it is optional, and you can leave it. *(02:15:34)*

## 20. Using AI for Git tasks

*02:16:15–02:20:42*

- **Q:** What writing task, besides explaining your changes, did the instructor say AI can help with in Git?
    - **A:** Writing a commit message, by condensing many changes into one that you copy and paste in. *(02:17:12)*

- **Q:** Which emojis does the instructor tell agents to begin AI-written commit messages with?
    - **A:** The robot emoji or the sparkle emoji. *(02:18:06)*

- **Q:** What did the instructor warn about when an AI tells you which buttons to click?
    - **A:** The buttons might not exist or not be where it says. You can follow up and tell it the button doesn't exist. *(02:19:07)*

- **Q:** State how an agent in the coding environment differs from ChatGPT or Claude on the web interface.
    - **A:** It can run commands and code, see your actual code base, and tell you something specific about it. *(02:20:04)*

## 21. Forming groups in Canvas

*02:20:42–02:27:38*

- **Q:** Where in Canvas do you form groups?
    - **A:** On the People tab, under the group project tab. *(02:21:54)*

- **Q:** How do you join a group in Canvas?
    - **A:** Drag your name into a group. *(02:21:02)*

- **Q:** How many people are in each group?
    - **A:** Four per group, capped at four. Maybe two groups have three people. *(02:22:47)*

- **Q:** What happened to students without a group by the bottom of the hour?
    - **A:** The instructor dragged them into a group, including people who weren't in class. *(02:21:02)*

## 22. Creating the group project repository

*02:27:38–02:48:16*

- **Q:** Who in each group makes the copy of the group project?
    - **A:** The person Canvas lists as the group leader. Everyone else is added to that one copy. *(02:28:37)*

- **Q:** Name the link sent out in Canvas that every group starts from.
    - **A:** The HDSX Project Template. *(02:29:36)*

- **Q:** Which button on the template creates the group repository?
    - **A:** Use this template. *(02:30:29)*

- **Q:** Which button should you not click for the group project template, even though you used it for individual homework?
    - **A:** The fork button. For the group project you click Use this template. *(02:35:44)*

- **Q:** What did the instructor suggest including in the repository name?
    - **A:** Ideally the course name. You can change the name later. *(02:31:47)*

- **Q:** If the repository is private, who else must be added?
    - **A:** The instructor and the TA. *(02:32:29)*

- **Q:** List the menu path for adding teammates to the group repository.
    - **A:** Settings, then Collaborators, then Add People. *(02:33:35)*

- **Q:** What must teammates do after they are invited?
    - **A:** Accept the emailed invitation. They can't make changes if they don't accept. *(02:34:06)*

- **Q:** How many people should be listed in each group repository?
    - **A:** Five or six. *(02:36:37)*

- **Q:** State the final check everyone should be able to do.
    - **A:** Click Code and open the group project as a new codespace. *(02:44:20)*

- **Q:** Where are the instructor's office hours after class?
    - **A:** On the third floor, right in front of the elevator. *(02:45:06)*

---

- prompt: prompt-recall-1-remember.md @ a4a33f4
- prompt-hash: 01819167624a
- model: claude-opus-5-5 (requested: opus)
- backend: claude
- inputs: transcript-plaud.md
- notes-input: notes-class-main--claude-opus-5-5.md @ 565117a33945
- generated: 2026-12-02
