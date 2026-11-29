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

Docs: [Agno `MCPTools` over stdio](https://docs.agno.com/tools/mcp/transports/stdio),
[MCP architecture: host, client, server](https://modelcontextprotocol.io/docs/learn/architecture)

<details><summary>Stuck?</summary>

```python
tools=[MCPTools(command="python 2-mcp/servers/orders.py")],
```
</details>

Run `broken-headphones` and open the page.

**Look for:**

- The tool definitions now come from the MCP server we connected. It
  provides two tools: `find_orders` and `read_order`. Click one and look at
  its name, description and inputs. Can you find where each part comes from
  in `2-mcp/servers/orders.py`?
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

Docs (MCP Python SDK v2): [Tools](https://py.sdk.modelcontextprotocol.io/servers/tools/),
[Handling errors](https://py.sdk.modelcontextprotocol.io/servers/handling-errors/)

### EX 4. Test it in the MCP Inspector

The Inspector is a page where you call a server's tools by hand, without an
agent:

```bash
mcp-inspector uv run python 2-mcp/servers/shipping.py
```

It opens in your browser. Under **Servers**, switch the server on (it is
listed as `uv`, the command that starts it).

- **Tools**: pick your tool. Is its description the one you meant to write?
- Call it with `4417`, `5140`, then with `9999` (no such order). What does the model get back in each case?
  Does your error tell it what to do next?

Docs: [MCP Inspector](https://modelcontextprotocol.io/docs/tools/inspector)


### EX 5. Connect it

Add it to the agent, next to the orders server, and run `broken-headphones`
again.

**Done when** the agent says the headphones were delivered on 3 March, and
`where-is-my-kettle` gets the promised date, 20 March.

### EX 6. Same server, another app

Your server isn't tied to the agent: any MCP client can start it. opencode,
the coding assistant in this codespace, is one. You add an MCP server to opencode with one terminal command:

```bash
opencode mcp add shipping -- uv run python 2-mcp/servers/shipping.py
```

Start it from `exercises/`, check that the server connects, and ask:

```bash
cd exercises
opencode mcp list
opencode
```

"When was order 4417 delivered?"

**Look for:** opencode calls your tool as `shipping_shipment`: it puts the
server's name in front, so the tools of two servers can't clash. The
description and inputs are the ones the agent saw. You wrote no additional code for
opencode: the server stayed the same.

Docs: [opencode MCP servers](https://opencode.ai/docs/mcp-servers)

#### Dig deeper (optional): start the server yourself

You may have noticed that we always give the harness the command that
starts the server. That is because so far the harness starts the server,
and when we close the harness, the server stops too. A server can also run
on its own and wait for clients to connect over HTTP. That is how vendors
ship theirs.

1. At the bottom of `2-mcp/servers/shipping.py`, change `mcp.run()` to
   `mcp.run("streamable-http")`. Then, in its own terminal, from
   `exercises/`, start your server:

   ```bash
   uv run python 2-mcp/servers/shipping.py
   ```

   It listens on `http://127.0.0.1:8000/mcp`.
2. Remove the server you connected to opencode in EX 6 by deleting the file
   `exercises/opencode.json`. Then connect opencode to the running server:

   ```bash
   opencode mcp add shipping --url http://127.0.0.1:8000/mcp
   ```

3. Point the agent at the same server:
   `MCPTools(url="http://127.0.0.1:8000/mcp", transport="streamable-http")`.
4. Run the ticket, then ask opencode. Watch the server's terminal: the
   requests of both clients arrive at the same process.

**Discuss:** who starts the server, who stops it, and where can it run? What
does a server on a URL need that one on stdin/stdout doesn't?

Docs: [Running your server (SDK)](https://py.sdk.modelcontextprotocol.io/run/),
[Agno `MCPTools` over HTTP](https://docs.agno.com/tools/mcp/transports/streamable_http),
[MCP transports (spec)](https://modelcontextprotocol.io/specification/latest/basic/transports)

---

### Resources and prompts (Optional)

A server can offer more than tools: resources (documents to read) and
prompts (templates to start a conversation from). The MCP spec gives each
one to a different party: the model calls tools, the app picks resources,
the user picks prompts.

1. Add the store's policies to your shipping server, one resource each:
   loop over `store.policies()` (each document has a `.path` and a `.text`)
   and call `mcp.add_resource(TextResource(uri=..., name=..., text=...))`,
   with `TextResource` from `mcp.server.mcpserver.resources`. The file name
   makes a good URI: `policy://returns`, `policy://late-delivery`.
2. Add one prompt with `@mcp.prompt()`: a reply template for a late
   delivery that takes an order number.
3. Find both in the Inspector, under **Resources** and **Prompts**.
4. Restart opencode from `exercises/`. Type `/shipping:` and pick your
   prompt, with `5140` as the order number. Then ask: "What does the
   store's returns policy say? Use the shipping server."

**Look for:** in opencode the prompt is a slash command: you chose it. The
policy came in through a tool call, `read_mcp_resource`: the model chose it.
Now run `broken-headphones` with the agent again: the page shows no
resources and no prompts. `MCPTools` only passes tools on.

**Discuss:** the spec says the app picks resources. Agno ignores them and
opencode lets the model pick them. Who should decide that a policy goes
into the window, and what does each choice cost?

Docs: SDK [Resources](https://py.sdk.modelcontextprotocol.io/servers/resources/)
and [Prompts](https://py.sdk.modelcontextprotocol.io/servers/prompts/);
spec [Resources](https://modelcontextprotocol.io/specification/latest/server/resources)
and [Prompts](https://modelcontextprotocol.io/specification/latest/server/prompts)
