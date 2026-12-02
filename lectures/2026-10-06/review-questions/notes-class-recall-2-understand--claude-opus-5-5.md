# Version control with Git, branches and pull requests: review questions, tier 2 — Understand

Date: 2026-10-06

Instructor: Daniel Chen

*Tier 2 of 5: Understand. Explain each answer in your own words before you read it; tier 1 (Remember) covers the facts, tiers 3 to 5 put them to use.*

## 1. Why version control: the "final_final" problem

*00:04:04–00:06:59*

- **Q:** Why does tracking versions by renaming files ("final", "final 2", "final 18" plus initials) break down as a project goes on?
    - **A:** You end up with a mess of "finals" and revisions. It gets worse when you pass the file to another person, because you then have to track who made which edits, when and where. Adding names or initials to the file name just makes the same problem grow as you collaborate. *(00:05:03)*

- **Q:** How does working with several files instead of one make the file-naming approach to versions even worse?
    - **A:** With several files you start passing around zip files of the whole project. You then name the zip files with the same messy convention, so the problem keeps compounding. *(00:06:02)*

- **Q:** Git was originally designed for code, so why can you still version-control a Quarto `.qmd` file, its rendered HTML or PDF, and its images?
    - **A:** Git was built for sharing and working on common code bases, but nothing stops you from using the same system for files that aren't code. A `.qmd` file mixes text and code, and that is fine to version-control. So are its outputs and the images the document produces. *(00:06:02)*

## 2. Using Git and GitHub beyond this course

*00:06:59–00:12:36*

- **Q:** Why did the instructor once keep his schoolwork on Bitbucket, and why did he later move it to GitHub?
    - **A:** Bitbucket used to offer free private repositories, while GitHub offered free public ones. He didn't want school work to be public, so it went on Bitbucket. Once GitHub allowed essentially unlimited private repositories, he moved everything to GitHub so it was all in one system. *(00:10:00)*

- **Q:** Why is a private GitHub repository for each course a reasonable backup for your coursework, and what kind of files should stay out of it?
    - **A:** You use the same skills as in this class (stage with the plus button, write a message, send it to GitHub), and you get a backup of your coursework. The instructor believes the cap is about two gigabytes per repository, so don't store movies or other very large files there. *(00:11:01)*

- **Q:** How do regular commits let you recover something you deleted by accident or go back to an earlier version?
    - **A:** Each commit is a snapshot of your entire project. Because those snapshots are stored, you can look at a previous version of a file, or restore it entirely. *(00:11:01)*

- **Q:** Why did the instructor suggest that taking notes in plain-text files such as `.qmd` fits well with GitHub?
    - **A:** A plain-text file can simply be saved and read directly on GitHub. That makes your notes from any course easy to store and view there, unlike PDFs or Word documents. *(00:11:58)*

## 3. Commits, staging, and why "save" is not "commit"

*00:12:36–00:17:50*

- **Q:** What is the difference between pressing Ctrl+S and making a commit?
    - **A:** Saving only writes the file in your coding environment. A commit is a snapshot that you have to tell the version control system to make. That is why files saved in Codespaces sometimes didn't appear when students submitted their repository URL. *(00:14:03)*

- **Q:** What happens behind the scenes when you click the plus button next to a file in Codespaces?
    - **A:** Clicking the plus button runs a command called `add`. The file goes into a staging area, where things are being "staged" or got ready to be saved. In Codespaces these files appear under **Staged Changes**. *(00:15:29)*

- **Q:** How do the commit message and the staging area come together when you click **Commit**?
    - **A:** The message you type becomes an entry in the project's running log. Clicking **Commit** takes whatever files are in the staging area and makes the snapshot, recorded with that message. *(00:15:58)*

- **Q:** Why does it matter for grading whether your work was committed and not just saved?
    - **A:** Graders look at the commits on GitHub and take the version from before the due date. Work that was only saved is not in those commits, so it isn't what gets graded. You can check by opening your repository on GitHub and refreshing it. *(00:16:55)*

## 4. Push, pull, and syncing with GitHub

*00:17:50–00:23:50*

- **Q:** Why do you rarely need to think about pushing and pulling in GitHub Codespaces, when you would on your own laptop?
    - **A:** On a laptop, your work is local, so you need push and pull to send it to GitHub and bring changes back. In Codespaces your work is already on GitHub. Commits therefore show up on the web interface almost automatically, although pushing is still happening under the hood. *(00:18:59)*

- **Q:** How do the plus button, the **Commit** button and the **Sync Changes** button in Codespaces map onto what Git does?
    - **A:** The plus button adds (stages) files. Typing a message and clicking **Commit** makes the snapshot. **Sync Changes** does the push, sending your commits up to GitHub. *(00:22:19)*

- **Q:** If you work on your own laptop outside this class, why did the instructor highly recommend not editing files directly on the GitHub website?
    - **A:** Editing on the website means you then have to worry about pulling those changes back. Your copies can get out of sync. *(00:19:57)*

- **Q:** Why will group work force you to pull changes into your own environment?
    - **A:** When one teammate works, they send their code up to the shared project. You may need that code for your own part, so you have to bring it into your environment. This push–pull syncing is how collaboration works in any coding environment. *(00:22:53)*

## 5. The week 4 example file: spotting code that won't run, and defensive path-checking

*00:23:50–00:32:09*

- **Q:** Why would the code the instructor pasted into the week 4 example `.qmd` file not run?
    - **A:** It was pasted as plain text, not inside a code chunk. It was missing the three backticks and the R engine, so Quarto did not treat it as code to run. The AI assistant, which could see the file, found this when asked. *(00:26:09)*

- **Q:** What visual cue in a Quarto document told the instructor something was wrong with the pasted code, and why is noticing cues like this useful?
    - **A:** Code in a Quarto document normally has a background colour, and the pasted code had none. Noticing cues like this helps when you paste code from a prompt, because it may not run the way you expect. *(00:26:55)*

- **Q:** How do the two candidate paths to the NHANES equity dataset differ, and which one was right for the week 4 example file?
    - **A:** The first path starts from the start of the project, in the examples folder. That was correct because the file was placed at the very beginning of the project. The second path begins with `../`, which goes one folder up. That one assumes you are working inside a homework assignment folder; from the project start it would take you outside the project. *(00:28:22)*

- **Q:** How did the path code end up with a single usable file path?
    - **A:** It checked which of the candidate paths actually had the file, and used that to subset the list of candidates. Only the first one existed, but the code still had to pull out that one item to get the path itself. *(00:29:19)*

- **Q:** Why do LLMs often generate extra checks, such as confirming a file exists before reading it?
    - **A:** A clear message like "I couldn't find this file because it doesn't exist" pinpoints the problem. If reading the file simply errors, the cause could be the file, the wrong reading function (for example, it isn't really a CSV), or parameters that don't fit the data. The checks let the LLM, and you, find where the error is. *(00:30:17)*

- **Q:** Why does the instructor now ask for such checks in his own code more often?
    - **A:** When code fails a check you were looking for, you know exactly why and where it stopped working. Without the check, your code "just stops working" and you have to spend more time figuring out why. *(00:31:12)*

## 6. `summarise()` and the commit-small habit

*00:32:09–00:37:26*

- **Q:** Why are a count, a mean and a median all called summary statistics?
    - **A:** A summary statistic takes a bunch of numbers and gives you one number back. A count, a mean and a median all do that. *(00:32:09)*

- **Q:** What does `summarise()` give you back, compared with a single summary statistic?
    - **A:** `summarise()` takes all the summary statistics you want to calculate and returns them as a data frame. The result is a data set of summary statistics, such as the number of rows and the number missing in two columns. *(00:33:07)*

- **Q:** Why did the instructor encourage committing after each small, bite-sized task, even though commits aren't graded?
    - **A:** The habit forces you to work in smaller pieces. When code is new to you, it helps to break a problem into small pieces and chip away at them. *(00:34:33)*

- **Q:** Why is work easier to review when it is committed in small pieces?
    - **A:** The diff shows all the changes since the last commit, so small commits give small diffs to read. If you are handed a 100-line analysis all at once, it takes a long time to work out what is happening, both for yourself and for others. *(00:36:27)*

- **Q:** Why should you click the sync button after committing in this class?
    - **A:** Grading is based on what is on GitHub. Sync pushes your commits there. When you work alone and all your work is in your view, it is effectively just a push. *(00:36:27)*

## 7. Reading a diff, `group_by()`, and dropping groups

*00:37:26–00:46:54*

- **Q:** Why did the new week 4 code produce three rows of summary statistics instead of one?
    - **A:** The new code added `group_by()` on the income group. There are three levels of income group, so `summarise()` gives one row of summary statistics per group. *(00:38:24)*

- **Q:** How does a diff show a line you changed, and why does it look that way?
    - **A:** Green marks what was added and red marks what was taken away. The computer reads a changed line as deleting the old line and adding a new one. A modified line therefore appears as a red deletion plus a green addition. *(00:39:19)*

- **Q:** Why is the diff a good place to review code, whether you typed it or an AI did?
    - **A:** The diff shows exactly what changed since your last snapshot. You can check that the change makes sense and work out what is actually happening, whoever wrote the code. *(00:39:19)*

- **Q:** How did the instructor read the `filter()`, `group_by()`, `summarise()` pipeline step by step?
    - **A:** `filter()` reduces the rows by criteria: here, BMI and income group not missing, and age greater than 20 and less than 80. `group_by()` signals that upcoming calculations will happen once for each income group. `summarise()` states the calculations, here `n` and mean BMI. *(00:40:12)*

- **Q:** What do `.groups = "drop"` and piping into `ungroup()` have in common?
    - **A:** Both give you back a regular, ungrouped data frame. Later calculations on that data frame then no longer happen at the group level. *(00:43:00)*

- **Q:** Why is a `group_by()` that is never undone a common mistake?
    - **A:** If you forget to drop the groups, a `summarise()` much later in the code, say fifty lines on, will silently calculate per income group. You may have wanted it for the whole column, such as the total count rather than the count per group. So whenever you see `group_by()`, you should expect an ungrouping step to follow. *(00:42:06)*

- **Q:** What does the "groups" line printed with a data frame mean, and why should you want it gone when you don't need grouping?
    - **A:** It is a visual indicator that the data frame is still grouped, here by income group with three groups. You might forget it is there and then run grouped calculations you didn't want. That is why code drops groups explicitly or calls `ungroup()`. *(00:43:58)*

- **Q:** Why is checking for ungrouping especially your job in this course?
    - **A:** You are not writing code piece by piece by hand; much of it is AI-assisted. That means you have to make these checks yourself, and ungrouping is one of them. *(00:44:54)*

## 8. Breaking code, discarding changes, and using history

*00:46:54–00:54:05*

- **Q:** When the instructor changed a `1` to a `2` in the path code and the dataset could no longer be found, how would committing as soon as code works help?
    - **A:** You can look at the diff since the last working commit and see exactly what changed. The cause might be an accidental keystroke, something that just got put in, or a model that thought you were in a different working directory. *(00:47:52)*

- **Q:** What does **Discard Changes** do to a file, and why does frequent committing make it more useful?
    - **A:** Right-clicking a file and choosing **Discard Changes** returns it to the last commit. If you commit whenever code works, the last commit is a working state. You also have a smaller diff to examine when something breaks. *(00:48:45)*

- **Q:** How does Git replace the "final 1, final 2, final_DC" naming convention, and why is that better?
    - **A:** The version labels move from file names into commit messages. Everyone, including a new teammate, can see clearly that there is one file everyone works with. Nobody has to hunt for which "final" version is current. *(00:50:39)*

- **Q:** How can you use commits to see how a file got to its current state or to recover deleted code?
    - **A:** Git stores every snapshot. You can click an earlier commit, such as the changes from week 3, and see the files as they were at that point. You can then pull out code you deleted or trace how the file evolved. *(00:51:14)*

- **Q:** Why does doing an entire analysis in one giant commit hurt you later?
    - **A:** If something breaks, the only earlier state to compare against is "finished my analysis". You would have to start from the beginning and hunt piece by piece. With a sequence of small commits you can check each diff and ask whether it is related to the problem, stepping back commit by commit. *(00:53:06)*

## 9. The `.gitignore` file: not tracking generated outputs

*00:59:22–01:09:49*

- **Q:** Why might you not want rendered HTML and PDF files under version control in a group project?
    - **A:** They can always be regenerated from the source document. They also cause trouble when two people change them at the same time. *(01:00:15)*

- **Q:** What is a conflict, and why is a conflict in a PDF worse than one in a text file?
    - **A:** A conflict is what happens when two people edit the same file at the same time. A conflict in a file you can easily edit can be fixed by hand. A conflict in a PDF can't really be fixed, so you end up deleting the PDF and regenerating it anyway. *(01:00:15)*

- **Q:** What is the difference between a file marked **M** and an untracked file in the Codespaces changes list?
    - **A:** **M** means modified: Git was already tracking the file and you changed it, as with the week 4 example after its title was edited. A newly created file, such as a freshly rendered PDF, is untracked: Git sees it as new to the repository. *(01:02:13)*

- **Q:** Why does the convenient "stage all" button make a `.gitignore` file valuable?
    - **A:** Without ignore rules you have to remember every time not to add files you don't want, which is a lot to keep track of. Since clicking add-all is so much easier, you end up committing files you don't care about. You want to set up your work so that adding everything is safe. *(01:04:31)*

- **Q:** How does a `.gitignore` file work, and why might you not see it when browsing files normally?
    - **A:** Git ignores any file, or pattern of files, listed in it. Its name begins with a dot, which makes it a hidden file: normal file browsing won't show it, though coding interfaces show hidden files and folders. *(01:05:01)*

- **Q:** How did the pattern `file*.pdf` make the class's PDFs disappear from the changes list?
    - **A:** The star stands for any characters, so the pattern matches `file1.pdf`, `file2.pdf` and so on. Once `.gitignore` was saved with that pattern, Git ignored those files and they no longer appeared. *(01:06:00)*

- **Q:** How can a file still be tracked even when an ignore pattern matches it?
    - **A:** You can force-add the file. You can also add a line starting with an exclamation mark ("bang") followed by the file name, such as `!file1.pdf`, which un-ignores that one file. *(01:08:53)*

- **Q:** Why can an ignore pattern hide files you actually wanted to track?
    - **A:** A loosely written pattern, such as one matching anything containing "pdf", ignores any file with that sequence of characters in its name. Patterns can capture too much, so you may need to modify them. *(01:07:56)*

- **Q:** If a file you changed doesn't show up in the changes list, what two explanations should you check, in what order?
    - **A:** First, you may not have saved it; if it isn't saved, Git doesn't know it changed or is new. If you are sure it is saved, open `.gitignore` and look for a pattern that governs that file. *(01:07:01)*

- **Q:** Why is it useful to commit a change to `.gitignore` with a descriptive message?
    - **A:** If a file such as a report PDF later fails to show up when you wanted it, you can see in the commit history that you ended up ignoring something. *(01:07:01)*

## 10. Ignoring folders, relative paths, and project structure

*01:09:49–01:16:22*

- **Q:** How does where the `.gitignore` file sits affect how its patterns are read?
    - **A:** Patterns are found relative to where the ignore file is, here the top of the project. It is the same relative-path idea as loading a dataset from the project's starting point. Patterns without a slash refer to files from the root of the repository. *(01:10:20)*

- **Q:** Why does the `.quarto` folder appear twice in the template's `.gitignore`?
    - **A:** One entry ignores the `.quarto` folder at the very beginning of the project. The other uses a double star, a trick meaning "in all the other subfolders", to ignore `.quarto` folders anywhere deeper. *(01:11:45)*

- **Q:** How can you tell which files are good candidates to ignore?
    - **A:** One sign is a pile of files in the staging view that you don't recognise. Another is files your code generates, such as figures or datasets. Those risk going out of date with your code, and they can always be regenerated by running the code. *(01:12:39)*

- **Q:** Why does the project template have separate data and output folders?
    - **A:** They give fixed locations where generated figures and datasets go and where data is read from. If you save outputs to a dedicated output folder, you can ignore that whole folder instead of individual files. Everything your code generates is then ignored automatically. *(01:13:37)*

- **Q:** How does ignoring generated outputs guard against figures going out of date?
    - **A:** The code is the most important thing, and running it regenerates the figure, for example a PNG, from the current code. Anything that reads that file when the document renders picks up the updated version. If an output is missing, that is a hint to rerun code higher up. *(01:14:32)*

- **Q:** Why might you ignore a large file, such as a one-gigabyte video for another course, in a course repository?
    - **A:** It doesn't fit on GitHub, so you ignore it in the repository and keep it elsewhere on your computer, for example in Dropbox. *(01:15:30)*

## 11. Working in groups: why branches

*01:16:22–01:27:38*

- **Q:** Why does a group project usually need one person to reach a common starting point quickly?
    - **A:** Some tasks are blocked until the data is loaded and cleaned. You can't make figures or summary statistics from data that hasn't been processed. If that step isn't done, it doesn't matter who is responsible for the dashboard. *(01:17:19)*

- **Q:** How does branching let teammates work without affecting each other?
    - **A:** A branch is like a parallel universe of commits. Changes you make there don't affect anyone else's work until you are ready to combine them. *(01:19:17)*

- **Q:** Why is it important to be able to work independently on separate tracks, such as EDA and plotting?
    - **A:** You want to commit and push to GitHub, your safe place where work is saved and gradable, as frictionlessly as possible. Without separate tracks, everyone has to keep coordinating their code. That is especially hard when people don't work at the same time or in the same place. Syncing can then happen at agreed times, like every Monday morning. *(01:21:12)*

- **Q:** How does a branch look in the history view, and how does that differ from working on `main`?
    - **A:** A branch is still a straight-line sequence of commits made with the same add-and-commit steps. The only difference is its name: before, all of that sequence was called `main`. *(01:24:12)*

- **Q:** Why learn branching vocabulary when you won't be tested on it?
    - **A:** It helps when debugging. It also gives you the words to describe your situation to an LLM, such as "my teammate is on this branch, I'm on that branch, how do we combine our code?", so it can help you. *(01:26:39)*

## 12. Creating a branch in Codespaces

*01:27:38–01:31:05*

- **Q:** What does the indicator next to `main` in the Codespaces status bar mean?
    - **A:** It tells you that something is out of date: you have commits that haven't been pushed to the remote yet. In the demo there were three. *(01:27:38)*

- **Q:** What is the difference between `main` and `origin/main`, and why is it a useful cue when they aren't on the same commit?
    - **A:** `main` is your branch, and `origin/main` is the version that exists on GitHub. When they are not together, some of your work isn't on GitHub yet. If you submitted your homework at that moment, that work wouldn't be there. *(01:28:32)*

- **Q:** How does creating a new branch change what happens when you commit?
    - **A:** Before, `main` moved forward with each commit, so going back to `main` gave you its newest state. After you create a branch, each new commit moves that branch (B1, or "my first branch") forward instead. *(01:30:31)*

## 13. Committing on a branch and publishing it

*01:36:25–01:45:08*

- **Q:** How does being on a branch other than `main` change the way you make commits?
    - **A:** It doesn't change the mechanics. You are always tied to some branch and carry it with you as you commit. The only difference is the branch's name, so you click and type exactly the same things as before. *(01:37:18)*

- **Q:** When you publish a branch for the first time, why should you choose the `origin` copy with your own (or your group's) name?
    - **A:** That is the version you are allowed to edit. The copy with the teaching team's name will most likely not let you make changes. *(01:39:42)*

- **Q:** Why didn't the week 4 example on GitHub show the new code chunk until the instructor switched to `my_first_branch`?
    - **A:** The change was committed only on `my_first_branch`, and GitHub was showing the `main` branch. A branch is like a parallel copy of the project, so the change appears only when you view that branch. *(01:40:39)*

- **Q:** Why is it useful to push a branch to GitHub even when its work isn't finished?
    - **A:** The unfinished work still exists somewhere on GitHub. Teammates, or you, can look at code on another branch and even open and run it, without it affecting their own work. *(01:41:32)*

- **Q:** Why should the `main` branch always be kept in a working state?
    - **A:** If everyone's half-completed work flowed in, the code wouldn't work. New features live on other branches so that `main` stays a place where the code just runs. *(01:42:20)*

- **Q:** How do branches relate to the old problem of emailing files and zip files with special names?
    - **A:** The underlying problem of seeing each other's work and finding time to combine it still exists. Git and GitHub hide it in the history and branching system. They coordinate the work instead of relying on file names, zip files and email. *(01:43:18)*

- **Q:** Why does Git work better with plain-text files than with Word documents or PDFs?
    - **A:** Differences between plain-text files are easy to see because they are regular text. Word documents sometimes work because they are special zip files that some programs can unpack. PDFs are like pictures of pages, so there's no meaningful diff. People who use Git a lot gradually move toward plain-text tools. *(01:44:12)*

## 14. In-class exercise: a branch for your README

*01:45:08–01:50:56*

- **Q:** What happens to the files in your editor when you toggle between `main` and another branch?
    - **A:** The actual files change to that branch's version. In the demo, the week 4 example on `main` lacked the two code chunks, and switching to `my_first_branch` showed them. *(01:49:12)*

- **Q:** Why create a branch first when you are assigned a track of work?
    - **A:** You avoid ending up with unfinished code that you then send to the rest of your team, where it might break their work. A branch is also a nice way to try something out. *(01:50:06)*

- **Q:** Why did everyone need to commit their `README` change on a branch and push it during class?
    - **A:** The branch with the `README` change fed into the next part of the class: merging it back into `main` through a pull request. *(01:47:01)*

## 15. Asking the Copilot agent to explain your changes

*01:50:56–01:56:40*

- **Q:** How did the Copilot agent work out what had changed in the repository?
    - **A:** It asked to run `git status`, which reproduces what the Source Control panel shows, and found that only the README had changed. It then ran a diff of that file. These models see nothing until output is printed to the screen. Once it had seen the output, it could correctly report that the README had been updated. *(01:51:53)*

- **Q:** Why should you be careful when an AI agent asks to run a Git command containing `restore` or `reset`?
    - **A:** Those two words mark commands that may delete things. You should be mindful before approving them. *(01:51:53)*

- **Q:** How can asking the agent to summarise your changes help you check your work?
    - **A:** In a separate turn or a new conversation, you can ask what just happened and get an explanation that makes sense to you. If you already have a sense of what changed, the two should agree. *(01:55:42)*

- **Q:** Why do small commits make the agent's summaries more useful?
    - **A:** With ten tasks across ten files, the agent can still summarise, but you then have to understand ten things at once. You get a wall of AI-generated text that is easy to skim and ignore. That may be fine for a throwaway project, but not for a real report. *(01:54:48)*

## 16. Pull requests: merging a branch back into `main`

*01:56:40–02:08:48*

- **Q:** What does a pull request do, and why does it matter in a course where code is AI-assisted?
    - **A:** A pull request lets you review the changes on a branch and merge them into another branch. It is the final place where a human comes in to review the code before it reaches `main`. *(01:59:03)*

- **Q:** Why do Bitbucket and GitLab call a pull request a "merge request"?
    - **A:** You are combining (merging) two branches together, and you are requesting permission to do it. On a team, that usually means asking a teammate to review; alone, you ask yourself. *(02:03:18)*

- **Q:** Why should the code on a branch run from top to bottom before you merge it, even if the task isn't fully finished?
    - **A:** A branch should be about one feature, and it doesn't have to be complete; data cleaning, for example, never really ends. When you combine it with the team's work, others should at least be able to run your code from top to bottom. *(02:00:02)*

- **Q:** Why must the base repository on a pull request be your own or your group's?
    - **A:** If it shows someone else's username, such as the original course template, you are asking to send your changes back to that project, which is not what you want. Using **Use this template** for the group project avoids this step. *(02:02:25)*

- **Q:** Why should you review your own diff before clicking **Create** on a pull request?
    - **A:** You should review your own work before asking anyone else to. Check whether files that don't belong have crept in (delete them and add them to the ignore file). Also check whether you edited a file you shouldn't have, which you may need to discard. *(02:04:11)*

- **Q:** Why does it matter if a file you expected is missing from the pull request's diff?
    - **A:** If it doesn't show up there, it won't be in `main`, so it's as if it never happened. Possible reasons: you didn't save it, you didn't commit it, you didn't sync it, or it is ignored. *(02:06:28)*

- **Q:** If you spot a typo in a teammate's section while working on your own branch, why ask them to fix it rather than fixing it yourself?
    - **A:** Editing their part could make your work collide with theirs, which leads to conflicting changes and a whole separate interface for handling them. It also keeps your branch focused on one task rather than many things in one pull request. *(02:05:04)*

- **Q:** Why give a pull request a meaningful title and description?
    - **A:** The description documents what you did, which on a real project should be meaningful, although simple bullet points are fine in this class. The title helps people find the pull request in the list and see whose change does what. *(02:08:48)*

## 17. Reviewing, updating, and merging a pull request

*02:08:48–02:16:15*

- **Q:** When a reviewer asks for a change, why don't you need to delete the pull request and make a new one?
    - **A:** You make the change on the same branch, then add, commit and sync. As long as you don't delete the branches, they stay in sync and the pull request updates automatically. *(02:09:45)*

- **Q:** Why did the review comment collapse after the instructor pushed his fix?
    - **A:** The new commit modified the line that had been commented on, so GitHub marks the comment as outdated. It collapses it, assuming you have addressed that change. *(02:13:41)*

- **Q:** Why did the instructor put backticks around his GitHub username in the README?
    - **A:** Backticks give the username code formatting. That is a good habit for anything that should be copied and pasted exactly as written. *(02:12:11)*

- **Q:** Why did the README on `main` still show the original text after the fix had been pushed to the branch?
    - **A:** The fix existed only on the `add name` branch. It reaches `main` only after you click **Merge pull request** and confirm, which merges that branch into `main`. *(02:14:37)*

## 18. Using AI for Git tasks

*02:16:15–02:20:42*

- **Q:** Why does the instructor tell AI agents to start their commit messages with a robot or sparkle emoji?
    - **A:** It signals that he prompted the AI and the commit was mostly handled by it, for example a boring renaming task. If something goes wrong in work that mixes hand-written and AI-written code, the marker helps figure out where the problem may have come from. *(02:18:06)*

- **Q:** How can an AI help when you don't know what to write in a commit message?
    - **A:** If you can't remember what you did, or it lists twenty changes, you can ask it to condense them into a commit message and paste that in. This works much better when changes are small and branches cover small features. *(02:17:12)*

- **Q:** Why should you be careful when an AI tells you which buttons to click?
    - **A:** Sometimes the buttons it describes don't exist or aren't exactly as described. You can follow up by telling it the button doesn't exist and asking where it is. *(02:19:07)*

- **Q:** How does an AI agent in your coding environment differ from using ChatGPT or Claude in a browser?
    - **A:** The agent can run commands. Those commands see your actual code base, so it can tell you something specific about it and execute code there. In a browser, the model only sees what you paste in. *(02:20:04)*

## 19. Creating the group project repository

*02:27:38–02:48:16*

- **Q:** Why does only the group leader create the group repository?
    - **A:** The group should have one copy of the project, not four. The leader makes that copy and everyone else is added to it. Others may try the steps, but they must not submit their own copy or confuse the group about which copy is the real one. *(02:28:37)*

- **Q:** Why must the instructor and TA be added as collaborators on the group repository?
    - **A:** So they can actually see your project, especially if you make it private. *(02:29:36)*

- **Q:** Why must teammates accept the emailed invitation?
    - **A:** Until they accept it, they can't make changes to the group repository. *(02:34:06)*

- **Q:** Why does the group project use **Use this template** instead of **Fork**?
    - **A:** With a fork, pull requests can default to sending your changes back to the original course template, so you have to change the base repository each time. Creating the repository from the template avoids that step. *(02:02:25)*

- **Q:** Why does opening the group project as a codespace change who sees your commits?
    - **A:** It works like your individual assignments, but now it is a collaborative environment. When you add, commit and sync there, everyone in the group can see the same body of work. *(02:44:20)*

---

- prompt: prompt-recall-2-understand.md @ a4a33f4
- prompt-hash: 11fa82d241b9
- model: claude-opus-5-5 (requested: opus)
- backend: claude
- inputs: transcript-plaud.md
- notes-input: notes-class-main--claude-opus-5-5.md @ 565117a33945
- generated: 2026-12-02
