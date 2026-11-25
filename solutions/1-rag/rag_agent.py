"""RAG exercise: what the chapter connects to the agent. One possible solution, up to advanced A.

Copy it over exercises/1-rag/rag_agent.py, and search.py over
exercises/1-rag/search.py, to use it.
"""

from search import search_past_cases, search_policies

# Text added to the end of the agent's instructions.
instructions = """

## Search

You can search the store's policies and past cases. Search the policies for the rule that applies before you decide what the store should do.
"""

# No index for Agno to search by itself: the two tools below replace Agno's own search tool.
knowledge = None

tools = [search_policies, search_past_cases]
