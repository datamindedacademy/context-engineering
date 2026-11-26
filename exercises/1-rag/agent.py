"""The support agent of the RAG chapter. Run it from exercises/: uv run python 1-rag/agent.py sweater-return"""

import os
from pathlib import Path

from agno.agent import Agent
from agno.db.in_memory import InMemoryDb
from agno.models.openai.like import OpenAILike
from dotenv import load_dotenv

from knowledge import documents  # noqa: F401  (EX 3)
from search import search_policies  # noqa: F401  (EX 4)
from support.cli import main
from support.store import store  # noqa: F401  (EX 2)
from tools import StoreTools

load_dotenv()

instructions = (Path(__file__).parent / "instructions.md").read_text()

# TODO (EX 2): every policy and every past case, as one text.
#   store.policies() and store.past_cases() are lists. Each document has .path and .text.
all_documents = ""

agent = Agent(
    name="Support agent",
    model=OpenAILike(
        id=os.getenv("MODEL"),
        base_url=os.getenv("MODEL_BASE_URL"),
        api_key=os.getenv("MODEL_API_KEY"),
    ),
    system_message=instructions,  # EX 2: add all_documents
    # TODO (EX 3): give the agent `documents`, with the `knowledge` argument.
    tools=[StoreTools()],  # EX 4: add search_policies
    db=InMemoryDb(),
    tool_call_limit=10,
    telemetry=False,
)

if __name__ == "__main__":
    main(agent)
