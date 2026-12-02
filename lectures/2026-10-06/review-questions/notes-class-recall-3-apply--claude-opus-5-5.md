# Git version control, branches and pull requests: review questions, tier 3 — Apply

Date: 2026-10-06

Instructor: Daniel Chen

*Tier 3 of 5: Apply. Work each situation through before you read the answer; tiers 1 (Remember) and 2 (Understand) cover the facts and reasons it relies on.*

## 1. Commits, staging, and why "save" is not "commit"

*00:12:36–00:17:50*

- **Q:** You pressed Ctrl+S on your homework `.qmd` in Codespaces and submitted your repository URL. The grader says your latest changes aren't there. What went wrong, and what do you do?
    - **A:** Saving a file does not create a commit, so the changes never became a snapshot that GitHub holds. Stage the file with the **+** button, write a commit message, click **Commit**, and then sync. Grading looks only at commits on GitHub. *(00:14:03)*

- **Q:** Put these steps in order so that a changed file ends up as a snapshot: write a message, click the **+** next to the file, click **Commit**.
    - **A:** First click **+**, which runs `add` and puts the file under **Staged Changes**. Then type the message, then click **Commit**. The commit takes whatever is in the staging area, together with the message, and makes the snapshot. *(00:15:58)*

- **Q:** You think you've committed your homework, but you want to confirm the graders will see it. How do you check?
    - **A:** Open the repository on the GitHub website and refresh the page. Your latest work should appear there. If it doesn't, the graders won't see it. *(00:16:55)*

- **Q:** You commit and push a fix to your homework a few hours after the due date. Which version of your work gets graded?
    - **A:** The version from your commits before the due date. Graders go back through the commit history to the version before the deadline, so the late fix isn't part of what they grade. *(00:16:55)*

## 2. Push, pull, and syncing with GitHub

*00:17:50–00:23:50*

- **Q:** You've just committed your work in Codespaces. Which button gets that commit up to GitHub, and what is it doing?
    - **A:** Click **Sync Changes**. It does the push for you, sending your commits up to GitHub. In theory it pulls and pushes at the same time, but when you work alone it is really only pushing. *(00:22:19)*

- **Q:** For another course, you keep a Git repository on your own laptop instead of in Codespaces. You make commits. Why don't they appear on GitHub, and what do you need to do?
    - **A:** On a laptop, committing only makes the snapshot locally. You need the push/pull step to send it to GitHub, using the push button in your Git interface. In Codespaces this feels automatic only because your work already lives on GitHub. *(00:18:59)*

- **Q:** You keep a repository on your laptop that syncs to GitHub. You're tempted to make a quick edit directly on the GitHub website. What problem does this create?
    - **A:** You then have to pull that edit back into your laptop copy, and the two copies can get out of sync. The advice was to avoid editing on the site directly in that setup. *(00:19:57)*

- **Q:** A teammate has pushed code you need for your part of the group project. What do you have to do before you can use it in your own coding environment?
    - **A:** Pull their changes from GitHub into your environment. When one person sends code up to the shared project, the others must sync to get it. This manual push/pull syncing is how collaboration works. *(00:22:53)*

## 3. The week 4 example file: spotting code that won't run, and defensive path-checking

*00:23:50–00:32:09*

- **Q:** You paste R code from the textbook or an AI into a `.qmd` file, and it won't run. What is likely missing, and how could you have spotted it by eye?
    - **A:** The code isn't inside a code chunk: it needs the three backticks and the `r` engine around it. The visual cue is that in a Quarto document, code chunks have a background colour. Pasted code with no coloured background is a sign something is wrong. *(00:26:55)*

- **Q:** You can't see why your pasted code won't run. What can you do instead of guessing?
    - **A:** Ask the AI assistant why it isn't working. Copilot has the context of the open file, and in the demo it correctly found that the code wasn't in a code chunk. *(00:26:09)*

- **Q:** Code builds a character vector of two candidate paths to the NHANES equity data. One starts with `examples/...` and the other with `../`. Your `.qmd` sits at the top of the project. Which path should succeed, and when would the `../` one be right?
    - **A:** The `examples/...` path succeeds, because paths are read from where the document is, and that is the project root. `..` means one folder up, which from the root would leave the project entirely. The `../` path is the right one when the document is inside one of the homework assignment folders. *(00:28:22)*

- **Q:** AI-generated code checks which candidate file exists before reading it, and stops with a message if none does. You'd rather delete those checks to keep things short. What do you lose?
    - **A:** You lose a clear diagnosis. A failing check says exactly that the file doesn't exist. A bare error from the reading function could mean the wrong file type, a missing file, or bad parameters. Checks like this make it faster to find where and why code fails, for you and for the LLM. *(00:30:17)*

## 4. `summarise()` and the commit-small habit

*00:32:09–00:37:26*

- **Q:** You pipe the NHANES equity data into `summarise()` to calculate the number of rows and the number of missing values in two columns. There is no `group_by()`. What shape of output do you expect?
    - **A:** A data frame with one row of summary statistics. Each summary statistic takes many values and returns one number, and `summarise()` collects them into a data frame. *(00:37:26)*

- **Q:** You've just got a small piece of your analysis working, such as one summary table. What should you do before moving on, and why?
    - **A:** Stage and commit it with a meaningful message straight away. Committing after each bite-sized task makes you work in small pieces. It also means each diff is small enough to review. *(00:34:33)*

- **Q:** A teammate asks you to review their analysis, and it arrives as one change of about a hundred lines. What would have made it easier to review?
    - **A:** Smaller commits, each one a small finished piece. Work is much easier to review in small pieces. A hundred lines delivered in one go takes a long time to understand, for yourself and for others. *(00:36:27)*

## 5. Reading a diff, `group_by()`, and dropping groups

*00:37:26–00:46:54*

- **Q:** You add `group_by()` on income group before `summarise()` in the NHANES equity code. Income group has three levels. How does the output change?
    - **A:** It goes from one row of summary statistics to three rows, one per income group. The same kinds of calculations are made separately for each group. *(00:38:24)*

- **Q:** You open the diff after editing one line of code. You see the old line in red and the new line in green. Did you delete something by mistake?
    - **A:** No. Git shows a changed line as a deleted line (red) and an added line (green). Green is what you added and red is what was taken away, so one edited line appears as both. *(00:39:19)*

- **Q:** You're reading a pipeline: `filter()` (BMI not missing, income group not missing, age greater than 20 and less than 80), then `group_by()` income group, then `summarise()` with `n` and mean BMI. In what order do you read it, and what does each step do to the data?
    - **A:** `filter()` cuts the rows down to those meeting all the conditions. `group_by()` signals that the coming calculations will happen once per income group. `summarise()` then gives the count and mean BMI for each group. *(00:40:12)*

- **Q:** You print your data frame and see a line saying it is grouped by income group, with 3 groups. You don't need grouping any more. What do you do, and why bother?
    - **A:** Remove the grouping with `.groups = "drop"` inside `summarise()` or by piping into `ungroup()`. If you don't need grouping, you shouldn't see that groups line. You might forget it's there and later run grouped calculations you didn't want. *(00:43:58)*

- **Q:** AI-written code has a `group_by()` and never drops the groups. Fifty lines later, a `summarise()` is meant to give one overall count. What happens?
    - **A:** It silently gives a count per income group instead of one total. Whenever you see `group_by()` in code you didn't type yourself, check that `.groups = "drop"` or `ungroup()` follows it. It's on you to make that check. *(00:42:06)*

## 6. Breaking code, discarding changes, and using history

*00:46:54–00:54:05*

- **Q:** In the path-selection code you change a `1` to a `2`, then restart R. What happens when you run the document?
    - **A:** It stops, saying it can't find the dataset. After a restart nothing from the earlier session is left, so the code can't load the data and the rest of your code won't work either. *(00:46:54)*

- **Q:** Your code worked at your last commit, and now it doesn't. You don't know whether you, an accidental keystroke, or the AI changed something. Where do you look first?
    - **A:** Look at the diff since the last commit. It shows exactly what changed. The cause might be a stray keystroke, or a model that assumed a different working directory. The smaller your commits, the smaller the diff you have to search. *(00:47:52)*

- **Q:** You can't work out why a file broke, and you just want it back the way it was when it worked. What do you do, and what will you get?
    - **A:** Right-click the file in the Source Control changes list and choose **Discard Changes**. The file goes back to its state at your last commit. That is why it pays to commit as soon as code works. *(00:48:45)*

- **Q:** You deleted a code chunk weeks ago and now want to see how you wrote it. How do you get it back?
    - **A:** Click an earlier commit in the history, such as one from week 3, to see the files as they were at that point. Because every commit stores a snapshot, you can go back in time and copy out the deleted code. *(00:51:14)*

- **Q:** You did your entire analysis and committed it once as "finished my analysis". Now something is broken. Why is this hard to debug?
    - **A:** The only earlier state to compare against is the very start. You would have to go through the analysis piece by piece to find the problem. With a sequence of small commits, you can look at what each diff touched and step back one commit at a time to pinpoint the change. *(00:53:06)*

## 7. The `.gitignore` file: not tracking generated outputs

*00:59:22–01:09:49*

- **Q:** Your group is editing a report and keeps committing the rendered PDF and HTML. Two people re-render at the same time. Why is this a problem, and what's the alternative?
    - **A:** You get a conflict in the PDF. Unlike a conflict in a text file, you can't really fix that by hand: you'd delete the PDF and re-render it anyway. Since outputs can always be regenerated from the `.qmd`, leave them out of version control. *(01:00:15)*

- **Q:** In Source Control, your `.qmd` shows an **M** next to it, and a freshly rendered PDF also appears in the list. What does each mean?
    - **A:** **M** means modified: Git was already tracking the `.qmd`, and you've changed it. The new PDF is an untracked file: Git has noticed it but has never tracked it. *(01:03:07)*

- **Q:** You keep having to remember not to stage `file1.pdf`, `file2.pdf` and `file3.pdf` whenever you click stage-all. What do you add to `.gitignore`, and what happens when you save it?
    - **A:** Add the pattern `file*.pdf`, where `*` matches any characters. Once you save `.gitignore`, those PDFs disappear from the changes list. Then you can safely stage everything and commit the ignore rule with a descriptive message. *(01:06:00)*

- **Q:** `file*.pdf` is in `.gitignore`, but you want Git to track `file1.pdf` specifically. What do you write?
    - **A:** Add `!file1.pdf`. The `!` ("bang") un-ignores that one file despite the broader rule. Force-adding the file is another way to track it. *(01:08:53)*

- **Q:** You've clearly edited a file, but it doesn't show up in Source Control. In what order do you check?
    - **A:** First check whether you actually saved it, because Git can't see unsaved changes. If you're sure it's saved, open `.gitignore` and look for a pattern that matches the file. *(01:07:56)*

- **Q:** Your `.gitignore` has a loose pattern that matches any file with "pdf" in its name. A report file you need is now missing from your changes. What's going on, and how do you fix it?
    - **A:** The pattern is capturing too much, so it ignores files you want tracked. Tighten (modify) the pattern so the files you need get through, or un-ignore the specific file with `!`. *(01:07:56)*

## 8. Ignoring folders, relative paths, and project structure

*01:09:49–01:16:22*

- **Q:** `.gitignore` sits at the top of your project, and you want to ignore a folder that is nested inside other folders. How must you write the pattern?
    - **A:** Write it as a relative path from where `.gitignore` sits, which is the project root. This is the same relative-path idea as reading a dataset. To match a folder in any subfolder, use `**`, which is why the template ignores the `.quarto` folder twice. *(01:11:45)*

- **Q:** Your code saves cleaned datasets and figures into many different files. How can you structure the project so you don't have to ignore each one?
    - **A:** Save all generated files into a dedicated output folder, for example under `data`, and ignore that whole folder. Everything your code generates is then ignored automatically. You can rerun the code to regenerate any of it. *(01:13:37)*

- **Q:** You click stage-all and see several files you don't recognise. What should you do with them?
    - **A:** Treat them as candidates for `.gitignore`. Unrecognised files, and anything your code generates, such as figures or derived datasets, don't need tracking. Tracking them risks them going out of date relative to the code. *(01:12:39)*

- **Q:** A figure your document reads is missing from your project folder. What does that tell you, and what do you do?
    - **A:** It's a hint that the figure was deleted or out of date, so rerun the code higher up that generates it. The code is the most important thing, and running it should regenerate the up-to-date output. *(01:14:32)*

- **Q:** An instructor in another course gives you a 1 GB video, and you'd like it inside your course repository folder. What do you do?
    - **A:** Ignore it in `.gitignore` so it isn't pushed, because it's too big for GitHub. Store it somewhere else, such as Dropbox. *(01:15:30)*

## 9. Working in groups: why branches

*01:16:22–01:27:38*

- **Q:** You're responsible for figures in your group project, but the data hasn't been loaded and cleaned yet. What has to happen first?
    - **A:** The person responsible for loading and cleaning the data has to get it into a usable state. Everyone needs that common starting point, and figures or summary statistics can't be made from unprocessed data. *(01:18:18)*

- **Q:** You'll be trying out many `group_by()` and `mutate()` versions for the EDA, while a teammate writes plotting code. How do you work without your half-finished changes affecting theirs?
    - **A:** Work on your own branch, a parallel line of commits. You can commit and push freely, and your changes don't affect your teammate's work until you're ready. You coordinate and combine the work at agreed times. *(01:20:15)*

- **Q:** You're stuck combining your code with a teammate's and want help from an LLM. How do you phrase the problem?
    - **A:** Describe it using Git's vocabulary, for example: "My teammate is working on branch X and I'm on branch Y; how do we combine our code?" Knowing the terms is what lets you tell the model what you're doing so it can help. *(01:26:39)*

## 10. Creating a branch in Codespaces

*01:27:38–01:31:05*

- **Q:** In the history view, `main` and `origin/main` point to different commits. If you submitted your repository right now, what would be missing?
    - **A:** Some of your work. `origin/main` is the version on GitHub, so commits on `main` that haven't been pushed aren't there yet. Sync before submitting. *(01:28:32)*

- **Q:** You want to start a branch in Codespaces. Which steps do you follow?
    - **A:** Click the branch name (`main`) in the bottom bar, choose **Create new branch**, and type a name such as `my_first_branch`. The branch is created exactly where you are. *(01:29:31)*

- **Q:** You've just created a new branch from `main` and now make a commit. Which branch moves forward?
    - **A:** The new branch. You carry the branch you're on with you, so each new commit moves it along while `main` stays where it was. *(01:30:31)*

## 11. Committing on a branch and publishing it

*01:36:25–01:45:08*

- **Q:** You commit on a new branch and click **Publish Branch**. It asks where to publish. Which option do you choose?
    - **A:** Choose **origin**, the copy with your username (or later, your group's name). Don't pick the teaching team's copy: you most likely can't change it, so the push won't be allowed. *(01:39:42)*

- **Q:** You published your branch, but when you open the file on GitHub your change isn't there. What do you check?
    - **A:** Which branch GitHub is showing. On `main` the change won't appear. Switch the branch selector to your branch and the file shows your new code. *(01:40:39)*

- **Q:** A teammate wants to see how you did something on your unfinished branch. What can they do?
    - **A:** Tell them the branch and the file. They can view it on GitHub, or even open it and run your code, without it touching `main` or their own work. *(01:41:32)*

- **Q:** You have half-finished code. Should it go on `main` or on a branch?
    - **A:** On a branch. `main` should always be in a state where the code runs. Unfinished features live on branches so they don't break everyone else's work. *(01:42:20)*

- **Q:** You want useful diffs of your group's report history. Which kinds of file should you write it in?
    - **A:** Plain text files, such as `.qmd`. Word files only sometimes give diffs, because they are special zip files underneath. PDFs basically don't give meaningful diffs. *(01:44:12)*

## 12. In-class exercise: a branch for your README

*01:45:08–01:50:56*

- **Q:** Put in order the steps for adding your name and GitHub username to `README` on a branch.
    - **A:** Create a new branch, check it shows as your current branch, and edit the line at the top of `README`. Then stage and commit on that branch, and push (publish) the branch to GitHub. *(01:46:03)*

- **Q:** You're on `my_first_branch` and you're about to start a new task branch. Where should you be first?
    - **A:** On `main`. Switch back to `main` before creating the new branch, so the new task starts from the main line and not from another unfinished branch. *(01:49:12)*

- **Q:** You switch from `my_first_branch` back to `main` with the editor open on the week 4 example file. What happens to the file?
    - **A:** It changes to the `main` version, so the code chunks you committed only on `my_first_branch` disappear. Switch back and they reappear. *(01:49:12)*

## 13. Asking the Copilot agent to explain your changes

*01:50:56–01:56:40*

- **Q:** You ask the Copilot agent to summarise your changes, and it asks permission to run `git status`. Why does it need to run that?
    - **A:** The model can't see your screen; it only sees output printed to the terminal. `git status` gives it the same information as the Source Control panel, such as that `README` changed. It then looks at the diff to see what changed in the file. *(01:51:53)*

- **Q:** An AI agent asks permission to run a Git command containing `restore` or `reset`. What do you do?
    - **A:** Stop and be careful before approving. Those two words mark commands that may delete your work. *(01:51:53)*

- **Q:** The agent has written code for you, and you're about to commit. How can you use the AI to check your understanding?
    - **A:** In a separate turn or a new conversation, ask "what just happened?" so it summarises the changes. Compare its summary with your own sense of what changed. If the two match, that's a check on your work. *(01:53:49)*

- **Q:** You ask the agent to summarise one giant change spanning ten files, and it returns a wall of text. What's the risk for a real report, and what prevents it?
    - **A:** It's easy to skim and ignore a wall of AI text and miss things that matter. That's fine for a toy project, but not for a real analysis someone relies on. Small commits and branches give short summaries you can actually read. *(01:54:48)*

## 14. Pull requests: merging a branch back into `main`

*01:56:40–02:08:48*

- **Q:** You published your branch, but the green **Compare & pull request** button has disappeared. How do you start a pull request?
    - **A:** Click **Branches**, find your branch, click the three dots and choose **New pull request**. It opens the same page as the green button. *(02:01:52)*

- **Q:** On the pull request page, the base repository shows the original course template under the teaching team's username. What do you do?
    - **A:** Change the base to the repository with your own name (or your group's). Otherwise you're asking to send your changes to the course's original project. Using **Use this template** for the group project avoids this step. *(02:02:25)*

- **Q:** Before clicking **Create** on your pull request, you scroll through the diff. What are you looking for?
    - **A:** Files that don't belong (delete them and add them to `.gitignore`), files you shouldn't have edited (discard those changes), and anything that doesn't make sense. Review your own work before asking anyone else to. *(02:04:11)*

- **Q:** A new file you created doesn't appear in your pull request's diff. What could explain this?
    - **A:** You may not have saved it, it may not be committed, the commit may not be synced to GitHub, or `.gitignore` may be ignoring it. If it isn't in the PR, it won't reach `main`, so go back and fix it. *(02:06:28)*

- **Q:** While cleaning data on your branch, you notice a typo in a teammate's prose section. What do you do?
    - **A:** Tell the teammate and ask them to fix it in their part of the work, instead of editing it in your pull request. Your edits could collide with theirs and create conflicts. Keep each branch focused on one task. *(02:05:04)*

- **Q:** Your data-cleaning branch isn't fully finished. Is it ready to merge into `main`?
    - **A:** It can be, as long as the code runs from top to bottom. It doesn't have to be completely done, since data cleaning never really ends. But the code on the branch must run before it's combined with the team's work. *(02:00:02)*

- **Q:** You're about to click **Create Pull Request**. What do you put in the title and description?
    - **A:** A meaningful title and a description of what changed. Something simple such as "cleaning my dataset" or a few bullet points is fine in this class. The title also helps everyone find whose change is which in the **Pull requests** tab. *(02:08:17)*

## 15. Reviewing, updating, and merging a pull request

*02:08:48–02:16:15*

- **Q:** A reviewer asks you to fix a typo in your open pull request. What do you do?
    - **A:** Make the fix on the same branch, then add, commit and sync. The pull request updates automatically. Don't delete it, and don't create a new branch or a new pull request. *(02:09:45)*

- **Q:** You're reviewing a teammate's pull request and want to comment on one specific line. Where do you do it?
    - **A:** Go to **Files changed** and hover over the line to leave a comment or start a review. The comment also shows up in the main conversation thread. *(02:10:44)*

- **Q:** You're writing a GitHub username in `README` that people may need to copy exactly. How should you format it?
    - **A:** Put backticks around it so it shows as code. That's a good habit for anything that should be copy-pasted exactly as written. *(02:12:11)*

- **Q:** You push a fix that addresses a review comment. What do you expect to see on the pull request?
    - **A:** The commit count goes up (for example from one to two). The comment on the changed line is marked outdated and may collapse, and **Files changed** shows the final version. *(02:12:42)*

- **Q:** Your pull request is approved. What are the final steps, and how do you confirm they worked?
    - **A:** Click **Merge pull request**, then confirm the merge. Deleting the branch on GitHub is optional, and it can be left in this class. Go to the repository on `main` and check the change is there. *(02:15:34)*

## 16. Using AI for Git tasks

*02:16:15–02:20:42*

- **Q:** Your changes cover twenty small edits, and you can't think how to sum them up in a commit message. What can you do?
    - **A:** Ask the AI agent to help write a commit message that condenses the changes, then paste it in. This works best when the changes are small. *(02:17:12)*

- **Q:** You mix hand-written commits with ones the AI mostly handled, and later something breaks. How could you have made it easier to trace where the problem came from?
    - **A:** Tell the agent to start AI-written commit messages with a robot or sparkle emoji. That marks which commits were mostly handled by the AI, so you can see where a problem may have come from. *(02:18:06)*

- **Q:** Copilot tells you to click a button in VS Code that doesn't exist. What do you do?
    - **A:** Follow up and tell it the button doesn't exist, and ask where it actually is. AI assistants sometimes describe buttons that aren't there, or aren't quite as described. *(02:19:07)*

## 17. Creating the group project repository

*02:27:38–02:48:16*

- **Q:** You're your group's listed leader, setting up the project from the HDSx project template. Which button do you click, and which one do you avoid?
    - **A:** Click **Use this template** to create a new repository under your GitHub username. Don't click **Fork**, which is what you used for individual homework and is the wrong button here. *(02:35:44)*

- **Q:** Everyone in your group sitting together starts creating their own copy from the template. What should happen instead?
    - **A:** Only the group leader makes the copy, and everyone else works on that one copy. Others must not submit their own copy as the group's, or confuse the group about which copy is real. *(02:36:37)*

- **Q:** Your group makes its project repository private. Who must you add, and where?
    - **A:** Go to **Settings**, then **Collaborators**, then **Add people**. Add all teammates plus the instructor and the TA, so the teaching team can see a private project. Each repository should list five or six people. *(02:36:37)*

- **Q:** Your teammate was added as a collaborator but can't make changes to the group repository. What's the likely fix?
    - **A:** They haven't accepted the email invitation. They need to open the email and accept it, because they can't make changes until they do. *(02:34:06)*

- **Q:** How does each group member confirm the setup is complete?
    - **A:** Click **Code** on the group repository and open it as a new codespace. Adding, committing and syncing there is now visible to the whole group. *(02:44:20)*

---

- prompt: prompt-recall-3-apply.md @ a4a33f4
- prompt-hash: c587751add14
- model: claude-opus-5-5 (requested: opus)
- backend: claude
- inputs: transcript-plaud.md
- notes-input: notes-class-main--claude-opus-5-5.md @ 565117a33945
- generated: 2026-12-02
