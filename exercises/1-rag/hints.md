# RAG: hints

One solution for each exercise. Try the exercise first.

## EX 1

The notebook has its answer in the last step, folded.

## EX 2

In `1-rag/agent.py`, in place of `all_documents = ""`:

```python
all_documents = "\n\n## Documents\n\n" + "\n\n".join(
    f"[{d.path}]\n{d.text}" for d in store.policies() + store.past_cases())
```

Inside `Agent(...)`:

```python
system_message=instructions + all_documents,
```

After the exercise, put it back:

```python
system_message=instructions,
```

## EX 3

In `1-rag/knowledge.py`, in place of `documents = None`:

```python
documents = Knowledge(vector_db=table("documents"))
```

In `1-rag/agent.py`, inside `Agent(...)`:

```python
knowledge=documents,
```

In `1-rag/instructions.md`, the first sentence under "What you can do":

```
You can read the customer's orders, and search the store's policies and past cases.
```

## EX 4

In `1-rag/agent.py`, delete the line `knowledge=documents,` and change the
`tools=` line:

```python
tools=[StoreTools(), search_policies],
```

## EX 5

TODO 2, in place of the `return` line: drop the archived pages, keep five,
and show the source and the date of each one.

```python
current = [p for p in passages if p.meta_data.get("status") != "archived"][:5]
return "\n\n".join(
    f"[{p.meta_data['source']}, updated {p.meta_data.get('updated', 'unknown')}]\n{p.content}"
    for p in current)
```

TODO 1, the docstring. Say what the policies are, when to search, and how
to write the query:

```python
"""Search the store's policies: the written rules for returns, refunds, broken or missing items, shipping, payments and warranty.

Use it before you tell a customer what the store allows. Never state a
rule from memory.

Returns the 5 passages nearest to the query, each with its source file
and the date it was last updated. If none of them answers, search again
with other words. One rule often points to another (a price limit, an
approval): search for that one too.

Args:
    query: The rule you need, in a few words, as a policy page would
        say it. Good: "return window for clothing". Bad: the
        customer's message, or anything about this one order.
"""
```

## Extra

In `1-rag/search.py`, under `search_policies`:

```python
past_cases = Knowledge(vector_db=table("past_cases"))


def search_past_cases(query: str) -> str:
    """Search the store's past cases: tickets that support closed before, each with the facts, the rule that was used and the decision.

    Use it to see how the store decided a ticket like this one. A past case
    is an example, not a rule: the rule may have changed since the case was
    closed. Check the rule with search_policies before you follow a case.

    Args:
        query: The customer's problem in a few words, for example
            "sweater too small, return".
    """
    passages = past_cases.search(query, max_results=3)
    return "\n\n".join(
        f"[{p.meta_data['source']}, closed {p.meta_data.get('closed', 'unknown')}]\n{p.content}"
        for p in passages)
```

In `1-rag/agent.py`, change the import and the `tools=` line:

```python
from search import search_past_cases, search_policies
```

```python
tools=[StoreTools(), search_policies, search_past_cases],
```
