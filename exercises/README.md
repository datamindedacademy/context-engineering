# Exercises: the support agent

You build the store's customer support agent, one chapter at a time, with
[Agno](https://docs.agno.com). You start from a bare agent with one tool. Every
exercise adds a capability, and a page shows what each change does to the
context window.

## What is in this folder

| Folder | What it is | Do you change it? |
| --- | --- | --- |
| `agent/` | The agent: the Agno agent (`agent.py`), its tools (`tools.py`) and its instructions (`instructions.md`). | Yes. This is your code. |
| `store/` | The fake online store: customers, orders, shipments, charges, policies and past cases, the actions the agent can take (refund, return label, replacement), and a search over the policies and past cases (`search.py`). Today is always 18 March 2026. | No. |
| `mcp_servers/` | MCP servers for the store's systems: orders, payments and returns, and a Shopify-like admin server (provided), and shipping (a skeleton you fill in). | Only `shipping.py`. |
| `procedures/` | The support team's procedures, one per kind of issue. The Skills exercise turns them into skills. | No. |
| `rag_pipeline.ipynb`, `rag/` | The notebook of the RAG exercise, and a fake document for one of its options. | The notebook. |
| `lab/` | The recorder and the viewer: every model call goes to `runs/`, and a page shows the context window of each one. | No. |
| `runs/` | The traces, one JSON file per conversation, and the page over them, `view.html`. Created when you run the agent. | No. |

The line between your code and ours: if a piece of code changes what goes
into the context window, it is in `agent/`.

## The exercises

One file per chapter, in the order of the course. Each one starts from the
agent as the one before left it; `solutions/` has a working agent for every
chapter, so you can always catch up.

| Chapter | Exercises | What the agent gets |
| --- | --- | --- |
| RAG | `rag_pipeline.ipynb`, then `rag_exercises.md` | A search over the policies and past cases |
| MCP | `mcp_exercises.md` | The store's systems as MCP servers |
| Skills | `skills_exercises.md` | The support team's procedures, loaded when a ticket needs them |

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

That sends one ticket and prints the reply. To keep talking to the agent
after its reply, add `--chat`; an empty line ends the conversation. To write
the first message yourself, run `--chat` without a ticket.

`--debug` prints every message Agno sends to the model, in the terminal.

Each message you send is a new run. The agent does not see the earlier
messages of the conversation unless you turn on `add_history_to_context`.

## See what the model read

Every conversation is recorded in `runs/`, one JSON file per conversation,
with the exact request of every model call (see `lab/trace.py`). After each
message the agent rebuilds one page over all of them: `runs/view.html`.
Open it in a browser once, then reload it to see new runs.

You only need to rebuild it by hand after you delete traces or change the
viewer. That also opens it:

```bash
uv run python -m lab.view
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
