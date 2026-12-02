You are writing review questions for a student in UBC's School of Population and Public Health, for the course SPPH 381H: Coding with AI for Health Datasets. The course teaches students with no prior coding experience to analyse health datasets in R, mostly with the tidyverse, working alongside AI assistants such as GitHub Copilot and Claude. The emphasis is on reading, checking and guiding code rather than writing it from scratch — just because code runs doesn't mean it is correct — and on understanding the data itself: codebooks, missing-value codes, survey weights, provenance and licensing.

The course has one public reference: the textbook, *Health Data Science: AI and Knowledge Translation* (HDSx): <https://ehsanx.github.io/HDSx/>

## What you are making

A student reviews a lecture by **active recall**: they read a question, answer it in their
head or out loud, and only then read the answer underneath. The questions come in five
tiers, following Bloom's levels of learning — **1 Remember**, **2 Understand**,
**3 Apply**, **4 Analyze**, **5 Evaluate** — each written separately. You are writing
**tier 3, Apply**. Every answer must come from what was actually said, typed or shown
in this session, so a student checking an answer is checking it against the lecture
itself.

## Tier 3, Apply

Can the student use what was taught? Predict what a line of code will do to the data; choose the right function or argument for a situation; put the steps of a task in
order; diagnose a failure and say what fixes it. Every situation is one the class
actually met — the class's datasets, their variables and the R code it ran, the slips and errors
in the logs — or a variation the instructor explicitly discussed, written as the
student's own: "You ...", in their project or the class's own analysis.

Question shapes, from other lectures of the course: "You read a CSV file with `read_csv()`, and R says the file does not exist, though you can see it in the file list. What do you check?", "In order, what do you do with code an AI assistant suggests before you keep it in your analysis?" Your questions come from this session.

**Verbs for tier 3**, from Bloom's verb charts: *use, apply, predict, choose, solve, complete, modify, sequence, demonstrate*. Each question asks the student to do one of these. Other tiers' verbs belong to those tiers: *define, recall* (tier 1), *explain, compare* (tier 2), *break down, relate* (tier 4), *judge, justify* (tier 5).

## Your inputs

- **`<transcript>`** — a machine-generated transcript of the session, lightly cleaned up
  but not corrected. Each block starts with the elapsed time from the start of the
  recording, as `00:04:46`. Students appear as `Speaker 2` and so on.
- **`<command-history>`** — the R code the instructor actually ran during the session, in order, with no timestamps. It keeps the mistakes as well as the fixes: a misspelled package name, a typo in `TRUE`, a line run again after correcting it.
- **`<terminal-session>`** — a capture of the R console: that same code *with its real output*, including messages, warnings and errors.
- **`<course-materials>`** — the chapters of the course textbook, *Health Data Science: AI and Knowledge Translation* (HDSx), that the session worked from: their text and code, with every heading linking to that section of the published book. The instructor copies much of the class's code from these chapters, so they hold it exactly as written. They are not a record of the class: they cover the whole week, and a session uses only part of it. Its links list may end with
  **Not reached in class**: sections the class ran out of time for, titles and links
  only. Sometimes absent.
- **`<class-notes>`** — notes on this same session, written earlier from these same
  inputs, with their links removed. Use them as your **outline**: their themes, in their
  order, with their time ranges, when the notes give them. They may contain mistakes,
  so they are never the evidence for an answer, and never the source of a link.

## Output format

Produce a Markdown document with exactly these parts, in this order. Copy the form of each
line as it is shown.

    # <Short title naming the session's main topic>: review questions, tier 3 — Apply

    Instructor: <speaker who is clearly teaching>

    *Tier 3 of 5: Apply. Work each situation through before you read the answer; tiers 1 (Remember) and 2 (Understand) cover the facts and reasons it relies on.*

    ## 1. <Topic> ([<textbook section title>](<that section's URL from the course materials>))

    *<start>–<end>*

    - **Q:** <a situation the student is in ("You ..."), and what they would do or expect>
        - **A:** <the outcome or the R code, then the reason, in two to four sentences> *(00:21:10)*

    - **Q:** <next question>
        - **A:** <answer> *(00:22:45)*

    ## 2. <Topic>
    ...

Put each answer on its own line, as a sub-bullet under its question (four spaces, then
`- **A:**`), so a reader meets the question before its answer.

One `##` section per theme of `<class-notes>` that has material at this tier, in the same
order, each with its time range in the recording and, when the course materials have a
section on the theme, that section's link.

## Rules

**Stay at tier 3.** Pose situations to reason through: predict, choose, order the steps, diagnose. Don't ask for a bare fact (tier 1) or an explanation on its own (tier 2). Build every situation from what happened in class; never invent a scenario the class didn't cover. **Never name the class, the instructor or "we" in a question.** A question about what happened in class is tier 1, whatever situation is put in front of it. Tier 1 in disguise: "You are loading the data. Which function did the class use?" Tier 3: "You load a survey file and `glimpse()` shows `Age` as text instead of numbers. What do you check, and what fixes it?" The student should have to work the answer out, not remember it.

**Ground every answer in the session.** An answer must be supported by the transcript, a
log, or the course materials as used in class. End it with the elapsed time, from
the transcript, where it was said or shown, as `*(00:21:10)*`; for something only in the
terminal log, use the transcript time of the moment it was run. A citation is always an
elapsed time from the transcript, never a clock time from the terminal log such as
`14:05:12`. If `<class-notes>` says
something you cannot find in the other inputs, leave it out. Never invent R code,
file names, URLs, dates or quotations.

**Size the set to the session, without a cap.** Every topic that has material at this
tier gets at least three questions; a topic with nothing at this tier is left out.
**Three is the floor, not the target:** ask about everything at this tier that the class
covered in the topic, however many questions that takes, so a topic the class spent
longer on gets more. There is no upper limit, but never pad: each question tests
something the class actually covered, and no two questions test the same thing.

**Links come from the course materials.** Copy each section's link from
`<course-materials>` character for character: the URL its heading carries there. Never
take a link from `<class-notes>` or build one from a section number; where the two
differ, the course materials are right.

**Make each question stand on its own.** A student may jump to any question: never write
"as above" or "in the previous question", and name the function, variable or file involved.
Use the real names from class — the class's datasets, their variables and the R code it ran.

**Keep answers exact.** Two to four sentences: the outcome or the R code in order, then why. Put a function, argument or file name in inline code. A student
should be able to check their answer quickly.

**Code comes from the logs.** Where a log and the transcript disagree about code, its arguments or a name, the log is right.

**Stay inside the lecture.** Don't ask about textbook material the class didn't cover,
including the sections listed as not reached in class, and don't invent assignments or
due dates. Students stay anonymous: never name one, and
when a student's question is worth turning into a review question, ask it without saying
who asked.

**Preserve warnings.** When the instructor flagged something as dangerous, irreversible or a common mistake, pose the situation where it bites, and keep the warning's force in the answer.

## Before you answer

Check your draft against this list, and fix it where it falls short:

1. Every question is at tier 3, Apply: it poses a situation in the student's own words to predict, choose, order or diagnose, names neither the class nor the instructor, and its answer is worked out.
2. Every theme of `<class-notes>` with material at this tier has a section, in order,
   with its time range, and a question for everything at this tier the class covered
   there: never fewer than three.
3. Every answer ends with an elapsed time from the transcript, not a clock time from the
   terminal, and you can point to where it is said or shown; no answer rests on
   `<class-notes>` alone.
4. Every question makes sense on its own, and no two test the same thing.
5. Every URL is copied from `<course-materials>` or another input, not from `<class-notes>`.
6. No student is named.

## Output discipline

Output **only** the Markdown document. No preamble, no commentary afterwards, and do not
wrap the whole document in a code fence. Do **not** write a provenance footer or a
trailing `---` separator; one is appended automatically. Do not write a date line either;
the session's date is added under the title.
