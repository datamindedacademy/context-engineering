"""RAG exercise: the search tools. One possible solution, up to advanced A.

Copy it over exercises/1-rag/search.py to use it (and instructions.md over
exercises/1-rag/instructions.md), and give the agent both tools in
1-rag/agent.py: `from search import search_past_cases, search_policies` and
`tools=[StoreTools(), search_policies, search_past_cases]`. Take `knowledge=`
out of the agent: these tools replace the search tool that Agno adds.

Three decisions are in this file, and each one is about the context window:

- Two tools, one per kind of document. A policy says what the store allows
  today. A past case shows what the team did on one day. In one list the
  past cases push the policies out, because they look like the ticket.
- The descriptions tell the model how to write the query. A query that looks
  like the passage finds the passage; the customer's own words find other
  customers' words.
- The results are short: a few passages, each with its source and its date,
  and no archived page. The model can only judge a passage's age if it sees it.
"""

from knowledge import past_cases, policies


def search_policies(query: str) -> str:
    """Search the store's policies: the written rules for returns, refunds, broken or missing items, shipping, payments and warranty.

    Use it before you tell a customer what the store allows. The policies
    are the only source for a rule: never state a rule from memory.

    Returns the 5 passages nearest to the query, each with its source file
    and the date it was last updated. If none of them answers, search again
    with other words. One rule often points to another (a price limit, an
    approval): search for that one too.

    Args:
        query: The rule you need, in a few words, as a policy page would
            say it. Good: "return window for clothing". Bad: the
            customer's message, or anything about this one order.
    """
    passages = policies.search(query, max_results=10)
    current = [p for p in passages if p.meta_data.get("status") != "archived"][:5]
    return "\n\n".join(
        f"[{p.meta_data['source']}, updated {p.meta_data.get('updated', 'unknown')}]\n{p.content}"
        for p in current)


def search_past_cases(query: str) -> str:
    """Search the closed tickets of the support team: for each one, the facts, the rule the team applied, the decision and the reply.

    Use it to see how the team handled a similar case and how they worded
    the reply. A past case is not a rule: it applied the policy of the day
    it was closed, and policies change. When a past case and a policy
    differ, the policy wins.

    Returns the 3 nearest cases, newest first, each with the date it was
    closed.

    Args:
        query: The situation, in a few words. For example "sweater too
            small, return after three weeks".
    """
    cases = sorted(past_cases.search(query, max_results=3), key=lambda p: p.meta_data["closed"], reverse=True)
    return "\n\n".join(f"[{p.meta_data['source']}, closed {p.meta_data['closed']}]\n{p.content}" for p in cases)
