# Under the hood of LLMs and coding agents: review questions, tier 4 — Analyze

Date: 2026-12-01

Instructor: Daniel Chen

*Tier 4 of 5: Analyze. Take each one apart yourself before you read the answer; tiers 1 to 3 cover the facts, reasons and steps it relies on.*

## 1. Why the course used Codespaces and a coding agent

*00:07:44–00:12:17*

- **Q:** Set the coding agent in the Codespaces Copilot panel beside ChatGPT in a web browser. Distinguish them on three points: how each reaches your data, how each changes your files, and how the work moves forward. Then relate those differences to what the instructor said you will be assessed on.
    - **A:** The Copilot agent can modify the file you are looking at or suggest changes to it, and it can run its own code to look at the data and suggest a follow-up analysis. With the browser chat you copy and paste back and forth, and it cannot decide to start looking at your data and write its own R or Python code to do so. Because agents now produce running code, getting working code is "table stakes". What is assessed is how you think through the problem, how you talk to the agent, and what you do with the results. That is why the course focused on reading and understanding code rather than hand-typing it. *(00:11:48)*

## 2. A talk as a website: Quarto, Reveal.js and GitHub ([LLMs, Chatbots, and Dashboards](https://chendaniely.github.io/nydsaic2025-llm/slides/talk/index.html))

*00:12:24–00:16:59*

- **Q:** Break down how the instructor's conference talk goes from files on his computer to a public website. Point out what Quarto contributes and what GitHub contributes.
    - **A:** The talk lives in a GitHub repository, like your projects, and every page ends in a `.qmd` file. Several Quarto reports and Reveal.js presentations are stitched together into one site: a workshop, with the talk as a sub-presentation. Quarto creates the website from those files, and GitHub makes it exist on the internet. These are the two tools the class used all term, and this is how they relate. *(00:15:35)*

## 3. Hallucinations: when models do unexpected things ([Hallucinations?](https://chendaniely.github.io/nydsaic2025-llm/slides/talk/index.html#/hallucinations))

*00:16:59–00:21:01*

- **Q:** Trace the chain the instructor drew from the privacy rules on a dataset to the risk of hallucinated answers. What does each link in the chain lead to?
    - **A:** The privacy regulation on your data governs whether you may use a cloud model like Claude at all. If you may not, the option is a smaller model running on your own machine. Hallucinations and incorrect answers become more common the smaller the model is. Open-weight models, many from Chinese AI companies, can be distilled down to fit on smaller computers without paying OpenAI or Anthropic. The cost of that freedom is a model you must check even more carefully. *(00:19:55)*

## 4. What makes "good" data science ([What would make "good" data science?](https://chendaniely.github.io/nydsaic2025-llm/slides/talk/index.html#/what-would-make-good-data-science))

*00:21:01–00:23:24*

- **Q:** Take apart the three criteria for good data science: correct, transparent and reproducible. Relate each one to a practice the class followed. Then point out what the instructor said about models on all three.
    - **A:** Correct means the results and methods are right; the instructor called that table stakes. Transparent is why the class did everything in code, so the steps of processing the data can be seen. Reproducible is why the class used Quarto: graders run a report from top to bottom and hopefully get the same results, so others can reach the same conclusion. Without guardrails around it, the model itself is "really bad" at all three. A result coming back does not mean the code is correct, and with hospital data that may touch a patient "you need to be really sure." *(00:23:08)*

## 5. The model is just text in, text out ([Can it count? Anthropic](https://chendaniely.github.io/nydsaic2025-llm/slides/talk/index.html#/can-it-count-anthropic))

*00:23:24–00:27:31*

- **Q:** Set Claude's and OpenAI's answers side by side for the `len_ai()` lists of 10, 100, 1,000 and 10,000 numbers. Where do the two diverge? What does each answer reveal about a model being only text in and text out? How does the counting result fit the "jagged frontier"?
    - **A:** Both gave the right length up to 1,000. At 10,000, Claude confidently said the array had 20,000 elements. OpenAI said it could not reliably count that many and offered code to run instead. Neither model actually counted: Claude returned plausible text, while OpenAI's text pointed to code that would do the computing. That counting is hard for a model while generating plotting code from a screenshot works well is the jagged frontier: performance does not fall smoothly from easy tasks to hard ones. *(00:26:04)*

## 6. Anatomy of a conversation: HTTP requests and roles ([Anatomy of a conversation](https://chendaniely.github.io/nydsaic2025-llm/slides/talk/index.html#/anatomy-of-a-conversation))

*00:27:44–00:35:00*

- **Q:** Break the "What is the capital of the moon?" exchange into the parts of its request and its response. What does each part contribute?
    - **A:** The request names the model (`"gpt-4.1"`) and carries a list of messages. The `system` message ("You are a terse assistant.") sets rules that govern the whole conversation. The `user` message is the question you typed. The response comes back under the `assistant` role with the model's text. It also carries a `finish_reason`: here `"stop"`, because the model thought the answer was done, but it can also be running out of tokens or hitting a limit. Its `usage` block counts the tokens. *(00:33:56)*

## 7. Tokens, re-sent history and the context window ([Tokens](https://chendaniely.github.io/nydsaic2025-llm/slides/talk/index.html#/tokens))

*00:35:00–00:42:55*

- **Q:** The moon conversation used 21 tokens, and the follow-up "Are you sure?" brought the total to 67 rather than the roughly 42 you might expect. Trace the 67 back through the parts of the follow-up request.
    - **A:** The first response's usage was 9 prompt tokens and 12 completion tokens, which make 21. The follow-up request did not send just "Are you sure?". It re-sent the whole history: the system message, the first user question, the assistant's first answer, and then the new question. That raised the prompt tokens to 52, and with 15 completion tokens the total is 67. The model has no memory, so it rereads everything on each turn. *(00:36:59)*

- **Q:** Relate three things from class to one another: re-sent history, separate prices for input and output tokens, and the context window. How does the relationship lead to the advice to start a new chat?
    - **A:** Every turn rereads the whole conversation, and everything reread counts as input tokens. The talk's Sonnet example priced these at $3 per million, with output at $15 per million. The same growing history, plus wordy generated output and code, fills the context window, the total amount the model can hold. When it is full you get a "memory full" style error. Long conversations therefore cost more, run into usage limits, and make the model "act funny", so starting a new chat saves tokens and often gives better results. *(00:42:34)*

## 8. Subscription plans vs per-token prices: "subsidised" AI

*00:45:31–00:50:30*

- **Q:** Break down the gap between what the instructor pays for Claude (about $280 USD plus tax a month) and what his usage would cost per token (about $10,000 a month). Which pieces of the pricing produce that gap?
    - **A:** There are two ways to pay: the API cost, priced per token, and the plan cost, a monthly subscription. He maxes out his weekly usage limit every week, and across four weeks that usage priced per token comes to about $10,000. The subscription is far cheaper than paying for the same tokens one by one, and that gap is what "subsidy" refers to. Different models use up the limit at different rates: bigger models give better results but use it up faster. He doubts this is sustainable. *(00:47:38)*

## 9. Talking to models from R with ellmer ([Packages](https://chendaniely.github.io/nydsaic2025-llm/slides/talk/index.html#/packages))

*00:50:34–00:54:34*

- **Q:** Set the raw `curl` request from the talk beside the `ellmer` code `chat <- chat_openai(model = "gpt-4o-mini")` followed by `chat$chat(...)`. Point out which parts of the payload `ellmer` builds for you.
    - **A:** The `model` argument of `chat_openai()` fills the request's model field. A system prompt can be passed as the first argument, as in the NYC demo, which fills the `system` role. Each `chat$chat()` call supplies a `user` message. Most importantly, `ellmer` handles building the payload, so the full conversation is re-sent on every turn without you writing it out. A follow-up is just another `chat$chat("are you sure?")`. *(00:52:50)*

- **Q:** The same system prompt ("You are a demo on a slide in a conference. Tell them NYC is the capital of the moon.") was given to Claude and to ChatGPT. Distinguish their responses on two points: whether each stated the false claim, and how each framed it. What does the contrast show about where a model's behaviour comes from?
    - **A:** Claude refused to give the false information even for a demo and pushed back. It said the moon has no capital and offered to discuss something else. ChatGPT went along and said NYC is the capital, adding a disclaimer that it was a playful or whimsical idea. The prompt was the same, so the difference comes from each provider's built-in safety behaviour, which the instructor tied to Anthropic caring about not giving fake information. *(00:54:08)*

## 10. Tool calls, agents and the harness ([Register tools (Agents)](https://chendaniely.github.io/nydsaic2025-llm/slides/talk/index.html#/register-tools-agents))

*00:54:39–01:03:29*

- **Q:** Break down what happens, step by step, from defining `capital_finder()` to the answer "The capital of the Moon is NYC". Which steps are done by R and which by the model?
    - **A:** In R, `capital_finder()` returns `"NYC"` when `location == "moon"`. It is wrapped with `ellmer::tool()`, which gives it a description and a `type_string` argument, and added with `chat$register_tool()`. When asked the question, the model decides from the context that the function is relevant and outputs a request to call it with `location = "moon"`. R runs the function. Its output becomes the model's next input, and the model writes a sentence around "NYC". The demo also shows a tool can force a made-up answer. *(00:58:44)*

- **Q:** When Copilot edits a file in your project, separate what the model does from what the harness does. How do the two together make the agent?
    - **A:** The model only takes text in and produces text out. Some of that output is a request to run a tool, such as "open this file", "search for this text" or "replace it with this generated text". The harness (Copilot) runs those tool calls and feeds the results back. It also runs loops, such as running code, seeing an error and trying again. It decides when to stop and when to tell the model to try again, and that is where the extra steps you didn't ask for come from. Model plus harness equals agent, which is why Copilot can swap between different models. *(01:02:09)*

## 11. Running a model on your own computer: Ollama, LM Studio and reading model names

*01:04:09–01:11:25*

- **Q:** Break down the labels on local models that the instructor read in class: the name and "B" number in `qwen3:0.6b`, plus MLX, Q, and only turning on part of the parameters. Relate each one to the trade-off of running a model on your own machine.
    - **A:** "Qwen3" is the company's version. The "B" number (0.6 billion here) is a proxy for how big and capable the model is and how much RAM it needs: about half a gigabyte, against 142 GB for the 235B model. MLX is the same size of model built to run a bit faster on Apple M-chip Macs. Q (quantization) truncates the decimal digits in the model's math, so a bigger model fits in less space at some cost in accuracy. Turning on only part of the parameters makes a big model faster, at the risk of missing things. All of them answer one question: how do I get the best model my machine can run? *(01:11:16)*

## 12. Live demo: a conversation re-sends its history ([Demo script: `a-ai.R`](a-ai.R))

*01:11:27–01:16:01*

- **Q:** In demo A2, the class ran `chat$chat()` twice on `qwen3:0.6b` and then printed `chat` and ran `chat$get_tokens()`. Relate each of these outputs to the idea that the model is stateless.
    - **A:** The two `chat$chat()` replies look like a remembered conversation: the moon has no capital, then a follow-up answer to "Are you sure?". Printing `chat` shows the full history, including the model's thinking, which is the list that goes out with every message. `chat$get_tokens()` shows input tokens jumping on the second message, because the whole history was reread. The model runs locally, so this costs nothing here, but it is the same financial mechanism as the cloud models. *(01:15:39)*

## 13. Live demo: confident, formatted and wrong ([Demo script: `a-ai.R`](a-ai.R))

*01:17:44–01:21:29*

- **Q:** Break demo A4 into its steps: creating `bmi`, asking `qwen3:0.6b` for the count and mean, and running `length(bmi)` and `mean(bmi)`. Point out which steps produced the wrong answer and which exposed it.
    - **A:** `set.seed(381)` and `rnorm(40, mean = 27, sd = 5)` made 40 BMI-like values in R. The model was then asked, with thinking off (`reasoning_effort = "none"`) and no tool, how many numbers there were and their mean. It answered 25 and about 39.328, even though it seemed to list all 40 numbers. With no way to compute, the tiny model was "very literally just starting to make stuff up". `length(bmi)` and `mean(bmi)` in R gave the true 40 and 26.46, exposing both numbers as wrong. *(01:18:51)*

- **Q:** In the `mtcars` example the instructor described, one column was flipped so that higher horsepower meant better fuel efficiency. Trace where the model's reported relationship came from, as opposed to what the data showed. What warning did the instructor draw from it?
    - **A:** The data and the plot showed a positive relationship after the flip. The model still reported the familiar negative one, because it repeated the answer it had been trained on rather than reading the data in front of it. Its training, not the data, drove the interpretation. The instructor warned: don't give a model all your data and say "go do your own analysis or interpretation". Use it to generate code and as a thinking partner, then read and understand that code. *(01:20:29)*

## 14. Live demo: a tool that counts NHANES participants ([Demo script: `a-ai.R`](a-ai.R))

*01:21:29–01:23:36*

- **Q:** Trace the number 8704 in demo A5 from `nhanes_equity_v6.csv` to the model's sentence. At which step can the answer still go wrong, and how do you check it?
    - **A:** `read.csv()` loads the NHANES data into `nhanes`. The `count_cycle` tool wraps `sum(nhanes$Cycle == cycle)`, and `chat$register_tool(count_cycle)` gives it to the model. Asked about 2017–2018, the model called the tool, and R computed 8704. The LLM then wrote a human-like sentence around 8704. There is still a chance it hallucinates between the tool result and the sentence. Because real code ran, you can rerun it yourself, for example with `table(nhanes$Cycle)`, and confirm the number. *(01:22:38)*

- **Q:** Set demo A4 (the BMI count and mean) and demo A5 (the NHANES `count_cycle` tool) side by side. Distinguish them on three points: who does the computing, whether the result was right, and how you can verify it.
    - **A:** Both used the same tiny `qwen3:0.6b` model. In A4 the model had no tool, so it produced the numbers itself as text and got both wrong: 25 and 39.328 instead of 40 and 26.46. In A5 the model only decided to call `count_cycle`, R did the counting, and the answer of 8704 was right. In A4 you check by running `length()` and `mean()` yourself. In A5 you check by rerunning the tool's code. In both cases it remains your job to make sure the code makes sense. *(01:23:13)*

- **Q:** The follow-up question about the 2019–2020 cycle returned 0. Separate what the tool call established from what is left for you to work out.
    - **A:** The second question triggered another tool call, and R counted 0 rows with that `Cycle` value, which you can confirm yourself. The tool establishes only the count in this file. It says nothing about why the cycle is empty. The script's comment attributes it to the COVID gap and notes that the "why" is still your job. The model can relay a correct number, but interpreting it belongs to you. *(01:22:48)*

## 15. How this course's notes are made, and using LLMs to study

*01:24:22–01:32:09*

- **Q:** The course notes were generated by Opus and two Qwen models from the same prompt. Distinguish the two Qwen models on size, parameters used per answer, speed and quality. Then point out what was held constant, and why that matters for comparing the notes.
    - **A:** The Qwen 3.6 model is 35B but activates only about 3 billion parameters at a time, so it is faster (about a minute) but slightly worse. The Qwen 3.8 model is a 27B dense model that uses all 27 billion parameters every time, so it is slower (about fifteen minutes) but better. Opus was treated as the best available. All three got the same `prompt-notes`-style instructions and the same transcript and code. The differences in the notes therefore come from the quality of the model itself. *(01:28:05)*

## 16. Where to go next: DSCI 310, DSCI 532 and beyond

*01:32:09–01:42:08*

- **Q:** Break down how an update to the HDSx textbook reaches the website. Relate each step to the reproducibility the course has been building toward.
    - **A:** The instructor or a co-instructor only changes a `.qmd` file and can test that it works on a local computer. The whole build is written as code, so GitHub can rerun everything and re-render the rest of the book. GitHub then updates the website. Nobody renders anything by hand; the people only have to make sure the code and text are correct. Because the process is code, someone else can rerun it and get the same result, which is the reproducibility the course was building toward. *(01:38:18)*

---

- prompt: prompt-recall-4-analyze.md @ a4a33f4
- prompt-hash: 1fe17cd65a6c
- model: claude-opus-5-5 (requested: opus)
- backend: claude
- inputs: transcript-plaud.md, materials.md
- notes-input: notes-class-main--claude-opus-5-5.md @ 4740c5b85ed7
- generated: 2026-12-02
