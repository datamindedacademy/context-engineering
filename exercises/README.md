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

- **Left: the run.** The ticket, one row per model call, and the reply. The
  bar in each row is the window at that call: the system (instructions and
  tool list), the context, and in violet what is new. Pick a call, or step
  through the calls with the arrow keys.
- **Middle: the context window of that call**, as on the slides. It fills from
  the floor up: instructions, tool list, ticket, then every tool call and
  tool result. The height of a slab follows its tokens. Violet marks what is
  new since the call before. The dashed slab on top is what the model writes
  next.
- **Right: the text of the slab you click.** The instructions and the tool
  list open into their parts, with a token count each.
- **At the top:** tokens in the fullest window, and tokens read over the run.
  The second adds up every call: the model rereads the whole window at every
  step.

Token counts per block use one tokenizer (OpenAI's o200k) for every model, so
they are estimates.
