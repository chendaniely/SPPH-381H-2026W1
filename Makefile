# Class notes: generate notes from session transcripts with the course prompt
# (prompt-notes.md). The generator is class-notes/scripts/class_notes.py in the public
# chendaniely/skills repository; README-prompt.md explains the whole setup.
#
#   make               same as `make notes`
#   make notes         generate notes for sessions that don't have them yet
#   make notes-force   rebuild every session from the current prompt (after editing it)
#   make payload ONLY=<session folder>   print the exact message sent for one session
#   make fetch URL=<plaud share link>    add a session from a recording (instructor only)
#   make recall        review questions, five tiers, for sessions without them
#   make recall-force  rebuild every session's review questions (after editing a prompt-recall file)
#   make recall-check  check every session's notes and review questions (class-notes-review)
#
# The course website (https://chendaniely.github.io/SPPH-381H-2026W1/):
#
#   make site          build the sidebar, then render the site into _site/
#   make preview       build the sidebar, then preview the site in your browser
#   make test-tools    run the tests for the sidebar script (tools/)
#   make help          list every target
#
# Extra flags pass through ARGS, e.g. `make notes ARGS="--dry-run"` or
# `make notes-force ARGS="--only <session folder> --model sonnet"`.
# If you cloned the skills repo somewhere else, add CLASS_NOTES=<path to class_notes.py>
# (and REVIEW=<path to class-notes-review/scripts/review.py>).

CLASS_NOTES ?= $(HOME)/.claude/skills/class-notes/scripts/class_notes.py
REVIEW ?= $(HOME)/.claude/skills/class-notes-review/scripts/review.py
PYTHON ?= python3
ARGS ?=

.PHONY: notes notes-force payload fetch recall recall-force recall-check site preview test-tools help

notes:  ## Generate notes for sessions with no notes yet
	$(PYTHON) $(CLASS_NOTES) generate $(ARGS)

notes-force:  ## Rebuild every session from the current prompt
	$(PYTHON) $(CLASS_NOTES) generate --force $(ARGS)

payload:  ## Print the message sent for one session (ONLY=<folder>)
	$(PYTHON) $(CLASS_NOTES) payload --only $(ONLY) $(ARGS)

fetch:  ## Add a session from a Plaud share link (URL=<link>)
	$(PYTHON) $(CLASS_NOTES) fetch $(URL) $(ARGS)

recall:  ## Review questions, five tiers, for sessions without them (ARGS="--only <folder> --model <m> --stale")
	$(PYTHON) $(CLASS_NOTES) generate --recall all $(ARGS)

recall-force:  ## Rebuild every session's review questions from the current prompts
	$(PYTHON) $(CLASS_NOTES) generate --recall all --force $(ARGS)

recall-check:  ## Check every session's notes and review questions (ARGS="--only <folder>")
	$(PYTHON) $(REVIEW) check $(ARGS)

site:  ## Build the website into _site/ (sidebar, then quarto render)
	$(PYTHON) tools/build_site_nav.py
	quarto render

preview:  ## Build the sidebar, then preview the website locally
	$(PYTHON) tools/build_site_nav.py
	quarto preview

test-tools:  ## Run the tests for the website's sidebar script
	uv run --quiet --with pytest pytest tools/tests -q

help:  ## List the targets
	@awk 'BEGIN {FS = ":.*## "} /^[a-zA-Z_-]+:.*## / {printf "  %-12s %s\n", $$1, $$2}' $(MAKEFILE_LIST)
