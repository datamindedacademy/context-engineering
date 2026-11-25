# Exercises: the support agent

You build the store's customer support agent, one chapter at a time, with
[Agno](https://docs.agno.com). You start from a bare agent with one tool. Every
exercise adds a capability, and a page shows what each change does to the
context window.

## What is in this folder

| Folder | What it is | Do you change it? |
| --- | --- | --- |
| `agent/` | The agent, for all chapters: the Agno agent (`agent.py`), its tools (`tools.py`) and its instructions (`instructions.md`). | Read it. The RAG and Skills chapters do not change it; the MCP chapter says what to change. |
| `data/` | The store's data: customers, orders, shipments, charges, tickets, policies and past cases. Today is always 18 March 2026. | No. Read it. |
| `1-rag/`, `2-mcp/`, `3-skills/`, `4-subagents/` | One folder per chapter, in course order: the exercises (`README.md`) and the files you write or fill in for them. A chapter connects its work to the agent in its own file (`1-rag/rag_agent.py`, `3-skills/skills_agent.py`). | Yes. This is where you work. |
| `runs/` | The traces, one file per conversation, and the page over them, `view.html`. Created when you run the agent. | No. |
| `index/` | The search indexes over the policies and the past cases. Created at the first search, on your machine. | No. |

You keep one agent for the whole course. Each chapter adds a capability to
it, so at the end it has retrieval, MCP servers, skills and subagents.

The code that runs the exercises (the store, the recorder, the viewer, the
command line) is in `support/`, at the root of the repository. `uv sync`
installs it. You do not need to read it.

The line between your code and ours: if a piece of code changes what goes
into the context window, it is in `agent/` or in a chapter folder. You write
yours in the chapter folders.

## Agno in one minute

The agent is about 20 lines of [Agno](https://docs.agno.com) in `agent/agent.py`:

| In the code | What it is |
| --- | --- |
| `Agent(...)` | Runs the loop: it calls the model, runs the tools the model asks for, appends their results, and calls the model again. |
| `model=` | The model. `OpenAILike` talks to any provider that speaks the OpenAI chat format. |
| `system_message=` | The instructions, from `instructions.md`, then the text that a chapter adds. Agno adds nothing to them. |
| `tools=` | What the model can call. `StoreTools` in `tools.py` is a `Toolkit`: a group of Python functions. |
| `knowledge=`, `skills=` | An index that Agno searches itself, and the agent's skills. Both are empty until the RAG and the Skills chapter. |
| `db=` | Where Agno keeps the conversation while the program runs. |

Agno has more switches (history, memory, knowledge, skills). Each one adds to
the context window. They are off until an exercise turns one on.

## Set up

From the root of the repository:

```bash
uv sync
```

```bash
cp exercises/.env.example exercises/.env
```

Put your API key in `exercises/.env`. Any provider that speaks the OpenAI
chat format works: set `MODEL_BASE_URL`, `MODEL_API_KEY` and `MODEL`.

## Run the agent

Run everything from this folder:

```bash
cd exercises
```

```bash
uv run python -m agent --list
```

```bash
uv run python -m agent broken-headphones
```

That sends one ticket and prints the tool calls and the reply. To keep talking
to the agent after its reply, add `--chat`; an empty line ends the conversation. To write
the first message yourself, run `--chat` without a ticket.

`--debug` prints every message Agno sends to the model, in the terminal.

Each message you send is a new run. The agent does not see the earlier
messages of the conversation unless you turn on `add_history_to_context`.

## See what the model read

Every conversation is recorded in `runs/`, one JSON file per conversation,
with the exact request of every model call (see `support/trace.py`). After each
message the agent rebuilds one page over all of them: `runs/view.html`.
Open it in a browser once, then reload it to see new runs.

You only need to rebuild it by hand after you delete traces or change the
viewer. That also opens it:

```bash
uv run python -m support.view
```

- **Left: the conversation.** Pick one, newest first. Click a message to see
  its context.
- **Right: the context window of that message.** One small window per model
  call, filling from the floor up, as on the slides. Below, the window of the
  selected call and the list of what the model read, block by block, with a
  token count each. Violet marks what is new since the call before. Click a
  block to read its text.
- **Tokens read over the run** adds up every call: the model rereads the whole
  window at every step.

Token counts per block use one tokenizer (OpenAI's o200k) for every model, so
they are estimates.
