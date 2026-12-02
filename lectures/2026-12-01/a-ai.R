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
