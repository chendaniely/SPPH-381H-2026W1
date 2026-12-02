# Version Control with Git, Branches and Pull Requests, and Setting Up Group Projects

Date: 2026-10-06

Instructor: Daniel Chen

## Summary

This session stepped back from data analysis to look more closely at Git, the version control system students have been using all term to submit homework through GitHub. The instructor started with the "final_v2_FINAL_DC.docx" problem that Git is designed to solve. He then explained what really happens when you click the buttons in GitHub Codespaces. The **+** button stages files, the commit button takes a snapshot, and the sync button pushes that snapshot up to GitHub. He stressed that saving a file with Ctrl+S is not the same as committing it. Since grading looks at what is on GitHub before the deadline, work that was saved but never committed and synced is invisible to the graders.

He showed these ideas with a week 4 example Quarto file taken from the textbook, which runs `summarise()` on the NHANES equity data and later uses `group_by()`. The demonstration showed how to read a *diff* (the red and green view of what changed). It showed why small, frequent commits make code easier to review and easier to roll back with "Discard Changes". It also covered why a `group_by()` should normally be followed by `.groups = "drop"` or `ungroup()`. He then introduced the `.gitignore` file. This file stops Git tracking generated outputs such as PDFs, HTML files and figures. He explained ignore patterns (`*`, `!`, `**`) and showed how a project's `data/` and `output/` folders make ignoring easier.

The second half prepared students for group work. Students learned *branching*: working in a parallel line of commits so that unfinished work does not break `main`. They practised creating a branch, committing a change to `README`, and publishing the branch. The instructor then walked through a *pull request*: creating it against the correct base repository, reviewing your own diff, writing a description, taking review comments, pushing fixes to the same branch, and merging into `main`. He also showed the Copilot agent summarising repository changes by running `git status` and `git diff`, and suggested marking AI-written commits with a robot emoji.

Class ended with students forming groups of up to four in Canvas. The listed group leader created the group repository from the HDSx project template with **Use this template** (not Fork) and added teammates, the instructor and the TA as collaborators.

## Key takeaways

- Saving a file is not committing it: you must stage (**+**), write a message, commit, and sync before your work exists on GitHub, where it is graded.
- Commit small, working pieces of work often, because small diffs are easier to review, easier to explain with an AI, and easier to roll back with "Discard Changes".
- When code uses `group_by()`, check that the groups are removed afterwards (`.groups = "drop"` or `ungroup()`), or later calculations will silently run per group.
- Use a `.gitignore` file to stop Git tracking files your code can regenerate (PDFs, HTML, figures, output data), and check it first when a file you changed "doesn't show up".
- Do each task on its own branch, and merge it into `main` through a pull request only when the code runs from top to bottom.
- When opening a pull request, make sure the base repository is your own or your group's, never the teaching team's template.
- For the group project, one group leader clicks **Use this template** (not Fork) and adds teammates, the instructor and the TA as collaborators; everyone else must accept the email invitation.

## Knowledge Points

### 1. Session overview and this week's logistics

*00:01:50–00:04:04*

- **Today's focus**: version control with Git. Students have already used Git all term: committing homework, pushing it to their GitHub repository, and submitting the URL for grading.
- **Group formation this week**: students can form their own groups in Canvas. Anyone left over will be assigned to a group by the instructor.
- **Two tasks due next week**: a Git practice assignment and the first group project setup.
- **Group setup differs from homework setup**: for homework, students forked a repository and opened it as a codespace. For the group project you click **Use this template** instead of **Fork**. Only one person per group does this and then adds everyone else.

### 2. Why version control: the "final_final" problem

*00:04:04–00:06:59*

- **Version control**: a system that keeps track of the versions of your files over time, so you don't have to do it by hand.
- **The problem it solves**: people track versions in file names, such as "final", "final 2", "final_18" with initials added. This gets worse when you pass files to collaborators and need to know who changed what, and when.
- **Multiple files make it worse**: whole projects end up passed around as zip files named with the same messy convention.
- **Git isn't only for code**: it was designed for shared code bases, but any file can be version controlled. That includes Quarto `.qmd` files (a mix of text and code), the HTML or PDF files they render to, and images.

### 3. Using Git and GitHub beyond this course

*00:06:59–00:12:36*

- **A repository per course**: you can keep a private GitHub repository for each of your UBC courses as a backup of your coursework. The instructor showed one of his own old course repositories.
- **Private vs public repositories**: historically Bitbucket offered free private repositories and GitHub offered free public ones. GitHub now allows essentially unlimited private repositories, so most people use it.
- **Size limit**: the instructor believes the cap is about 2 GB per repository, so don't store movies or very large files there.
- **Plain text notes**: taking notes in plain text files such as `.qmd` makes them easy to save and read on GitHub.
- **History**: committing regularly lets you look at, or fully restore, earlier versions of a file, for example something you deleted by accident.

### 4. Commits, staging, and why "save" is not "commit"

*00:12:36–00:17:50*

- **Commit**: a snapshot of your project that you have to tell Git to make. It is not the same as pressing Ctrl+S.
- **Staging area**: clicking the **+** next to a file (or the "stage all" **+**) runs `git add` behind the scenes. This places the file in the staging area, where files are "getting ready" to be saved. In Codespaces these files appear under **Staged Changes**.
- **Commit message**: the text you type before clicking **Commit**. It becomes part of the running log of the project's history.
- **Checking your work is on GitHub**: open your repository on the GitHub website and refresh. Your latest commit should appear there.
- **How grading works**: graders look at the commits on GitHub and take the version from before the due date.

> [!WARNING]
>
> Saving a file does not create a commit. If you only save, your files may not appear when you submit the repository URL, and the graders will not see that work. Stage, commit and sync.

### 5. Push, pull, and syncing with GitHub

*00:17:50–00:23:50*

- **Remote**: the copy of the repository on GitHub, as opposed to the copy you are working in.
- **Push / pull**: push sends your local commits up to GitHub; pull brings changes from GitHub down to your copy. On your own laptop you would do this explicitly.
- **In Codespaces**: your work already lives on GitHub, so much of this happens behind the scenes. The **Sync Changes** button pushes (and pulls) for you.
- **Mapping buttons to Git**: **+** = add (stage), message + **Commit** = make the snapshot, **Sync** = push to GitHub.
- **Collaboration needs pulling**: when teammates push their work, you have to pull it into your own environment. Group projects will give you practice at this.
- **Git in the real world**: if a workplace uses version control for code, there is roughly a 98% chance it is Git.

> [!WARNING]
>
> If you work on your own laptop and sync with GitHub, the instructor highly recommended not editing files directly on the GitHub website. Doing so means you have to pull, and your copies can get out of sync.

### 6. The week 4 example file: spotting code that won't run, and defensive path-checking

*00:23:50–00:32:09*

- **Demo file**: the instructor created a week 4 example `.qmd` file at the top of the project and pasted in code from the textbook.
- **Why pasted code didn't run**: the code was pasted as plain text. It was not inside an R code chunk, which needs three backticks and the `r` engine. The Copilot assistant, which could see the file, found the problem when asked.
- **Visual cues**: in a Quarto document, code chunks have a background colour. When that colour is missing, something is wrong. Learn to notice cues like this when you paste code from an AI.
- **Candidate paths**: the code built a character vector with `c()` holding two possible locations of the NHANES equity dataset. One was relative to the project root (`examples/nhanes-equity/...`). The other started with `../`, meaning one folder up, which is the right path when working from a homework folder.
- **Choosing the path that exists**: the code checked which candidate file actually exists (with `file.exists()`), kept that one, and pulled out the single remaining path.
- **Defensive checks**: LLMs often generate checks like this. A clear "this file doesn't exist" message is much easier to debug than a vague error from a reading function. The instructor now prompts for such checks more often.
- **Know where your project starts**: relative paths are resolved from where the document thinks it is located.

### 7. `summarise()` and the commit-small habit

*00:32:09–00:37:26*

- **Summary statistic**: a calculation that takes many numbers and returns one, such as a count, mean or median.
- **`summarise()`**: a function that calculates the summary statistics you ask for and returns them as a data frame. The example counted rows and counted missing values in two columns, using the trick from last week.
- **First commit**: the instructor staged the file and committed it with a short message about week 4 and summarising.
- **The habit**: after each small, bite-sized task, commit it. Commits are not graded, but the habit makes you break problems into smaller pieces.
- **Small changes are easier to review**: a 100-line analysis handed over all at once takes far longer to review than a series of small changes.
- **Don't forget to sync**: grading uses GitHub, so click **Sync** after committing.

### 8. Reading a diff, `group_by()`, and dropping groups

*00:37:26–00:46:54*

- **Replacing the code**: the instructor replaced the code with a version that adds `filter()` and `group_by()`. The output went from one row of summary statistics to three rows, one per income group.
- **Diff**: Git's view of the changes since the last commit (written "diff" in documentation). Green lines were added and red lines were removed. A changed line appears as one line deleted and a new one added.
- **Reviewing the diff**: whether you or an AI wrote the code, the diff is where you check what actually changed.
- **Reading a pipeline step by step**:
  - `filter()` keeps rows that meet conditions. Here that meant BMI and income group not missing, and age greater than 20 and less than 80.
  - `group_by()` signals that later calculations happen once per group.
  - `summarise()` gives the calculations, here `n` and mean BMI.
- **`.groups = "drop"`**: returns an ordinary, ungrouped data frame after `summarise()`. Piping into `ungroup()` does the same thing.
- **The "Groups:" line**: printing a grouped data frame shows a line telling you it is grouped, for example by income group with 3 groups. If you don't need grouping, you should not see this line.

> [!WARNING]
>
> If a `group_by()` is never undone, a `summarise()` 50 lines later will silently calculate per group when you wanted the whole column. Whenever you see `group_by()` in code, especially AI-written code you didn't type yourself, check that it is followed by `.groups = "drop"` or `ungroup()`.

### 9. Breaking code, discarding changes, and using history

*00:46:54–00:54:05*

- **Deliberate breakage**: the instructor changed a `1` to a `2` in the path-selection code. After restarting R, the dataset could no longer be found.
- **Diffs locate the cause**: if you committed as soon as the code worked, the diff shows exactly what changed since then. The cause might be an accidental keystroke, or an AI that assumed a different working directory.
- **Discard Changes**: right-click a changed file and choose **Discard Changes** to return it to the last commit.
- **Commit messages replace file names**: Git moves the "final_1, final_2" labels into commit messages. Everyone works on one clearly named file, and the `main` branch represents the steady state of the analysis.
- **Going back in time**: you can click an earlier commit (for example "changes from week 3") to see the files as they were, or recover code you deleted.
- **More commits is rarely wrong**: an entire analysis in one giant commit makes it very hard to find which change broke things.

### 10. Break and assignment due dates

*00:54:05–00:59:22*

- **Five-minute break** before moving on to ignore files and project management.
- **Missing Canvas due date**: a student noticed a newly released assignment showed no due date on Canvas. The instructor said he needed to fix this because the assignment had just been released.
- **Where to look**: follow the due date on the assignment page itself.
- **Standing rule**: Canvas due dates are always the Monday before class at 4:00.

### 11. The `.gitignore` file: not tracking generated outputs

*00:59:22–01:09:49*

- **Why not track rendered outputs**: HTML and PDF files can always be regenerated from the source `.qmd`. In group work they cause problems.
- **Conflict**: what happens when two people edit the same file at the same time. A conflict in a text file can be fixed by hand. A conflict in a PDF can't, and you end up deleting and re-rendering it anyway.
- **File status letters**: Codespaces marks tracked files that have changed with **M** (modified). Newly created files are untracked.
- **The "stage all" temptation**: the stage-all button is convenient. Without ignore rules, you either remember every time which files to leave out, or you end up committing junk.
- **`.gitignore`**: a special file, normally at the top of the repository, that lists files or patterns Git should not track. Its name begins with a dot, so it is a hidden file that normal file browsers don't show, but coding interfaces do.
- **Patterns**:
  - `*` matches any characters. `file*.pdf` ignored `file1.pdf`, `file2.pdf`, and so on, which then disappeared from the changes list.
  - `!` ("bang") un-ignores a specific file, for example `!file1.pdf`.
  - Files can also be force-added despite a matching ignore pattern.
- **Patterns can over-match**: a loose pattern containing "pdf" may ignore any file with "pdf" in its name. Tighten the pattern if needed.
- **Troubleshooting a missing file**:
  1. Did you actually save it?
  2. If yes, open `.gitignore` and look for a pattern that matches it.

### 12. Ignoring folders, relative paths, and project structure

*01:09:49–01:16:22*

- **Relative to the ignore file**: patterns are read relative to where `.gitignore` sits, which is the project root here. This is the same relative-path idea used when reading datasets.
- **Folders**: you can ignore whole folders, but subfolders must be given with relative path notation. Simply moving a pattern did not work in the demo.
- **`**`**: matches any subfolder. That is why the template ignores the `.quarto` folder twice, once at the root and once in any subfolder.
- **What to ignore**: files you don't recognise in the staging list, and anything your code generates (figures, derived datasets). Tracking these risks them going out of date relative to the code.
- **Project structure helps**: the template has a `data` folder and an `output` folder. Saving generated files into a dedicated output folder means you can ignore that one folder instead of individual files.
- **Code is the most important thing**: running the code should always regenerate the outputs. A missing output is a hint to rerun earlier code.
- **Outside class**: a large file such as a 1 GB lecture video can be ignored and stored elsewhere, for example in Dropbox.

### 13. Working in groups: why branches

*01:16:22–01:27:38*

- **Linear history is enough alone**: everything so far is all you need for a solo project.
- **Groups split tasks**: often one person must first load and clean the data so everyone has a common starting point.
- **Branching**: working in a "parallel universe" of commits, so your changes don't affect teammates until you are ready.
- **Why it matters**: each person (EDA, figures, report prose) can commit and push freely without constantly coordinating. Syncing happens at agreed times, for example every Monday.
- **A branch is still a straight line**: in history view a branch is a linear sequence of commits; only its name differs. Before branching, everything was on `main`.
- **Vocabulary for AI**: you won't be tested on this, but knowing the terms helps you describe problems to an LLM. For example: "my teammate is on branch X, I'm on branch Y, how do we combine our code?"

### 14. Creating a branch in Codespaces

*01:27:38–01:31:05*

- **Branch button**: the bottom bar shows the current branch, `main`, with indicators for commits not yet pushed.
- **`main` vs `origin/main`**: in the history view, `main` is your local branch and `origin/main` is the version on GitHub. When they are not at the same commit, some of your work is not yet on GitHub and would not be graded if you submitted now.
- **Creating a branch**: click the branch name and choose **Create new branch**. The instructor named his `my_first_branch`.
- **What changes**: new commits now move the new branch forward instead of `main`.
- **Movement break**: a five-minute stretching break followed (01:31:05–01:36:25).

### 15. Committing on a branch and publishing it

*01:36:25–01:45:08*

- **You carry your branch with you**: you are always on some branch, and each commit moves that branch forward. Previously that was `main`; now it is `my_first_branch`.
- **Same mechanics**: the instructor added back the original count-missing `summarise()` as a new chunk, reviewed the diff, and committed. After the commit, `main` and `origin/main` stayed behind while the new branch moved ahead.
- **Publish Branch**: the first push of a new branch asks where to publish. Choose **origin**, the copy with your username (or later, your group's). Don't choose the teaching team's copy, which you can't edit.
- **Viewing branches on GitHub**: the file on `main` lacked the change; switching the GitHub branch selector to `my_first_branch` showed it.
- **Benefits**: unfinished work is still backed up on GitHub, and teammates can view or even run code on your branch without it affecting `main`.
- **Keep `main` working**: `main` should always be in a state where the code runs; new features live on branches.
- **Plain text is best for diffs**: Word files sometimes work because they are special zip files. PDFs essentially don't, which is one reason Git users move toward plain text tools.

### 16. In-class exercise: a branch for your README

*01:45:08–01:50:56*

- **Task**: create a new branch (any name). At the top of `README`, add your name and GitHub username to the line "This is your working project for SPPH…". Commit on that branch and push the branch to GitHub.
- **Switching branches**: clicking the branch name lets you toggle between branches. The file contents in the editor change to match.
- **Start from `main`**: make sure you are on `main` before creating a new task branch.
- **Branch first**: when assigned a track of work, create a branch first so half-finished code doesn't break teammates' work.
- **Instructor's demo**: he created a branch for adding his name and edited `README`.

### 17. Asking the Copilot agent to explain your changes

*01:50:56–01:56:40*

- **Prompt**: the instructor asked the agent something like "I just made a change to the repo, can you summarise?"
- **What it ran**: it asked permission to run Git commands. `git status` reproduces what the Source Control panel shows. `git diff` shows the red and green changes. The model can only "see" what is printed to the screen.
- **Result**: it correctly reported that `README` had been updated.
- **Uses**: in a separate turn or a new conversation, ask the agent to summarise or explain changes. Compare its answer with your own understanding as a way to check your work.
- **Small commits help here too**: ten changes across ten files produce a wall of AI text that is hard to absorb. People tend to skim it, which is fine for toy projects but not for a real report.

> [!WARNING]
>
> When an AI agent asks to run Git commands containing `restore` or `reset`, be careful: these may delete your work.

### 18. Pull requests: merging a branch back into `main`

*01:56:40–02:08:48*

- **Publish, then compare**: after publishing the branch, a **Create pull request** / **Compare & pull request** button appears. If it disappears, go to **Branches**, click the three dots next to your branch, and choose **New pull request**.
- **Pull request (PR)**: GitHub's interface for reviewing a branch's changes and merging them into another branch. Bitbucket and GitLab call it a "merge request". It is the final point where a human reviews code, which matters in a course where code is AI-assisted.
- **One feature per branch**: a branch doesn't have to be finished, but its code should run from top to bottom before merging.
- **Review your own work first**: before clicking **Create**, scroll through the diff and ask:
  - Are there files that don't belong? Delete them and add them to `.gitignore`.
  - Did you edit something you shouldn't have?
  - Is a file missing? It may not have been saved, committed or synced, or it may be ignored.
- **Stay in your lane**: if you spot a typo in a teammate's section, ask them to fix it instead of editing it yourself. This avoids conflicts.
- **Title and description**: give the PR a meaningful title and a description of the changes. A few bullet points is fine in this class.

> [!WARNING]
>
> On the pull request page, the base repository must be your own (or your group's). If it shows anyone else's username, such as the original course template, change it. Otherwise you are asking to send your changes to the course's project. Using **Use this template** for the group project avoids this step.

### 19. Reviewing, updating, and merging a pull request

*02:08:48–02:16:15*

- **Finding it again**: the **Pull requests** tab at the top of the repository lists open PRs by title.
- **Comments**: on **Files changed**, hover over a line to leave a comment or start a review. Comments also appear in the main conversation thread.
- **Updating a PR**: to address feedback, make the change on the same branch, then add, commit and sync. The PR updates automatically. Don't delete the branch or create a new PR.
- **Demo**: a review comment asked for the username to be in code formatting. The instructor put backticks around his username in `README` on the branch and pushed. The PR showed two commits, and the comment collapsed as outdated.
- **Backticks for exact text**: putting backticks around text that should be copied exactly as written (like a username) is a good habit.
- **Merging**: click **Merge pull request**, then confirm. `main` now contains the change. Deleting the branch on GitHub is optional; it can be left in this class.

### 20. Using AI for Git tasks

*02:16:15–02:20:42*

- **Ask what you've done**: as shown earlier, the agent can run Git commands to tell you what has changed. This works much better with small commits and branches.
- **Commit messages**: ask the AI to help condense many changes into a commit message, then paste it in.
- **Robot emoji convention**: the instructor tells agents to start AI-written commit messages with a robot or sparkle emoji. This marks commits mostly handled by the AI and helps trace where a problem may have come from.
- **Pasting errors**: you can paste error messages and ask what buttons to click. Copilot in VS Code is usually good at this.
- **AI agent vs web chat**: unlike ChatGPT or Claude in a browser, an agent in the coding environment can run commands and see your actual code base.

> [!WARNING]
>
> AI assistants sometimes describe buttons that don't exist or aren't where they say. If so, tell the assistant that the button doesn't exist and ask again.

### 21. Forming groups in Canvas

*02:20:42–02:27:38*

- **Where**: Canvas, then **People**, then the **Group project** tab. Drag your name into a group.
- **Size**: groups of four (capped at four), with perhaps two groups of three.
- **Unassigned students**: anyone not in a group by the deadline the instructor set, including people absent from class, was placed into a group by the instructor.
- **Sit together**: once groups formed, students sat with their groups for the setup step.

### 22. Creating the group project repository

*02:27:38–02:48:16*

- **Group leader**: Canvas lists one member as group leader. Only that person makes the copy of the project; everyone else works on that one copy. Others may try it, but must not submit their own copy or confuse the group.
- **Template**: the instructor shared the HDSx project template link in Canvas. Click **Use this template** to create a new repository; you don't need all the branches.
- **Naming**: owner = the leader's GitHub username. Any name is fine; ideally include the course name. It can be changed later.
- **Visibility**: public or private is up to you. If private, the instructor and TA must be added so they can see it.
- **Adding collaborators**: go to **Settings**, then **Collaborators**, then **Add people**. Add every teammate plus the instructor and the TA. Each repository should list five or six people.
- **Accepting invitations**: teammates receive an email and must accept it, or they can't make changes.
- **Final check**: everyone should be able to click **Code** and open the group project as a new codespace. Commits and syncs there are visible to the whole group.
- **Office hours**: after class, in front of the elevator on the third floor.

> [!WARNING]
>
> For the group project, click **Use this template**, not **Fork**. Fork is what you used for individual homework, and it is the wrong button here.

## Code from class

### Ignoring generated PDFs with `.gitignore`

```gitignore
file*.pdf      # ignore file1.pdf, file2.pdf, ... (* matches any characters)
!file1.pdf     # "bang" un-ignores this one file despite the rule above
```

After saving `.gitignore`, the matching PDFs disappeared from the Source Control changes list, and the ignore rule was committed with its own descriptive message.

## Questions

- **Q:** A student asked whether they could submit an assignment late, because Canvas showed no due date for it.
  **A:** Canvas showed no date only because the assignment had just been released. Follow the due date on the assignment page; Canvas due dates are always the Monday before class at 4:00.
- **Q:** (question inaudible) How many people can be in a group?
  **A:** Four per group, capped at four in Canvas, with perhaps two groups having three people.

## Assignments

- [ ] Git practice assignment, due next week (the Monday before class, 4:00).
- [ ] Group project setup, due next week (the Monday before class, 4:00). The group leader creates the repository from the HDSx project template with **Use this template**, then adds all teammates, the instructor and the TA as collaborators. Every member accepts the invitation and confirms they can open the project in a codespace.

## Textbook

- [Health Data Science: AI and Knowledge Translation (HDSx)](https://ehsanx.github.io/HDSx/): source of the week 4 example code (NHANES equity `summarise()` / `group_by()`) and of the suggested AI prompts for Git tasks.

---

- prompt: prompt-notes.md @ 47ff9ea
- prompt-hash: d3f96f95a529
- model: claude-opus-5-5 (requested: opus)
- backend: claude
- inputs: transcript-plaud.md
- generated: 2026-12-02
