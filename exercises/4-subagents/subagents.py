"""
Skeleton for the subagent tool used in the Subagents chapter of the exercises.
"""

import os
from pathlib import Path

from agno.agent import Agent
from agno.models.openai.like import OpenAILike

from support.trace import record  # shows the subagent's model calls on the page
from tools import BackOffice  # tools.py, next to this file

PROMPTS = Path(__file__).parent / "agents"  # the subagents' system messages


async def investigate(brief: str) -> str:
    """TODO (EX 1): what the main agent reads to decide when to call this tool.
    Say what it does, when to use it, and what comes back.

    Args:
        brief: TODO (EX 1): what the brief must hold.
    """
    system_message = (PROMPTS / "investigator.md").read_text()

    # TODO (EX 1)
    #    Build a new Agent, you can take inspiration from agent.py: the same model settings,
    #    the system_message we gave above and only the read tools:
    #    BackOffice(include_tools=["read_orders", "read_shipment", "find_charges"]).
    subagent = ...

    record(subagent) # this is needed to show the subagent in the context visualizer we use in the exercises
    run = await subagent.arun(brief)
    return run.content or "The subagent returned nothing."
