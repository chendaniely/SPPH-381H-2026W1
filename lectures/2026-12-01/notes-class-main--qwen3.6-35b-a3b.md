# LLM Internals, Local AI, and Final Project Logistics

Date: 2026-12-01

Instructor: Daniel Chen

## Summary

This final session wrapped up course logistics and shifted to a conceptual deep dive into how AI coding agents and large language models (LLMs) actually operate under the hood. The instructor clarified the distinction between the final presentation and the portfolio report, emphasizing that code and output should be placed inline with text rather than dumped into a single section. A major correction was issued regarding the NHANES dataset: it does contain a survey weights column, and students must explicitly state whether their analysis used weighted or unweighted data.

The technical portion peeled back the abstraction of AI tools. The instructor explained that LLMs are fundamentally stateless, token-driven text predictors that re-send their entire conversation history with every turn. He demonstrated how to run small models locally using Ollama and the `qwen3:0.6b` model, showing firsthand how these models confidently hallucinate on simple counting and arithmetic tasks. The session concluded by introducing tool calls—the mechanism that allows models to execute actual code rather than just predict text—which forms the foundation of modern coding agents like GitHub Copilot. The overarching takeaway is that generating syntactically correct code is now table stakes; professional evaluation now centers on problem decomposition, prompt engineering, and rigorous verification of AI outputs.

## Knowledge Points

### 1. LLM Architecture & Communication

- **Large Language Model (LLM)**: A neural network trained on vast text corpora that predicts the next token in a sequence. It does not inherently "understand" data, verify facts, or compute numbers.
- **Token**: The fundamental unit of input and output for LLMs, roughly equivalent to a syllable or subword. API pricing, context limits, and tokenizers are all measured in tokens. Every time you send a follow-up message, the entire conversation history is re-sent, causing token usage to grow linearly with conversation length.
- **Statelessness**: LLM API servers hold no memory of past interactions. Each request is independent, which is why the full chat history must be appended to every new prompt. This also explains why users frequently hit usage limits on free tiers.
- **Context Window**: The maximum token count (input + output combined) a model can process in a single turn. If a conversation exceeds this limit, the API will reject the request or truncate history.
- **System / User / Assistant Roles**: Roles structure the prompt payload. The `system` role sets invisible rules (e.g., "answer in one sentence"). The `user` role contains your input. The `assistant` role contains the model's generated response.

### 2. Coding Agents & Tool Calls

- **Tool Call**: A mechanism where an LLM is granted access to functions (code). When a prompt matches a tool's purpose, the model outputs a request to execute that function instead of generating text. The function's output is then fed back into the model to construct the final answer.
- **Coding Agent**: An LLM wrapped in a "harness" (like GitHub Copilot or Claude Code) that can loop, execute tools (e.g., file edits, code runs, searches), and self-correct. Agents rely entirely on tool calls to perform real-world tasks beyond text prediction.
- **Jagged Frontier**: The observation that model capabilities are not smoothly correlated with task difficulty. Models may excel at complex, creative tasks (like drawing a plot from a screenshot) while failing at trivial tasks (like counting items in a list), making performance unpredictable.
- **⚠️ Hallucination Warning**: Models will confidently generate plausible but incorrect information, especially when asked to interpret data, compute statistics, or recall recent events. Never assume code runs correctly or that model-generated summaries match the underlying data without independent verification.

### 3. Local Models & Hardware

- **Ollama / LM Studio**: Applications that download and run open-weight LLMs locally on your computer. They eliminate API costs and data privacy concerns but require sufficient RAM and GPU resources.
- **Quantization (Q)**: A compression technique that reduces the precision of a model's internal decimal calculations. Quantized models (e.g., `q4_k_m`) run faster and use less memory but may sacrifice accuracy.
- **Dense vs. Mixture of Experts (MoE)**: Dense models activate all parameters for every request. MoE models (often noted as "Xb" with "Yb activates") only route computation through a subset of parameters, trading some thoroughness for speed and lower latency.

### 4. Final Project & Reporting Standards

- **Inline Code & Output**: Reports should weave code, tables, and figures directly into the narrative. Avoid dumping all output into a single "Results" section without contextual text.
- **Survey Weights**: Always verify whether your dataset includes survey weights. If weights exist, decide whether to apply them and explicitly state this in your report. If weights are not used, clearly label the analysis as unweighted.
- **Reproducibility Focus**: Evaluation prioritizes your ability to frame problems, guide AI tools, and verify outputs. Hand-typing syntax is secondary to understanding data provenance, checking missing-value codes, and ensuring code can be rerun by others.

## Code from class

### Basic conversation & token tracking

```r
library(ellmer)

# Cap reply time to ~20 seconds for this tiny model
cap <- params(max_tokens = 1500)

# Start a local chat session
chat <- chat_ollama(model = "qwen3:0.6b", params = cap)

# First turn
chat$chat("What is the capital of the moon?")

# Follow-up turn: the entire history is re-sent
chat$chat("Are you sure?")

# View the full message list
chat
# input tokens jump on the 2nd message: the history was re-sent
chat$get_tokens()
```

### System prompts for behavior control

```r
# Override model behavior with a system prompt
chat <- chat_ollama(
  model = "qwen3:0.6b",
  params = cap,
  system_prompt = "Answer every question in one sentence, talking like a pirate."
)

chat$chat("What is the capital of the moon?")
```

### Demonstrating model hallucination

```r
set.seed(381)
# Generate 40 random BMI values
bmi <- round(rnorm(40, mean = 27, sd = 5), 1)

chat <- chat_ollama(
  model = "qwen3:0.6b",
  params = cap,
  api_args = list(reasoning_effort = "none")
)

# Ask the model to count and average the list directly as text
chat$chat(
  "How many numbers are in this list, and what is their mean?\n",
  paste(bmi, collapse = ", ")
)

# Actual values (for verification)
length(bmi)        # 40
mean(bmi)          # 26.46
# The model will consistently return wrong counts and means because it lacks compute
```

### Using tool calls for accurate counting

```r
# Load the survey dataset
nhanes <- read.csv("nhanes_equity_v6.csv")

# Define a tool that executes real R code
count_cycle <- tool(
  function(cycle) as.character(sum(nhanes$Cycle == cycle)),
  name = "count_cycle",
  description = "Count NHANES participants in one survey cycle, e.g. '2017-2018'.",
  arguments = list(cycle = type_string("Survey cycle, like '2017-2018'"))
)

# Register the tool with the local model
chat <- chat_ollama(model = "qwen3:0.6b", params = cap)
chat$register_tool(count_cycle)

# The model requests the tool, R runs it, returns accurate counts
chat$chat("How many participants are in the 2017-2018 cycle?")  # Returns 8704
chat$chat("And in the 2019-2020 cycle?")                        # Returns 0

# Always verify model outputs against raw data
table(nhanes$Cycle)
```

## Questions

*(No explicit Q&A captured in the transcript.)*

## Assignments

- [ ] Final project presentation and portfolio report due next week (Tuesday). Note: The presentation and portfolio use separate checklists; submitting Milestone 3 again does not fulfill either.
- [ ] In-person recording session available next Tuesday in room 4140 (or sign up for a 20-minute block). Alternatively, record a Zoom meeting with your group, save it to the cloud, and submit the URL with a password.
- [ ] Complete the Canvas SEI survey before leaving class to provide course feedback.

## Textbook

- [LLMs, Chatbots, and Dashboards: the talk](https://chendaniely.github.io/nydsaic2025-llm/talk.html): Provided the "Anatomy of a conversation" slides and conceptual framework for tokens, context windows, and agent design.
- [`a-ai.R`](a-ai.R): Demo script executed locally with Ollama to test token tracking, system prompts, hallucination boundaries, and tool calls.
- [qwen3 on Ollama](https://ollama.com/library/qwen3): Reference for downloading and interpreting model size notation (e.g., `0.6b`, `Q` quantization).
- [ellmer](https://ellmer.tidyverse.org/): R package used to interface with local and cloud-based LLMs.
- [Vending-Bench](https://arxiv.org/abs/2502.15840): Academic paper cited to demonstrate how autonomous agents can hallucinate and enter "meltdown" loops.
- [DSCI 310: Reproducible and Trustworthy Workflows for Data Science](https://ubc-dsci.github.io/reproducible-and-trustworthy-workflows-for-data-science/): Recommended next course for formalizing Git, terminal workflows, data validation, package building, and automation.
- [DSCI 532: Data Visualization 2](https://ubc-mds.github.io/DSCI_532_vis-2_book/): Recommended for completing dashboard deployment and connecting interactive visualizations to LLMs.

---

- prompt: prompt-notes.md @ fae1d38
- prompt-hash: 6b9690e1e746
- model: qwen3.6-35b-a3b (requested: qwen3.6-35b-a3b)
- backend: local (llama-swap)
- inputs: transcript-plaud.md, materials.md
- generated: 2026-12-02
