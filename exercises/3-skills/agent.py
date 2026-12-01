"""The support agent of the Skills chapter. Run it from exercises/: uv run python 3-skills/agent.py broken-headphones"""

import os
from pathlib import Path

from agno.agent import Agent
from agno.db.in_memory import InMemoryDb
from agno.models.openai.like import OpenAILike
from agno.skills import LocalSkills, Skills  # noqa: F401  (EX 1)
from dotenv import load_dotenv

from support.cli import main
from tools import StoreTools

load_dotenv()

HERE = Path(__file__).parent
SKILLS_FOLDER = str(HERE / "skills")  # one folder per skill, each with a SKILL.md

instructions = (HERE / "instructions.md").read_text()

# TODO 1 (EX 1): load the skills of SKILLS_FOLDER, with Skills and LocalSkills.
skills = None

agent = Agent(
    name="Support agent",
    model=OpenAILike(
        id=os.getenv("MODEL"),
        base_url=os.getenv("MODEL_BASE_URL"),
        api_key=os.getenv("MODEL_API_KEY"),
    ),
    # TODO 2 (EX 1): add the list of skills to the system message, and give `skills` to the agent.
    system_message=instructions,
    tools=[StoreTools()],
    db=InMemoryDb(),
    tool_call_limit=10,
    telemetry=False,
)

if __name__ == "__main__":
    main(agent)
