"""Tests for the website's sidebar script.

Run: make test-tools
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from build_site_nav import (  # noqa: E402
    PROMPT_PAGES,
    SITE_FILES,
    build_nav,
    executable_fences,
    label_for,
    lecture_label,
    main,
    site_pages,
)


def make_lecture(root, folder, files):
    """Write `files` ({name: text}) into lectures/<folder>/ under root."""
    for name, text in files.items():
        path = root / "lectures" / folder / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text)


def full_lecture(title):
    return {
        "notes-class-main--qwen3.6-35b-a3b.md": "# Qwen's title\n\nbody\n",
        "notes-class-main--claude-opus-5-5.md": "# %s\n\nbody\n" % title,
        "notes-plaud.md": "[](plaud://image?id=x)\n\nSummary\n",
        "materials.md": "# Week 12\n\ntext\n",
        "transcript-plaud.md": "Speaker 1: hello\n",
        "plaud.md": "https://web.plaud.ai/s/x\n",
    }


def make_site(root):
    (root / "README.md").write_text("# Course\n")
    (root / "prompt-notes.md").write_text("# Prompt\n")
    (root / "README-prompt.md").write_text("# How\n")
    make_lecture(root, "2026-11-24", full_lecture("Writing the Report"))
    make_lecture(root, "2026-12-01", full_lecture(
        "Last Class: How LLMs and Coding Agents Work Under the Hood"))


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
    make_site(tmp_path)
    nav = build_nav(tmp_path)
    sections = [c for c in nav["website"]["sidebar"]["contents"] if "section" in c]
    assert [s["section"][:6] for s in sections[:2]] == ["Dec 1 ", "Nov 24"]
    first = sections[0]
    assert first["section"] == "Dec 1 · Last Class: How LLMs and Coding Agents Work Under the Hood"
    assert first["href"] == "lectures/2026-12-01/notes-class-main--claude-opus-5-5.md"
    assert [i["text"] for i in first["contents"]] == ["Notes: Claude Opus 5.5",
        "Notes: Qwen3.6 35B-A3B (local)", "Plaud's notes", "Readings", "Transcript (on GitHub)"]
    assert first["contents"][-1]["href"] == ("https://github.com/chendaniely/SPPH-381H-2026W1"
                                             "/blob/main/lectures/2026-12-01/transcript-plaud.md")
    assert nav["website"]["sidebar"]["contents"][0] == {"text": "Home", "href": "index.qmd"}
    assert nav["site-labels"]["lectures/2026-12-01/notes-plaud.md"] == "Plaud's notes · Dec 1"
    assert nav["site-labels"]["lectures/2026-12-01/notes-class-main--claude-opus-5-5.md"] \
        == "Notes: Claude Opus 5.5 · Dec 1"
    assert nav["site-labels"]["prompt-notes.md"] == "The notes prompt"
    assert nav["site-labels"]["README-prompt.md"] == "How the prompt works"
    assert sections[-1]["section"] == "How these notes are made"
    assert [i["href"] for i in sections[-1]["contents"]] == ["prompt-notes.md", "README-prompt.md"] + [
        "prompt-recall-%d-%s.md" % (n, tier)
        for n, tier in enumerate(["remember", "understand", "apply", "analyze", "evaluate"], 1)]


def test_review_questions_by_tier_then_model(tmp_path):
    make_lecture(tmp_path, "2026-12-01", {
        "notes-class-main--claude-opus-5-5.md": "# T\n",
        "review-questions/notes-class-recall-2-apply--claude-opus-5-5.md": "q\n",
        "review-questions/notes-class-recall-1-remember--qwen3.6-35b-a3b.md": "q\n",
        "review-questions/notes-class-recall-1-remember--claude-opus-5-5.md": "q\n",
    })
    section = next(c for c in build_nav(tmp_path)["website"]["sidebar"]["contents"]
                   if "section" in c)
    assert [i["text"] for i in section["contents"]] == [
        "Notes: Claude Opus 5.5",
        "Review questions 1, Remember (Claude Opus 5.5)",
        "Review questions 1, Remember (Qwen3.6 35B-A3B (local))",
        "Review questions 2, Apply (Claude Opus 5.5)",
    ]


def test_executable_fence_found(tmp_path):
    make_site(tmp_path)
    make_lecture(tmp_path, "2026-12-01", {
        "materials.md": "# Week 12\n\n> ```{r}\n> x <- 1\n> ```\n",
        "notes-class-main--claude-opus-5-5.md": "# T\n\n```{.r}\nx <- 1\n```\n",
        "transcript-plaud.md": "```{r}\n",           # never rendered, so never checked
        "materials-next-class.md": "```{r}\n",
    })
    found = executable_fences(site_pages(tmp_path), tmp_path)
    assert found == ["lectures/2026-12-01/materials.md:3: > ```{r}"]
    assert main([str(tmp_path)]) == 1 and not (tmp_path / "_sidebar.yml").exists()


def test_lecture_without_pages_skipped(tmp_path):
    make_site(tmp_path)
    make_lecture(tmp_path, "2026-12-08", {"transcript-plaud.md": "x\n", "plaud.md": "x\n"})
    nav = build_nav(tmp_path)
    assert not any("Dec 8" in c.get("section", "") for c in nav["website"]["sidebar"]["contents"])


def test_suffixed_folder(tmp_path):
    make_site(tmp_path)
    make_lecture(tmp_path, "2026-12-08-lab", {"notes-class-main--claude-opus-5-5.md": "# Lab: Joins\n"})
    assert lecture_label(tmp_path / "lectures/2026-12-08-lab") == "Dec 8 (lab) · Lab: Joins"
    sections = [c for c in build_nav(tmp_path)["website"]["sidebar"]["contents"] if "section" in c]
    assert sections[0]["section"].startswith("Dec 8 (lab)")


def test_heading_links_reduced_to_text(tmp_path):
    make_lecture(tmp_path, "2026-09-15", {
        "notes-class-main--claude-opus-5-5.md": "Date: x\n\n# Week 1: [R](https://r-project.org) basics\n"})
    assert lecture_label(tmp_path / "lectures/2026-09-15") == "Sep 15 · Week 1: R basics"


def test_lecture_without_heading_is_its_date(tmp_path):
    make_lecture(tmp_path, "2026-10-06", {"notes-plaud.md": "[](plaud://image?id=x)\n"})
    assert lecture_label(tmp_path / "lectures/2026-10-06") == "Oct 6"


def test_main_writes_yaml(tmp_path):
    make_site(tmp_path)
    assert main([str(tmp_path)]) == 0
    assert json.loads((tmp_path / "_sidebar.yml").read_text())["website"]["sidebar"]


def test_recall_prompts_listed():
    for n, tier in enumerate(["remember", "understand", "apply", "analyze", "evaluate"], 1):
        name = "prompt-recall-%d-%s.md" % (n, tier)
        assert (name, "Review questions prompt %d: %s" % (n, tier.capitalize())) in PROMPT_PAGES
        assert name in SITE_FILES
