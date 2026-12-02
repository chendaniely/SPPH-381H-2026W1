# Course website: design

This repository becomes a Quarto website on GitHub Pages: a landing page for the course,
and every lecture's notes in a sidebar, with search. Settled with Daniel on 2026-12-02.

## Intent

Daniel: "converting this current repo into a quarto website with the lecture notes so they
can be viewed and looked at when rendered. also quarto has a search feature." The home
page links "the main course textbook, repo, and project template information so it serves
as an unofficial canvas landing page for the course. everything else is in the textbook i
just need a decent index page (which will be the same as the readme) and have students
navigate the rest of the notes on the site." It also "will round out the topics i covered
in the last class on leveraging quarto and github as tools you can build on to do cool
things in the future."

## Decided by Daniel

| Question | Answer |
|---|---|
| What each lecture shows (2026-12-02) | Notes from all three models, with the Opus notes as the lecture's main page; under it, the qwen models' notes, Plaud's notes, the readings (`materials.md`), and review questions once they exist. Transcripts stay in the repository, linked from each lecture but not rendered, so search finds notes rather than raw transcript lines. Not chosen: Opus notes only; everything, transcripts included. |
| Look (2026-12-02) | "let's also use the ubc quarto brand i made": [UBC-MDS/ubc-quarto-brand](https://github.com/UBC-MDS/ubc-quarto-brand), format `ubc-html`. |
| Approval and build (2026-12-02) | "review the plan with fable, make any necessary changes on your own and then just build it": the plan is reviewed on Fable, Claude applies the changes it calls for and builds the site, including the landing page text, switching on Pages and the deploy, without a further check-in. |

## What Quarto does by default (checked 2026-12-02, Quarto 1.11.6)

A scratch copy of this repository rendered with only `project: type: website` and an
automatic sidebar:

- every Markdown file became a page, 67 in all: notes, Plaud's notes, readings, the 11
  transcripts, the one-line `plaud.md` link files, `materials-next-class.md` and the two
  prompt files;
- `README.md` was skipped, and with no `index` page the home page redirected to
  `README-prompt.html`;
- search indexed every page (335 entries), transcripts included;
- the automatic sidebar listed all 67 pages ungrouped by date, labelled by each page's
  first heading ("Summary", "Plaud", "Transcript Plaud"), and browser tabs showed file
  names;
- files the pages link to (`a-ai.R`, the CSV, the screenshots) were copied, so they
  download;
- one notes file stopped the whole render: qwen3.6's notes for 2026-11-24 write an R block
  as ```` ```{r #fig-bmi-income} ````, and Quarto refuses executable code in a `.md` file.

## Design

- **Home page.** `README.md` stays the single source: `index.qmd` includes it, so GitHub
  and the site show the same page. It is rewritten as the landing page: what the course
  is, the links (the textbook, the project template, the homework workspace, the Final
  Portfolio and presentation briefs and checklist, the NHANES worked example, this
  repository), and how to read the notes (three models' notes and Plaud's, and how they
  are made). Daniel reviews its text before it is committed.
- **What renders.** `index.qmd`, each lecture's notes (`notes-class-main--*.md`),
  `notes-plaud.md` and `materials.md`, later `review-questions/*.md`, and the two prompt
  pages (`prompt-notes.md`, `README-prompt.md`) under "How these notes are made". Not
  rendered: transcripts, `plaud.md`, `materials-next-class.md`, `CLAUDE.md`, `docs/`,
  `instructor/` (git-ignored).
- **Sidebar.** Generated, not automatic: a short script, adapted from DSCI 522's
  `tools/build_index.py`, writes `_sidebar.yml` (read through `metadata-files`) with one
  group per lecture, newest first, each file under a readable label ("Notes: Claude Opus
  5.5", "Plaud's notes", "Readings", "Transcript (on GitHub)", …). The script also gives
  each page a readable browser title. It runs before every render, locally and on GitHub.
- **Brand.** `quarto add UBC-MDS/ubc-quarto-brand`, pinned to commit `903cdaa`: the README's
  `@v0.1.0` fails because the repository has no tags. The extension's files are committed
  in `_extensions/`. custom-callout and quizdown are not installed: the notes have no
  callouts or quizzes.
- **Code blocks never run.** Notes are Markdown, so a fence written as ```` ```{r} ```` is
  turned into ```` ```r ```` by `class-notes`' `tidy`, which the generator already runs on
  everything it writes; `tidy` then fixes the one existing file. That is a small change to
  the class-notes skill, with a test.
- **Publishing.** A GitHub Action renders the site on every push to `main` and deploys it
  to GitHub Pages, at <https://chendaniely.github.io/SPPH-381H-2026W1/>. Pages has to be
  switched on in the repository settings (source: GitHub Actions); that and the first push
  wait for Daniel's go-ahead.
- **Commands.** `make site` builds the sidebar and renders; `make preview` serves it
  locally; `make help` lists them.
- **Docs.** `CLAUDE.md` gains a short section: the site, what renders, and that the
  sidebar is regenerated after each new session (the Action does it on push).

Built 2026-12-02 from the plan `docs/superpowers/plans/2026-12-02-course-website.md`.
