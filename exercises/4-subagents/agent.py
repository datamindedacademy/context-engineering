"""The support agent of the Subagents chapter, built with Agno. Yours to change.

    uv run python 4-subagents/agent.py three-issues     (from the exercises/ folder)

Every chapter has its own agent, in its own folder: this file, the tools in
tools.py and the instructions in instructions.md. What you change here
changes no other chapter.

In this chapter the agent can act. Its tools are the store's back office
(BackOffice in tools.py): it reads the raw records of the orders, the
shipments and the card payments, and it can refund and send a part.

A bare Agno agent: we give it the full system message ourselves and turn
every automatic context feature off, so the model reads only what we put
there. Agno runs the loop: it calls the model, runs the tools the model
asks for, appends their results, and calls the model again.
"""

import os
from pathlib import Path

from agno.agent import Agent
from agno.db.in_memory import InMemoryDb
from agno.models.openai.like import OpenAILike
from dotenv import load_dotenv

from support.cli import main
from tools import BackOffice  # tools.py, next to this file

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
    tools=[BackOffice()],  # every tool of the back office
    db=InMemoryDb(),  # keeps the conversation while the program runs; adds nothing to the context
    tool_call_limit=10,  # stops a run that keeps calling tools; raise it if you need more
    telemetry=False,
)

if __name__ == "__main__":
    main(agent)  # the command line: a ticket, --list, --chat, --debug
