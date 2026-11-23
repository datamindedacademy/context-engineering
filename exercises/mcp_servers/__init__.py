"""MCP servers for the store's systems.

| server   | what it is                                                        | yours? |
| -------- | ----------------------------------------------------------------- | ------ |
| orders   | a small server over the orders, two tools written for the model   | no     |
| shopify  | a stand-in for a big vendor server: one tool per API endpoint     | no     |
| shipping | the in-house shipping system: nobody ships a server for it        | yes    |
| actions  | payments and returns: charges, refunds, labels, replacements      | no     |

Each one is a separate process. An agent starts it and talks to it over
stdin/stdout (the stdio transport), from the `exercises/` folder:

    python -m mcp_servers.orders
"""
