"""Skills: one possible solution. Copy it over exercises/3-skills/agent.py, and skills/ over exercises/3-skills/skills/."""

import os
from pathlib import Path

from agno.agent import Agent
from agno.db.in_memory import InMemoryDb
from agno.models.openai.like import OpenAILike
from agno.skills import LocalSkills, Skills
from dotenv import load_dotenv

from support.cli import main
from tools import StoreTools

load_dotenv()

HERE = Path(__file__).parent
SKILLS_FOLDER = str(HERE / "skills")  # one folder per skill, each with a SKILL.md

instructions = (HERE / "instructions.md").read_text()

skills = Skills(loaders=[LocalSkills(SKILLS_FOLDER)])

agent = Agent(
    name="Support agent",
    model=OpenAILike(
        id=os.getenv("MODEL"),
        base_url=os.getenv("MODEL_BASE_URL"),
        api_key=os.getenv("MODEL_API_KEY"),
    ),
    system_message=instructions + "\n" + skills.get_system_prompt_snippet(),
    tools=[StoreTools()],
    skills=skills,
    db=InMemoryDb(),
    tool_call_limit=10,
    telemetry=False,
)

if __name__ == "__main__":
    main(agent)
