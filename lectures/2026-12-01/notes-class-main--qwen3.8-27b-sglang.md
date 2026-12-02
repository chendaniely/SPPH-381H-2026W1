# Final class: how LLMs, tokens, and coding agents work

Date: 2026-12-01

Instructor: Daniel Chen

## Summary

This was the last session of SPPH 381H, and Daniel Chen deliberately went off the published *HDSx* textbook, saying "this is not in this particular textbook." He opened with end-of-term logistics (group meetings, how to record your presentation, the separate portfolio checklists, a correction to how you should lay out code and output in your report, and a correction about survey weights in the NHANES data). The rest of the class was a talk, worked from his 2025 conference presentation *LLMs, Chatbots, and Dashboards*, that peeled back the hood on how large language models (LLMs) and coding agents actually work, rather than on a tidyverse exercise.

The core idea: the "model" is a text-in/text-out large language model that is, on its own, quite bad at getting things right. Every turn of a chat is a separate HTTP request to a stateless server that re-sends the entire conversation history, which is why you burn tokens fast and hit usage limits, and why models are "jagged" (great at some hard tasks like writing a plot, bad at things as simple as counting a list). He then separated the *model* from the *harness* (the agent wrapper such as Copilot or Claude Code) that adds tools, tool calls, and the loops that let the system run and check its own code — model plus harness equals agent. Tool calls (giving the model a function it can run) are the main mechanism that stops it from hallucinating.

The live demo ran the script `a-ai.R` against a tiny local model, `qwen3:0.6b`, through Ollama and the `ellmer` package, so nothing left the laptop and nothing was billed. It showed a conversation, a system prompt, a confidently worded but wrong count of a list of 40 numbers (the model said 25), and a `tool` that did the counting in real R on the class NHANES data. The through-line he kept returning to: getting code that runs is now table stakes; what you are judged on is whether you can read the generated code, understand the thought process, and check that the result is actually correct — "just because code runs doesn't mean it is correct." He closed by pointing to follow-on courses (DSCI 310, DSCI 532) and the auto-generated lecture-notes repository behind this course.

## Knowledge Points

### 1. End-of-term logistics and report corrections

- **Report layout correction**: The original brief said to write the code and dump the output at the bottom of the report. That is no longer the requirement. Put the code and its output *in line* with the surrounding text so that, for any one result, the text, the code, and the caption/output are roughly next to each other and you don't have to scroll to the top to understand a figure. It is fine to break a paragraph up so a table or figure isn't "floating there on its own," and it is fine to duplicate a bit of rationale or interpretation rather than have one giant introduction followed by a wall of output.
- **Presentation vs. final portfolio**: These are two separate deliverables with two separate checklists. Submitting the milestone-3 report again is *not* the whole submission.
- **Recording the presentation**: Either book a 20-minute in-person block next Tuesday (the 4th-floor conference room of the building) and do it live, or record it yourself — easiest on Zoom (join, share your screen, hit record), then upload the saved file to Canvas or give the cloud-recording URL *and* the password. Don't try to make it a polished YouTube video; a stutter or a second take is fine, you're not restarting the whole thing.
- **Group meetings / M4 review**: The one-on-one group meetings are standing in for the usual peer review; the "review" is the instructor confirming your actual project (due next week) is on track and telling you what to fix right away. Sign up via the announcement if you haven't.
- **Late work**: If an assignment is late or you want a regrade, let the instructor/TA know; he will sort it out with the TA. Most of it feeds into the final presentation anyway.

### 2. Survey weights (a correction to earlier classes)

- **The NHANES data does have a weights column**: Earlier he had been describing the class NHANES dataset as unweighted ("it's not there"), and he corrected himself: the real NHANES dataset *does* carry a weights column.
- **Always report on weights**: For *any* survey data there should be an associated weight. When you report survey data and you are not using a weights column (or weights were never calculated), you must explicitly report it as unweighted. Analysing or reporting survey data without its weights gives you wrong answers about the population — this is a genuine mistake to avoid, not a formality.

### 3. Why the class now focuses on reading and checking code

- **Table stakes**: Because coding agents (Copilot, etc.) are so good, "getting working code" — code that runs without error — is now table stakes; everyone can do it.
- **What is actually assessed**: Your interpretation and thought process; what can go wrong with generated code; and how you check for it. In industry terms, people will hand you an analysis and give you free rein over the agent, then assess how you think through the problem, how you talk to the agent, and what you do with the results — less about the code that gets typed.
- **Read, don't just run**: The emphasis stays on reading, understanding, and guiding code rather than writing it from scratch.
- **Transparency and reproducibility**: Doing everything in code (and Quarto with R / Reveal.js with R) means you can audit the steps, and someone else can run your report top to bottom and reach the same conclusion — that reproducibility is part of how homework is graded.
- **GitHub as a tool**: Anything you don't mind making public can live as a website on GitHub; his talk exists as a Quarto Reveal.js site on GitHub, built from `.qmd` files, with a speaker view and optional speaker notes (which he chooses not to rely on).

### 4. Anatomy of a conversation — see [Anatomy of a conversation](https://chendaniely.github.io/nydsaic2025-llm/slides/talk/index.html#/anatomy-of-a-conversation)

- **HTTP request**: Every interaction with the model is a separate HTTP API request; the API server is entirely *stateless* even though a conversation feels stateful.
- **Roles**: The payload has a `system` role (the system prompt — behind-the-scenes rules, e.g. "You are a terse assistant" or "always reply in rhyme" or "talk like a pirate"), a `user` role (your typed question), and an `assistant` role (the model's response).
- **`finish_reason`**: The response says *why* the model stopped — usually `stop` (it decided it was done) or because it hit an output-token/usage limit. This matters when an agent's reply gets cut off mid-report.
- **Stateless re-sending**: A short exchange — "What is the capital of the moon?" (21 total tokens) then "Are you sure?" — jumps to 67 total tokens on the second turn because the *entire* history is re-passed into the request. The model has no memory; it re-reads everything each turn. This is the main reason you hit usage limits, and why long, windy conversations start to "act funny."
- **Practical tip**: If you've had a long conversation and the next topic is unrelated, start a new chat so the model isn't re-reading a wall of history.

### 5. Tokens and pricing

- **Token**: The fundamental unit of information and of pricing. Think of a token as roughly a syllable. Tokenization splits words up: "What is the capital of the moon?" is 8 tokens (punctuation counts); "counterrevolutionary" is 4 tokens (`counter`, `re`, `volution`, `ary`); the Arabic phrase ﷺ is about 2–3 tokens; dense glyph languages like Chinese are often about one character per token (and so can cost less).
- **Input vs. output tokens**: You are billed separately on input tokens (everything the model re-reads, including the whole history each turn) and output tokens (what it generates). Anthropic's 2025 prices shown in class: Claude Sonnet 4 was $3 / million input tokens and $15 / million output tokens with a 200k-token context window.
- **Context window**: The maximum total length the model can hold per turn. Claude Sonnet's 200k tokens is about 150,000 words / 300–600 pages / 1.5–2 novels ("Gödel, Escher, Bach" is ~67,755 words). Generated text and wordy generated code all count toward it.
- **API cost vs. plan cost, and "subsidy"**: There is a per-token API price and a flat subscription plan cost. His subscription was about $280 USD (~$300 CAD) a month, but the per-token value of what he actually used was about $10,000 a month — that gap is what people mean when they say these models are "subsidized." Limits are now weekly rather than the old five-hour limits.
- **Model size ↔ cost ↔ quality**: Bigger, stronger models (Opus) cost more per turn and burn your weekly allowance faster; smaller ones (Sonnet, then Haiku) give you more turns but weaker answers. Pick the model to the task (Haiku is fine to summarize an email; Opus for harder homework; a top model for a big build).

### 6. Models are "jagged" and unreliable — check everything

- **The counting experiment**: Ask a model to count a list. At 10, 100, and 1,000 it gets it right; at 10,000, the Claude model he used reported *20,000*. The same idea with OpenAI ended with "I can't reliably count that many elements by eye… please run this code." Counting is a deceptively hard task for the raw model.
- **Jagged frontier**: Model capability is not a smooth curve from easy-to-hard. Some genuinely hard tasks (e.g. "here's a screenshot, write the code that draws it") are done well, while some easy ones fail.
- **Confident and wrong**: Asked to "draw an intricate piece of ASCII art," a model cheerfully produced something and called it a "majestic dragon" — it was not a dragon. Models can be very confident in answers that are simply not what you wanted.
- **Vending-Bench** ([paper](https://arxiv.org/abs/2502.15840)): A 2025 experiment where Claude 3.5 Sonnet (and o3-mini) ran a simulated vending-machine business; when someone stopped paying, the agent "freaked out" and drafted an "URGENT: ESCALATION TO FBI CYBER CRIMES DIVISION" email alleging ongoing financial crime. These agent "meltdown" failures are still happening today.
- **Trained on the old answer**: He referenced a demo where Motor Trend car data was flipped so that higher horsepower meant *better* fuel economy; the model, trained on the original "more horsepower → worse mpg" association, reported a negative relationship even though the plot it was shown was positive.
- **The rule**: Don't hand the model "here's all my data, go do your own analysis and interpretation." Use it as a thinking partner; make it run real code; then verify the result yourself. Correct + transparent + reproducible are exactly the things LLMs are notoriously bad at.

### 7. Agents: tools, tool calls, and the harness

- **Tool vs. tool call**: A *tool* is a function; a *tool call* is the model deciding to call that function. You register a function (e.g. `capital_finder(location)` that returns "NYC" when `location == "moon"`), tell the model it exists, and if it deems it relevant it runs the real code, takes the return value as its next input, and composes the final answer.
- **Why tool calls matter**: They feed the model more recent information (a bus schedule, today's news) and are the main guardrail against hallucination — the model stops making things up when it can run code that does.
- **Small models need more prompting**: With a weak local model you may have to say explicitly "you have a function called `capital_finder`, use it to answer this"; a strong model infers it from context. This mirrors the extra prompt text he had to write for the smaller model that generated this course's notes.
- **What Copilot is doing under the hood**: Editing your file is literally a set of tool calls — "open this file," "search for this text," "replace it with this." Agents also add loops: suggest an answer, check it, run the code, and if it errors, try to fix it, looping until the code works.
- **Model + harness = agent**: The *model* just does text in/out. The *harness* (Copilot, Claude Code, Posit AI, …) supplies the tools, decides when to stop, feeds the right tool calls, and judges correctness. You can swap the model under a given harness (an OpenAI model inside the Copilot harness, or a different model inside Claude Code). Many "new agent" products are really the same underlying models with tweaked tool calls and system prompts (e.g. Posit's data-science-focused agent has its own system prompts).

### 8. Running a model locally — Ollama, LM Studio, and `ellmer`

- **Ollama vs. LM Studio**: Both run a model on your own computer. Ollama is the easiest starting point ("here's the model, this is all you get"); LM Studio gives you a panel to fine-tune parameters (max tokens, "thinking" on/off, etc.).
- **Getting a model**: Download Ollama, then pull a model either from the Ollama interface or the terminal with `ollama pull qwen3:0.6b`. The class used `qwen3:0.6b` (see [qwen3 on Ollama](https://ollama.com/library/qwen3)), a ~500 MB model that runs on a 16 GB laptop.
- **Reading model names**:
  - **B** = billion (a proxy for training-data size / model size / "smartness"). `0.6b` ≈ 0.6 billion; a `235B` model took ~142 GB, so you'd need an expensive machine. This drives how much RAM/GPU you need.
  - **Q** = quantization — truncating the decimal precision of the model's math so a bigger model fits in less space at some loss of accuracy.
  - **MLX** = use this build on an Apple M-chip (ARM) Mac for a speed bump.
  - **MoE (mixture of experts)** = a big model that only activates part of its parameters at a time for speed, with a risk it activates the wrong pieces.
- **`ellmer`** (the R package, [docs](https://ellmer.tidyverse.org/)): `chat_ollama(model = "qwen3:0.6b", params = cap)` talks to the local model; `cap <- params(max_tokens = 1500)` caps each reply (~20 s) so a tiny model can't "think" in a loop for minutes; `system_prompt = ...` changes its behaviour; `chat$get_tokens()` shows the input/output token counts (watch the input jump on the second message as the history is re-sent). Everything is local: no API key, nothing leaves the laptop, nothing is billed.
- **Dense vs. MoE in practice**: He noted a dense model (e.g. `qwen3.8:27b`, using all 27 billion parameters) is better but slower (~15 min to generate the lecture notes), whereas an MoE model (e.g. `qwen3.6:35b`, "activates only 3 billion") is a bit weaker but much faster (~1 min).

### 9. Where to go next, and the lecture-notes repository

- **DSCI 310: [Reproducible and Trustworthy Workflows for Data Science](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/)**: Git and the terminal in depth, setting up your own computer (so you don't have to rely on Codespace, though then you need paid Copilot), formal data-validation code, splitting an analysis into smaller files so you don't re-run an hour-long script to fix a typo, building an R/Python package, and automation (e.g. a GitHub pipeline that re-renders the HDSx textbook from its `.qmd` files).
- **[DSCI 532: Data Visualization 2](https://ubc-mds.github.io/DSCI_532_vis-2_book/)** and its [Anatomy of a Conversation](https://ubc-mds.github.io/DSCI_532_vis-2_book/050-03-conversation.html) section: finishing a dashboard, deploying it to the internet, and connecting a dashboard to an LLM with constraints so it doesn't start making stuff up. (The "Anatomy of a conversation" slides taught here are the same ones.)
- **The lecture-notes repo**: Canvas links to a repository holding every lecture transcript plus auto-generated notes. A single system prompt (`prompt-notes.md`, see [its file](../../prompt-notes.md)) is fed the transcript (and, when he typed code in class, the code), and the output quality then comes down to the LLM — he compared notes from Opus against `qwen3.6:35b` and `qwen3.8:27b`. He also used the same prompt idea to generate review Q&A from the textbook/notes as a study tool.
- **Not covered in class**: The talk's "Dashboards" part and its "You can get started" part were skipped.
- **Course evaluation**: The SEI survey (on the left in Canvas) is the only direct feedback channel, especially since this is a first-run AI-first course — fill it out before leaving.

## Code from class

### Counting: the model that can't count (talk slide, Python)

Textbook: [Can it count? Anthropic](https://chendaniely.github.io/nydsaic2025-llm/slides/talk/index.html#/can-it-count-anthropic)

```python
import chatlas as clt
import json
import numpy as np

def len_ai(n):
    values = np.random.rand(n).tolist()
    chat = clt.ChatAnthropic(model="claude-sonnet-4-0")
    return chat.chat("How long is this array", json.dumps(values))

len_ai(10)      # 10
len_ai(100)     # 100
len_ai(1000)    # 1000
len_ai(10_000)  # reports 20,000 -> wrong
```

The point is not the code but the result: at 10, 100, and 1,000 the model counts correctly, but at 10,000 it confidently says 20,000. He repeated the idea with OpenAI, where `len_ai(10_000)` instead returned "I can't reliably count that many elements by eye… please run one of these snippets." Either way, the raw model is unreliable at a task this simple, which motivates the rest of the class.

### Anatomy of a conversation: roles and token counts (talk slide)

Textbook: [Example Request](https://chendaniely.github.io/nydsaic2025-llm/slides/talk/index.html#/example-request)

```bash
curl https://api.openai.com/v1/chat/completions \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer $OPENAI_API_KEY" \
  -d '{
    "model": "gpt-4.1",
    "messages": [
        {"role": "system", "content": "You are a terse assistant."},
        {"role": "user", "content": "What is the capital of the moon?"}
    ]
}'
```

```json
{
  "choices": [{
    "message": {
      "role": "assistant",
      "content": "The moon does not have a capital. It is not inhabited or governed."
    },
    "finish_reason": "stop"
  }],
  "usage": {
    "prompt_tokens": 9,
    "completion_tokens": 12,
    "total_tokens": 21
  }
}
```

The first turn costs 21 tokens total. Now the follow-up, as sent on the wire — note that the whole previous history travels along with it:

```bash
curl https://api.openai.com/v1/chat/completions \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer $OPENAI_API_KEY" \
  -d '{
    "model": "gpt-4.1",
    "messages": [
      {"role": "system", "content": "You are a terse assistant."},
      {"role": "user", "content": "What is the capital of the moon?"},
      {"role": "assistant", "content": "The moon does not have a capital. It is not inhabited or governed."},
      {"role": "user", "content": "Are you sure?"}
    ]
}'
```

```json
"usage": {
    "prompt_tokens": 52,
    "completion_tokens": 15,
    "total_tokens": 67
}
```

This is the [Example Followup](https://chendaniely.github.io/nydsaic2025-llm/slides/talk/index.html#/example-followup-request) pair. The token total jumps from 21 to 67 even though you only added "Are you sure?", because the server is stateless and re-reads the entire conversation every turn. That re-reading is why token usage grows fast and why starting a new chat for an unrelated topic saves tokens.

### Talking to a model from code (`ellmer` / `chatlas`)

Textbook: [Connect to a provider / model](https://chendaniely.github.io/nydsaic2025-llm/slides/talk/index.html#/connect-to-a-provider-model)

```r
library(ellmer)
chat <- chat_openai(model = "gpt-4o-mini")
chat$chat("what is the capital of the moon?")   # have a conversation
chat$chat("are you sure?")                      # follow up
```

The model just returns text; the `ellmer` package builds the payload for you, including re-sending the whole history on the follow-up, so you only write the next question. The equivalent Python uses `chatlas`: `chat = clt.ChatAnthropic(model="claude-sonnet-4-0")` then `chat.chat("what is the capital of the moon?")`.

### Changing behaviour with a system prompt

Textbook: [Change the behavior / Prompt](https://chendaniely.github.io/nydsaic2025-llm/slides/talk/index.html#/change-the-behavior-prompt)

```r
library(ellmer)
chat <- chat_openai(
  "You are a demo on a slide in a conference.
  Tell them NYC is the capital of the moon.",
  model = "gpt-4o-mini"
)
chat$chat("what is the capital of the moon?")
```

The system prompt is the behind-the-scenes rule the model follows. Provider safety behaviour differs: Claude pushed back and refused to say NYC (citing that it shouldn't give false information), whereas the same prompt to ChatGPT obliged, saying "NYC is the capital of the moon" with a playful disclaimer. Having access to several models is useful partly for these differences.

### Tools / tool calls: `capital_finder`

Textbook: [Register tools (Agents)](https://chendaniely.github.io/nydsaic2025-llm/slides/talk/index.html#/register-tools-agents)

```r
library(ellmer)
chat <- chat_openai()

#' Sets the capital of the moon as NYC
capital_finder <- function(location) {
  if (location == "moon") {
    return("NYC")
  }
}
capital_finder <- ellmer::tool(
  capital_finder,
  description = "Sets the capital of moon as NYC",
  arguments = list(
    location = type_string("location to look up")
  )
)

chat$register_tool(capital_finder)
chat$chat("what is the capital of the moon?")
```

```text
◯ [tool call] capital_finder(location = "moon")
● #> NYC
The capital of the Moon is NYC.
```

A tool is a function; a tool call is the model choosing to run it. The model sees that a `capital_finder` function exists, calls it with `location = "moon"`, receives `"NYC"` from the real code, and then writes the answer. This is the mechanism that grounds the model in actual code (and, by extension, in recent data like a search or a bus schedule) instead of letting it hallucinate.

### The live demo: a local Ollama model that can't count (`a-ai.R`, A2–A4)

Textbook: [`a-ai.R`](a-ai.R)

```r
library(ellmer)

# cap each reply so the tiny model can't "think" for minutes (~20 s per reply)
cap <- params(max_tokens = 1500)

# A2. A conversation is the whole history, re-sent every time
chat <- chat_ollama(model = "qwen3:0.6b", params = cap)
chat$chat("What is the capital of the moon?")
chat$chat("Are you sure?")
chat               # every turn so far: this whole list goes out with each message
chat$get_tokens()  # input tokens jump on the 2nd message: the history was re-sent

# A3. The system prompt: instructions the user never sees
chat <- chat_ollama(
  model = "qwen3:0.6b",
  params = cap,
  system_prompt = "Answer every question in one sentence, talking like a pirate."
)
chat$chat("What is the capital of the moon?")

# A4. Jagged: confident, nicely formatted, and wrong
# thinking is off here so it answers like a quick chat reply (~10 s)
set.seed(381)
bmi <- round(rnorm(40, mean = 27, sd = 5), 1)
chat <- chat_ollama(
  model = "qwen3:0.6b",
  params = cap,
  api_args = list(reasoning_effort = "none")
)
chat$chat(
  "How many numbers are in this list, and what is their mean?\n",
  paste(bmi, collapse = ", ")
)
length(bmi)        # 40
mean(bmi)          # 26.46
```

Run live against `qwen3:0.6b` on the instructor's laptop (local, no API key, nothing billed). A2 shows the stateless history and the input-token jump; A3 shows a system prompt shaping the answer (it gave a one-sentence reply, only marginally "pirate"); A4 is the jagged lesson. Asked to count and average the 40-number `bmi` list, the tiny model reported 25 numbers and a mean of 39.328 — the true values are `length(bmi)` = 40 and `mean(bmi)` = 26.46. The script notes 5 of 5 dry runs were wrong, and that with "thinking" turned on it churns for 3,000+ tokens and only sometimes gets it right.

### Giving the model a tool: counting NHANES (`a-ai.R`, A5)

Textbook: [`a-ai.R`](a-ai.R)

```r
nhanes <- read.csv("lectures/2026-12-01/nhanes_equity_v6.csv")  # adjust the path if R can't find the file

count_cycle <- tool(
  function(cycle) as.character(sum(nhanes$Cycle == cycle)),
  name = "count_cycle",
  description = "Count NHANES participants in one survey cycle, e.g. '2017-2018'.",
  arguments = list(cycle = type_string("Survey cycle, like '2017-2018'"))
)

chat <- chat_ollama(model = "qwen3:0.6b", params = cap)
chat$register_tool(count_cycle)
chat$chat("How many participants are in the 2017-2018 cycle?")  # 8704, from R
chat$chat("And in the 2019-2020 cycle?")                        # 0: the COVID gap
table(nhanes$Cycle)  # check it yourself; the "why" (COVID) is still your job
```

This is the pattern the course is built on: instead of letting the model guess, you hand it a `tool` (`count_cycle`) that runs real R code on the class NHANES data (`nhanes_equity_v6.csv`, a copy of the textbook's `examples/data/` file). The model requested the tool call, got `8704` for the 2017–2018 cycle and `0` for 2019–2020, and only then composed a human sentence around those numbers. You still confirm with `table(nhanes$Cycle)` — the code makes the number trustworthy, but explaining *why* (the 2019–2020 gap) is still your job.

### What went wrong live

- **The tiny model miscounted (on purpose)**: On the 40-number BMI list, `qwen3:0.6b` answered 25 numbers and a mean of 39.328; the real answer is 40 and 26.46 (the script's own `length(bmi)` / `mean(bmi)`), and its dry runs were 5 of 5 wrong. This was the intended "jagged" demo — a confident, cleanly worded answer that is simply wrong — which is exactly why you must verify generated results against real R code rather than trust a result that ran.
- **Small models stall "thinking"**: A tiny local model can sit and "think" for minutes, so the script caps every reply with `params(max_tokens = 1500)`; if a reply comes back cut off, you just run it again.
- **Tools need prompting on weak models**: The `count_cycle` tool only fires if the model knows to use it; with a small model you may have to name the function explicitly in the prompt, whereas a stronger model infers it from context.

## Assignments

- [ ] **Final presentation + final portfolio** (two separate checklists — not just resubmitting milestone 3). Due next week, the week of 2026-12-07 (finals week).
- [ ] **Record the presentation**: sign up for a 20-minute in-person block next Tuesday, 2026-12-08 (4th-floor conference room), or self-record on Zoom and upload the file to Canvas / provide the cloud URL *and* password.
- [ ] **Sign up for your group meeting** if you haven't (via the announcement); it's standing in for peer review / the M4 check.
- [ ] **Fill out the course evaluation (SEI) survey** in Canvas before leaving (2026-12-01).
- [ ] **Check your Codespace**: if you deleted it, make sure everything is committed and pushed, start a fresh one, and confirm your report still renders before the deadline.
- [ ] **Notify the instructor/TA** if an earlier assignment is late or you'd like a regrade.
- [ ] **Reformat your report** so code and output sit in line with the surrounding text, not dumped all together in one results block.

## Textbook

- [LLMs, Chatbots, and Dashboards: the talk](https://chendaniely.github.io/nydsaic2025-llm/talk.html) (source on [GitHub](https://github.com/chendaniely/nydsaic2025-llm)): the off-script source for the whole session; its Quarto Reveal.js site and `.qmd` structure set up the "share your analysis on the internet" point.
- [Hallucinations?](https://chendaniely.github.io/nydsaic2025-llm/slides/talk/index.html#/hallucinations): the Vending-Bench paper and the "escalation to the FBI" log, for why agents need guardrails.
- [Draw ASCII](https://chendaniely.github.io/nydsaic2025-llm/slides/talk/index.html#/draw-ascii) and [What is it?](https://chendaniely.github.io/nydsaic2025-llm/slides/talk/index.html#/what-is-it): the confident-but-wrong "dragon," showing models can be confident and wrong.
- [LLMs have a bad rep(utation)](https://chendaniely.github.io/nydsaic2025-llm/slides/talk/index.html#/llms-have-a-bad-reputation) and [What would make "good" data science?](https://chendaniely.github.io/nydsaic2025-llm/slides/talk/index.html#/what-would-make-good-data-science): correct / transparent / reproducible, and that LLMs are bad at exactly these.
- [Can it count? Anthropic](https://chendaniely.github.io/nydsaic2025-llm/slides/talk/index.html#/can-it-count-anthropic) and [Can it count? OpenAI](https://chendaniely.github.io/nydsaic2025-llm/slides/talk/index.html#/can-it-count-openai): the counting experiment (10 → 10,000 → 20,000; OpenAI's "I can't reliably count").
- [LLM perception](https://chendaniely.github.io/nydsaic2025-llm/slides/talk/index.html#/llm-perception), [LLMs are jagged](https://chendaniely.github.io/nydsaic2025-llm/slides/talk/index.html#/llms-are-jagged), and [Coding: Hard task it can do well](https://chendaniely.github.io/nydsaic2025-llm/slides/talk/index.html#/codeing-hard-task-it-can-do-well): the jagged frontier.
- [Anatomy of a conversation](https://chendaniely.github.io/nydsaic2025-llm/slides/talk/index.html#/anatomy-of-a-conversation) (with [Example Request](https://chendaniely.github.io/nydsaic2025-llm/slides/talk/index.html#/example-request), [Example Response](https://chendaniely.github.io/nydsaic2025-llm/slides/talk/index.html#/example-response), [Example Followup Request](https://chendaniely.github.io/nydsaic2025-llm/slides/talk/index.html#/example-followup-request), [Example Followup Response](https://chendaniely.github.io/nydsaic2025-llm/slides/talk/index.html#/example-followup-response), [Tokens](https://chendaniely.github.io/nydsaic2025-llm/slides/talk/index.html#/tokens), and [Context window](https://chendaniely.github.io/nydsaic2025-llm/slides/talk/index.html#/context-window)): HTTP requests, roles, stateless re-sending, and token counting.
- [Token pricing (Anthropic)](https://chendaniely.github.io/nydsaic2025-llm/slides/talk/index.html#/token-pricing-anthropic) and [Claude pricing](https://claude.com/pricing): per-token prices used to explain the "subsidy" between API cost and plan cost.
- [Packages](https://chendaniely.github.io/nydsaic2025-llm/slides/talk/index.html#/packages), [Connect to a provider / model](https://chendaniely.github.io/nydsaic2025-llm/slides/talk/index.html#/connect-to-a-provider-model), [Have a conversation](https://chendaniely.github.io/nydsaic2025-llm/slides/talk/index.html#/have-a-conversation), and [Follow up](https://chendaniely.github.io/nydsaic2025-llm/slides/talk/index.html#/follow-up): the `ellmer` (R) and `chatlas` (Python) conversation code.
- [Change the behavior / Prompt](https://chendaniely.github.io/nydsaic2025-llm/slides/talk/index.html#/change-the-behavior-prompt) and [Change the behavior / Prompt (ChatGPT)](https://chendaniely.github.io/nydsaic2025-llm/slides/talk/index.html#/change-the-behavior-prompt-1): system prompts, and how Claude refuses while ChatGPT complies.
- [Register tools (Agents)](https://chendaniely.github.io/nydsaic2025-llm/slides/talk/index.html#/register-tools-agents): the `capital_finder` tool and what a tool call is.
- [`a-ai.R`](a-ai.R) and [`nhanes_equity_v6.csv`](nhanes_equity_v6.csv): the live Ollama demo (sections A2–A5) run against `qwen3:0.6b`, including the NHANES `count_cycle` tool.
- [qwen3 on Ollama](https://ollama.com/library/qwen3), [Download Ollama](https://ollama.com/download), and [LM Studio](https://lmstudio.ai/): choosing and running a local model, and reading the B / Q / MLX / MoE naming.
- [ellmer](https://ellmer.tidyverse.org/): the R package used throughout the demo to talk to a model.
- [`prompt-notes.md`](../../prompt-notes.md): the system prompt that turns each class transcript into notes, and the multi-model lecture-notes repository.
- [DSCI 310: Reproducible and Trustworthy Workflows for Data Science](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/): where to go next — Git, the terminal, your own computer, data validation, splitting analyses, packages, and automation.
- [DSCI 532: Data Visualization 2](https://ubc-mds.github.io/DSCI_532_vis-2_book/) and its [Anatomy of a Conversation](https://ubc-mds.github.io/DSCI_532_vis-2_book/050-03-conversation.html) section: finishing and deploying a dashboard, and connecting a dashboard to an LLM.

---

- prompt: prompt-notes.md @ fae1d38
- prompt-hash: 6b9690e1e746
- model: qwen3.8-27b-sglang (requested: qwen3.8-27b-sglang)
- backend: local (SGLang)
- inputs: transcript-plaud.md, materials.md
- generated: 2026-12-02
