"""Skills exercise: the agent with its systems, its search and its skills. One possible solution.

Copy it over exercises/agent/agent.py to use it, with the other files of
solutions/skills/. Changed from the MCP solution: the actions server, the
search tools of the RAG exercise, and the skills (the list in the
instructions, and the tools that load a skill and run its scripts).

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

from agent.skills import make_skill_tools, skill_list
from agent.tools import make_tools
from store import Store

EXERCISES = Path(__file__).resolve().parent.parent
load_dotenv(EXERCISES / ".env")

INSTRUCTIONS = (Path(__file__).parent / "instructions.md").read_text()

# One line per skill, at the end of the instructions: read at every call.
# The body of a skill enters the window only when the model loads it.
INSTRUCTIONS = INSTRUCTIONS.rstrip() + "\n\n" + skill_list()


def model() -> OpenAILike:
    """Any provider that speaks the OpenAI chat format. Set in exercises/.env."""
    return OpenAILike(
        id=os.environ.get("MODEL", "anthropic/claude-haiku-5.5"),
        base_url=os.environ.get("MODEL_BASE_URL", "https://openrouter.ai/api/v1"),
        api_key=os.environ.get("MODEL_API_KEY") or "missing-key",
    )


def build_agent(store: Store | None = None) -> Agent:
    return Agent(
        id="support-agent",
        name="Support agent",
        model=model(),
        system_message=INSTRUCTIONS,  # the whole system message: Agno adds nothing to it
        tools=[
            # Agno starts each server as a process, from the exercises/ folder,
            # and asks it for its tools (tools/list) at the start of every run.
            MCPTools(command="python -m mcp_servers.orders"),
            MCPTools(command="python -m mcp_servers.shipping"),
            MCPTools(command="python -m mcp_servers.actions"),
            *make_tools(store or Store()),  # search_policies, search_past_cases
            *make_skill_tools(),  # load_skill, run_skill_script
        ],
        db=InMemoryDb(),  # keeps the conversation while the program runs; adds nothing to the context
        tool_call_limit=10,  # stops a run that keeps calling tools; raise it if you need more
        telemetry=False,
    )
