"""Skills exercise: the agent with its skills. One possible solution.

Copy it over exercises/agent/agent.py, and the skills/ folder to
exercises/agent/skills/, to use it. Changed from the start: the agent has
skills. If your agent has the search tools of the RAG chapter or the servers
of the MCP chapter, keep them: add only the three lines on skills.

---

The support agent, built with Agno. Yours to change.
"""

import os
from pathlib import Path

from agno.agent import Agent
from agno.db.in_memory import InMemoryDb
from agno.models.openai.like import OpenAILike
from agno.skills import LocalSkills, Skills
from dotenv import load_dotenv

from agent.tools import StoreTools

load_dotenv()  # the model settings, from exercises/.env

HERE = Path(__file__).parent

# Every folder in agent/skills/ with a SKILL.md is a skill.
skills = Skills(loaders=[LocalSkills(str(HERE / "skills"))])

agent = Agent(
    name="Support agent",
    # Any provider that speaks the OpenAI chat format.
    model=OpenAILike(
        id=os.getenv("MODEL"),
        base_url=os.getenv("MODEL_BASE_URL"),
        api_key=os.getenv("MODEL_API_KEY"),
    ),
    # The whole system message: the instructions, then the list of skills (one name and one
    # description per skill). Agno adds nothing else to it.
    system_message=(HERE / "instructions.md").read_text() + "\n" + skills.get_system_prompt_snippet(),
    tools=[StoreTools()],
    skills=skills,  # adds the tools that load a skill, a reference or a script
    db=InMemoryDb(),  # keeps the conversation while the program runs; adds nothing to the context
    tool_call_limit=10,  # stops a run that keeps calling tools; raise it if you need more
    telemetry=False,
)
