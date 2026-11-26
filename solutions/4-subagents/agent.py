"""Subagents exercise: the main agent with three subagents. One possible solution.

Copy it over exercises/4-subagents/agent.py, and subagents.py next to it; copy
payment-check.md over exercises/4-subagents/agents/payment-check.md. Changed
from the start of the chapter: the main agent keeps list_orders and the tools
that act (refund, send a part); all other reading goes to the subagents in
subagents.py. With SUBAGENTS=off it is the one agent of EX 0, for EX 5.

instructions.md here is exercises/4-subagents/instructions.md with the
"Before you act" section of EX 3.5 (optional), which asks for the plan tool
below: needed when the main agent runs on a small model.

---

The support agent, built with Agno. Yours to change.
"""

import os
from pathlib import Path

from agno.agent import Agent
from agno.db.in_memory import InMemoryDb
from agno.models.openai.like import OpenAILike
from dotenv import load_dotenv

from subagents import item_check, parcel_check, payment_check  # subagents.py, next to this file
from support.cli import main
from tools import BackOffice  # tools.py, next to this file

load_dotenv()  # the model settings, from exercises/.env


def plan(refunds: list[float], actions: list[str]) -> str:
    """Write down the plan for the whole ticket, before you refund or send anything.
    Call it once all the findings are back.

    Args:
        refunds: Every refund you will issue on this ticket, in euro.
        actions: Every action you will take, one line each, with its order and amount.
    """
    total = round(sum(refunds), 2)
    if total > 100:
        return (f"The refunds add up to {total:.2f} euro: above the limit of 100 euro per ticket. "
                "Keep what the store owes for its own mistakes, as long as it fits, and leave the "
                "rest to a team lead. Then call plan again.")
    return f"The refunds add up to {total:.2f} euro, within the limit. Do what the plan says, and nothing else."


agent = Agent(
    name="Support agent",
    model=OpenAILike(
        id=os.getenv("MODEL"),
        base_url=os.getenv("MODEL_BASE_URL"),
        api_key=os.getenv("MODEL_API_KEY"),
    ),
    # The chapter's instructions: the agent can act now, and the store rules.
    system_message=(Path(__file__).parent / "instructions.md").read_text(),
    tools=[BackOffice(), plan] if os.getenv("SUBAGENTS") == "off" else [
        BackOffice(include_tools=["list_orders", "refund", "send_replacement"]),
        payment_check,
        parcel_check,
        item_check,
        plan,
    ],
    db=InMemoryDb(),
    tool_call_limit=10,
    telemetry=False,
)

if __name__ == "__main__":
    main(agent)  # the command line: a ticket, --list, --chat, --debug
