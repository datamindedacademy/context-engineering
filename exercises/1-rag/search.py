"""The search tool over the store's policies. Yours to write (RAG exercises, EX 4 and EX 5).

A search tool is where you decide what the search puts in the context
window. The model sees three things of it: its inputs, its description (the
docstring) and its result.

To give it to the agent, in 1-rag/rag_agent.py:

    from search import search_policies

    tools = [search_policies]
"""

import json  # noqa: F401  (for TODO 1)

from knowledge import policies  # 1-rag/knowledge.py. Also there: past_cases, documents


def search_policies(query: str) -> str:
    # TODO 2 (EX 5): the description. It is the only place to tell the model when to search
    #   and how to write the query. Describe `query` under "Args:" too.
    """Search the store's policies.

    Args:
        query: What to search for.
    """
    # The 10 passages nearest to the query. Each passage has:
    #   passage.content    its text
    #   passage.meta_data  a dict: source (the file), updated (a date), and for some pages
    #                      status ("archived") and replaced_by
    passages = policies.search(query, max_results=10)

    # TODO 3 (EX 5): the result. Which passages do you drop (look at meta_data)? How many do
    #   you keep? What do you show of each one, so the model can tell an old page from a new one?

    # TODO 1 (EX 4): return the passages as text. Start plain: the content and the meta_data
    #   of every passage, as JSON (json.dumps).
    raise NotImplementedError("TODO 1 in 1-rag/search.py: return the passages as text.")
