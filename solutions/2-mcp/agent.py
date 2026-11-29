"""MCP exercise: the agent with the orders and shipping servers. One possible solution.

Copy it over exercises/2-mcp/agent.py to use it. Changed from the start:
the StoreTools toolkit is gone, the tools come from two MCP servers.

---

The support agent, built with Agno. Yours to change.

A bare Agno agent: we give it the full system message ourselves and turn
every automatic context feature off, so the model reads only what we put
there. Agno runs the loop: it calls the model, runs the tools the model
asks for, appends their results, and calls the model again.

Agno has many switches that add to the context (history, memory, knowledge,
the date, ...). Each one you turn on shows up in the window. Try one, run a
ticket, and find what it added in the viewer.
"""

import os
from pathlib import Path

from agno.agent import Agent
from agno.db.in_memory import InMemoryDb
from agno.models.openai.like import OpenAILike
from agno.tools.mcp import MCPTools
from dotenv import load_dotenv

from support.cli import main

load_dotenv()  # the model settings, from exercises/.env

agent = Agent(
    name="Support agent",
    # Any provider that speaks the OpenAI chat format.
    model=OpenAILike(
        id=os.getenv("MODEL"),
        base_url=os.getenv("MODEL_BASE_URL"),
        api_key=os.getenv("MODEL_API_KEY"),
    ),
    # The whole system message: Agno adds nothing to it.
    system_message=(Path(__file__).parent / "instructions.md").read_text(),
    tools=[
        # Agno starts each server as a process, from the exercises/ folder,
        # and asks it for its tools (tools/list) at the start of every run.
        MCPTools(command="python 2-mcp/servers/orders.py"),
        MCPTools(command="python 2-mcp/servers/shipping.py"),
        # EX 2: the big vendor server. Watch the window fill.
        # MCPTools(command="python 2-mcp/servers/shop_admin.py"),
    ],
    db=InMemoryDb(),  # keeps the conversation while the program runs; adds nothing to the context
    tool_call_limit=10,  # stops a run that keeps calling tools; raise it if you need more
    telemetry=False,
)

if __name__ == "__main__":
    main(agent)  # the command line: a ticket, --list, --chat, --debug
