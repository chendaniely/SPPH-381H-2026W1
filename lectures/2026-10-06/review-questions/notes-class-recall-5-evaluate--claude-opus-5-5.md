# Version control with Git, branches and pull requests: review questions, tier 5 — Evaluate

Date: 2026-10-06

Instructor: Daniel Chen

*Tier 5 of 5: Evaluate. Decide and justify your verdict before you read the answer; the criteria are the ones given in class.*

## 4. Commits, staging, and why "save" is not "commit"

*00:12:36–00:17:50*

- **Q:** A student edits their homework `.qmd` in Codespaces, presses Ctrl+S, and submits the repository URL without staging or committing. Judge whether their latest work will be graded.
    - **A:** No. Saving a file does not create a commit, and grading looks at the commits on GitHub from before the due date. Work that is saved but not committed and synced may not appear at the URL at all. Check by refreshing the repository page on GitHub. *(00:16:55)*

## 5. Push, pull, and syncing with GitHub

*00:17:50–00:23:50*

- **Q:** For a course outside this class, you plan to keep your work on your laptop, sync it to a GitHub repository, and sometimes make quick edits directly on the GitHub website. Assess this plan.
    - **A:** It is not recommended. The instructor highly recommended not editing on the GitHub site in this setup, because you then have to pull those edits back down, and your copies can get out of sync. *(00:19:57)*

## 6. The week 4 example file: spotting code that won't run, and defensive path-checking

*00:23:50–00:32:09*

- **Q:** You paste code from the textbook into your week 4 `.qmd`. It has no background colour like the other code chunks, but the text looks like correct R. Decide whether it is ready to run.
    - **A:** No. The code is not inside a code chunk: it is missing the three backticks and the `r` engine, so it will not run as code. The missing background colour is the visual cue the instructor said to watch for when pasting code, including code from an AI. *(00:26:55)*

- **Q:** An LLM's code for loading the NHANES equity data first builds a vector of candidate paths with `c()`, then keeps only the path where the file actually exists, and stops with a "file doesn't exist" message otherwise. A teammate wants to delete these checks as clutter. Argue whether to keep them.
    - **A:** Keep them. A failed check that says exactly which file could not be found is much easier to debug than a vague error from the reading function. That vague error could come from the wrong file type, the wrong parameters, or a missing file. The instructor said he now prompts for checks like these more often for this reason. *(00:31:12)*

## 7. `summarise()` and the commit-small habit

*00:32:09–00:37:26*

- **Q:** A teammate finishes a whole 100-line analysis and then sends it to you in one go, asking you to review it. Critique this way of working.
    - **A:** It makes review hard. Faced with a hundred lines at once, a reviewer will take a long time to work out what is happening. Committing after each small, bite-sized task makes the work much easier to review, for yourself and for others. The habit also pushes you to break the problem into smaller pieces. *(00:36:27)*

## 8. Reading a diff, `group_by()`, and dropping groups

*00:37:26–00:46:54*

- **Q:** An AI assistant pastes a new `filter()` / `group_by()` / `summarise()` pipeline into your file. It runs, so you plan to commit it without opening the diff. Is that acceptable?
    - **A:** No. The diff is the review step: green shows what was added and red shows what was removed. The instructor said this is where you check what actually happened, whether you typed the code or the AI did. *(00:39:19)*

- **Q:** AI-written code uses `group_by(income group)` and `summarise()`, but has no `.groups = "drop"` and no `ungroup()`. When printed, the result shows a "groups" line. A teammate says recent versions of `summarise()` drop groups anyway, so no check is needed. Judge this argument.
    - **A:** Reject it. Whenever you see `group_by()`, you should expect an ungrouping step. If the grouping stays, a later `summarise()` can silently calculate per group when you wanted the whole column. The rule of thumb is that you should not see the "groups" line unless you need grouping. Because the code in this class is AI-assisted rather than written by hand, it is up to you to make this check. *(00:44:54)*

## 9. Breaking code, discarding changes, and using history

*00:46:54–00:54:05*

- **Q:** A student plans to do the entire data cleaning and analysis, then make one commit at the end called "finished my analysis". Assess this plan.
    - **A:** It is a poor plan. If something breaks, the only earlier state to compare against is the whole analysis, so you would have to hunt for the bug piece by piece from the very beginning. Many small commits made whenever the code works give small diffs that pinpoint what changed. They also let you use **Discard Changes** to return to a working state. "There's almost nothing wrong" with writing more commits than you think you need. *(00:52:10)*

- **Q:** Your code worked an hour ago, but now the dataset can't be found, and you can't see why. Since your last commit you have made one small change. Is right-clicking the file and choosing **Discard Changes** a reasonable move?
    - **A:** Yes, provided you committed as soon as the code worked. **Discard Changes** returns the file to the last commit, so a recent commit means you lose little and get back to working code. The instructor called this the easiest way to deal with a break you can't explain. *(00:48:45)*

## 11. The `.gitignore` file: not tracking generated outputs

*00:59:22–01:09:49*

- **Q:** Your group plans to commit the rendered HTML and PDF of your report every time anyone renders it. Assess this plan.
    - **A:** It is a bad idea while you are working on the report. Those files can always be regenerated from the source document. When two people change them at the same time, the conflict in a PDF can't really be fixed: you end up deleting it and re-rendering anyway. A conflict in an editable text file, by contrast, can be fixed. *(01:00:15)*

- **Q:** Instead of writing a `.gitignore`, a student plans to remember every time which generated files to leave unstaged, and never to use the stage-all button. Defend or critique this approach.
    - **A:** Critique it. It means a lot of extra things to remember, and the convenient stage-all button makes it easy to commit files you don't care about. The instructor's advice was to structure the project so you can stage everything, and to use a `.gitignore` to keep unwanted files out. *(01:04:31)*

- **Q:** To stop PDFs being tracked, a teammate writes a loose `.gitignore` pattern that matches any file with "pdf" anywhere in its name. Later, a report file you changed doesn't appear in the changes list. Judge whether the pattern is a likely culprit.
    - **A:** It is very likely the cause. After checking that you actually saved the file, `.gitignore` is the next place to look. A loose pattern can capture too much and ignore any file with "pdf" in its name. Tighten the pattern, or use `!` to un-ignore the specific file. *(01:07:56)*

## 12. Ignoring folders, relative paths, and project structure

*01:09:49–01:16:22*

- **Q:** A student wants to commit every figure PNG and cleaned dataset their code produces, "so nothing gets lost". Assess this.
    - **A:** It is not advisable. Generated outputs risk going out of date with the code: you change the code but forget to update the figure. The code is the most important thing, and running it should regenerate any output you need. Save outputs into a dedicated output folder and ignore the whole folder, rather than tracking or ignoring individual files. *(01:13:37)*

## 13. Working in groups: why branches

*01:16:22–01:27:38*

- **Q:** A group of four plans to skip branches and have everyone commit straight to `main` while one person does EDA, another makes figures and another writes the prose. Judge this plan.
    - **A:** It is a poor plan. Everyone would have to keep coordinating their code with each other's. Branches let each person commit and push freely in a "parallel universe", without their changes affecting teammates until they are ready. The group can then synchronise at agreed times. The instructor said that without this, five people working on one thing quickly becomes "a train wreck". *(01:20:15)*

## 14. Creating a branch in Codespaces

*01:27:38–01:31:05*

- **Q:** In the Codespaces history view, `main` and `origin/main` sit on different commits, and the status bar shows commits waiting to be pushed. Is it safe to submit your homework URL now?
    - **A:** No. `origin/main` is the version on GitHub. When it is not on the same commit as your `main`, some of your work is not on GitHub, and it would be missing from what gets graded. Sync first. *(01:28:32)*

## 15. Committing on a branch and publishing it

*01:36:25–01:45:08*

- **Q:** When publishing a new branch, a student picks the remote that has the teaching team's name on it instead of the one with their own username. Assess this choice.
    - **A:** It is wrong. Choose `origin`, the copy with your own username (or your group's name). You most likely don't have access to change the teaching team's copy, so it won't let you push there. *(01:39:42)*

- **Q:** A teammate wants to merge their half-finished cleaning code into `main` so that everyone "has the latest". Argue for or against.
    - **A:** Argue against. `main` should always be in a state where the code just works, and unfinished features belong on their own branch. The branch is still backed up on GitHub, and teammates can look at it or run it there without it breaking `main`. *(01:42:20)*

- **Q:** A group plans to write its report as a PDF, edited and passed around through Git, and review each other's changes by looking at diffs. Judge whether Git will serve them well.
    - **A:** Poorly. Diffs work best on plain text files. PDFs usually fail because there is no meaningful diff of a change inside a page. This is why people who use Git a lot migrate toward plain text formats, such as a Quarto `.qmd` source. *(01:44:12)*

## 16. In-class exercise: a branch for your README

*01:45:08–01:50:56*

- **Q:** You are assigned the figures for the group project and plan to start editing on whatever branch you happen to be on, then create a branch later "if needed". Assess this.
    - **A:** Create the branch first, starting from `main`. When you are assigned a track of work, a branch keeps your unfinished code from being sent to the rest of the team, where it could break their work. *(01:50:06)*

## 17. Asking the Copilot agent to explain your changes

*01:50:56–01:56:40*

- **Q:** While summarising your repository, the Copilot agent asks permission to run a Git command containing `reset`. You usually approve everything it asks. Decide whether to approve this one without thinking.
    - **A:** Don't approve it automatically. The instructor flagged `restore` and `reset` as the two words to be wary of, because those commands may delete your work. Commands like `git status` and `git diff`, which only show what changed, are a different matter. *(01:51:53)*

- **Q:** For a report on a real health dataset, the agent returns a long wall of text summarising ten changes across ten files. You skim it and accept it, as you might in a toy project. Is that acceptable?
    - **A:** No. Skimming is fine for projects you are only trying things out on. For a real analysis and report, you need to understand everything that is happening. Check the agent's summary against your own understanding: the two should agree. Smaller commits make such summaries much easier to absorb. *(01:55:42)*

## 18. Pull requests: merging a branch back into `main`

*01:56:40–02:08:48*

- **Q:** On the pull request page, the base repository shows a username that is neither yours nor a teammate's. A student clicks **Create pull request** anyway. Judge this.
    - **A:** It is a mistake. The base must be the version with your own name, or your group's. Otherwise you are asking to send your changes back to the original course template project. Change the base before creating the pull request. *(02:02:25)*

- **Q:** While working on the data cleaning branch, you notice a typo in a teammate's prose section and fix it in the same pull request. Defend or critique this.
    - **A:** Critique it. It is much easier to tell the teammate responsible and have them fix it in their own part of the work. Editing their section risks colliding with their changes and causing conflicts. Keep each branch focused on one task. *(02:05:04)*

- **Q:** A teammate opens a pull request for their data cleaning branch. The cleaning isn't complete, and the code errors halfway through. Judge whether it is ready to merge.
    - **A:** It is not ready. The cleaning doesn't have to be fully finished, since data cleaning never really ends. But before the branch is combined with the team's work, the code should at least run from top to bottom. The pull request is the final point where a human reviews the work. *(02:00:02)*

## 19. Reviewing, updating, and merging a pull request

*02:08:48–02:16:15*

- **Q:** A reviewer asks for a small fix on your open pull request. You plan to delete the branch and start a brand-new pull request with the fix. Assess this plan.
    - **A:** It is unnecessary. Make the change on the same branch, then add, commit and sync, and the pull request updates automatically. Comments on lines you changed collapse as outdated. You only create the pull request once, as long as you don't delete the branches. *(02:13:41)*

## 20. Using AI for Git tasks

*02:16:15–02:20:42*

- **Q:** A teammate thinks starting AI-written commit messages with a robot or sparkle emoji is pointless decoration. Defend the practice.
    - **A:** It is useful. The emoji signals that a commit was mostly handled by the AI after you prompted it. If something goes wrong while you are reviewing work that mixes hand-written and AI-written code, the mark helps you figure out where the problem may have come from. *(02:18:06)*

## 22. Creating the group project repository

*02:27:38–02:48:16*

- **Q:** A group leader creates the group project by clicking **Fork** on the HDSx project template, just as they did for individual homework. Judge this.
    - **A:** It is the wrong button. For the group project, click **Use this template**, not **Fork**. Fork is for individual homework, and forking leaves pull requests pointing back at the course's template instead of your own repository. *(02:36:37)*

- **Q:** A group makes its project repository private and adds all four teammates, but not the instructor or the TA. Is the setup complete?
    - **A:** No. With a private repository, the instructor and TA must be added as collaborators, or they cannot see your work. Each repository should list five or six people. *(02:32:29)*

- **Q:** A teammate has been added as a collaborator but hasn't accepted the email invitation yet. They say they will just start working in a codespace. Assess this.
    - **A:** It won't work. Accepting the invitation is really important, because you can't make changes to the group repository until you do. *(02:34:06)*

---

- prompt: prompt-recall-5-evaluate.md @ a4a33f4
- prompt-hash: 2db01fac3469
- model: claude-opus-5-5 (requested: opus)
- backend: claude
- inputs: transcript-plaud.md
- notes-input: notes-class-main--claude-opus-5-5.md @ 565117a33945
- generated: 2026-12-02
