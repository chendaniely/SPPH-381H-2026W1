# SPPH 381H 2026W1: class notes

`lectures/<date>/` holds one folder per class session. Notes come from the `class-notes`
skill (`make notes`, `make notes-force`, or `class_notes.py generate --only <folder>`).
Students read this repo, and they are novice coders.

## Textbook chapters (`materials.md`)

The course textbook is HDSx: published at <https://ehsanx.github.io/HDSx/>, source in
`ehsanx/HDSx` (Quarto book, one folder per week under `weeks/`). When Daniel says a
session used a week's chapters, write them to that session's `materials.md`. Get each
chapter's `.qmd` with `gh api`, in the order `_quarto.yml` lists them, plus any assignment
README the week links to. Then:

- Keep the text, tables and code. Drop HTML comments, `AI-EDIT` markers, video embeds
  and `#|` chunk options. Inline any `{{< include >}}` snippets.
- Turn each heading into a link to its section, taking the ids from the published page's
  `<section id="…">`. Pandoc keeps dots in ids, e.g. `#create-helpers.py`.
- Turn links between chapters into published `.html` URLs.
- Turn callouts (`::: {.callout-…}`) into blockquotes that open with the callout's title
  in bold, or its type (**Note**, **Tip**, …) when it has no title.
- State the source commit in the file's opening lines.
- Check the week against the transcript first: the assignment named in class should be
  that week's. 2026-10-20 was Week 6 (A5, M1), not Week 7.

`lectures/2026-10-13/materials.md` (Week 5) is the worked example.

## Hand additions to generated notes

- The generator runs `claude -p --setting-sources ""`, so it never sees this file. It
  reads only `transcript-plaud.md`, `history.*`, `terminal.txt` / `*console*.txt` and
  `materials.md`, and a review-question run also reads that model's own
  `notes-class-main--*.md` (links stripped) as its outline. Screenshots and any other
  files in a session folder are ignored.
- Anything added to a `notes-class-*.md` file by hand is lost when that session is
  regenerated. That includes `make notes-force`, which rebuilds every session. After
  regenerating a session listed below, re-apply its additions, then run
  `class_notes.py tidy --check`.
- The additions go into every model's `notes-class-*.md` for that session, Opus's and
  each qwen model's. Copy them from the file's previous version (`git show`), or from the
  Opus notes for a qwen model; never rewrite them from memory. Do it before that model's
  review questions for the session are written: they use the model's own notes as their
  outline.
- macOS screenshot names have a narrow no-break space (U+202F) before AM/PM, which breaks
  Markdown image links. Rename them to `screenshot-<what-it-shows>.png` first.
- Hand-added instructions are for students who have never coded. Write numbered,
  click-by-click steps. Name each button exactly as it appears on screen, say what the
  student should see after each step, and put the ⚠️ warning on the step where the
  mistake happens. Give each image alt text that describes what it shows.

## Review questions

- The five `prompt-recall-<n>-<tier>.md` files (Remember, Understand, Apply, Analyze,
  Evaluate) are the course's own, made by the class-notes-qa skill from its templates.
  Its values file is `instructor/class-notes-qa-values.json` (git-ignored).
- For one session: `make recall ARGS="--only <folder> --model <m> --stale"`. For long
  runs: `instructor/runs/run-generate.sh <log> --recall all --stale --model <m>`, never
  through `make` (the wrapper retries only on exit 2, the script's own "endpoint dropped",
  and appends to its log). It needs `S` exported as the path to `class_notes.py`.
- Outputs go in `lectures/<date>/review-questions/notes-class-recall-<n>-<tier>--<model>.md`.
- Each model's tiers use its own main notes as their outline. So regenerate a model's
  notes first, then re-apply 2026-09-29's hand additions to that model's 09-29 notes,
  before its 09-29 questions are written.
- Run logs go in `instructor/runs/`, and review reports in
  `instructor/class-notes-review/` (both git-ignored).

## Course website

The repo is also a Quarto website, <https://chendaniely.github.io/SPPH-381H-2026W1/>.
`README.md` is its home page (`index.qmd` only includes it), so README text is for
students: plain words, labels rather than file names, no due dates (Canvas has them).

- **Renders** (`project.render` in `_quarto.yml`): `index.qmd`, `prompt-notes.md`,
  `README-prompt.md`, the five `prompt-recall-*.md`, and in each `lectures/<date>/`:
  `notes-class-main--*.md`,
  `notes-plaud.md`, `materials.md`, `review-questions/*.md`. Files a page links to (scripts,
  data, screenshots) are copied, so they download.
- **Never rendered:** `transcript-plaud.md` (each lecture links to it on GitHub instead),
  `plaud.md`, `materials-next-class.md`, `CLAUDE.md`, `docs/`, `instructor/`.
- **Build locally:** `make site` renders into `_site/`; `make preview` serves it;
  `make test-tools` tests the sidebar script.
- **Sidebar and page labels** come from `tools/build_site_nav.py`, which writes
  `_sidebar.yml` (generated, git-ignored) before every render. A new model's notes need a
  `MODEL_NAMES` entry there for a readable label; until then the raw model id shows. Keep
  its `SITE_FILES` and `LECTURE_GLOBS` in step with `project.render`.
  `_filters/title-from-heading.lua` turns each page's leading `#` heading into its title
  and its label into the subtitle. `_filters/github-alerts.lua`, which runs first, turns
  GitHub alert boxes (`> [!WARNING]`) into callouts; Quarto would show them as literal
  text.
- **A fence Quarto reads as executable** (```` ```{r} ````) stops the whole render.
  `class_notes.py tidy` rewrites them in notes; for any other file, the sidebar script names
  the file and line before Quarto runs.
- **Publishing:** `.github/workflows/publish.yml` rebuilds and deploys to GitHub Pages on
  every push to `main`, so a new session appears once its notes are pushed.
- **Brand:** `_extensions/ubc/` is UBC-MDS/ubc-quarto-brand at commit `903cdaa`
  (`format: ubc-html`).

## 2026-09-29 lecture

Context: Daniel worked out the Codespaces fix live, about an hour before class. It is
demoed at 00:00:07–00:07:02 and 00:15:56–00:19:30 and recapped at 00:51:18. It isn't
written down anywhere else yet, so these notes are the students' only written copy. The
details come from the workspace's `.devcontainer/devcontainer.json`
(`ehsanx/HDSx-workspace`): port 8000, labelled "Rendered reports", is started by
`postAttachCommand` running `python3 -m http.server 8000 --bind 127.0.0.1` each time
VS Code connects. The first line of `history.txt` is Daniel's note saying when to run
that command. It was not typed in class.

After regenerating, make sure every model's `lectures/2026-09-29/notes-class-*.md` has
the items below. Knowledge Point numbers differ between models and prompt versions: find
each theme by its time range. A model may fold the port 8000 demo into a longer theme
(qwen3.6's Knowledge Point 2 of 2026-12-02 runs 00:06:11–00:19:30). Then item 2 goes at
the end of that theme, where the demo falls.

1. **Knowledge Point 1 (from 00:00:07): numbered steps for getting the fix**, in class order. Open the
   codespace → commit and push (⚠️ unpushed work is lost) → delete the codespace (it keeps
   the setup it was built with) → **Sync fork → Update branch** (⚠️ not **Discard
   commits**), followed by `screenshot-sync-fork.png` → **Code → Create codespace on
   main**.
2. **The port 8000 Knowledge Point (from 00:15:56; Knowledge Point 4 in the Opus notes
   of 2026-12-02): numbered steps for viewing reports**. Quarto: Preview → Ports tab
   → port 8000 row ("Rendered reports") → right-click → **Port Visibility → Public**,
   followed by `screenshot-port-8000-public.png` and a ⚠️ that Public lets anyone with
   the address see the workspace files, so it's never OK with private data → **Preview
   in Editor** → **Continue** → click the `.html` file.
3. **"If port 8000 is missing"**, right after step 2's list. New terminal (**+**), not R →
   run the `history.txt` command → it prints `Serving HTTP on 127.0.0.1 port 8000` and
   keeps running (leave it open, and open another terminal for R), followed by
   `screenshot-http-server-terminal.png` → back to the Ports steps. `Address already in
   use` means the server is already running.
4. The `python3` command stays under Code from class (it comes from `history.txt`),
   pointing back to the port 8000 Knowledge Point by its number, and without the
   screenshot.
