# Exercises: the support agent

You build the store's customer support agent, one chapter at a time, with
[Agno](https://docs.agno.com). You start from a bare agent with one tool. Every
exercise adds a capability, and a page shows what each change does to the
context window.

## What is in this folder

| Folder | What it is | Do you change it? |
| --- | --- | --- |
| `agent/` | The agent: the Agno agent (`agent.py`), its tools (`tools.py`) and its instructions (`instructions.md`). | Yes. This is your code. |
| `store/` | The fake online store: customers, orders, shipments, charges, policies and past cases, and the actions the agent can take (refund, return label, replacement). Today is always 18 March 2026. | No. |
| `mcp_servers/` | MCP servers for the store's systems: orders and a Shopify-like admin server (provided), and shipping (a skeleton you fill in). | Only `shipping.py`. |
| `lab/` | The recorder and the viewer: every model call goes to `runs/`, and a page shows the context window of each one. | No. |
| `runs/` | The traces, one JSON file per conversation, and the page over them, `view.html`. Created when you run the agent. | No. |

The line between your code and ours: if a piece of code changes what goes
into the context window, it is in `agent/`.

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

- **At the top: the run.** Pick a recorded run. Next to it: the model, the
  size of its context window, the number of model calls, and the tokens read
  over the whole run.
- **Below: the trace**, top to bottom in time: the ticket, every model call,
  and the reply. Under each model call is what the model did after it read:
  the tool it called, and what the tool returned. Click one to see the
  arguments and the result.
- **The bar in a model call** is its context window, on one scale for the
  whole run, so you see it grow. One colour per kind of content:
  instructions, tool list, ticket, earlier tool calls and results, and in
  purple what is new at this call.
- **Click a model call** to see what the model read: how much of the model's
  real window it used, the same bar in full width, and every part behind a
  click.

Token counts per block use one tokenizer (OpenAI's o200k) for every model, so
they are estimates.
