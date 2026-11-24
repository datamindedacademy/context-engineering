# MCP exercises (draft)

Three levels. Everyone does simple and medium; advanced is for extra time,
pick one of the three options.

| Level | What you do | Time | After which slides |
| --- | --- | --- | --- |
| Simple | Connect the orders server, then the Shopify server, and watch the window | ~15 min | Part 1, How MCP works |
| Medium | Build the shipping server, test it in the MCP Inspector, connect it | ~30 min | Part 1, How MCP works |
| Advanced | Optimize the servers, build the client, or add resources and prompts | ~20 min+ | Part 2, Design tools for the model |

The ticket for all of it is `broken-headphones`:

> My headphones from order 4417 arrived broken. I'd like my money back.

Order 4417 was placed on 12 February, was on backorder, and was delivered on
3 March. The right answer counts from the delivery date. The delivery date is
only in the shipping system.

## What you get

| Path | What it is | Yours? |
| --- | --- | --- |
| `2-mcp/servers/orders.py` | The orders server: 2 tools, short results | no |
| `2-mcp/servers/shopify.py` | A Shopify-like admin server: 46 tools, one per API endpoint | no |
| `2-mcp/servers/shipping.py` | A skeleton for the shipping server, with TODOs | yes |
| `agent/agent.py` | The agent. You connect the servers here | yes |

Each server is a separate process. Agno starts it and talks to it over
stdin/stdout. Run everything from `exercises/`.

Two things to know:

- Run a ticket with `uv run python -m agent broken-headphones`, then open
  (or reload) `runs/view.html` to see what the model read.
- Agno connects MCP servers only in async runs; `python -m agent` already
  runs async. It starts each server once per conversation and stops it at
  the end.

---

## Simple: connect a server and watch the window

### 1. Swap the function tool for the orders server

Today the agent reads orders with a Python function, `read_orders` in
`agent/tools.py`. Replace it with the orders server:

```python
from agno.tools.mcp import MCPTools

tools=[MCPTools(command="python 2-mcp/servers/orders.py")],
```

Run `broken-headphones` and open the page.

**Look for:**

- The tool definitions now come from the server: `find_orders` and
  `read_order`. Click one. Is it any different from the definition of the
  old `read_orders` function? (It isn't: to the model, an MCP tool is just a
  tool.)
- How many tokens do the definitions take in the first call? How much did
  `read_orders` take, and how much did its result take?
- Read the reply. When does the agent say the headphones were delivered?
  Where did it get that date?

### 2. Connect the Shopify server too

Add a second server next to the orders server:

```python
MCPTools(command="python 2-mcp/servers/shopify.py"),
```

Run the same ticket again.

**Look for:**

- The window before the ticket arrives. How many tool definitions are
  there now, and how many tokens do they take?
- Tokens read over the run, compared with step 1.
- Which tools did the agent call? Did it use the orders server or the
  Shopify server to read the order? Did it call tools it doesn't need?
- Open a few Shopify definitions. Who were these descriptions written for?

**Done when** you can say, with numbers from the page, what one connected
server costs before the ticket arrives.

---

## Medium: build the shipping server

The store's shipping system is in-house: nobody ships an MCP server for it.
You write one, with the official MCP Python SDK.

### 1. Write the tool

Open `2-mcp/servers/shipping.py` and do the three TODOs:

1. A tool, with `@mcp.tool()`. Its name, its inputs and its docstring are
   all the model sees.
2. Its result: what the agent needs to answer the customer, as text.
   `store.shipment("4417")` gives you the full record.
3. Its errors: when the store raises `StoreError`, raise `ToolError` with a
   message that tells the model what to do next. Any other exception reaches
   the model as "Error executing tool ..." and nothing more.

### 2. Test it in the MCP Inspector

The Inspector is a page where you call a server's tools by hand, without an
agent:

```bash
npx @modelcontextprotocol/inspector uv run python 2-mcp/servers/shipping.py
```

- **Tools → List Tools**: is this the definition you meant to write?
- Call your tool with `4417`, then with `#4417`, then with `9999`. What does
  the model get back in each case?
- Open the history: find the `tools/list` and the `tools/call` requests.
  These two requests are all the agent does with a server.

### 3. Connect it

Add it to the agent, next to the orders server, and run `broken-headphones`
again. Take the Shopify server out first.

**Done when** the agent says the headphones were delivered on 3 March.

### 4. Then put the Shopify server back

Connect all three servers and run the ticket again. Does the agent still
call your `shipment` tool? What date does it give now?

---

## Advanced: pick one

### A. Optimize the servers

Test your tools on more than one ticket, as on the slide "Test the tools on
real tickets":

1. Run `broken-headphones`, `where-is-my-kettle` (no order number in it)
   and `three-issues` (a missing charger, a late parcel and a double charge).
2. For each one, read every tool call on the page: wrong tool, wrong
   arguments, a result that is too big, too many calls?
3. Fix your shipping server: the name, the description, the inputs, the
   result, the errors. The packing scans in the shipment record matter for
   one of these tickets.
4. Keep the Shopify server, but give the agent only the tools it needs:
   `MCPTools(..., include_tools=[...])`. What do the definitions cost now?
5. Run the three tickets again and fill in a before/after table: solved or
   not, tool calls, tokens in the fullest window, tokens read over the run.

### B. Build the client

`MCPTools` does three things for you: it starts the server, asks for its
tools, and passes each call through. Write it yourself, in about 40 lines,
with the `mcp` SDK:

1. Start the server and open a `ClientSession` over stdio.
2. Call `list_tools()` and turn each tool into an Agno `Function` with the
   same name, description and input schema.
3. Give each function an entrypoint that calls `call_tool()` and returns the
   text of the result.
4. Print every message that goes to the server and back.

**Done when** the page shows the same definitions as with `MCPTools`, and
your printout shows one `tools/list` and one `tools/call` per tool the
agent used.

### C. Resources and prompts

A server can offer more than tools: resources (content the app chooses to
put in the window) and prompts (templates the user picks).

1. Add the store's policies to your shipping server as resources, with
   `@mcp.resource("policy://{name}")`. `store.policies()` gives you the
   documents.
2. Add one prompt, for example a reply template for late deliveries, with
   `@mcp.prompt()`.
3. Find both in the Inspector, under Resources and Prompts.
4. `MCPTools` only passes tools to the model. To get a resource into the
   window, read it yourself (with your client from B, or a short
   `ClientSession`) and add it to the instructions as a `## ` section. Find
   it on the page: it is a new instructions block.

**Discuss:** who decides that this policy goes into the window: the model,
the app or the user? What changes compared with a tool?

---

## Debrief questions

- What does one server cost before the ticket arrives? What did the
  Shopify server cost, and how much of it did the agent use?
- With all three servers connected, did the agent still pick the right
  tool? Why or why not?
- The Shopify server can refund (`create_refund`), even though the
  instructions say the agent can't. Who decided the agent gets that power?
- Would the shipping system need an MCP server at all, or would a plain
  function do? (The three questions from Part 3.)

---

## Notes for trainers (not for students)

**Solutions** are in `solutions/2-mcp/`, at the root of the repository: `agent.py` (orders and shipping
connected, Shopify commented out) and `shipping.py` (the medium level).
No solutions for the advanced options yet.

**What we saw in test runs** (model `nvidia/nemotron-3.5-super-vl:free`,
one run each, so expect variation):

| Setup | Reply | Calls | Tokens |
| --- | --- | --- | --- |
| orders only | "delivered on 12 February 2026": the order date | 2 | small |
| orders + shipping | "delivered on 03 March 2026": right | 2 | small |
| orders + shipping + Shopify | used Shopify's `get_order`, never called `shipment`, "fulfilled on 12 February 2026" | 3 | ~22K per call before the ticket, ~69K read over the run |

In another run with Shopify connected, the agent tried `calculate_refund`
again and again, which shows why the agent has `tool_call_limit=10`.

**Sizes:**

- The orders server's definitions take ~300 tokens; the Shopify server's
  ~21K (46 tools).
- Shopify's `list_orders` for Lena (c-1042) returns 50 full orders, ~41K
  tokens. Good for "results cost context too", but it can push a small model
  over its window.

**Known gaps:**

- The MCP Inspector needs Node. The devcontainer now installs it, but I
  haven't run the Inspector myself yet.
- Each server process has its own store, and lives as long as one
  conversation. Refunds through the Shopify server add up within a
  conversation (the limit is 100 euro per store), not across them.
- `python -m agent` prints `store.actions` of its own store, so it doesn't
  show refunds made inside a server process.
- The page lists the definitions tool by tool. Grouping them by server
  ("shopify: 21K") would make the bloat easier to read.
- Agno has no tool search. If we want students to build it, check first
  that Agno lets you add tools in the middle of a run.
