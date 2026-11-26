# MCP exercises


The main support ticket for these exercises is `broken-headphones`:

> My headphones from order 4417 arrived broken. I'd like my money back.

Run everything from the `exercises/` folder.

This chapter has its own agent, in the `2-mcp/` folder: `agent.py`, its
tools in `tools.py` and its instructions in `instructions.md`. The servers
are in `2-mcp/servers/`. Nothing you change here changes another chapter.

### EX 0. Setup

Run the agent as it is today on the ticket:

```bash
uv run python 2-mcp/agent.py broken-headphones
```

Then `uv run python -m support.view` to analyze your session

**Look for:** which tool did the agent call, what did it get back, and what
does the reply do about the delivery date it can't see?

Order 4417 was placed on 12 February, was on backorder, and was delivered on
3 March. The right answer counts from the delivery date. The delivery date is
only in the shipping system which our agent does not have access to yet.

---

## Connect a server and watch the window

### EX 1. Swap the function tool for the orders server

Today the agent reads orders with a Python function, `read_orders` in
`2-mcp/tools.py`. An MCP server we built for you offers the same data:
`2-mcp/servers/orders.py`. Open it: two functions marked
`@mcp.tool()`, and `mcp.run()` at the bottom. A server is a separate program:
the agent starts it with `python 2-mcp/servers/orders.py` and
talks to it over stdin/stdout.

Now give the agent the server instead of the function. In `2-mcp/agent.py`,
replace `StoreTools()` with Agno's `MCPTools`
(`from agno.tools.mcp import MCPTools`), which takes the command that starts
the server.

<details><summary>Stuck?</summary>

```python
tools=[MCPTools(command="python 2-mcp/servers/orders.py")],
```
</details>

Run `broken-headphones` and open the page.

**Look for:**

- The tool definitions now come from the server: `find_orders` and
  `read_order`. Click one. How does it differ from the definition of the
  old `read_orders` function?
- Compared with EX 0, the definitions take more tokens and the results far
  fewer. Which change comes from MCP, and which from how `orders.py` was
  written?

### EX 2. Connect the shop's admin server too

The platform the store's shop runs on ships its own MCP server: 46 tools for
orders, customers, products, refunds and more. More tools should make a more
capable agent, so add it next to the orders server and see if it helps:

```python
MCPTools(command="python 2-mcp/servers/shop_admin.py"),
```

Run the same ticket again.

**Look for:**

- The window before the ticket arrives. How many tool definitions are
  there now, and how many tokens do they take?
- Tokens read over the run, compared with step 1.
- Which tools did the agent call? Did any of the new tools help it answer?
  How many of their definitions did it read at every call?
- Open a few of the new definitions. Who were these descriptions written for?

Did the agent get better? If not, take the server out: a server you don't
use still costs its definitions at every call.

---

## Build the shipping server

The store's shipping system is in-house: nobody ships an MCP server for it.
You write one, with the official MCP Python SDK.

### EX 3. Write the tool

Open `2-mcp/servers/shipping.py` and do the three TODOs:

1. A tool, with `@mcp.tool()`. Its name, its inputs and its docstring are
   all the model sees.
2. Its result: what the agent needs to answer the customer, as text, both
   for a parcel that arrived (`4417`) and for one still on its way (`5140`,
   the kettle of the `where-is-my-kettle` ticket).
   `store.shipment("4417")` gives you the full record.
3. Its errors: when the store raises `StoreError`, raise `ToolError` with a
   message that tells the model what to do next. Any other exception reaches
   the model as "Error executing tool ..." and nothing more.

### EX 4. Test it in the MCP Inspector

The Inspector is a page where you call a server's tools by hand, without an
agent:

```bash
mcp-inspector uv run python 2-mcp/servers/shipping.py
```

It opens in your browser. Under **Servers**, switch the server on (it is
listed as `uv`, the command that starts it).

- **Tools**: pick your tool. Is its description the one you meant to write?
- Call it with `4417`, `5140`, then with `9999` (no such order), then with `2577`
  (an order that was cancelled). What does the model get back in each case?
  Does your error tell it what to do next?


### EX 5. Connect it

Add it to the agent, next to the orders server, and run `broken-headphones`
again.

**Done when** the agent says the headphones were delivered on 3 March, and
`where-is-my-kettle` gets the promised date, 20 March.

### EX 6. Same server, another app

Your server isn't tied to the agent: any MCP client can start it. opencode,
the coding assistant in this codespace, is one. Create `exercises/opencode.json` and add the following to it:

```json
{
  "$schema": "https://opencode.ai/config.json",
  "mcp": {
    "shipping": {
      "type": "local",
      "command": ["uv", "run", "python", "2-mcp/servers/shipping.py"]
    }
  }
}
```

opencode adds this file to the `opencode.json` at the root of the repository,
which sets the model, and starts the server in the folder you started opencode
in. So start it from `exercises/`, check that the server connects, and ask:

```bash
cd exercises
opencode mcp list
opencode
```

"When was order 4417 delivered?"

**Look for:** opencode calls your tool as `shipping_shipment`: it puts the
server's name in front, so the tools of two servers can't clash. The
description and inputs are the ones the agent saw. You wrote no code for
opencode: the server stayed the same, only the client changed.

#### Dig deeper (optional): start the server yourself

So far the client starts the server: one server process per client, gone
when the client stops. A server can also run on its own and wait for
clients over HTTP. That is how vendors ship theirs: a URL, not a command.

1. At the bottom of `2-mcp/servers/shipping.py`, change `mcp.run()` to
   `mcp.run("streamable-http")`. Then, in its own terminal, from
   `exercises/`, start your server:

   ```bash
   uv run python 2-mcp/servers/shipping.py
   ```

   It listens on `http://127.0.0.1:8000/mcp`. Change it back to
   `mcp.run()` when you are done.
2. In `exercises/opencode.json`, swap the command for the URL:

   ```json
   "shipping": { "type": "remote", "url": "http://127.0.0.1:8000/mcp" }
   ```

3. Point the agent at the same server:
   `MCPTools(url="http://127.0.0.1:8000/mcp", transport="streamable-http")`.
4. Run the ticket, then ask opencode. Watch the server's terminal: the
   requests of both clients arrive at the same process.

**Discuss:** who starts the server, who stops it, and where can it run? What
does a server on a URL need that one on stdin/stdout doesn't?

---

## Advanced: (still needs to be reviewed)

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
4. Put the shop admin server back, but give the agent only the tools it needs:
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
   it on the page: the instructions block is now bigger.

**Discuss:** who decides that this policy goes into the window: the model,
the app or the user? What changes compared with a tool?

---

## Debrief questions

- What does one server cost before the ticket arrives?
- The agent read all 46 shop admin definitions at every call, and called
  tools that couldn't answer the ticket. What did that cost? What would
  have kept it away from them (fewer tools, clearer descriptions)?
- The shop admin server can refund (`create_refund`), even though the
  instructions say the agent can't. Who decided the agent gets that power?
- Would the shipping system need an MCP server at all, or would a plain
  function do? (The three questions from Part 3.)
