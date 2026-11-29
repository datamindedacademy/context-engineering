# Exercises: the support agent

You build the store's customer support agent with
[Agno](https://docs.agno.com). Every chapter has its own agent, in its own
folder. You give it one capability, and a page shows what each change does
to the context window.

## What is in this folder

| Folder | What it is | Do you change it? |
| --- | --- | --- |
| `data/` | The store's data: customers, orders, shipments, charges, tickets, policies and past cases. Today is always 18 March 2026. | No. Read it. |
| `1-rag/`, `2-mcp/`, `3-skills/`, `4-subagents/` | One folder per chapter, in course order: the exercises (`README.md`), the chapter's agent (`agent.py`, `tools.py`, `instructions.md`) and the files you write or fill in. | Yes. This is where you work. |
| `runs/` | The traces, one file per conversation, and the page over them, `view.html`. Created when you run the agent. | No. |
| `index/` | The search indexes over the policies and the past cases. Created at the first search, on your machine. | No. |

Every chapter has its own agent. The four agents share the store's data and
nothing else: what you change in one chapter changes no other chapter, so
you can do the chapters in any order, or skip one.

| In a chapter folder | What it is |
| --- | --- |
| `agent.py` | The Agno agent. You run this file, and you connect the chapter's work here. |
| `tools.py` | The agent's tools. |
| `instructions.md` | The agent's instructions: its system message. |

In `1-rag/` and `2-mcp/` the agent starts the same: it can read the
customer's orders, and nothing else. In `3-skills/` it also reads the
shipment of an order. In `4-subagents/` it starts with the
store's back office: it reads orders, shipments and payments, and it can
refund and send a part.

A Python file next to `agent.py` is imported by its name, for example
`from search import search_policies` in `1-rag/agent.py`.

The code that runs the exercises (the store, the recorder, the viewer, the
command line) is in `support/`, at the root of the repository. `uv sync`
installs it. You do not need to read it.

The line between your code and ours: if a piece of code changes what goes
into the context window, it is in a chapter folder.

## Agno in one minute

An agent is about 20 lines of [Agno](https://docs.agno.com), for example in `1-rag/agent.py`:

| In the code | What it is |
| --- | --- |
| `Agent(...)` | Runs the loop: it calls the model, runs the tools the model asks for, appends their results, and calls the model again. |
| `model=` | The model. `OpenAILike` talks to any provider that speaks the OpenAI chat format. |
| `system_message=` | The instructions, from `instructions.md`. Agno adds nothing to them. |
| `tools=` | What the model can call. `StoreTools` in `tools.py` is a `Toolkit`: a group of Python functions. |
| `db=` | Where Agno keeps the conversation while the program runs. |
| `main(agent)` | The last line: the command line that sends a ticket to the agent and records the run. |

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

## Run an agent

Run everything from this folder. You run the `agent.py` of a chapter:

```bash
cd exercises
```

```bash
uv run python 2-mcp/agent.py --list
```

```bash
uv run python 2-mcp/agent.py broken-headphones
```

That sends one ticket and prints the tool calls and the reply. To keep talking
to the agent after its reply, add `--chat`; an empty line ends the conversation. To write
the first message yourself, run `--chat` without a ticket.

`--debug` prints every message Agno sends to the model, in the terminal.

Each message you send is a new run. The agent does not see the earlier
messages of the conversation unless you turn on `add_history_to_context`.

## See what the model read

Every conversation of every agent is recorded in `runs/`, one JSON file per conversation,
with the exact request of every model call (see `support/trace.py`). After each
message the agent rebuilds one page over all of them: `runs/view.html`.
Open it in a browser once, then reload it to see new runs. In a codespace,
the agent prints a `http://localhost:8765/view.html` link instead: click it,
then reload that tab.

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
