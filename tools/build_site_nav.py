"""Write the course website's sidebar and page labels to `_sidebar.yml`.

The sidebar has Home, then one group per lecture folder in `lectures/`, newest first, each
with its pages under readable labels ("Notes: Claude Opus 5.5", "Plaud's notes", "Readings",
…) and a link to its transcript on GitHub, then "How these notes are made". The file also
holds `site-labels`, each page's label, which `_filters/title-from-heading.lua` turns into a
subtitle, or into the title of a page with no `#` heading.

Before writing, it checks every page the site renders for a code fence Quarto would try to
run (```{r}): Quarto refuses executable code in a `.md` file and names no line, so this
names the file and line instead, and writes nothing.

`make site`, `make preview` and the GitHub Action run it before every render; `_sidebar.yml`
is generated, not committed. Adapted from DSCI 522's `tools/build_index.py`. Standard library
only.

Usage: python3 tools/build_site_nav.py [repository root]
"""
import json
import re
import sys
from pathlib import Path

REPO_URL = "https://github.com/chendaniely/SPPH-381H-2026W1"

# Model ids, as they appear in notes file names, and how the site shows them.
# A new model needs an entry here; until then its notes show the raw id.
MODEL_NAMES = {
    "claude-opus-5-5": "Claude Opus 5.5",
    "qwen3.6-35b-a3b": "Qwen3.6 35B-A3B (local)",
    "qwen3.8-27b-sglang": "Qwen3.8 27B (local)",
}

TIERS = ["remember", "understand", "apply", "analyze", "evaluate"]
RECALL_PROMPTS = ["prompt-recall-%d-%s.md" % (n, tier) for n, tier in enumerate(TIERS, 1)]

PROMPT_PAGES = [("prompt-notes.md", "The notes prompt"),
                ("README-prompt.md", "How the prompt works")] + [
    (name, "Review questions prompt %d: %s" % (n, tier.capitalize()))
    for n, (name, tier) in enumerate(zip(RECALL_PROMPTS, TIERS), 1)]

# The files the site renders: keep in step with `project.render` in `_quarto.yml`.
# README.md stands in for index.qmd, which only includes it.
SITE_FILES = ["README.md", "prompt-notes.md", "README-prompt.md"] + RECALL_PROMPTS
LECTURE_GLOBS = ["notes-class-main--*.md", "notes-plaud.md", "materials.md",
                 "review-questions/*.md"]

SESSION_FOLDER = re.compile(r"^(\d{4}-\d{2}-\d{2})(?:-(.+))?$")
NOTES = re.compile(r"^notes-class-main--(.+)\.md$")
REVIEW = re.compile(r"^review-questions/notes-class-recall-(\d+)-(.+?)--(.+)\.md$")
MD_LINK = re.compile(r"\[([^\]]*)\]\([^)]*\)")
# Quarto's own check for executable code in a Markdown file: a regex over every line.
QUARTO_EXEC = re.compile(r"^[\t >]*```+\s*\{([a-zA-Z][a-zA-Z0-9_.]*)([^}]*)?\}\s*$")
MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun",
          "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]


def model_name(model):
    return MODEL_NAMES.get(model, model)


def label_for(name):
    """The sidebar label for a file (its path relative to its lecture folder), or None
    for a file the site doesn't render."""
    notes = NOTES.match(name)
    if notes:
        return "Notes: %s" % model_name(notes.group(1))
    if name == "notes-plaud.md":
        return "Plaud's notes"
    if name == "materials.md":
        return "Readings"
    review = REVIEW.match(name)
    if review:
        n, tier, model = review.groups()
        return "Review questions %s, %s (%s)" % (n, tier[:1].upper() + tier[1:], model_name(model))
    return None


def page_order(name):
    """Sort key within a lecture: Claude's notes, other notes by model, Plaud's notes,
    readings, then review questions by tier number and model."""
    notes = NOTES.match(name)
    if notes:
        model = notes.group(1)
        return (0 if model.startswith("claude-") else 1, 0, model)
    if name == "notes-plaud.md":
        return (2, 0, "")
    if name == "materials.md":
        return (3, 0, "")
    review = REVIEW.match(name)
    if review:
        return (4, int(review.group(1)), review.group(3))
    return (5, 0, name)


def date_label(folder):
    """`Dec 1`, or `Dec 8 (lab)` for a suffixed folder like 2026-12-08-lab."""
    date, suffix = SESSION_FOLDER.match(Path(folder).name).groups()
    _, month, day = date.split("-")
    label = "%s %d" % (MONTHS[int(month) - 1], int(day))
    return "%s (%s)" % (label, suffix) if suffix else label


def lecture_pages(folder):
    """The pages the site renders from one lecture folder, in sidebar order, as paths
    relative to the folder."""
    names = {p.relative_to(folder).as_posix() for pattern in LECTURE_GLOBS
             for p in folder.glob(pattern) if p.is_file()}
    return sorted((n for n in names if label_for(n)), key=page_order)


def first_heading(path):
    """The first `# ` heading in a file, with Markdown links reduced to their text."""
    for line in path.read_text(encoding="utf-8").splitlines():
        if line.startswith("# "):
            return MD_LINK.sub(r"\1", line[2:]).strip()
    return None


def lecture_label(folder):
    """`<Mon> <day>[ (<suffix>)] · <first heading of the lecture's first page>`."""
    folder = Path(folder)
    label = date_label(folder)
    pages = lecture_pages(folder)
    heading = first_heading(folder / pages[0]) if pages else None
    return "%s · %s" % (label, heading) if heading else label


def lecture_folders(root):
    """Session folders under lectures/, newest first."""
    lectures = root / "lectures"
    folders = [p for p in lectures.iterdir()
               if p.is_dir() and SESSION_FOLDER.match(p.name)] if lectures.is_dir() else []
    return sorted(folders, key=lambda p: SESSION_FOLDER.match(p.name).groups(""), reverse=True)


def site_pages(root):
    """Every file the site renders, as absolute paths (README.md for the home page)."""
    root = Path(root)
    pages = [root / name for name in SITE_FILES if (root / name).is_file()]
    for folder in lecture_folders(root):
        pages += [folder / name for name in lecture_pages(folder)]
    return pages


def executable_fences(paths, root):
    """`<path from root>:<line>: <the line>` for each line Quarto would read as executable."""
    found = []
    for path in paths:
        for number, line in enumerate(Path(path).read_text(encoding="utf-8").splitlines(), 1):
            if QUARTO_EXEC.match(line):
                found.append("%s:%d: %s" % (Path(path).relative_to(root).as_posix(), number, line))
    return found


def build_nav(root):
    """The sidebar and page labels, as the dict written to `_sidebar.yml`."""
    root = Path(root)
    contents = [{"text": "Home", "href": "index.qmd"}]
    labels = {}
    for folder in lecture_folders(root):
        pages = lecture_pages(folder)
        if not pages:
            continue      # fetched, but no notes generated yet
        base = folder.relative_to(root).as_posix()
        items = []
        for name in pages:
            href = "%s/%s" % (base, name)
            items.append({"text": label_for(name), "href": href})
            labels[href] = "%s · %s" % (label_for(name), date_label(folder))
        if (folder / "transcript-plaud.md").is_file():
            items.append({"text": "Transcript (on GitHub)",
                          "href": "%s/blob/main/%s/transcript-plaud.md" % (REPO_URL, base)})
        contents.append({"section": lecture_label(folder), "href": items[0]["href"],
                         "contents": items})
    contents.append({"section": "How these notes are made",
                     "contents": [{"text": text, "href": href} for href, text in PROMPT_PAGES]})
    labels.update(dict(PROMPT_PAGES))
    return {"website": {"sidebar": {"contents": contents}}, "site-labels": labels}


def main(argv):
    root = Path(argv[0]) if argv else Path(__file__).resolve().parents[1]
    found = executable_fences(site_pages(root), root)
    if found:
        print("These lines would make Quarto try to run code, and stop the render:", file=sys.stderr)
        for entry in found:
            path = entry.split(":", 1)[0]
            fix = ("run class_notes.py tidy" if Path(path).name.startswith("notes-")
                   else "write ```r, or ```{{r}} inside a code block")
            print("  %s\n    fix: %s" % (entry, fix), file=sys.stderr)
        return 1
    nav = build_nav(root)
    (root / "_sidebar.yml").write_text(json.dumps(nav, indent=2, ensure_ascii=False) + "\n",
                                       encoding="utf-8")
    sections = [c for c in nav["website"]["sidebar"]["contents"] if "section" in c]
    pages = [i for s in sections for i in s["contents"] if not i["href"].startswith("http")]
    print("Wrote _sidebar.yml: %d lectures, %d pages." % (len(sections) - 1, len(pages)))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
