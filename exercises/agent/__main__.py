"""Run the agent from the terminal. Provided.

    uv run python -m agent --list                    the store's tickets
    uv run python -m agent broken-headphones         one ticket, one reply
    uv run python -m agent broken-headphones --chat  then keep writing to the agent
    uv run python -m agent --chat                    write the first message yourself

Every conversation is recorded in runs/ (see lab/trace.py), and the page
runs/view.html is rebuilt after every message. Open it once, then reload it.
"""

import argparse
import asyncio
import os
import sys

from agent.agent import build_agent
from lab.trace import Trace
from lab.view import build_page
from lab.window import context_window
from store import Store


def ticket_message(ticket: dict, store: Store) -> str:
    customer = store.customer(ticket["customer_id"])
    return (f"Ticket from {customer['name']} (customer id {customer['customer_id']}), "
            f"sent {ticket['sent_at']}:\n\n{ticket['text']}")


def mcp_tools(agent) -> list:
    from agno.tools.mcp import MCPTools
    return [t for t in agent.tools or [] if isinstance(t, MCPTools)]


async def ask(prompt: str) -> str:
    try:
        return (await asyncio.to_thread(input, prompt)).strip()
    except EOFError:
        return ""


async def converse(first: str | None, chat: bool, trace: Trace, store: Store, agent, user_id: str | None):
    # Start the MCP servers once, so they live as long as the conversation.
    # (Left to itself, Agno starts and stops them at every message.)
    servers = mcp_tools(agent)
    for server in servers:
        await server.connect()
    try:
        message = first or await ask("you> ")
        while message:
            trace.turn(message)
            try:
                run = await agent.arun(message, session_id=trace.id, user_id=user_id)
                status = getattr(run, "status", None)
                reply, status = run.content or "", str(getattr(status, "value", status or "ok")).lower()
            except Exception as e:
                reply, status = f"The run failed: {e}", "error"
            trace.end(reply, status=status, actions=store.actions)
            build_page()  # so a reload of runs/view.html shows this message already
            print(f"\nagent> {reply}\n")
            message = await ask("you> ") if chat else ""
    finally:
        for server in servers:
            await server.close()


def main():
    p = argparse.ArgumentParser(prog="python -m agent")
    p.add_argument("ticket", nargs="?", help="a ticket id (see --list)")
    p.add_argument("--list", action="store_true", help="list the store's tickets")
    p.add_argument("--chat", action="store_true", help="keep the conversation going: an empty line ends it")
    p.add_argument("--debug", action="store_true", help="print every message Agno sends, in the terminal")
    a = p.parse_args()

    store = Store()
    if a.list or not (a.ticket or a.chat):
        for t in store.tickets.values():
            print(f"{t['ticket_id']:<20} {t['customer_id']}  {t['text']}")
        return
    if a.ticket and a.ticket not in store.tickets:
        sys.exit(f"No ticket {a.ticket!r}. Run with --list to see them.")
    if not os.environ.get("MODEL_API_KEY"):  # agent.agent loaded exercises/.env
        sys.exit("MODEL_API_KEY is not set. Copy exercises/.env.example to exercises/.env and put your key in it.")

    ticket = store.tickets.get(a.ticket)
    first = ticket_message(ticket, store) if ticket else None
    user_id = ticket["customer_id"] if ticket else None

    agent = build_agent(store)
    agent.debug_mode = a.debug
    trace = Trace(a.ticket or "chat", meta={"ticket_id": a.ticket, "customer_id": user_id,
                                            "model": agent.model.id,
                                            "context_window": context_window(agent.model.id, agent.model.base_url)})
    trace.attach(agent)
    if first:
        print(f"you> {first}")

    try:
        asyncio.run(converse(first, a.chat, trace, store, agent, user_id))
    except KeyboardInterrupt:
        print()
    finally:
        for action in store.actions:
            print("action:", action)
        page = build_page()
        print(f"Trace: {trace.path}")
        print(f"See what the model read: open {page}")


if __name__ == "__main__":
    main()
