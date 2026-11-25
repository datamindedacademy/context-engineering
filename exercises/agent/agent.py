"""The support agent, built with Agno.

A bare Agno agent: we give it the full system message ourselves and turn
every automatic context feature off, so the model reads only what we put
there. Agno runs the loop: it calls the model, runs the tools the model
asks for, appends their results, and calls the model again.

Each chapter connects its work to this agent from its own folder:
1-rag/rag_agent.py and 3-skills/skills_agent.py. They start empty, so the
agent starts bare. You change those files, not this one.
"""

import os
from pathlib import Path

import rag_agent as rag  # exercises/1-rag/rag_agent.py
import skills_agent as skills  # exercises/3-skills/skills_agent.py
from agno.agent import Agent
from agno.db.in_memory import InMemoryDb
from agno.models.openai.like import OpenAILike
from dotenv import load_dotenv

from agent.tools import StoreTools

load_dotenv()  # the model settings, from exercises/.env

agent = Agent(
    name="Support agent",
    # Any provider that speaks the OpenAI chat format.
    model=OpenAILike(
        id=os.getenv("MODEL"),
        base_url=os.getenv("MODEL_BASE_URL"),
        api_key=os.getenv("MODEL_API_KEY"),
    ),
    # The whole system message: the instructions, then what the chapters add. Agno adds nothing to it.
    system_message=(Path(__file__).parent / "instructions.md").read_text()
    + rag.instructions
    + skills.instructions,
    tools=[StoreTools(), *rag.tools],
    knowledge=rag.knowledge,  # an index that Agno searches itself; None until the RAG chapter
    skills=skills.skills,  # None until the Skills chapter
    db=InMemoryDb(),  # keeps the conversation while the program runs; adds nothing to the context
    tool_call_limit=10,  # stops a run that keeps calling tools; raise it if you need more
    telemetry=False,
)
