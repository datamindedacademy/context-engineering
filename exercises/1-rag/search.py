"""Your own search tool over the store's policies."""

import json
import sys

from agno.knowledge.knowledge import Knowledge

from knowledge import table

policies = Knowledge(vector_db=table("policies"))


def search_policies(query: str) -> str:
    # TODO 1 (EX 5): the description. Say when to search and how to write the query.
    """Search the store's policies.

    Args:
        query: What to search for.
    """
    # Each passage has .content (its text) and .meta_data: a dict with "source" (the file),
    # "updated" (a date) and, for an old page, "status" ("archived").
    passages = policies.search(query, max_results=10)

    # TODO 2 (EX 5): the result. Choose which passages the model gets, and what it sees of each one.
    return json.dumps([{"content": p.content, "meta_data": p.meta_data} for p in passages], indent=2)


if __name__ == "__main__":
    print(search_policies(sys.argv[1]))
