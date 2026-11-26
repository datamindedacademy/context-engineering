"""Subagents exercise: three defined subagents. One possible solution.

Copy it to exercises/4-subagents/subagents.py, with agent.py next to it.

Each subagent is a tool of the main agent. Behind the tool, a new Agno agent
starts with an empty context: its own system message (a prompt file in
4-subagents/agents/), the brief, and only the read tool it needs. What it
answers last is the tool result: the only thing the main agent sees.
"""

import os
from pathlib import Path

from agno.agent import Agent
from agno.models.openai.like import OpenAILike

from support.trace import record
from tools import BackOffice  # tools.py, next to this file

PROMPTS = Path(__file__).resolve().parent / "agents"


async def run_subagent(name: str, prompt: str, tools: list[str], brief: str) -> str:
    subagent = Agent(
        name=name,
        model=OpenAILike(
            id=os.getenv("SUBAGENT_MODEL") or os.getenv("MODEL"),
            base_url=os.getenv("MODEL_BASE_URL"),
            api_key=os.getenv("MODEL_API_KEY"),
            max_tokens=2000,  # a finding is short: stop a subagent that rambles
        ),
        system_message=(PROMPTS / prompt).read_text(),
        tools=[BackOffice(include_tools=tools)],  # it can look, not act
        tool_call_limit=5,
        telemetry=False,
    )
    record(subagent)  # its model calls get their own lane on the page
    run = await subagent.arun(brief)
    return run.content or "The subagent returned nothing."


async def payment_check(brief: str) -> str:
    """Check a customer's card payments in a subagent, and get back one finding.

    Use it for every payment issue: a double charge, a charge the customer does
    not recognise. It reads the raw payment records, so you don't have to. It
    returns a JSON finding: what it found, the charge ids, and the options.

    Args:
        brief: The customer id, the order if you know it, and what to check.
    """
    return await run_subagent("payment_check", "payment-check.md", ["find_charges"], brief)


async def parcel_check(brief: str) -> str:
    """Check where the parcel of one order is in a subagent, and get back one finding.

    Use it for a late or lost parcel. It reads the shipment and its tracking
    events. It returns a JSON finding: the status, the days late, and the
    options the store's rules allow.

    Args:
        brief: The customer id, the order number, and what the customer says.
    """
    return await run_subagent("parcel_check", "parcel-check.md", ["read_shipment", "read_orders"], brief)


async def item_check(brief: str) -> str:
    """Check in a subagent whether a part was missing from a parcel, and get back one finding.

    Use it when the customer says an item or a part did not arrive. It reads
    the packing scans of the shipment. It returns a JSON finding with the SKU
    of the part to send.

    Args:
        brief: The order number and the missing part.
    """
    return await run_subagent("item_check", "item-check.md", ["read_shipment"], brief)
