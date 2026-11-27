~1.5 min. The exercise of this chapter, in one picture. The ticket is the one from the start: the merino sweater that is too small. What makes it hard: the store takes items back within 30 days of delivery, but until 15 January 2026 it was 14 days, and the old returns page and the old cases are still in the store's documents, 44 policy pages and about 200 past cases. The old page looks like the answer, and you will see the search find it.

[click] Five steps, one per exercise (`exercises/1-rag/README.md`):
1. A search by hand, in the notebook `rag_pipeline.ipynb`: chunking, embedding, the index and the answer, before a framework hides them. With the ticket as the query, the search finds past cases, not the rule: the first one is the same sweater in 2024, refused under the 14-day rule.
2. Every document in the instructions: the agent gets the rule right, and you see what it costs. The instructions grow from about 220 tokens to about 31,000, read at every call.
3. Agno's search, connected to the agent: Agno, the framework of the exercises, has the notebook's pipeline as one class, `Knowledge`. The agent gets a search tool that Agno wrote.
4. Your own search tool over the policies, `search_policies` in `search.py`: it returns the 10 nearest passages as JSON, the archived page among them.
5. Repair the tool: its result (drop the archived pages, keep fewer, show the source and the date of each passage) and its description (when to search, and how to write the query). Every result under 700 tokens.
The advanced part adds a search over the past cases, two searches for one ticket, a poisoned past case, and the components of Part 2 one at a time.

[click] Watch the viewer after every run: `runs/view.html`, the page the agent rebuilds after each message (or `uv run python -m support.view`). It shows each model call as a context window, like the slides, with a token count per block. Look at the tokens of each block and over the run, the query the model writes before the tool result (the ticket, or the rule?), and the files in each tool result.

Bridge: open `exercises/1-rag/README.md` and start with the notebook. After the exercise, the agent knows the store's rules, but not the facts of the order, and it cannot act on them. That is where the MCP chapter starts.
