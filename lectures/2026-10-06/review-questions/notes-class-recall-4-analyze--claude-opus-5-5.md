# Version control with Git, branches and pull requests: review questions, tier 4 — Analyze

Date: 2026-10-06

Instructor: Daniel Chen

*Tier 4 of 5: Analyze. Take each one apart yourself before you read the answer; tiers 1 to 3 cover the facts, reasons and steps it relies on.*

## 1. Commits, staging, and why "save" is not "commit"

*00:12:36–00:17:50*

- **Q:** A student saves a homework file with Ctrl+S, then submits the repository URL, and the graders don't see the work. Trace that file from the editor to the grader's view. At which steps can it get stuck, and what does each step contribute?
    - **A:** Saving only writes the file in the Codespaces environment. It does not create a snapshot. Clicking the **+** button runs `add`, which places the file in the staging area under **Staged Changes**. Typing a message and clicking **Commit** takes whatever is staged and makes the snapshot in the running log. Grading looks at the commits on the GitHub repository from before the due date, so a file that stops at "saved" never reaches the grader. Refreshing the repository page on GitHub is the visual check that the work actually arrived. *(00:16:55)*

## 2. Push, pull, and syncing with GitHub

*00:17:50–00:23:50*

- **Q:** Break the Source Control buttons in Codespaces into the Git operations each one performs. Then point out which of these steps would become explicit if you worked on your own laptop instead.
    - **A:** The **+** button adds (stages) files. The message plus the **Commit** button makes the snapshot. The **Sync Changes** button pushes the commits up to GitHub. In Codespaces your work already lives on GitHub, so much of the push and pull happens behind the scenes. On a laptop you would need the push/pull mechanic explicitly to send your work to GitHub, and to bring a teammate's pushed code back into your own environment. *(00:22:19)*

## 3. The week 4 example file: spotting code that won't run, and defensive path-checking

*00:23:50–00:32:09*

- **Q:** The textbook code pasted into the week four example `.qmd` file would not run. Separate the cause of the failure from the visual cue that revealed it, and relate the two.
    - **A:** The cause was that the code was not inside a code chunk. It was missing the three backticks and the R engine, so Quarto treated it as plain text rather than code. The cue was that Quarto code chunks normally have a background colour, and the pasted code had none. The missing colour is a visible symptom of the missing chunk markers. The Copilot assistant, which had the file as context, identified the same cause when asked. *(00:26:09)*

- **Q:** Break down the candidate-paths code for loading the NHANES equity data into its steps, and say what each step contributes.
    - **A:** First, `c()` builds a character vector of two possible paths. One starts at the project root (`examples/...`). The other starts with `../`, which fits a document sitting inside a homework folder. Next, the code checks which of those files actually exists and uses that check to subset the vector, leaving only the first path for a file placed at the top of the project. Finally, it pulls the single remaining item out, so what is left is just the path of a file that exists. Together, these checks mean a failure reads as "this file doesn't exist" rather than an unclear error from the reading function. *(00:29:19)*

## 4. `summarize()` and the commit-small habit

*00:32:09–00:37:26*

- **Q:** Distinguish what the commit-small habit does for the person writing the code from what it does for the person reviewing it.
    - **A:** For the writer, committing after each bite-sized task forces the problem to be broken into small pieces that can be chipped away one at a time. For the reviewer, each commit's diff shows only a small set of changes. A hundred lines handed over in one go would take a long time to make sense of. The two benefits are linked: the small pieces the writer works in are what make the diffs small enough to review. The instructor noted that commits themselves are not graded, but the habit pays off in both roles. *(00:35:28)*

## 5. Reading a diff, `group_by()`, and dropping groups

*00:37:26–00:46:54*

- **Q:** After the code was replaced, the summary output went from one row to three. Break the new pipeline into its steps, and point out which step caused the extra rows.
    - **A:** `filter()` reduces the rows to those with BMI and income group not missing and age greater than 20 and less than 80. `group_by()` on income group signals that the upcoming calculations happen once per group. `summarize()` then calculates `n` and mean BMI. Because the data has three income groups, the `group_by()` step is what turned one row into three, one per group. `.groups = "drop"` then returns an ordinary data frame. *(00:41:09)*

- **Q:** The instructor warned that a `group_by()` that is never undone "bites people". Examine where in a workflow that problem starts, where it shows up, and how you can detect it before it does damage.
    - **A:** The problem starts at the `group_by()` call if it is not followed by `.groups = "drop"` or `ungroup()`. The result stays grouped. It shows up much later, perhaps fifty lines on, when a `summarize()` that was meant to give a total for the whole column silently calculates per income group instead. You can detect it when you print the data frame: a grouped data frame shows a line saying it is grouped by income group, with 3 groups. If you don't need grouping, that line should not be there. Because the code is AI-assisted rather than typed by hand, the instructor stressed that this check falls on you. *(00:43:58)*

- **Q:** In the diff view, a single edited line appears in both red and green. Break down how Git represents that edit, and relate it to how you should read the diff.
    - **A:** Git treats a changed line as a deletion of the old line plus the addition of a new one. The red line is what was taken away and the green line is what was put in its place. So a line showing up in both colours means it was changed, not that the code was duplicated. Reading red against green line by line is the review step, whether you or the AI typed the code. *(00:39:19)*

## 6. Breaking code, discarding changes, and using history

*00:46:54–00:54:05*

- **Q:** The instructor changed a `1` to a `2` in the path code and restarted R, and the dataset could no longer be found. Trace how small commits help with each stage of recovering from this.
    - **A:** First, the failure only appears after R is restarted, because the previously loaded dataset is no longer in memory. Second, since a commit was made as soon as the code worked, the diff since that commit is small and shows exactly the changed number. The cause could be an accidental keystroke or a model that assumed a different working directory. Third, right-clicking the file and choosing **Discard Changes** returns it to the last commit, which is a known working state. If the only fallback were one giant "finished my analysis" commit, you would instead have to hunt piece by piece from the beginning. *(00:48:45)*

## 7. The `.gitignore` file: not tracking generated outputs

*00:59:22–01:09:49*

- **Q:** Set a conflict in a source `.qmd` file side by side with a conflict in a rendered PDF. Where do they differ, and how does that difference lead to `.gitignore`?
    - **A:** Both arise when two people edit the same file at the same time. A conflict in an editable text file can actually be fixed by hand. A conflict in a PDF can't, so the real fix is to delete it and regenerate it from the source. Since the PDF can always be regenerated, tracking it adds risk with no benefit. Listing such outputs in `.gitignore` stops Git tracking them, so they can't conflict in the first place. *(01:00:15)*

- **Q:** A file you changed "doesn't show up" in Source Control. Break the troubleshooting down into its checks, in order, and say what each one rules out.
    - **A:** First, check whether you actually saved the file with Ctrl+S. If it wasn't saved, Git doesn't know it changed or exists. Second, if you are sure it was saved, open `.gitignore` and look for a pattern that governs that file. A loose pattern, such as one matching anything containing "pdf", can capture more than intended. In that case you tighten the pattern, force-add the file, or un-ignore it with `!`. *(01:07:56)*

## 8. Ignoring folders, relative paths, and project structure

*01:09:49–01:16:22*

- **Q:** Relate the template's `data` and `output` folders to the `.gitignore` file and to keeping figures up to date. How do the pieces fit together?
    - **A:** Code saves generated figures and datasets into a fixed output location. That lets `.gitignore` ignore the whole folder instead of listing individual files. Because those outputs are not tracked, the code remains the most important thing: running it regenerates the figure or dataset. This guards against a tracked figure going out of date after the code changes. A missing output becomes a hint to rerun code higher up. *(01:13:37)*

## 9. Working in groups: why branches

*01:16:22–01:27:38*

- **Q:** The instructor drew branches as coloured lines that seemed to split off, then said each one is "really just a straight line". Break down what changes and what stays the same when you work on a branch.
    - **A:** What stays the same is the mechanics: a branch is still a linear sequence of commits, and you still add, commit, add, commit. What changes is the name the commits are made under, such as branch one, two or three, instead of `main`, where everything lived before. The isolation is what that name buys you: your work doesn't affect a teammate's until you are ready, and coordinating happens at agreed times. *(01:24:12)*

## 10. Creating a branch, committing on it, and publishing it

*01:27:38–01:45:08*

- **Q:** In the history view, `main` and `origin/main` sat at different commits, and after a commit on `my_first_branch` a third marker moved ahead. Point out what each marker represents and what their positions tell you.
    - **A:** `main` is your local main branch, and `origin/main` is the version on GitHub. When the two are not next to each other, some of your commits haven't been pushed, so that work would be missing if you submitted now. After committing on the new branch, `main` and `origin/main` stayed where they were, while the branch moved forward to the new commit. That shows each commit carries the branch you are on, not `main`. *(01:39:11)*

- **Q:** Separate what a pushed but unmerged branch makes possible from what it protects, using the week four example as viewed on GitHub.
    - **A:** On `main`, the week four example on GitHub lacked the new code chunk. Switching the branch selector to `my_first_branch` showed it. So unfinished work is still backed up on GitHub, and a teammate can view or even run it. At the same time, `main` is protected: half-completed code stays off it, and `main` should always be in a state where the code runs. *(01:42:20)*

## 11. Asking the Copilot agent to explain your changes

*01:50:56–01:56:40*

- **Q:** When asked to summarise a change to the repo, the Copilot agent ran Git commands before it answered. Break down the sequence it followed, and relate each step to what the model can "see".
    - **A:** The model sees nothing until output is printed to the screen. So it first ran `git status`, which reproduces the Source Control panel and showed that only the README changed. It then looked at the diff of that file, which gave it the red and green changes. Only after it had seen both outputs could it report that the README was updated. The instructor warned that commands containing `restore` or `reset` may delete work, so approve those with care. *(01:51:53)*

## 12. Pull requests: merging a branch back into `main`

*01:56:40–02:08:48*

- **Q:** Break down the self-review you should do on your own pull request before clicking **Create**, and relate each check to the fix it leads to.
    - **A:** First, look for files that don't belong: delete them and make sure they are in the ignore file. Second, look for a file you edited that you shouldn't have: go back and discard those changes. Third, look for a file that should be there but isn't, because if it's missing here, it won't reach `main`. It may not have been saved, committed or synced, or it may be ignored. Finally, check that the base repository carries your own or your group's name. Otherwise you are asking to send changes to the original course template. *(02:06:28)*

## 13. Reviewing, updating, and merging a pull request

*02:08:48–02:16:15*

- **Q:** A review comment asked for the username in the README to be in code formatting. Trace how that request moved through the pull request until it was merged.
    - **A:** The comment was left on **Files changed** and also appeared in the conversation thread. On the same `add name` branch, the instructor put backticks around his username, then committed and pushed. No new branch or new pull request was needed. The pull request updated automatically: it showed two commits instead of one, the files view showed the final version, and the comment collapsed as outdated. Clicking **Merge pull request** and confirming then brought the change into `main`. *(02:12:42)*

## 14. Using AI for Git tasks

*02:16:15–02:20:42*

- **Q:** The instructor tells agents to start AI-written commit messages with a robot or sparkle emoji. Examine how that marker helps when work written by hand and work done by the LLM are mixed in one history.
    - **A:** The emoji signals that the commit was mostly handled by the AI after you prompted it and, hopefully, reviewed it. It might be a boring task such as renaming many things. When something goes wrong during review, the markers separate AI-handled commits from hand-written ones. That helps narrow down where the problem potentially came from. *(02:18:06)*

## 15. Creating the group project repository

*02:27:38–02:48:16*

- **Q:** Set the group project setup side by side with the individual homework setup. Cover the button used, who does it, and how teammates get access.
    - **A:** For homework you clicked **Fork**. For the group project only the listed group leader clicks **Use this template** on the HDSx project template, which avoids the pull request step of switching the base repository away from the course template. The leader then goes to **Settings** and **Collaborators** and adds every teammate, plus the instructor and the TA, so each repository lists five or six people. Teammates must accept the emailed invitation, or they can't make changes. Everyone then works on that one copy, opened as a codespace, where commits and syncs are visible to the whole group. *(02:36:37)*

---

- prompt: prompt-recall-4-analyze.md @ a4a33f4
- prompt-hash: 1fe17cd65a6c
- model: claude-opus-5-5 (requested: opus)
- backend: claude
- inputs: transcript-plaud.md
- notes-input: notes-class-main--claude-opus-5-5.md @ 565117a33945
- generated: 2026-12-02
