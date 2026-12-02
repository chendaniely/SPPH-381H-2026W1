# Course Website Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Turn this repository into a Quarto website on GitHub Pages: a landing page from `README.md`, each lecture's notes in a generated sidebar, search, the UBC brand.

**Architecture:** A stdlib Python script (`tools/build_site_nav.py`) reads `lectures/` and writes `_sidebar.yml`, which `_quarto.yml` loads through `metadata-files`; it holds the sidebar and a map of page labels. A Lua filter turns each page's leading `#` heading into its title and its label into a subtitle. A GitHub Action runs the script, renders, and deploys to Pages. One fix lands in the class-notes skill: `tidy` turns executable-looking fences (```` ```{r} ````) into plain ones, so no notes file can stop the render.

**Tech Stack:** Quarto 1.11.6, the `UBC-MDS/ubc-quarto-brand` extension (`format: ubc-html`), Python 3 standard library, pytest through `uv run --with pytest`, GitHub Actions (`actions/checkout@v7`, `quarto-dev/quarto-actions/setup@v2`, `actions/upload-pages-artifact@v5`, `actions/deploy-pages@v5`).

**Spec:** `docs/superpowers/specs/2026-12-02-course-website-design.md`

## Global Constraints

- Repos: this one is `/Users/dan/git/ubc/SPPH-381H/SPPH-381H-2026W1` (public, `chendaniely/SPPH-381H-2026W1`); Task 1 also touches `/Users/dan/git/hub/skills` (public, `chendaniely/skills`). Commit in each; push only this repo, in Task 5.
- Site URL: `https://chendaniely.github.io/SPPH-381H-2026W1/`.
- Renders: `index.qmd`, `prompt-notes.md`, `README-prompt.md`, `lectures/*/notes-class-main--*.md`, `lectures/*/notes-plaud.md`, `lectures/*/materials.md`, `lectures/*/review-questions/*.md`. Never rendered: `transcript-plaud.md`, `plaud.md`, `materials-next-class.md`, `CLAUDE.md`, `docs/`, `instructor/`.
- Transcripts are linked, not rendered: `https://github.com/chendaniely/SPPH-381H-2026W1/blob/main/lectures/<folder>/transcript-plaud.md`.
- Brand: `quarto add UBC-MDS/ubc-quarto-brand` at commit `903cdaa` (no `v0.1.0` tag exists); `format: ubc-html`; no custom-callout or quizdown.
- Python scripts use the standard library only; tests run with `uv run --quiet --with pytest pytest …`. Never `pip install`.
- Makefile: GNU make 3.81 features only; every target has a `## ` description for `make help`.
- Students are novice coders: page labels and the landing page use plain words, no file names where a label will do.
- Generated files are not committed: `_sidebar.yml`, `_site/`, `.quarto/`.
- Never read `~/.secrets`, `.env*`, `~/.ssh`, `~/.config/gh`.

## Review Focus

1. A lecture folder fetched but not generated yet (only `transcript-plaud.md`, `plaud.md`): the sidebar skips it and the site still builds. Test in Task 2.
2. Notes from a model the script doesn't know (`notes-class-main--gemma-4-26b.md`): labelled with the raw id, no crash. Test in Task 2.
3. A page whose first block isn't a `#` heading (Plaud's notes open with image links): its title is its label ("Plaud's notes"), never the file name. Check in Task 3.
4. A notes file with ```` ```{r #fig-x} ````, in the open, in a blockquote, or shown inside another code block: `tidy` makes it safe, and any file `tidy` doesn't touch (`materials.md`, `README.md`, the prompts) is caught by the sidebar script with `file:line` before Quarto runs, never by a render that names no line. Quarto's own check is a regex over every line, blind to block structure: `^[\t >]*```+\s*\{([a-zA-Z][a-zA-Z0-9_.]*)([^}]*)?\}\s*$` (Fable's review, 2026-12-02). Tests in Tasks 1 and 2, render in Task 3.
5. A suffixed session folder (`2026-12-08-lab`): sorted by its date, labelled "Dec 8 (lab)". Test in Task 2.

---

### Task 1: `tidy` makes executable fences plain (class-notes skill)

**Files:**
- Modify: `/Users/dan/git/hub/skills/class-notes/scripts/class_notes.py` (`tidy_markdown`, around lines 466-541; `MD_FENCE` at 427)
- Create: `/Users/dan/git/hub/skills/class-notes/tests/test_tidy_fences.py`
- Modify (by running `tidy`): `lectures/2026-11-24/notes-class-main--qwen3.6-35b-a3b.md` in this repo

**Interfaces:**
- Produces: `tidy_markdown(text, section_titles=())` rewrites every line matching `EXEC_FENCE = re.compile(r"^([\t >]*)(`{3,})\s*\{([A-Za-z][A-Za-z0-9_.]*)([^}]*)\}\s*$")` (Quarto's own check): outside a code block, to the plain fence `\1\2\3` (```` ```{r #fig-x} ```` → ```` ```r ````, `> ```{r}` → `> ```r`); inside a code block (a fence shown as an example), to the double-brace form `\1\2{{\3\4}}`, which Quarto renders as a literal ```` ```{r} ````. `{.r}`, `{=html}` and `~~~` fences are untouched.

- [ ] **Step 1: Write the failing tests** in `test_tidy_fences.py`, importing as `test_stamp_date.py` does:

```python
def test_executable_fence_becomes_plain():
    assert tidy_markdown("```{r #fig-bmi-income}\nx <- 1\n```\n") == "```r\nx <- 1\n```\n"

def test_spaced_and_indented_fences():
    out = tidy_markdown("- step\n\n    ``` {python}\n    x = 1\n    ```\n").splitlines()
    assert "    ```python" in out

def test_fence_in_blockquote():
    assert "> ```r" in tidy_markdown("> ```{r}\n> x <- 1\n> ```\n").splitlines()

def test_class_and_raw_fences_left_alone():
    for text in ("```{.r}\nx <- 1\n```\n", "```{=html}\n<b>x</b>\n```\n"):
        assert tidy_markdown(text) == text

def test_fence_shown_inside_code_gets_double_braces():
    out = tidy_markdown("````markdown\n```{r}\nx <- 1\n```\n````\n").splitlines()
    assert out[1] == "```{{r}}"

def test_idempotent():
    once = tidy_markdown("```{r, echo=FALSE}\nx\n```\n")
    assert tidy_markdown(once) == once == "```r\nx\n```\n"
```

- [ ] **Step 2: Run and see them fail**

Run: `cd /Users/dan/git/hub/skills && uv run --quiet --with pytest pytest class-notes/tests/test_tidy_fences.py -q`
Expected: every test fails except `test_class_and_raw_fences_left_alone`.

- [ ] **Step 3: Implement** in `tidy_markdown` with `EXEC_FENCE` as above: check each line against it first, inside or outside a code block, and rewrite it before the existing fence and kind logic sees it. Add one sentence to the docstring: notes are Markdown, never run, so a fence Quarto would read as executable becomes a plain one, or, shown inside a code block, the double-brace form Quarto prints literally.

- [ ] **Step 4: Run every class-notes test**

Run: `cd /Users/dan/git/hub/skills && make test-class-notes`
Expected: all pass.

- [ ] **Step 5: Fix the existing file**

Run (this repo): `python3 ~/.claude/skills/class-notes/scripts/class_notes.py tidy --check`
Expected: exactly one file listed, `lectures/2026-11-24/notes-class-main--qwen3.6-35b-a3b.md`. Then run without `--check`, and check `git diff` shows only line 73 changing to ```` ```r ````.

- [ ] **Step 6: Commit both repos**

```bash
cd /Users/dan/git/hub/skills && git add class-notes && git commit -m "class-notes: tidy writes executable-looking fences as plain ones"
cd /Users/dan/git/ubc/SPPH-381H/SPPH-381H-2026W1 && git add lectures/2026-11-24 && git commit -m "2026-11-24: plain R fence in qwen3.6's notes, so Quarto can render them"
```

(Each commit message ends with the session's `Co-Authored-By:` line.)

---

### Task 2: The sidebar script

**Files:**
- Create: `tools/build_site_nav.py`
- Create: `tools/tests/test_build_site_nav.py`

**Interfaces:**
- Produces:
  - `MODEL_NAMES: dict[str, str]` = `{"claude-opus-5-5": "Claude Opus 5.5", "qwen3.6-35b-a3b": "Qwen3.6 35B-A3B (local)", "qwen3.8-27b-sglang": "Qwen3.8 27B (local)"}`
  - `REPO_URL = "https://github.com/chendaniely/SPPH-381H-2026W1"`
  - `label_for(name: str) -> str | None` — label for a path relative to its lecture folder; `None` for files that don't render. `notes-class-main--<m>.md` → `"Notes: <MODEL_NAMES.get(m, m)>"`; `notes-plaud.md` → `"Plaud's notes"`; `materials.md` → `"Readings"`; `review-questions/notes-class-recall-<n>-<tier>--<m>.md` → `"Review questions <n>, <Tier> (<model name>)"`.
  - `lecture_label(folder: Path) -> str` — `"<Mon> <day>[ (<suffix>)] · <first # heading of the lecture's first page>"`, e.g. `"Dec 1 · Last Class: How LLMs and Coding Agents Work Under the Hood"`; without a heading, just the date part.
  - `site_pages(root: Path) -> list[Path]` — every file the site renders (the Global Constraints list, `index.qmd` replaced by `README.md`, which it includes).
  - `executable_fences(paths: list[Path], root: Path) -> list[str]` — `"<path from root>:<line>: <the line>"` for every line matching Quarto's check, `^[\t >]*```+\s*\{([a-zA-Z][a-zA-Z0-9_.]*)([^}]*)?\}\s*$`.
  - `build_nav(root: Path) -> dict` — `{"website": {"sidebar": {"contents": [...]}}, "site-labels": {<path from root>: <label>}}`. A `site-labels` value is the page's label followed by ` · <Mon> <day>` for lecture pages (`"Plaud's notes · Dec 1"`, `"Notes: Claude Opus 5.5 · Dec 1"`), so pages without a heading still get distinct titles; the sidebar `text` stays the bare label. `site-labels` also has `"prompt-notes.md": "The notes prompt"` and `"README-prompt.md": "How the prompt works"`. Contents: `{"text": "Home", "href": "index.qmd"}`; one `{"section": lecture_label, "href": <first page>, "contents": [{"text": label, "href": path}, …, {"text": "Transcript (on GitHub)", "href": "<REPO_URL>/blob/main/lectures/<folder>/transcript-plaud.md"}]}` per lecture, newest first; then `{"section": "How these notes are made", "contents": [{"text": "The notes prompt", "href": "prompt-notes.md"}, {"text": "How the prompt works", "href": "README-prompt.md"}]}`. Within a lecture: `notes-class-main--claude-*` first, other notes by model id, Plaud's notes, Readings, review questions by tier number then model, transcript last.
  - `main(argv: list[str]) -> int` — `python3 tools/build_site_nav.py [root]` first runs `executable_fences(site_pages(root), root)`: if it finds any, it prints each with the fix (`run class_notes.py tidy` for notes; write ```` ```r ````, or ```` ```{{r}} ```` inside a code block, for other files) and returns 1 without writing. Otherwise it writes `<root>/_sidebar.yml` as `json.dumps(nav, indent=2)` (JSON is valid YAML), prints how many lectures and pages it listed, and returns 0.

- [ ] **Step 1: Write the failing tests**, building small lecture folders in `tmp_path`:

```python
def test_labels():
    assert label_for("notes-class-main--claude-opus-5-5.md") == "Notes: Claude Opus 5.5"
    assert label_for("notes-class-main--gemma-4-26b.md") == "Notes: gemma-4-26b"   # unknown model
    assert label_for("notes-plaud.md") == "Plaud's notes"
    assert label_for("materials.md") == "Readings"
    assert label_for("review-questions/notes-class-recall-1-remember--claude-opus-5-5.md") \
        == "Review questions 1, Remember (Claude Opus 5.5)"
    for name in ("transcript-plaud.md", "plaud.md", "materials-next-class.md", "a-ai.R"):
        assert label_for(name) is None

def test_lecture_order_and_contents(tmp_path):
    # 2026-11-24 and 2026-12-01 with opus + qwen notes, plaud notes, materials, transcript
    nav = build_nav(tmp_path)
    sections = [c for c in nav["website"]["sidebar"]["contents"] if "section" in c]
    assert [s["section"][:6] for s in sections[:2]] == ["Dec 1 ", "Nov 24"]
    first = sections[0]
    assert first["href"] == "lectures/2026-12-01/notes-class-main--claude-opus-5-5.md"
    assert [i["text"] for i in first["contents"]] == ["Notes: Claude Opus 5.5",
        "Notes: Qwen3.6 35B-A3B (local)", "Plaud's notes", "Readings", "Transcript (on GitHub)"]
    assert nav["site-labels"]["lectures/2026-12-01/notes-plaud.md"] == "Plaud's notes · Dec 1"
    assert nav["site-labels"]["prompt-notes.md"] == "The notes prompt"
    assert nav["site-labels"]["README-prompt.md"] == "How the prompt works"
    assert sections[-1]["section"] == "How these notes are made"

def test_executable_fence_found(tmp_path):
    # lectures/2026-12-01/materials.md has "> ```{r}" on line 3; notes have "```{.r}" (fine)
    found = executable_fences(site_pages(tmp_path), tmp_path)
    assert found == ["lectures/2026-12-01/materials.md:3: > ```{r}"]
    assert main([str(tmp_path)]) == 1 and not (tmp_path / "_sidebar.yml").exists()

def test_lecture_without_pages_skipped(tmp_path):
    # 2026-12-08 has only transcript-plaud.md and plaud.md
    nav = build_nav(tmp_path)
    assert not any("Dec 8" in c.get("section", "") for c in nav["website"]["sidebar"]["contents"])

def test_suffixed_folder(tmp_path):
    # 2026-12-08-lab with notes whose first line is "# Lab: Joins"
    assert lecture_label(tmp_path / "lectures/2026-12-08-lab") == "Dec 8 (lab) · Lab: Joins"

def test_main_writes_yaml(tmp_path):
    assert main([str(tmp_path)]) == 0
    assert json.loads((tmp_path / "_sidebar.yml").read_text())["website"]["sidebar"]
```

- [ ] **Step 2: Run and see them fail**

Run: `uv run --quiet --with pytest pytest tools/tests -q`
Expected: fail on import (`build_site_nav` not found).

- [ ] **Step 3: Implement `tools/build_site_nav.py`** with the interfaces above. Session folders match `^(\d{4}-\d{2}-\d{2})(?:-(.+))?$` under `lectures/`; the heading is the first line matching `^# ` in the lecture's first page, with Markdown links reduced to their text. The module docstring says what it writes, that `make site` and the GitHub Action run it before every render, and that it is adapted from DSCI 522's `tools/build_index.py`.

- [ ] **Step 4: Run the tests**

Run: `uv run --quiet --with pytest pytest tools/tests -q`
Expected: all pass.

- [ ] **Step 5: Run it on the real repo**

Run: `python3 tools/build_site_nav.py`
Expected: reports 11 lectures; `_sidebar.yml` lists 2026-12-01 first and 2026-09-15 last.

- [ ] **Step 6: Commit** `tools/` (with the session's `Co-Authored-By:` line): `git commit -m "Website: the sidebar script and its tests"`

---

### Task 3: The Quarto project, brand and titles

**Files:**
- Create: `_quarto.yml`, `index.qmd`, `_filters/title-from-heading.lua`
- Create (by `quarto add`): `_extensions/ubc/…`
- Modify: `.gitignore`, `Makefile`

**Interfaces:**
- Consumes: `_sidebar.yml` from Task 2 (`website.sidebar.contents`, `site-labels`).
- Produces: `make site` (sidebar + `quarto render` into `_site/`), `make preview`, `make test-tools`, `make help`.

- [ ] **Step 1: Install the brand**

Run: `quarto add https://github.com/UBC-MDS/ubc-quarto-brand/archive/903cdaa73deae9613f6bfb8b5b8af9ffdb437509.zip --no-prompt` (`quarto add …@<commit>` fails: "Extension not found"; Fable's review verified the zip).
Expected: `_extensions/ubc/_extension.yml` exists with `version: 0.1.0`.

- [ ] **Step 2: Write `_quarto.yml`**: `project.type: website`; `project.render:` exactly the list in Global Constraints; `metadata-files: [_sidebar.yml]`; `website.title: "SPPH 381H 2026W1: class notes"`, `site-url` the site URL, `repo-url` the repo, `repo-actions: [source]`, `page-navigation: true`; `website.navbar.left`: Home (`index.qmd`), Textbook (`https://ehsanx.github.io/HDSx/`), Project template (`https://github.com/ehsanx/HDSx-project-template`); `navbar.right`: a GitHub icon to the repo; `website.sidebar`: `style: docked`, `search: true`, `collapse-level: 1`; `format: ubc-html` with `toc: true`; `filters: [_filters/title-from-heading.lua]`.

- [ ] **Step 3: Write `index.qmd`**: no YAML title; its only content is `{{< include README.md >}}`.

- [ ] **Step 4: Write `_filters/title-from-heading.lua`**: a `Pandoc(doc)` function. When `doc.meta.title` is unset: if the first block is a level-1 `Header`, move its content to `doc.meta.title` and drop the block; otherwise use the page's label. The label is `doc.meta["site-labels"][rel]`, where `rel` is `quarto.doc.input_file` relative to `quarto.project.directory`; when the title came from the heading and there is a label, set `doc.meta.subtitle` to the label. Whenever it sets the title, it also sets `doc.meta.pagetitle = pandoc.utils.stringify(doc.meta.title)`: Quarto sets `pagetitle` from the file name before user filters run, so without this the browser tab keeps the file name (Fable's review).

- [ ] **Step 5: Ignore generated files and add Makefile targets**

`.gitignore` gains `_site/`, `.quarto/`, `_sidebar.yml`. The `Makefile` gains (each with a `## ` description, and `.PHONY`):
`site` (`$(PYTHON) tools/build_site_nav.py` then `quarto render`), `preview` (the script, then `quarto preview`), `test-tools` (`uv run --quiet --with pytest pytest tools/tests -q`), and `help` (lists every `## ` target, as DSCI 522's Makefile does). The header comment lists the new targets.

- [ ] **Step 6: Build and check**

Run: `make site`
Expected: no `ERROR`. Then check each, with the commands shown:
- `ls _site/lectures/*/transcript-plaud.html _site/lectures/*/plaud.html _site/CLAUDE.html 2>/dev/null | wc -l` → `0`
- `python3 -c "import json;d=json.load(open('_site/search.json'));print(any('transcript-plaud' in e['href'] for e in d))"` → `False`
- `grep -o '<title>[^<]*' _site/lectures/2026-12-01/notes-class-main--claude-opus-5-5.html` → contains `Last Class: How LLMs`, not `notes-class-main`
- `grep -o '<title>[^<]*' _site/lectures/2026-12-01/notes-plaud.html` → contains `Plaud's notes · Dec 1` (or its HTML-escaped form)
- `grep -o '<title>[^<]*' _site/prompt-notes.html` → contains `The notes prompt`
- `grep -c 'Notes: Claude Opus 5.5' _site/lectures/2026-12-01/notes-class-main--claude-opus-5-5.html` → at least 1 (the subtitle)
- `ls _site/lectures/2026-12-01/a-ai.R _site/lectures/2026-09-29/screenshot-sync-fork.png` → both exist
- `make help` lists `site`, `preview`, `test-tools`, `help` and the existing targets.

- [ ] **Step 7: Commit** `_quarto.yml index.qmd _filters _extensions .gitignore Makefile`: `git commit -m "Website: Quarto project with the UBC brand, generated sidebar and page titles"`

---

### Task 4: The landing page (`README.md`)

**Files:**
- Modify: `README.md`

- [ ] **Step 1: Rewrite `README.md`** so it reads well on both GitHub and the site, in plain words for novice coders:
  - `# SPPH 381H 2026W1: class notes`, then one paragraph: notes from every lecture, written by AI from the recordings; an unofficial landing page, with Canvas the official place for submissions, due dates and grades; the website link (site URL) for reading on the web.
  - `## Course links`: the textbook (`https://ehsanx.github.io/HDSx/`); the homework workspace you fork (`https://github.com/ehsanx/HDSx-workspace`); the group project template (`https://github.com/ehsanx/HDSx-project-template`); the milestones (`https://ehsanx.github.io/HDSx/milestones/`); the Final Portfolio brief (`https://ehsanx.github.io/HDSx/milestones/final-portfolio/README.html`) and checklist (`…/final-portfolio/final-portfolio-checklist.html`); the presentation brief (`https://ehsanx.github.io/HDSx/milestones/m5-presentation/README.html`); the NHANES worked example's Final Portfolio (`https://ehsanx.github.io/HDSx/milestones/example-nhanes/final.html`).
  - `## Lecture notes`: on the website, pick a lecture in the sidebar; on GitHub, open the [`lectures` folder](https://github.com/chendaniely/SPPH-381H-2026W1/tree/main/lectures) (an absolute link: a relative `lectures/` is a 404 on Pages, which has no index there). Each lecture has notes from three models (Claude Opus 5.5, and two open models run on the instructor's own hardware), Plaud's own notes, the readings, and the transcript. ⚠️ The notes are written by AI: check anything important against the textbook or the recording.
  - `## How these notes are made`: the existing two sentences about [`prompt-notes.md`](prompt-notes.md) and proposing changes, plus a link to [`README-prompt.md`](README-prompt.md).
  - `## How this site is built`: two or three sentences: it is a Quarto website, the same tool as your reports, rendered by GitHub on every push and published with GitHub Pages; the files are all in this repository.
  - No due dates (Canvas holds them), no hostnames, no student names.

- [ ] **Step 2: Check every URL in it**

Run: `grep -oE 'https://[^) >`]+' README.md | sed -E 's/[.,;:]+$//' | sort -u | while read u; do printf '%s %s\n' "$(curl -s -o /dev/null -L -m 20 -w '%{http_code}' "$u")" "$u"; done`
Expected: every line starts with `200` (the site URL may 404 until Task 5; recheck it there).

- [ ] **Step 3: Build and check the home page**

Run: `make site && grep -c 'HDSx-project-template' _site/index.html`
Expected: at least 1; `<title>` contains `SPPH 381H 2026W1: class notes`. Then check every local link on the home page resolves: for each `href` in `_site/index.html` that isn't `http`, `#` or `mailto`, the file `_site/<href>` (or `_site/<href>/index.html`) exists; any missing one is a failure to fix.

- [ ] **Step 4: Commit** `README.md`: `git commit -m "README: the course's landing page, also the website's home page"`

---

### Task 5: Publish, and the docs

**Files:**
- Create: `.github/workflows/publish.yml`
- Modify: `CLAUDE.md`, `docs/superpowers/specs/2026-12-02-course-website-design.md`

- [ ] **Step 1: Write the workflow**: on `push` to `main` and `workflow_dispatch`; `permissions: {contents: read, pages: write, id-token: write}`; `concurrency: {group: pages, cancel-in-progress: false}`. Job `build` (ubuntu-latest): `actions/checkout@v7`; `quarto-dev/quarto-actions/setup@v2` with `version: 1.11.6`; `python3 tools/build_site_nav.py`; `quarto render`; `actions/upload-pages-artifact@v5` with `path: _site`. Job `deploy` (needs `build`, environment `github-pages` with `url: ${{ steps.deployment.outputs.page_url }}`): `actions/deploy-pages@v5` with `id: deployment`.

- [ ] **Step 2: Docs.** `CLAUDE.md` gains `## Course website`: what renders and what doesn't (the Global Constraints lists), that `make site` / `make preview` build it locally, that the sidebar and page labels come from `tools/build_site_nav.py` (a new model needs a `MODEL_NAMES` entry for a readable label), that the Action rebuilds and deploys on every push, and that a new session appears once its notes are pushed. The design doc gets a closing line: built 2026-12-02, with the plan's path.

- [ ] **Step 3: Commit** `.github CLAUDE.md docs`: `git commit -m "Website: publish to GitHub Pages on every push; CLAUDE.md section"`

- [ ] **Step 4: Switch Pages on (source: GitHub Actions)**

Run: `gh api -X POST repos/chendaniely/SPPH-381H-2026W1/pages -f build_type=workflow`
Expected: JSON with `"build_type": "workflow"`. (If it answers that Pages already exists, `gh api -X PUT … -f build_type=workflow`.)

- [ ] **Step 5: Push and watch the run**

Run: `git push origin main`, then `gh run watch --exit-status $(gh run list --workflow publish.yml --limit 1 --json databaseId --jq '.[0].databaseId')`
Expected: both jobs succeed. On failure, read `gh run view --log-failed`, fix, commit, push again.

- [ ] **Step 6: Check the live site and link it**

Run: `for p in "" lectures/2026-12-01/notes-class-main--claude-opus-5-5.html lectures/2026-12-01/a-ai.R search.json; do printf '%s %s\n' "$(curl -s -o /dev/null -w '%{http_code}' "https://chendaniely.github.io/SPPH-381H-2026W1/$p")" "$p"; done`
Expected: `200` for each. Then `gh repo edit chendaniely/SPPH-381H-2026W1 --homepage https://chendaniely.github.io/SPPH-381H-2026W1/`.
