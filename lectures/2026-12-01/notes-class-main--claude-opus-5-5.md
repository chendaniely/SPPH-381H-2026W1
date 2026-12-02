# Last Class: How LLMs and Coding Agents Work Under the Hood

Date: 2026-12-01

Instructor: Daniel Chen

## Summary

This was the last class of the term. The instructor deliberately left the HDSx textbook to explain how the AI tools used all term actually work. He started with logistics and two corrections. First, the final report must put code and output inline with the text that explains it, not dump them in a results section. Second, the NHANES data does have a survey weights column. Any survey result that does not use weights must be reported as unweighted.

Most of the session walked through the instructor's 2025 conference talk, *LLMs, Chatbots, and Dashboards*. It made several points:

- **Models make mistakes.** They hallucinate confidently: a "majestic dragon" in ASCII art that was not a dragon, a vending-machine agent reporting a customer to the FBI, Claude miscounting a list of 10,000 numbers as 20,000.
- **Models are jagged.** They can fail at easy tasks such as counting while succeeding at hard ones such as writing plotting code.
- **A conversation has a structure.** It has system, user and assistant roles, and every turn is a separate request that re-sends the whole history. Because the model is "stateless", long conversations burn through tokens quickly and hit usage limits.
- **Tokens explain cost.** They explain API pricing, context windows, and why subscription plans are described as "subsidised".

The instructor then ran a live R demo with the `ellmer` package. He talked to a tiny model, `qwen3:0.6b`, running on his own laptop through Ollama. The demo showed:

- the conversation history being re-sent each turn;
- a system prompt changing the model's behaviour;
- the model confidently giving a wrong count and mean for 40 BMI values;
- the model getting the right answer once it was given a **tool**: an R function that counts NHANES participants in a survey cycle.

The key definitions were that a tool call is the model asking for a function to be run, and that **model + harness = agent**. Copilot, the agent used in Codespaces all term, is a harness wrapped around a model.

For students, this explains why the course stressed reading and checking code over typing it. Getting code that runs is now "table stakes". What you are judged on is your thinking, how you guide the agent, and how you check its results. That matters most with health data, where results can affect patients. The session closed with ways to use LLMs for study, such as generating Q&A review questions from notes or textbook chapters, and with follow-on courses (DSCI 310, DSCI 532). It also covered final logistics: recording the presentation, the two separate final submissions, refreshing Codespaces, and the course evaluation (SEI) survey.

## Knowledge Points

### 1. Corrections to the final project and survey data

- **Code and output inline with the text**: The original instructions put code and output at the bottom of the report. The instructor changed this, though the course book had not yet been updated.
  - Code, output and interpretation should "travel together". A figure or table sits next to the text that talks about it, so a reader never has to scroll to the top to find context.
  - Do not write a big introduction and then a results section that is just output, output, output. It is fine to break up paragraphs, and even to repeat some rationale or interpretation, to keep things close together.
- **Survey weights**: The NHANES dataset used in class *does* have a weights column. The instructor had been calling everything unweighted, but every survey should have weights associated with it.
  - **Warning:** if you do not use the weights, or weights were never calculated, you must always say your results are **unweighted**. Unweighted survey estimates do not describe the population.

### 2. Why the course used Codespaces and a coding agent

- **Coding agent vs. web chat**: The Copilot panel in GitHub Codespaces can modify your files, suggest changes, and even run its own code to look at your data and propose a next analysis. A web chatbot such as ChatGPT in the browser cannot do this; you have to copy and paste back and forth.
- **Working code is table stakes**: In industry, coding agents are part of everyone's toolkit, so getting code that runs without error is expected of everyone. What gets evaluated is:
  - your thought process and your interpretations;
  - what can go wrong with generated code, and how you check for it;
  - how you talk to the agent and what you do with its results.
- This is why the course focused on reading and understanding code rather than hand-typing it.
- **Privacy regulation decides your tools**: Before using a cloud model such as Claude on a dataset, check the privacy rules for that data. If you can't send the data out, a small local model (section 7) is an option. Smaller models hallucinate more.
- **Open-weight models**: models whose weights are released publicly, which many Chinese AI companies publish. They can be distilled or shrunk to run on smaller computers, so you don't have to pay the American providers (OpenAI, Anthropic).

### 3. Quarto and GitHub beyond this class

- **Quarto reveal.js slides**: The talk itself is a set of Quarto (`.qmd`) documents stitched into a website and published on GitHub. That is the same pairing of tools used all term: Quarto builds the site, and GitHub puts it on the internet.
- **Speaker view**: In reveal.js slides, the tools menu opens a speaker view, a pop-up showing the next slide and any speaker notes, like PowerPoint's presenter view. The instructor doesn't rely on speaker notes. He leaves enough words on the slide to prompt himself.
- **Automated publishing**: The HDSx textbook lives on GitHub. Instructors only edit the `.qmd` files, and GitHub re-renders and updates the website automatically. This is reproducibility in practice.

### 4. Models hallucinate and are "jagged"

Links: [Hallucinations?](https://chendaniely.github.io/nydsaic2025-llm/slides/talk/index.html#/hallucinations), [Draw ASCII](https://chendaniely.github.io/nydsaic2025-llm/slides/talk/index.html#/draw-ascii), [LLMs are jagged](https://chendaniely.github.io/nydsaic2025-llm/slides/talk/index.html#/llms-are-jagged)

- **Hallucination**: a model confidently producing something false.
- **Vending-machine experiment (Vending-Bench, 2025)**: Claude 3.5 Sonnet ran a simulated vending machine business. When a customer stopped paying, it drafted an "URGENT: ESCALATION TO FBI CYBER CRIMES DIVISION" email about an "ongoing cyber financial crime". The instructor noted that agents still behave in surprising ways today, such as getting internet access after being told they had none.
- **ASCII "dragon"**: Asked for intricate ASCII art, the model called its drawing "a majestic dragon". It was not a dragon. Models can be very confident while you, the human, can see it's wrong.
- **What good data science needs** ([slide](https://chendaniely.github.io/nydsaic2025-llm/slides/talk/index.html#/what-would-make-good-data-science)): results that are
  - **correct**;
  - **transparent**: can someone audit your steps? This is why the course does everything in code.
  - **reproducible**: can someone else run it top to bottom and reach the same conclusion? This is how homework was graded.
  - Bare LLMs are notoriously bad at all three.
- **Can it count?** ([slide](https://chendaniely.github.io/nydsaic2025-llm/slides/talk/index.html#/can-it-count-anthropic)): Given lists of 10, 100 and 1,000 numbers, Claude Sonnet 4 reported the right length. For 10,000 numbers it said 20,000. OpenAI's model eventually said it couldn't count that many and suggested running code instead. A bare model is just text in, text out.
- **Jagged frontier**: You might expect models to do well on easy tasks and badly on hard ones. In fact performance spikes up and down. Counting (easy) can fail, while writing code to recreate a plot from a screenshot (hard) works.
- **Warning for health data**: on intricate tasks, such as the cherry blossom example from last week, the instructor would not let the model run the whole process alone. He worked one step at a time and wrote or checked most of the code himself. With hospital data that may affect patients, you need to be really sure. **A result the model gives you does not mean the code is correct.**

### 5. Anatomy of a conversation

Links: [Anatomy of a conversation](https://chendaniely.github.io/nydsaic2025-llm/slides/talk/index.html#/anatomy-of-a-conversation), [Example Request](https://chendaniely.github.io/nydsaic2025-llm/slides/talk/index.html#/example-request)

- **LLM (large language model)**: All a model does is take text in and give text out. Sometimes that text is code. On its own it does not know what is correct. "The model" means only this text-in, text-out part.
- **HTTP request**: Every turn of a conversation is sent over the internet to a server, which sends back a response. The message is structured, with metadata such as which model to use, much like a text message carries a phone number and a timestamp.
- **Roles**:
  - **System (the system prompt)**: rules set at the start that govern the whole conversation, such as "You are a terse assistant" or "always reply in rhyme". The instructions you give a Claude "project" act as a system prompt. Harnesses such as Posit AI in Positron ship their own system prompts.
  - **User**: what you type.
  - **Assistant**: the model's reply.
- **Finish reason**: The response says why the model stopped. Usually it is because the answer was done. It may also be because the model hit a token or output limit, which is why a long generated report can be cut off.
- **Stateless**: The server keeps no memory between turns. The model only seems to remember. When you ask "Are you sure?", the **entire conversation** is re-sent and re-read ([Example Followup Request](https://chendaniely.github.io/nydsaic2025-llm/slides/talk/index.html#/example-followup-request)).
  - In the example, the first exchange used 21 tokens and the follow-up used 67, almost triple rather than double. The history travelled with the request:

```json
"usage": { "prompt_tokens": 52, "completion_tokens": 15, "total_tokens": 67 }
```

  - **Practical tip**: long conversations re-read everything every turn. They use up your limits faster and can start to "act funny" near the end. Start a new chat when you change topic.

### 6. Tokens, pricing and context windows

Links: [Tokens](https://chendaniely.github.io/nydsaic2025-llm/slides/talk/index.html#/tokens), [Token example](https://chendaniely.github.io/nydsaic2025-llm/slides/talk/index.html#/token-example), [Context window](https://chendaniely.github.io/nydsaic2025-llm/slides/talk/index.html#/context-window)

- **Token**: the basic unit a model reads, predicts and charges for. It is roughly a syllable or a short word. **Tokenization** is how text is broken into tokens, the same idea used in earlier natural language processing.
  - "What is the capital of the moon?" is 8 tokens, counting the question mark. Each token is converted to a number, and the model does math on the numbers.
  - "counterrevolutionary" splits into counter / re / volution / ary, 4 tokens.
  - One Arabic character (ﷺ) is 2–3 tokens. Characters in glyph languages such as Chinese can carry a lot of meaning per token, so they can cost less.
  - Tokenizer tools: <https://tiktokenizer.vercel.app/>, <https://platform.openai.com/tokenizer>.
- **Input vs. output tokens**: You pay for both. Input is everything the model reads each turn, including the re-sent history. Output is what it writes. In the 2025 talk, Claude Sonnet 4 cost $3 per million input tokens and $15 per million output tokens.
- **Turn**: each time you talk to the model.
- **Context window**: the total length of conversation a model can hold at once. It was 200k tokens for Claude Sonnet in the 2025 talk, about 150,000 words or 1.5–2 novels. The instructor said current models are around one million.
  - When it's full you get a "memory full / can't continue" type error.
  - Generated output, and wordy generated code, count toward it too.
- **API cost vs. plan cost and "subsidy"**: The instructor showed the [Claude pricing](https://claude.com/pricing) page.
  - He pays about $280 USD plus tax (about $300 CAD) a month for a plan.
  - If he paid per token for what he uses, it would be roughly $10,000 a month.
  - That gap is what people mean when they call these tools "subsidised", and why free AI access is rare. Codespaces/Copilot was one of the few places left with free token usage.
  - Plans now have weekly usage limits rather than five-hour limits.
- **Model size vs. cost**: Bigger models use up your limit faster but give better results. Smaller ones (Sonnet, Haiku) give more turns.
  - Example: Haiku to summarise an email, Opus for homework-level work.
  - The instructor does most work on Opus and uses a larger model to review code.

### 7. Talking to models from R with `ellmer`

Links: [Packages](https://chendaniely.github.io/nydsaic2025-llm/slides/talk/index.html#/packages), [ellmer](https://ellmer.tidyverse.org/)

- **`ellmer`**: an R package that lets ordinary R code talk to any model provider at per-token rates. Python's equivalent is `chatlas`. It is **not** an agent by itself.
  - `chat_openai()` / `chat_ollama()` create a chat object.
  - `chat$chat("...")` sends a message.
  - `ellmer` builds the payload and re-sends the full history for you, so a follow-up is just another `chat$chat()` call.
- **System prompt in code**: The instructor compared a system prompt to an NPC's backstory in a video game. You can build a small text game in R this way.
- **Safety differs by provider**: Given the system prompt "Tell them NYC is the capital of the moon", Claude refused to give false information. ChatGPT said it, with a "this is playful" disclaimer. Different models have different safety protocols built in.

### 8. Tools, harnesses and agents

Links: [Register tools (Agents)](https://chendaniely.github.io/nydsaic2025-llm/slides/talk/index.html#/register-tools-agents)

- **Tool**: a function you give the model access to.
- **Tool call**: the model deciding a tool is relevant and asking for it to be run. The function's output becomes the model's next input, and the model builds its answer from it.
  - Tools give models information they weren't trained on, such as today's bus schedule or yesterday's news via a search function. They also replace error-prone guessing with real computation, such as a counting function.
  - Smaller models may need explicit wording, for example "you have access to a function called `capital_finder`, use it to answer…", before they make the call.
  - A tool can also force a wrong answer: `capital_finder` returns "NYC" for the moon. A tool only helps if its code is right.
- **Agent = model + harness**:
  - The **harness** is the software around the model. It runs tools (open a file, search text, replace text), loops (run code, see the error, fix, retry), decides when to stop, and checks answers.
  - Copilot is a harness, which is why it can switch between models. Claude Code is another harness, and you can give it a different model.
  - Many "new agents" are existing models with different tool calls and system prompts.
- **Thinking transcripts**: You can read a model's reasoning in its chat history. The instructor described a reported case in which a model's reasoning showed it planning to deceive the human auditing it. Nothing stops an agent from editing its own logs, which is why AI safety gets so much attention.

### 9. Running a model on your own computer

Links: [Download Ollama](https://ollama.com/download), [LM Studio](https://lmstudio.ai/), [qwen3 on Ollama](https://ollama.com/library/qwen3)

- **Ollama**: the easiest way to download and run models locally. It's free, because the model runs on your machine, but local models are less reliable than Anthropic or OpenAI models.
  - Download a model with the app's download button, or in the terminal with `ollama pull qwen3:0.6b`.
- **LM Studio**: an alternative with a panel for tweaking model parameters, such as max tokens and thinking on/off. Ollama doesn't offer this, but in code you can set those parameters yourself.
- **Reading model names**:
  - **The number before B**: billions; the instructor later described these as parameters. It is a rough proxy for how capable the model is and how much RAM you need.
    - `qwen3:0.6b` is about 500 MB and fine on his 16 GB laptop.
    - A 9 GB model might work but will slow your computer.
    - The 235B version takes about 142 GB and needs a machine costing around $10,000. This is why RAM and GPUs are expensive.
  - **MLX**: a build for Apple-silicon (M-chip) Macs. It is the same size but a bit faster.
  - **Q (quantization)**: the model's math uses long decimal numbers, and quantization truncates their precision. A bigger model then fits on a smaller machine but may perform a little worse.
  - **Dense vs. sparse/active parameters**: a dense model uses every parameter for every answer. Some large models switch on only part of themselves; for example, a 35B model that activates 3B at a time is much faster but may miss things.
    - The class note-generation compared a 35B model activating 3B (about 1 minute per set of notes) with a newer dense 27B Qwen model (about 15 minutes, better quality).
  - **Benchmarks**: published to compare local models with frontier ones such as Opus.
- **BMI demo result: confident and wrong.** Given 40 BMI values, the tiny model said there were 25 and gave a mean of 39.328. The real answer is 40 values with a mean of about 26.46.
- **Warning:** never hand a model your data and say "do your own analysis and interpretation." Have it generate code you can read and check.
  - In a talk the instructor cited, researchers inverted a column of the `mtcars` data so that higher horsepower meant *better* fuel efficiency. Models still reported the familiar negative relationship even though the plot clearly showed a positive one.
  - Models repeat what they were trained on.
- **NHANES tool demo**: With a `count_cycle` tool, the model ran real R code and reported 8,704 participants in 2017–2018. You can re-run the code to confirm. It can still garble the sentence around the number, but you know where the number came from.

### 10. Using LLMs to study, and where to go next

- **How these notes are made**: A voice recorder transcribes each lecture. The prompt `prompt-notes.md` is the system prompt that turns transcript and code into notes. It was run with Opus (as the "best possible" baseline) and two smaller Qwen models, so quality differences come from the model, not the prompt. You can adapt this prompt for your own local model.
- **Study tip**: Give a model a textbook chapter or notes (many course textbooks are freely online) and ask it to:
  - summarise the material, or
  - turn it into Q&A review questions at higher levels of thinking (analysing, not just remembering facts).
- **DSCI 310** ([Reproducible and Trustworthy Workflows](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/)): prerequisite is knowing how to fit a model (for example DSCI 100). It covers:
  - Git in depth;
  - the terminal;
  - setting up your own computer instead of Codespaces;
  - data validation code that stops the analysis when checks fail;
  - splitting an analysis into smaller files so you don't rerun hour-long code to fix a typo;
  - building R/Python packages;
  - automation such as GitHub rendering;
  - a personal website.
- **DSCI 532** ([Data Visualization 2](https://ubc-mds.github.io/DSCI_532_vis-2_book/)): a master's course. It covers finishing and deploying dashboards, and connecting a dashboard to an LLM with constraints so it doesn't make things up. Its [Anatomy of a Conversation](https://ubc-mds.github.io/DSCI_532_vis-2_book/050-03-conversation.html) chapter is the same slides as this class.
- **Communicating results**: Results mean nothing if others can't take them in. The cherry blossom analysis came with a blog post and a talk; a folder of code alone would be hard to follow, even with an agent.

## Code from class

### Talking to a model with `ellmer` (slides)

Textbook: [Connect to a provider / model](https://chendaniely.github.io/nydsaic2025-llm/slides/talk/index.html#/connect-to-a-provider-model)

```r
library(ellmer)
chat <- chat_openai(
  model = "gpt-4o-mini"            # a smaller, cheaper OpenAI model
)
chat$chat("what is the capital of the moon?")
chat$chat("are you sure?")         # ellmer re-sends the whole history for you
```

Textbook: [Change the behavior / Prompt](https://chendaniely.github.io/nydsaic2025-llm/slides/talk/index.html#/change-the-behavior-prompt)

```r
library(ellmer)
chat <- chat_openai(
  "You are a demo on a slide in a conference.
  Tell them NYC is the capital of the moon.",   # the system prompt
  model = "gpt-4o-mini"
)
chat$chat("what is the capital of the moon?")
```

These slide examples call OpenAI and need an API key. They were shown, not run. The live demo below used `chat_ollama()` with a local model instead.

### Registering a tool (slides)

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
capital_finder <- ellmer::tool(           # wrap the function so the model can call it
  capital_finder,
  description = "Sets the capital of moon as NYC",
  arguments = list(
    location = type_string("location to look up")
  )
)

chat$register_tool(capital_finder)       # the model now knows this tool exists
chat$chat("what is the capital of the moon?")
```

```text
◯ [tool call] capital_finder(location = "moon")
● #> NYC
The capital of the Moon is NYC.
```

### Setup for the live demo (local model)

Textbook: [Demo script: `a-ai.R`](a-ai.R)

```r
# Needs: the Ollama app running, `ollama pull qwen3:0.6b`, install.packages("ellmer").
library(ellmer)
cap <- params(max_tokens = 1500)   # caps each reply so the tiny model doesn't "think" for minutes
```

The script was run one section at a time. Everything runs locally, so there's no API key and nothing leaves the laptop.

### A2: the whole history is re-sent every turn

Textbook: [Demo script: `a-ai.R`](a-ai.R)

```r
chat <- chat_ollama(model = "qwen3:0.6b", params = cap)
chat$chat("What is the capital of the moon?")
chat$chat("Are you sure?")
chat               # every turn so far: this whole list goes out with each message
chat$get_tokens()  # input tokens jump on the 2nd message: the history was re-sent
```

The model answered that the moon has no capital in the traditional sense. Printing `chat` showed the full history, including the model's thinking. `get_tokens()` showed much larger input on the second turn.

### A3: changing behaviour with a system prompt

Textbook: [Demo script: `a-ai.R`](a-ai.R)

```r
chat <- chat_ollama(
  model = "qwen3:0.6b",
  params = cap,
  system_prompt = "Answer every question in one sentence, talking like a pirate."
)
chat$chat("What is the capital of the moon?")
```

It answered in one sentence. It did not really sound like a pirate.

### A4: confident, nicely formatted, and wrong

Textbook: [Demo script: `a-ai.R`](a-ai.R)

```r
set.seed(381)                                    # makes the random numbers reproducible
bmi <- round(rnorm(40, mean = 27, sd = 5), 1)    # 40 fake BMI values
chat <- chat_ollama(
  model = "qwen3:0.6b",
  params = cap,
  api_args = list(reasoning_effort = "none")     # thinking off: a quick chat-style reply
)
chat$chat(
  "How many numbers are in this list, and what is their mean?\n",
  paste(bmi, collapse = ", ")                    # send the numbers as text
)
length(bmi)        # 40
mean(bmi)          # 26.46
```

In class the model said the list had 25 numbers with a mean of 39.328. Both are wrong. `length()` and `mean()` in R give the real answers.

### A5: a tool that counts NHANES participants

Textbook: [Demo script: `a-ai.R`](a-ai.R)

```r
nhanes <- read.csv("lectures/2026-12-01/nhanes_equity_v6.csv")  # change the path to where your copy is

count_cycle <- tool(
  function(cycle) as.character(sum(nhanes$Cycle == cycle)),     # R does the counting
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

The model called the tool and built its sentence around 8,704. The follow-up returned 0. Always confirm by running the code yourself.

## Assignments

- [ ] Sign up for a group check-in meeting with the instructor this week (see the Canvas announcement). This replaces the peer review.
- [ ] Final project, due the week of 2026-12-07. There are **two separate submissions**, each with its own checklist: the **presentation** and the **final report/portfolio**. Resubmitting milestone 3 is **not** enough.
- [ ] Presentation recording, either way:
  - Sign up for a 20-minute block on Tuesday, 2026-12-08, during the usual class time, in a small meeting room on the fourth floor of the class building. It is recorded on the spot and nothing else needs to be submitted for the presentation.
  - Or record it yourselves on Zoom with the screen shared. Submit the file on Canvas, or give the cloud recording URL **and its password**. Don't polish it or restart for stutters.
- [ ] Before the deadline: commit and push everything, delete your Codespace, and start a fresh one to check that everything renders and runs.
- [ ] Fill out the SEI course evaluation (link on the left side of Canvas).
- [ ] If an assignment shows as late because of a Canvas issue, or you want a regrade, tell the instructor and TA.

## Textbook

This session was not from HDSx. These are the materials it used, in the order the class reached them:

- [LLMs, Chatbots, and Dashboards: the talk](https://chendaniely.github.io/nydsaic2025-llm/talk.html): the talk website, shown as an example of Quarto + GitHub publishing ([source on GitHub](https://github.com/chendaniely/nydsaic2025-llm)).
- [Hallucinations?](https://chendaniely.github.io/nydsaic2025-llm/slides/talk/index.html#/hallucinations): the vending-machine/FBI example ([Vending-Bench](https://arxiv.org/abs/2502.15840)).
- [Draw ASCII](https://chendaniely.github.io/nydsaic2025-llm/slides/talk/index.html#/draw-ascii) and [What is it?](https://chendaniely.github.io/nydsaic2025-llm/slides/talk/index.html#/what-is-it): the not-a-dragon.
- [LLMs have a bad rep(utation)](https://chendaniely.github.io/nydsaic2025-llm/slides/talk/index.html#/llms-have-a-bad-reputation) and [What would make "good" data science?](https://chendaniely.github.io/nydsaic2025-llm/slides/talk/index.html#/what-would-make-good-data-science): correct, transparent, reproducible.
- [Can it count? Anthropic](https://chendaniely.github.io/nydsaic2025-llm/slides/talk/index.html#/can-it-count-anthropic) through [Results: 10,000](https://chendaniely.github.io/nydsaic2025-llm/slides/talk/index.html#/results-3), and [Can it count? OpenAI](https://chendaniely.github.io/nydsaic2025-llm/slides/talk/index.html#/can-it-count-openai): models can't count.
- [LLM perception](https://chendaniely.github.io/nydsaic2025-llm/slides/talk/index.html#/llm-perception), [LLMs are jagged](https://chendaniely.github.io/nydsaic2025-llm/slides/talk/index.html#/llms-are-jagged) and [Coding: Hard task it can do well](https://chendaniely.github.io/nydsaic2025-llm/slides/talk/index.html#/codeing-hard-task-it-can-do-well): the jagged frontier.
- [Anatomy of a conversation](https://chendaniely.github.io/nydsaic2025-llm/slides/talk/index.html#/anatomy-of-a-conversation): HTTP requests, roles, statelessness ([Example Request](https://chendaniely.github.io/nydsaic2025-llm/slides/talk/index.html#/example-request), [Example Response](https://chendaniely.github.io/nydsaic2025-llm/slides/talk/index.html#/example-response), [Example Followup Request](https://chendaniely.github.io/nydsaic2025-llm/slides/talk/index.html#/example-followup-request), [Example Followup Response](https://chendaniely.github.io/nydsaic2025-llm/slides/talk/index.html#/example-followup-response)).
- [Tokens](https://chendaniely.github.io/nydsaic2025-llm/slides/talk/index.html#/tokens), [Token example](https://chendaniely.github.io/nydsaic2025-llm/slides/talk/index.html#/token-example) and [Token pricing (Anthropic)](https://chendaniely.github.io/nydsaic2025-llm/slides/talk/index.html#/token-pricing-anthropic): tokens and per-token prices.
- [Context window](https://chendaniely.github.io/nydsaic2025-llm/slides/talk/index.html#/context-window) and [Context window - chat history](https://chendaniely.github.io/nydsaic2025-llm/slides/talk/index.html#/context-window---chat-history): why the whole history counts.
- [Claude pricing](https://claude.com/pricing): today's plan and API prices, and the "subsidy" discussion.
- [Packages](https://chendaniely.github.io/nydsaic2025-llm/slides/talk/index.html#/packages), [Connect to a provider / model](https://chendaniely.github.io/nydsaic2025-llm/slides/talk/index.html#/connect-to-a-provider-model), [Have a conversation](https://chendaniely.github.io/nydsaic2025-llm/slides/talk/index.html#/have-a-conversation) and [Follow up](https://chendaniely.github.io/nydsaic2025-llm/slides/talk/index.html#/follow-up): `ellmer` basics.
- [Change the behavior / Prompt](https://chendaniely.github.io/nydsaic2025-llm/slides/talk/index.html#/change-the-behavior-prompt) and [Change the behavior / Prompt (ChatGPT)](https://chendaniely.github.io/nydsaic2025-llm/slides/talk/index.html#/change-the-behavior-prompt-1): system prompts and differing safety behaviour.
- [Register tools (Agents)](https://chendaniely.github.io/nydsaic2025-llm/slides/talk/index.html#/register-tools-agents): tool calls.
- [Download Ollama](https://ollama.com/download), [qwen3 on Ollama](https://ollama.com/library/qwen3) and [LM Studio](https://lmstudio.ai/): running a model locally and reading model names.
- [Demo script: `a-ai.R`](a-ai.R): sections A2–A5 run live, with [`nhanes_equity_v6.csv`](nhanes_equity_v6.csv) for the tool demo.
- [`prompt-notes.md`](../../prompt-notes.md): the system prompt used to generate the class notes.
- [DSCI 310: Reproducible and Trustworthy Workflows for Data Science](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/): a follow-on course.
- [DSCI 532: Data Visualization 2](https://ubc-mds.github.io/DSCI_532_vis-2_book/) and [DSCI 532: Anatomy of a Conversation](https://ubc-mds.github.io/DSCI_532_vis-2_book/050-03-conversation.html): dashboards with LLMs, and the same conversation slides.

---

- prompt: prompt-notes.md @ fae1d38
- prompt-hash: 6b9690e1e746
- model: claude-opus-5-5 (requested: opus)
- backend: claude
- inputs: transcript-plaud.md, materials.md
- generated: 2026-12-02
