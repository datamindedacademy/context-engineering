"""Run an agent from the terminal. Provided.

Every chapter has its own agent, and its agent.py ends with main(agent).
From the exercises/ folder:

    uv run python 1-rag/agent.py --list                 the store's tickets
    uv run python 1-rag/agent.py sweater-return         one ticket, one reply
    uv run python 1-rag/agent.py sweater-return --chat  then keep writing to the agent
    uv run python 1-rag/agent.py --chat                 write the first message yourself

Agno prints the conversation (aprint_response, acli_app). Every conversation
is recorded in runs/ (see support/trace.py), and the page runs/view.html is
rebuilt after every message. Open it once, then reload it. In a codespace
the line printed after each message is its localhost address instead.
"""

import argparse
import asyncio
import os
import sys

from agno.tools.mcp import MCPTools

from support.store import store
from support.trace import Trace
from support.view import IN_CODESPACE, build_page, serve


async def converse(agent, first: str | None, chat: bool, **ids):
    # Start the MCP servers once, so they live as long as the conversation.
    # (Left to itself, Agno starts and stops them at every message.)
    servers = [t for t in agent.tools or [] if isinstance(t, MCPTools)]
    for server in servers:
        await server.connect()
    try:
        if chat:
            await agent.acli_app(input=first, user="you", emoji="", exit_on=["", "exit", "quit"], **ids)
        else:
            await agent.aprint_response(first, **ids)
    finally:
        for server in servers:
            await server.close()


def main(agent):
    """The command line of one agent: call it at the end of the chapter's agent.py."""
    p = argparse.ArgumentParser(prog=f"python {sys.argv[0]}")
    p.add_argument("ticket", nargs="?", help="a ticket id (see --list)")
    p.add_argument("--list", action="store_true", help="list the store's tickets")
    p.add_argument("--chat", action="store_true", help="keep the conversation going: an empty line ends it")
    p.add_argument("--debug", action="store_true", help="print every message Agno sends, in the terminal")
    a = p.parse_args()

    if a.list or not (a.ticket or a.chat):
        for t in store.tickets.values():
            print(f"{t['ticket_id']:<20} {t['customer_id']}  {t['text']}")
        return
    if a.ticket and a.ticket not in store.tickets:
        sys.exit(f"No ticket {a.ticket!r}. Run with --list to see them.")

    if missing := [v for v in ("MODEL", "MODEL_BASE_URL", "MODEL_API_KEY") if not os.getenv(v)]:
        sys.exit(f"{', '.join(missing)} not set. Copy exercises/.env.example to exercises/.env "
                 "and put your key in it.")

    first, user_id = None, None
    if ticket := store.tickets.get(a.ticket):
        customer = store.customer(ticket["customer_id"])
        user_id = customer["customer_id"]
        first = (f"Ticket from {customer['name']} (customer id {user_id}), "
                 f"sent {ticket['sent_at']}:\n\n{ticket['text']}")

    agent.debug_mode = a.debug
    trace = Trace(a.ticket or "chat", meta={"ticket_id": a.ticket, "customer_id": user_id,
                                            "model": agent.model.id})
    trace.attach(agent)

    try:
        asyncio.run(converse(agent, first, a.chat, session_id=trace.id, user_id=user_id))
    except KeyboardInterrupt:
        print()
    except Exception as e:
        trace.end(f"The run failed: {e}", status="error", actions=store.actions)
        print(f"The run failed: {e}")
    finally:
        for action in store.actions:
            print("action:", action)
        print(f"Trace: {trace.path}")
        page = build_page()
        print(f"See what the model read: open {serve() if IN_CODESPACE else page}")
