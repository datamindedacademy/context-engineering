"""The support agent of the Skills chapter. Run it from exercises/: uv run python 3-skills/agent.py broken-headphones"""

import os
from pathlib import Path

from agno.agent import Agent
from agno.db.in_memory import InMemoryDb
from agno.models.openai.like import OpenAILike
from agno.skills import LocalSkills, Skills  # noqa: F401  (EX 2)
from dotenv import load_dotenv

from support.cli import main
from tools import StoreTools

load_dotenv()

HERE = Path(__file__).parent
SKILLS_FOLDER = str(HERE / "skills")  # one folder per skill, each with a SKILL.md

instructions = (HERE / "instructions.md").read_text()
procedures = "".join("\n\n" + page.read_text() for page in sorted((HERE / "procedures").glob("*.md")))  # EX 1

# TODO 1 (EX 2): load the skills of SKILLS_FOLDER, with Skills and LocalSkills.
skills = None

agent = Agent(
    name="Support agent",
    model=OpenAILike(
        id=os.getenv("MODEL"),
        base_url=os.getenv("MODEL_BASE_URL"),
        api_key=os.getenv("MODEL_API_KEY"),
    ),
    # TODO 2 (EX 2): add the list of skills to the system message, and give `skills` to the agent.
    system_message=instructions,  # EX 1: add procedures
    tools=[StoreTools()],
    db=InMemoryDb(),
    tool_call_limit=10,
    telemetry=False,
)

if __name__ == "__main__":
    main(agent)
