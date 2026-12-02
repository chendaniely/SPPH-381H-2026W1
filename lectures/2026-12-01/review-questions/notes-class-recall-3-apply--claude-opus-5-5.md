# How LLMs and coding agents work: review questions, tier 3 — Apply

Date: 2026-12-01

Instructor: Daniel Chen

*Tier 3 of 5: Apply. Work each situation through before you read the answer; tiers 1 (Remember) and 2 (Understand) cover the facts and reasons it relies on.*

## 1. Project logistics: one-on-ones and the final presentation recording

*00:00:26–00:04:13*

- **Q:** Your group recorded its final presentation on Zoom and saved it to the cloud instead of downloading the file. What do you hand in so the teaching team can watch it?
    - **A:** Submit the cloud recording URL together with its password. Without the password the team can't open and view the file. *(00:03:34)*

- **Q:** You plan to finish the course by uploading your milestone 3 report again, with the presentation recording attached. Will that cover what is due?
    - **A:** No. The presentation and the final report portfolio are two separate deliverables, and each has its own checklist. The portfolio is not just milestone 3 submitted again, so work through both checklists. *(00:02:30)*

- **Q:** Your group books one of the 20-minute in-person blocks in the fourth-floor meeting room and presents there. What else do you need to submit for the presentation portion?
    - **A:** Nothing. The presentation is recorded on the spot, so there is no file to submit for that portion. The final report portfolio is still a separate deliverable. *(00:01:47)*

## 2. Correction: keep code, output and text together

*00:04:25–00:06:48*

- **Q:** Your report draft has a long introduction, followed by a results section that is one chunk after another of code output. How do you restructure it?
    - **A:** Move each piece of code and its output next to the text that explains it, so they "travel together" as the reader goes. Output after output with no context around it is hard to navigate: "Don't do that." *(00:05:40)*

- **Q:** A figure in your report sits by itself after a long paragraph that discusses it along with several other points. What do you change?
    - **A:** Break the paragraph up so the part about the figure sits right next to it. Then the figure isn't floating on its own, and you don't need large paragraphs. *(00:05:17)*

- **Q:** You look at one screenful of your rendered report and see a plot, but the explanation of what it shows is back near the top. Does it pass, and what fixes it?
    - **A:** It fails. In any one snapshot, the text, code, output and caption should be roughly close together, and the reader shouldn't have to scroll to the top. Repeat the relevant rationale or interpretation near the plot; duplicating some text is fine. *(00:06:10)*

## 3. Correction: NHANES has a survey weights column

*00:06:48–00:07:42*

- **Q:** You compute summaries from the NHANES data without using its weights column. How do you label the results in your report?
    - **A:** Report them as unweighted. The NHANES data does have a weights column, so results that don't use it must say they are unweighted. *(00:07:30)*

- **Q:** You are working with a survey dataset in which weights were never calculated. Can you report your results without comment?
    - **A:** No. Whether you skipped the weights column or no weights exist, you should always report the results as unweighted in some way. *(00:07:30)*

- **Q:** You are about to report results from a new survey dataset. What should you look for in the data before you write them up?
    - **A:** Look for a weights column. Any survey should have a weight associated with it, and you must either use it or say clearly that your results are unweighted. *(00:07:05)*

## 4. A talk as a website: Quarto, Reveal.js and GitHub ([LLMs, Chatbots, and Dashboards](https://chendaniely.github.io/nydsaic2025-llm/slides/talk/index.html))

*00:12:24–00:16:59*

- **Q:** You have slides you don't mind making public, and you want them to exist as a website anyone can open. Which tool does which part?
    - **A:** Write the slides in Quarto (`.qmd` files, Reveal.js format), which builds the website. GitHub then puts that website on the internet. *(00:14:52)*

- **Q:** While you present your Quarto Reveal.js slides, you want to see the next slide coming, the way PowerPoint lets you. What do you open?
    - **A:** Open the tools menu and choose the speaker view. It gives you a pop-up you can drag to your own screen that shows the next slide. *(00:15:51)*

- **Q:** You want private reminders that the audience can't see while you present your Reveal.js slides. Where do you put them, and where will they show up?
    - **A:** Write speaker notes in the Quarto file. They appear in the speaker view, and you can change its layout. Don't rely on them completely: you never know what will work at a conference, so leave enough words on the slide itself to prompt you. *(00:16:17)*

## 5. Hallucinations: when models do unexpected things ([Hallucinations?](https://chendaniely.github.io/nydsaic2025-llm/slides/talk/index.html#/hallucinations))

*00:16:59–00:21:01*

- **Q:** You want an AI assistant to help analyse a health dataset. What do you check before you send the data to a cloud model like Claude?
    - **A:** Check the privacy regulation that governs that data. It decides whether you are allowed to use Claude at all. If you aren't, a smaller model running on your own machine is one option. *(00:19:41)*

- **Q:** Privacy rules push you to a small model running on your laptop instead of a large cloud model. How should you expect its answers to change?
    - **A:** Expect more hallucinations and incorrect answers, because these get more common the smaller the model is. Plan to check its output even more carefully. *(00:19:55)*

- **Q:** You ask a model for intricate ASCII art, and it confidently tells you it has drawn "a majestic dragon". What do you do with that claim?
    - **A:** Judge the output yourself instead of trusting its description. In the example, it was not a dragon. Models can be very confident and still make things up, so you, the human, have to say "no, that is not what I want." *(00:20:51)*

## 6. What makes "good" data science, and why LLMs struggle with it ([What would make "good" data science?](https://chendaniely.github.io/nydsaic2025-llm/slides/talk/index.html#/what-would-make-good-data-science))

*00:21:01–00:23:24*

- **Q:** You face a long, multi-step analysis, much bigger than "filter on this one column". How do you work with a coding agent on it?
    - **A:** Don't let the agent run the whole process on its own. Go one step at a time, write or check the code at each step, and ask questions as you go. Small, scoped requests are what these tools handle safely. *(00:21:17)*

- **Q:** Agent-written code runs on hospital data and returns a clean result. Can you report it?
    - **A:** Not yet. A result coming back doesn't mean the code is correct, and with hospital data that might affect a patient, "you need to be really sure". Check the code and the logic before you trust the number. *(00:22:04)*

- **Q:** Your report will be graded by someone running it from top to bottom on their own machine. What must be true of it, and why does doing the work in code help?
    - **A:** It must be reproducible: the other person reruns it and reaches the same results and conclusion. Doing every step in code also makes the work transparent, because anyone can see each processing step. *(00:22:38)*

## 7. The model is just text in, text out ([Can it count? Anthropic](https://chendaniely.github.io/nydsaic2025-llm/slides/talk/index.html#/can-it-count-anthropic))

*00:23:24–00:27:31*

- **Q:** You paste a list of 10,000 random numbers into a chat and ask the model how long the list is. What should you expect, and what do you do?
    - **A:** Expect an answer that may be confidently wrong: Claude said 20,000. A language model only turns text into text and doesn't really count. Get the length by running code instead. *(00:25:26)*

- **Q:** You ask a model to count a long list, and it replies that it can't count that many and gives you a snippet of code to run. What is your next step?
    - **A:** Run the code yourself to get the exact count. Once the list is long enough, running code is the reliable way to get the answer; the model's own text is not. *(00:25:59)*

- **Q:** A model just wrote complicated plotting code from a screenshot of a plot. Can you assume it will also handle an easy task like counting rows correctly?
    - **A:** No. Model performance is a jagged frontier: it can do well on some hard tasks, like coding, and fail at easy ones, like counting. Check each task on its own. *(00:26:52)*

## 8. Anatomy of a conversation: HTTP requests and roles ([Anatomy of a conversation](https://chendaniely.github.io/nydsaic2025-llm/slides/talk/index.html#/anatomy-of-a-conversation))

*00:27:44–00:35:00*

- **Q:** You want a model to reply tersely, or always in rhyme, for every message in a conversation. Which role in the request carries that instruction?
    - **A:** The system role, also called the system prompt. It is the set of rules given at the very start, and it governs the whole conversation. Your own messages go in the user role, and the model's replies come back in the assistant role. *(00:31:19)*

- **Q:** You set up a new Claude project and fill in the box that asks what you are trying to do and how the model should behave. Which part of the request are you writing?
    - **A:** The system prompt. Text like "be very clear about networking, but don't over-explain terminal commands" changes the way the model talks to you for that whole project. *(00:32:58)*

- **Q:** You asked an agent to write a whole report, and its answer stops partway through. What do you check to find out why?
    - **A:** Check the finish reason in the response. Either the model thought it was done, or it ran out of tokens or hit a limit, such as its output token limit for writing a long file. That limit is something you might have to adjust. *(00:34:38)*

## 9. Tokens, re-sent history and the context window ([Tokens](https://chendaniely.github.io/nydsaic2025-llm/slides/talk/index.html#/tokens))

*00:35:00–00:42:55*

- **Q:** A first exchange with a model used 21 tokens in total. You then ask only "Are you sure?" Predict roughly what the total for the follow-up will be, and why.
    - **A:** About 67 tokens, not around 42. The model is stateless, so the entire conversation travels with every new request and gets reread. *(00:36:59)*

- **Q:** You have had a long chat about one problem, and now you want to ask about something unrelated. How do you save tokens and get better answers?
    - **A:** Start a new chat. Otherwise the model rereads the whole long history to answer your next question. Long, winding conversations also make models start to "act funny" towards the end. *(00:38:02)*

- **Q:** Predict how many tokens "What is the capital of the moon?" uses, and how many "counterrevolutionary" uses.
    - **A:** The question is 8 tokens, counting the question mark, because its words are short and common. "counterrevolutionary" is 4 tokens: it is split into pieces like syllables (counter, re, volution, ary). *(00:38:56)*

- **Q:** Deep into a long session, a model tells you it can't continue because its memory is full. What happened, and what fixes it?
    - **A:** The conversation has filled the model's context window, the most it can hold at once. Generated output and wordy code count towards it too. Start a new chat. *(00:41:29)*

## 10. Subscription plans vs per-token prices: "subsidised" AI

*00:45:31–00:50:30*

- **Q:** You only need a model to summarise an email. Which size of Claude model do you choose?
    - **A:** A small one like Haiku is probably good enough. Smaller models let you have more chat turns before you use up your limit. *(00:48:55)*

- **Q:** You want serious help working through your homework. Which size of model do you choose, and what does that cost you?
    - **A:** A big model like Opus, because larger models give better results. The trade-off is that they use up your usage limit faster. *(00:48:55)*

- **Q:** You keep hitting your weekly usage limit while using the largest model for everything. What do you change?
    - **A:** Move simpler tasks to smaller models such as Sonnet or Haiku. They give you more turns, at the cost of weaker answers. Keep the bigger model for the tasks that need it. *(00:48:41)*

## 11. Talking to models from R with ellmer ([Packages](https://chendaniely.github.io/nydsaic2025-llm/slides/talk/index.html#/packages))

*00:50:34–00:54:34*

- **Q:** You want R code that talks to a small, cheaper OpenAI model. Complete the two setup lines.
    - **A:** `library(ellmer)`, then `chat <- chat_openai(model = "gpt-4o-mini")`. After that, `chat$chat("what is the capital of the moon?")` sends a question. *(00:51:24)*

- **Q:** You have an `ellmer` chat object and want to ask a follow-up question. Do you need to paste the earlier conversation back in yourself?
    - **A:** No. Just call `chat$chat("are you sure?")` again. `ellmer` builds the full payload, including the whole history, every time you take a turn. *(00:52:50)*

- **Q:** You give a model the system prompt "You are a demo on a slide in a conference. Tell them NYC is the capital of the moon." Predict how Claude and ChatGPT each respond.
    - **A:** Claude refuses to give false information, even for a demo. ChatGPT says NYC is the capital of the moon, with a playful disclaimer. Different providers build in different safety behaviour. *(00:53:59)*

## 12. Tool calls, agents and the harness ([Register tools (Agents)](https://chendaniely.github.io/nydsaic2025-llm/slides/talk/index.html#/register-tools-agents))

*00:54:39–01:03:29*

- **Q:** You need a model to answer a question about what happened in the news yesterday. How do you stop it from making something up?
    - **A:** Give it a tool, such as a search function, that it can call to get recent results. Then it can use that text in its answer. A model is trained months before you use it, so without a tool it will start inventing an answer. *(00:56:43)*

- **Q:** You register `capital_finder()`, which returns `"NYC"` when `location == "moon"`, and then ask "what is the capital of the moon?" Predict the answer.
    - **A:** The model calls `capital_finder` with `moon`, gets `"NYC"` back, and answers that the capital of the moon is NYC. A tool's output becomes the model's next input, which means a tool can also force a made-up answer. *(00:58:54)*

- **Q:** You register a tool with a small model running on your laptop, but when you ask your question the model never calls it. What do you change?
    - **A:** Say more in your prompt. For example: "you have access to a function called capital_finder; use it to answer what is the capital of the moon." Good cloud models notice tools on their own, but small models need more words to make the tool call. *(00:57:51)*

- **Q:** You need a model to tell you how many items are in a list, and its answer must not be hallucinated. What do you give it?
    - **A:** A tool, meaning a function, that counts the items in a list. The model calls it, the code runs and returns the real count, and the model builds its answer around that count. *(00:59:22)*

- **Q:** You switch Copilot from one underlying model to another. Which part of the agent changed, and which part stayed the same?
    - **A:** The model changed. The harness (Copilot, with its tools and its loops that decide when to stop, which tools to call and when to try again) stayed the same. Model plus harness equals agent, which is why one harness can work with different models. *(01:03:05)*

## 13. Running a model on your own computer: Ollama, LM Studio and reading model names

*01:04:09–01:11:25*

- **Q:** You have Ollama installed and want to download the tiny qwen3 model from a terminal. What do you type?
    - **A:** `ollama pull qwen3:0.6b`. You can also click the download button for that model in the Ollama app. Once the model is downloaded and Ollama is running, you can write code that uses it. *(01:12:00)*

- **Q:** You want to adjust a local model's parameters by clicking and dragging settings in a panel. Do you choose Ollama or LM Studio?
    - **A:** LM Studio. It exposes the model's parameters for fine-tuning, while Ollama is more "here's the model, this is all you get". *(01:05:01)*

- **Q:** You have a 16 GB laptop and are choosing among a 0.6B model of about half a gigabyte, a 9 GB model, and a 235B model that takes 142 GB. Predict how each would go.
    - **A:** The 0.6B model runs comfortably. The 9 GB one will probably run, but it will slow your computer down, because the same 16 GB has to run everything else too. The 142 GB model needs a machine costing around $10,000. *(01:07:44)*

- **Q:** You run models on an Apple M-chip Mac and see two versions of the same model, one labelled MLX. Which do you pick?
    - **A:** The MLX build. It is the same size but runs a bit faster on an ARM-based M-chip Mac. *(01:08:51)*

- **Q:** You want a bigger model than your machine can normally hold, and you see a version with a Q (quantization) label. What do you gain, and what do you give up?
    - **A:** You can run the bigger model in less space, because quantization truncates the decimals in the model's numbers. The cost is accuracy: the model may not perform as well. *(01:09:39)*

## 14. Live demo: a conversation re-sends its history ([Demo script: `a-ai.R`](a-ai.R))

*01:11:27–01:16:01*

- **Q:** You run `chat$chat("What is the capital of the moon?")`, then `chat$chat("Are you sure?")`, then `chat$get_tokens()`. Predict what the token counts show.
    - **A:** Input tokens jump on the second message. The model reread the whole conversation, so the history was sent again. This is the financial side of statelessness, made visible. *(01:15:39)*

- **Q:** You want to see every turn of an `ellmer` chat so far, including how the model was thinking. What do you run?
    - **A:** Print the chat object by running `chat`. It shows the full chat history, the whole list that goes out with each message, along with the model's thinking. *(01:14:21)*

- **Q:** You replace `chat_openai()` with `chat_ollama(model = "qwen3:0.6b", params = cap)`. Predict what changes in cost and in quality.
    - **A:** It costs nothing, because the model runs on your own computer. The trade-off is that it probably won't behave as well as Anthropic's or OpenAI's models. *(01:13:54)*

- **Q:** A tiny local model keeps "thinking" for minutes, and Ollama has no setting to stop it. Where do you set a limit?
    - **A:** In code. Create `cap <- params(max_tokens = 1500)` and pass `params = cap` to `chat_ollama()`. Settings like max tokens or thinking are model parameters that Ollama's interface doesn't let you change. *(01:12:51)*

## 15. Live demo: changing behaviour with the system prompt ([Demo script: `a-ai.R`](a-ai.R))

*01:16:01–01:17:44*

- **Q:** You want the local qwen3 model to answer every question in one sentence, talking like a pirate. Complete the call.
    - **A:** `chat <- chat_ollama(model = "qwen3:0.6b", params = cap, system_prompt = "Answer every question in one sentence, talking like a pirate.")`, then `chat$chat("What is the capital of the moon?")`. The system prompt is the rule the model is now governed by. *(01:16:01)*

- **Q:** You run that pirate system prompt on the tiny model. Predict the output, and say how you confirm the prompt worked.
    - **A:** You get a one-sentence answer, but it may not sound pirate-like at all. Read the output against each rule in the prompt: a small model may follow some of the instructions and not others. *(01:16:50)*

- **Q:** Two "new" AI agents call the same underlying model but behave differently on data problems. What most likely differs between them?
    - **A:** Their system prompts and their tool calls. Harnesses like Posit AI ship their own system prompts to help models work with data, even when they use the same models as other agents. *(01:17:27)*

## 16. Live demo: confident, formatted and wrong ([Demo script: `a-ai.R`](a-ai.R))

*01:17:44–01:21:29*

- **Q:** You give a model with no tools the 40 values in `bmi` and ask how many there are and what their mean is. It answers 25 numbers with a mean of 39.33. How do you check, and what do you find?
    - **A:** Run `length(bmi)` and `mean(bmi)` in R. They give 40 and about 26.46, so both of the model's numbers are wrong. Without tools or other support, the model is just making things up. *(01:18:51)*

- **Q:** In its answer, a model lists what looks like all 40 of your numbers, then reports that "the list has 25". Does the neat working-out make the answer trustworthy?
    - **A:** No. It is making thinking mistakes even when it shows its working, so a confident, well-formatted answer can still be wrong. Check it with code. *(01:21:01)*

- **Q:** You flip one column of the `mtcars` data so that higher horsepower now goes with better fuel efficiency, then show a model the data and the plot. Predict what it reports.
    - **A:** It will likely report the familiar negative relationship, even though your plot clearly shows a positive one. Models repeat what they were trained on. *(01:19:55)*

- **Q:** You are tempted to give an AI assistant your whole dataset and say "go do your own analysis and interpretation." What do you do instead?
    - **A:** Don't hand over the analysis. Use the model as a thinking partner that generates code, then read, run and check that code yourself. Left to analyse the data on its own, the model makes things up or repeats its training. *(01:20:40)*

## 17. Live demo: a tool that counts NHANES participants ([Demo script: `a-ai.R`](a-ai.R))

*01:21:29–01:23:36*

- **Q:** You register the `count_cycle` tool, which runs `sum(nhanes$Cycle == cycle)`, and ask "How many participants are in the 2017-2018 cycle?" Predict how the answer is produced.
    - **A:** The model calls `count_cycle` with `"2017-2018"`. R does the counting and returns 8704. The model then writes a human-like sentence around that number. *(01:22:15)*

- **Q:** A model answers 8704 after a tool call. Is the answer guaranteed, and how do you confirm it?
    - **A:** It isn't guaranteed, because the model could still garble the number between the tool and its sentence. Because real code ran, you can rerun it yourself, for example with `table(nhanes$Cycle)`, and check that you get the same count. *(01:22:38)*

- **Q:** You ask a follow-up, "And in the 2019-2020 cycle?", and the tool returns 0. What do you do with that result?
    - **A:** Confirm the 0 yourself in R. Working out why that cycle has no participants (the COVID gap) is still your job, not the tool's. It is up to you to make sure the code makes sense and works the way you want. *(01:22:48)*

## 18. How this course's notes are made, and using LLMs to study

*01:24:22–01:32:09*

- **Q:** You must choose between a 35B model that activates about 3B parameters at a time and a 27B dense model, both generating notes from the same prompt. Predict the trade-off.
    - **A:** The 35B model with about 3B active is much faster (about a minute) but a bit worse. The 27B dense model uses all its parameters every time, so it is slower (about 15 minutes) but gives better notes. *(01:27:13)*

- **Q:** A smaller model is doing a poor job with your prompt, compared with a large model given the same prompt. What do you change first?
    - **A:** Add more text to the prompt to guide it. Smaller models need more words to do what you want. *(00:58:12)*

- **Q:** You want to study a free online course textbook by active recall. How do you use an LLM for this?
    - **A:** Give the model the chapter or your notes, and ask it to reformat them as questions and answers. Ask for questions at higher levels of thinking, from remembering facts up to analysing. Then answer each question yourself before you read its answer. *(01:30:07)*

## 19. Where to go next: DSCI 310, DSCI 532 and beyond

*01:32:09–01:42:08*

- **Q:** Your analysis takes an hour to run, and you only need to fix a typo in one figure. How should the analysis have been organised?
    - **A:** Split it into smaller, separate files, so you rerun only the piece that produces that figure. Then you don't wait an hour to fix a typo. *(01:36:37)*

- **Q:** You want your analysis to stop on its own if the row count or the amount of missing data is wrong. What do you add?
    - **A:** Data validation code that does the checking for you. Then, if something goes wrong, the whole analysis stops instead of carrying on with bad data. *(01:35:58)*

- **Q:** Your Quarto book lives on GitHub, and you want a fix in a `.qmd` file to reach the published website without rendering anything yourself. How is that set up?
    - **A:** Build the whole render process in code, so GitHub can rerun it. Then you only change the `.qmd` file, and GitHub re-renders the book and updates the website. *(01:38:01)*

## 20. Wrap-up: final checks, recording tips and course evaluation

*01:42:20–01:47:12*

- **Q:** Your Codespace hasn't been refreshed since the fixes a month ago, and everything is due next week. In order, what do you do?
    - **A:** Commit and push everything, delete the old Codespace, start a new one, and confirm that everything renders and runs. Pushing first matters, because anything not pushed is lost when you delete the Codespace. *(01:42:37)*

- **Q:** Your group is recording its presentation over Zoom, and someone stutters partway through. What do you do?
    - **A:** Keep going; don't start the recording over. This isn't a polished YouTube video. One option is to run through it twice and submit the second take, once the nerves have gone. *(01:44:41)*

- **Q:** Your group is recording the presentation yourselves on Zoom. Put the steps in order.
    - **A:** One person creates a Zoom room and everyone joins. Start recording, share your screen, and present. Trim the first few minutes of setup if you like, then submit the recording. *(01:44:08)*

---

- prompt: prompt-recall-3-apply.md @ a4a33f4
- prompt-hash: c587751add14
- model: claude-opus-5-5 (requested: opus)
- backend: claude
- inputs: transcript-plaud.md, materials.md
- notes-input: notes-class-main--claude-opus-5-5.md @ 4740c5b85ed7
- generated: 2026-12-02
