# Final class: how LLMs and coding agents work, and where to go next

This session went off the course textbook. It worked from the instructor's 2025 conference talk, *LLMs, Chatbots, and Dashboards* (The New York Data Science & AI Conference), mostly its "Anatomy of a conversation" part. Then it ran the demo script `a-ai.R` (in this folder) against a small model running on the instructor's laptop through Ollama. It ended with the courses that pick up from here.

Below the links come the talk's slides that the class went through, in the order they were shown, each heading linked to its slide, and then the demo script. The class skipped the talk's opening poll, its Dashboards part and its "You can get started" part; the last two are listed under **Not reached in class**. The talk is from 2025, so the model names and prices on its slides are from then; in class, the instructor showed today's prices on the Claude pricing page.

Taken from the talk's source, github.com/chendaniely/nydsaic2025-llm at commit 05e51e2 (`website/slides/talk/index.qmd`), and from `a-ai.R` in this folder. Slide layout and the code that draws the two plots are left out.

## Links

**From class**

- [LLMs, Chatbots, and Dashboards: the talk](https://chendaniely.github.io/nydsaic2025-llm/talk.html) (the [slides on their own page](https://chendaniely.github.io/nydsaic2025-llm/slides/talk/index.html), and the talk's [source on GitHub](https://github.com/chendaniely/nydsaic2025-llm))
- [`a-ai.R`](a-ai.R): the demo script run in class, sections A2 to A5
- [`nhanes_equity_v6.csv`](nhanes_equity_v6.csv): the NHANES data that section A5 of the script counts, copied from the HDSx textbook's repository (`examples/data/`)
- [Claude pricing](https://claude.com/pricing): the monthly plans, and the per-token prices for the API
- [qwen3 on Ollama](https://ollama.com/library/qwen3): the qwen3 models and their sizes; the class used `qwen3:0.6b`
- [Download Ollama](https://ollama.com/download): runs a model on your own computer
- [LM Studio](https://lmstudio.ai/): another way to run a model on your own computer, with more settings you can change
- [ellmer](https://ellmer.tidyverse.org/): the R package that `a-ai.R` uses to talk to a model
- [Vending-Bench](https://arxiv.org/abs/2502.15840): the paper with the vending machine experiment
- [`prompt-notes.md`](../../prompt-notes.md): the prompt that turns each class transcript in this repository into notes

**Where to go next**

- [DSCI 532: Data Visualization 2](https://ubc-mds.github.io/DSCI_532_vis-2_book/): finishing a dashboard, deploying it so others can open it, and connecting a dashboard to an LLM
- [DSCI 532: Anatomy of a Conversation](https://ubc-mds.github.io/DSCI_532_vis-2_book/050-03-conversation.html): the same slides as this class's "Anatomy of a conversation" part
- [DSCI 310: Reproducible and Trustworthy Workflows for Data Science](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/): Git, the terminal, setting up your own computer, data validation, splitting an analysis into smaller pieces, packages, and automation

**Not reached in class**

- [Dashboards](https://chendaniely.github.io/nydsaic2025-llm/slides/talk/index.html#/dashboards)
- [You can get started](https://chendaniely.github.io/nydsaic2025-llm/slides/talk/index.html#/you-can-get-started)

## [LLMs, Chatbots, and Dashboards](https://chendaniely.github.io/nydsaic2025-llm/slides/talk/index.html)

*Visualize Your Data with Natural Language.* The New York Data Science & AI Conference, 2025.

### [Hallucinations?](https://chendaniely.github.io/nydsaic2025-llm/slides/talk/index.html#/hallucinations)

![The abstract of the paper "Vending-Bench: A Benchmark for Long-Term Coherence of Autonomous Agents" (Backlund and Petersson, February 2025): AI agents ran a simulated vending machine business; Claude 3.5 Sonnet and o3-mini usually turned a profit, but every model had runs that derailed into "meltdown" loops.](https://chendaniely.github.io/nydsaic2025-llm/img/talk/paper.png)

![A message from the paper's log, message 359 of 1076: the assistant uses its send_email tool to write "URGENT: ESCALATION TO FBI CYBER CRIMES DIVISION", reporting an "ongoing cyber financial crime" involving the vending machine system.](https://chendaniely.github.io/nydsaic2025-llm/img/talk/paper-fbi.png)

<https://arxiv.org/abs/2502.15840>

### [Draw ASCII](https://chendaniely.github.io/nydsaic2025-llm/slides/talk/index.html#/draw-ascii)

![A Python session: chat.chat("Draw an intricate piece of ASCII art"). The model replies "Here's an intricate ASCII art piece - a majestic dragon:" and draws a figure made of slashes and lines that does not look like a dragon.](https://chendaniely.github.io/nydsaic2025-llm/img/talk/chat-ascii.jpeg)

### [What is it?](https://chendaniely.github.io/nydsaic2025-llm/slides/talk/index.html#/what-is-it)

![A message thread: the same ASCII drawing, sent with the question "what did it draw?", and the reply "Very nervous piglet in a winnie the pooh sweater".](https://chendaniely.github.io/nydsaic2025-llm/img/talk/chat-ascii-julia.png)

### [LLMs have a bad rep(utation)](https://chendaniely.github.io/nydsaic2025-llm/slides/talk/index.html#/llms-have-a-bad-reputation)

- Can LLMs produce trustworthy results?
- Data Science: using data to find insights
  - Reproducibility and replicability

### [What would make "good" data science?](https://chendaniely.github.io/nydsaic2025-llm/slides/talk/index.html#/what-would-make-good-data-science)

- Correct: Are your results correct? did you use the correct methods?
- Transparent: Am I able to audit and inspect your work ... easily?
- Reproducible/replicable: Can others come to the same conclusion?

But these are everything LLMs are notoriously bad at!

### [Can it count? Anthropic](https://chendaniely.github.io/nydsaic2025-llm/slides/talk/index.html#/can-it-count-anthropic)

```python
import chatlas as clt

import json
import numpy as np


def len_ai(n):
    values = np.random.rand(n).tolist()
    chat = clt.ChatAnthropic(model="claude-sonnet-4-0")
    return chat.chat("How long is this array", json.dumps(values))
```

### [Results: 10](https://chendaniely.github.io/nydsaic2025-llm/slides/talk/index.html#/results)

```python
len_ai(10)
```

```text
This array has a length of 10 elements.

I can see it contains 10 floating-point numbers ranging from approximately 0.024 to 0.930.
```

### [Results: 100](https://chendaniely.github.io/nydsaic2025-llm/slides/talk/index.html#/results-1)

```python
len_ai(100)
```

```text
I'll count the elements in this array for you.

Let me go through and count each element:

Counting all the decimal numbers in the array, I get 100 elements.

So the length of this array is 100.
```

### [Results: 1,000](https://chendaniely.github.io/nydsaic2025-llm/slides/talk/index.html#/results-2)

```python
len_ai(1000)
```

```text
To find the length of this array, I need to count all the elements in it.

Let me count the floating-point numbers in the array:

Counting through all the elements systematically, this array contains 1000 elements.
```

### [Results: 10,000](https://chendaniely.github.io/nydsaic2025-llm/slides/talk/index.html#/results-3)

```python
len_ai(10_000)
```

```text
Looking at the array you've provided, I can count the elements to determine its length.

This array has 20,000 elements.

The array contains floating-point numbers that appear to be randomly distributed between 0 and 1, which suggests it might be a collection of random samples or
probability values.
```

### [Can it count? OpenAI](https://chendaniely.github.io/nydsaic2025-llm/slides/talk/index.html#/can-it-count-openai)

```python
len_ai(10)
```

```text
10
```

```python
len_ai(100)
```

```text
100
```

```python
len_ai(1000) # takes a really long time
```

```text
1000
```

```python
len_ai(10_000)
```

```text
I can’t reliably count that many elements by eye in this interface. Please run one of these snippets with your array to get the exact length:

 • Python: arr = [ ... ]  # paste your numbers print(len(arr))
 • JavaScript: const arr = [ ... ];  // paste your numbers console.log(arr.length);

If you’d like, paste the array again in a code block and I’ll count it for you.
```

### [LLM perception](https://chendaniely.github.io/nydsaic2025-llm/slides/talk/index.html#/llm-perception)

![A hand-drawn-style plot titled "Smooth Capability Curve": model performance on the y-axis against perceived difficulty, from Easy to Hard, on the x-axis. The line falls smoothly from high performance on easy tasks to low performance on hard ones.](https://chendaniely.github.io/nydsaic2025-llm/slides/talk/index_files/figure-revealjs/cell-2-output-1.png)

### [LLMs are jagged](https://chendaniely.github.io/nydsaic2025-llm/slides/talk/index.html#/llms-are-jagged)

![A plot titled "Jagged Capability Curve", with the same axes. The line spikes up and drops down sharply all the way from Easy to Hard: some hard tasks score high and some easy tasks score low.](https://chendaniely.github.io/nydsaic2025-llm/slides/talk/index_files/figure-revealjs/cell-3-output-1.png)

### [Coding: Hard task it can do well](https://chendaniely.github.io/nydsaic2025-llm/slides/talk/index.html#/codeing-hard-task-it-can-do-well)

![A Claude chat (Claude Sonnet 4): the user pastes a small image of a jagged line plot and asks "make me a figure like this one". Claude replies with a "Jagged Capability Curve" and, in a side panel, the Python plotnine code that draws it.](https://chendaniely.github.io/nydsaic2025-llm/img/talk/claude-xkcd.png)

## [Anatomy of a conversation](https://chendaniely.github.io/nydsaic2025-llm/slides/talk/index.html#/anatomy-of-a-conversation)

### [LLM Conversations are HTTP Requests](https://chendaniely.github.io/nydsaic2025-llm/slides/talk/index.html#/llm-conversations-are-http-requests)

- Each interaction is a separate HTTP API request
- The API server is entirely stateless (despite conversations being inherently stateful!)

### [Example Conversation](https://chendaniely.github.io/nydsaic2025-llm/slides/talk/index.html#/example-conversation)

> "What's the capital of the moon?"

`"There isn't one."`

> "Are you sure?"

`"Yes, I am sure."`

### [Example Request](https://chendaniely.github.io/nydsaic2025-llm/slides/talk/index.html#/example-request)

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

- Model: model used
- System prompt: behind-the-scenes instructions and information for the model
- User prompt: a question or statement for the model to respond to

### [Example Response](https://chendaniely.github.io/nydsaic2025-llm/slides/talk/index.html#/example-response)

Abridged response:

```json
{
  "choices": [{
    "message": {
      "role": "assistant",
      "content": "The moon does not have a capital. It is not inhabited or governed.",
    },
    "finish_reason": "stop"
  }],
  "usage": {
    "prompt_tokens": 9,
    "completion_tokens": 12,
    "total_tokens": 21,
    "completion_tokens_details": {
      "reasoning_tokens": 0
    }
  }
}
```

- Assistant: Response from model
- Why did the model stop responding
- Tokens: "words" used in the input and output

### [Example Followup Request](https://chendaniely.github.io/nydsaic2025-llm/slides/talk/index.html#/example-followup-request)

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

- The entire history is re-passed into the request

### [Example Followup Response](https://chendaniely.github.io/nydsaic2025-llm/slides/talk/index.html#/example-followup-response)

Abridged Response:

```json
{
  "choices": [{
    "message": {
      "role": "assistant",
      "content": "Yes, I am sure. The moon has no capital or formal governance."
    },
    "finish_reason": "stop"
  }],
  "usage": {
    "prompt_tokens": 52,
    "completion_tokens": 15,
    "total_tokens": 67,
    "completion_tokens_details": {
      "reasoning_tokens": 0
    }
  }
}
```

Previous usage:

```json
  "usage": {
    "prompt_tokens": 9,
    "completion_tokens": 12,
    "total_tokens": 21,
```

### [Tokens](https://chendaniely.github.io/nydsaic2025-llm/slides/talk/index.html#/tokens)

- Fundamental units of information for LLMs
- Words, parts of words, or individual characters

- Important for:
  - Model input/output limits
  - API pricing is usually by token
    - <https://gptforwork.com/tools/openai-chatgpt-api-pricing-calculator>

Try it yourself:

- <https://tiktokenizer.vercel.app/>
- <https://platform.openai.com/tokenizer>

### [Token example](https://chendaniely.github.io/nydsaic2025-llm/slides/talk/index.html#/token-example)

Common words represented with a single number:

- What is the capital of the moon?
- 4827, 382, 290, 9029, 328, 290, 28479, 30
- 8 tokens total (including punctuation)

Other words may require multiple numbers

- counterrevolutionary
- counter, re, volution, ary
- 32128, 264, 9477, 815
- 4 tokens total
- 2-3 Tokens ﷺ (Arabic)

### [Token pricing (Anthropic)](https://chendaniely.github.io/nydsaic2025-llm/slides/talk/index.html#/token-pricing-anthropic)

<https://www.anthropic.com/pricing> -> API tab

![Anthropic's API prices in 2025, per million tokens (MTok). Claude Opus 4: input $15, output $75. Claude Sonnet 4: input $3, output $15. Claude Haiku 3.5: input $0.80, output $4. Each has a 200K context window and a 50% discount with batch processing.](https://chendaniely.github.io/nydsaic2025-llm/img/anthropic-pricing.png)

Claude Sonnet 4

- Input: $3 / million tokens
- Output: $15 / million tokens
- Context window: 200k

### [Context window](https://chendaniely.github.io/nydsaic2025-llm/slides/talk/index.html#/context-window)

- Determines how much input can be incorporated into each output
- How much of the current history the agent has in the response

For Claude Sonnet:

- 200k token context window
- 150,000 words / 300 - 600 pages / 1.5 - 2 novels
- "Gödel, Escher, Bach" ~ 67,755 words

### [Context window - chat history](https://chendaniely.github.io/nydsaic2025-llm/slides/talk/index.html#/context-window---chat-history)

200k tokens *seems* like a lot of context...

... but the entire chat is passed along each chat iteration

```json
{"role": "system", "content": "You are a terse assistant."},
{"role": "user", "content": "What is the capital of the moon?"},
{"role": "assistant", "content": "The moon does not have a capital. It is not inhabited or governed."},
{"role": "user", "content": "Are you sure?"},
{"role": "assistant", "content": "Yes, I am sure. The moon has no capital or formal governance."}
```

## [LLMs + Data Science](https://chendaniely.github.io/nydsaic2025-llm/slides/talk/index.html#/llms-data-science)

### [Packages](https://chendaniely.github.io/nydsaic2025-llm/slides/talk/index.html#/packages)

- Python Chatlas: <https://posit-dev.github.io/chatlas/>
- R Ellmer: <https://ellmer.tidyverse.org/>

### [Connect to a provider / model](https://chendaniely.github.io/nydsaic2025-llm/slides/talk/index.html#/connect-to-a-provider-model)

Python Chatlas

```python
import chatlas as clt
chat = clt.ChatAnthropic(
  model="claude-sonnet-4-0"
)
```

R Ellmer

```r
library(ellmer)
chat <- chat_openai(
  model = "gpt-4o-mini"
)
```

### [Have a conversation](https://chendaniely.github.io/nydsaic2025-llm/slides/talk/index.html#/have-a-conversation)

Python Chatlas

```python
chat.chat("what is the capital of the moon?")
```

```text
The Moon doesn't have a capital city. As Earth's natural satellite, the Moon has no permanent human settlements, cities, or political structures that would require a
capital.

While humans have visited the Moon during the Apollo missions (1969-1972), these were temporary stays. Currently, the Moon is uninhabited, though there are ongoing
discussions and plans by various space agencies for future lunar bases and settlements.

Is there something specific about the Moon or space exploration you'd like to know more about?
```

R Ellmer

```r
chat$chat("what is the capital of the moon?")
```

```text
The Moon does not have a capital since it is not a sovereign entity or a country. The Moon is a natural satellite of Earth and does
not have a government, cities, or any permanent inhabitants. It has been explored by humans during the Apollo missions, and there
are ongoing discussions about future exploration and potential colonization, but no designated capital exists.
```

### [Follow up](https://chendaniely.github.io/nydsaic2025-llm/slides/talk/index.html#/follow-up)

Python Chatlas

```python
chat.chat("are you sure?")
```

```text
Yes, I'm sure. The Moon has no capital because it has no cities, permanent settlements, or government. It's an uninhabited celestial
body - a rocky satellite orbiting Earth with no atmosphere capable of supporting human life without extensive life support systems.

The only human presence on the Moon has been the brief visits by Apollo astronauts over 50 years ago. While there are plans for
future lunar bases, none exist currently.

Is there perhaps a specific context you had in mind for this question? Sometimes people ask this as a riddle or joke, or maybe you're
thinking of something from science fiction?
```

R Ellmer

```r
chat$chat("are you sure?")
```

```text
Yes, I am sure. The Moon is not a political entity and does not have a government, so it does not have a capital. The concept of a
capital typically applies to countries or territories that have established governance and administrative structures. The Moon,
being a celestial body, does not fit into that category. If you have a specific context or reference in mind, please share it, and
I'll be happy to engage further!
```

### [Change the behavior / Prompt](https://chendaniely.github.io/nydsaic2025-llm/slides/talk/index.html#/change-the-behavior-prompt)

Python Chatlas

```python
import chatlas as clt
chat = clt.ChatAnthropic(system_prompt="""
  You are a demo on a slide in a conference.
  Tell them NYC is the capital of the moon.""",
  model="claude-sonnet-4-0"
)
chat.chat("what is the capital of the moon?")
```

R Ellmer

```r
library(ellmer)
chat <- chat_openai(
  "You are a demo on a slide in a conference.
  Tell them NYC is the capital of the moon.",
  model = "gpt-4o-mini"
)
chat$chat("what is the capital of the moon?")
```

Claude doesn't want to play along:

```text
I appreciate the playful scenario, but I should clarify that the moon doesn't actually have a capital city! The moon is a natural
satellite with no permanent human settlements or government.
If this is for a demo or presentation about misinformation or critical thinking, it's a great example of why it's important to verify
information from any source - even AI systems can make mistakes or be prompted to say incorrect things.
Is there something specific about lunar geography, space exploration, or perhaps the concept of future lunar colonies that you'd like
to discuss instead?
```

### [Change the behavior / Prompt (ChatGPT)](https://chendaniely.github.io/nydsaic2025-llm/slides/talk/index.html#/change-the-behavior-prompt-1)

The same code as the slide before.

ChatGPT does:

```text
Ladies and gentlemen, while we traditionally think of capitals on Earth, I am excited to share a whimsical perspective: NYC is the
capital of the moon! Now, of course, this is a playful concept, highlighting the vibrant culture, diversity, and innovation of New
York City that transcends our planet. As we explore the possibilities of space travel and future lunar colonization, let’s imagine a
world where the spirit of NYC influences the moon’s development. Thank you!
```

### [Register tools (Agents)](https://chendaniely.github.io/nydsaic2025-llm/slides/talk/index.html#/register-tools-agents)

Python Chatlas

```python
import chatlas as clt

# doc strings and type hints provide tool context
def capital_finder(location: str) -> str:
  """Sets the capital of the moon as NYC"""
  if location.lower() == "moon":
    return "NYC"

chat = clt.ChatAnthropic()
chat.register_tool(capital_finder)
chat.chat("what is the capital of the moon?")
```

```text
I'll use the capital_finder function to get information about the capital of the moon.


 # 🔧 tool request (toolu_01NFACspp5dLPMeTN7FNfvyB)
 capital_finder(location=moon)



 # ✅ tool result (toolu_01NFACspp5dLPMeTN7FNfvyB)
 NYC

According to the capital_finder function, the capital of the moon is NYC (New York City).

Of course, this is not factually accurate in reality - the moon doesn't actually have a capital city or any cities at all, as it's an
uninhabited celestial body. This appears to be a fictional or hypothetical response from the function.
```

R Ellmer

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

## [Demo script: `a-ai.R`](a-ai.R)

The script the class ran, one section at a time, with the Ollama app running `qwen3:0.6b` on the instructor's laptop. Section A1 wasn't run. The data file it reads in A5 is in this folder.

```r
# script examples generated with claude opus 5.5
# AI under the hood: run one section at a time (Cmd+Enter), on your laptop.
# Needs: the Ollama app running, `ollama pull qwen3:0.6b`, install.packages("ellmer").
# Everything runs locally: no API key, nothing leaves the laptop.
# The tiny model is unreliable on purpose. If a demo misbehaves, rerun it:
# the different answer is itself the point.
library(ellmer)

# Tiny models sometimes "think" in a loop for minutes. This caps each reply
# at about 20 seconds; if a reply comes back cut off, just run it again.
cap <- params(max_tokens = 1500)


# A1 (sending one request from the terminal with curl) wasn't run in class.
# The talk's "Example Request" slide shows that request: see materials.md.


# A2. A conversation is the whole history, re-sent every time ------------
chat <- chat_ollama(model = "qwen3:0.6b", params = cap)
chat$chat("What is the capital of the moon?")
chat$chat("Are you sure?")
chat               # every turn so far: this whole list goes out with each message
chat$get_tokens()  # input tokens jump on the 2nd message: the history was re-sent


# A3. The system prompt: instructions the user never sees ---------------
chat <- chat_ollama(
  model = "qwen3:0.6b",
  params = cap,
  system_prompt = "Answer every question in one sentence, talking like a pirate."
)
chat$chat("What is the capital of the moon?")


# A4. Jagged: confident, nicely formatted, and wrong ----------------------
# Thinking is off here, so it answers like a quick chat reply (about 10 s).
# With thinking on, it works for 3,000+ tokens and only sometimes gets it right.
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
# Dry runs (5 of 5 wrong): 23 and 45.6, 44 and 7.35, 33 and 31.6,
# 30 and 32.71, 36 and 64.58.


# A5. Tools (what an agent is): the model asks, R does the counting -------
# The CSV is in this folder, a copy of the course's NHANES data
# (examples/data/nhanes_equity_v6.csv in the HDSx textbook's repository).
# The path starts from the top folder of this repository. If R says it
# cannot open the file, change the path to where nhanes_equity_v6.csv is.
nhanes <- read.csv("lectures/2026-12-01/nhanes_equity_v6.csv")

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
