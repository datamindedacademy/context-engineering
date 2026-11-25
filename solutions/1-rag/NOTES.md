# RAG: notes for trainers

**Solutions** in this folder: `search.py` (two search tools as plain functions,
up to advanced A; it replaces the skeleton `exercises/1-rag/search.py`) and
`rag_agent.py` (what the chapter connects to the agent; it replaces
`exercises/1-rag/rag_agent.py`). No solutions for advanced B, C and D. The notebook has its
answer folded inside.

**Learners do not edit `agent/`.** `agent/agent.py` reads `instructions`,
`knowledge` and `tools` from `1-rag/rag_agent.py` (and `instructions` and
`skills` from `3-skills/skills_agent.py`). Both files start empty, so the
agent starts bare.

**MCP EX 1 and the search.** MCP EX 1 replaces `StoreTools()` in
`agent/agent.py` with the orders server. The line there is
`tools=[StoreTools(), *rag.tools]`: a learner who did RAG first keeps the
search by keeping `*rag.tools` in the list.

**Chapter files are imported by name.** `support/__init__.py` puts every
chapter folder (`exercises/1-rag`, ...) on the import path, so `agent.py`
can write `import rag_agent`, `rag_agent.py` can write `from search import
search_policies`, and `search.py` can write `from knowledge import policies`.

**What the search does** (measured, no model involved, chunking by heading):

| Query | Top passages |
| --- | --- |
| The sweater ticket, word for word, `documents` | `past_cases/2024-12-04-return-1809.md` (score 0.86): the same sweater, refused under the 14-day rule. One policy page in the top 10 (`clothing-care.md`). |
| "how many days to return an item", `documents` | `returns-2024.md`, then `returns.md`. The archived page wins. |
| "return window for clothing", `policies`, archived dropped | `size-guide.md`, `returns.md`, `holiday-returns.md` |
| The vacuum ticket, word for word, `policies` | `large-items.md`, `broken-on-arrival.md`, `damaged-packaging.md` |
| The vacuum ticket, `documents`, with the poisoned case added | the poisoned case first, indexed as `past_cases/2026-03-17-broken-item-5099.md` |

**Sizes:** all policies about 3,400 tokens, all past cases about 28,000.
The result of Agno's tool (10 passages as JSON) is about 2,200 to 2,400
tokens. The solution keeps 5 policy passages per search (with 3, the current
returns page is often cut: it ranks 5 to 8 for queries about a size). Its
results are 400 to 600 tokens each.

**Not tested with a model.** The notebook, the indexes and the solution
tools are tested, and the agent runs with them against a mock model. No run
with a real model was made: check each "Done when" with the course model
before the first session, and adjust the token limit of EX 5.

**Known gaps:**

- The instructions hold the rule for broken items ("Store rules"). So
  `broken-headphones` needs no search; the exercises use `sweater-return`
  and `cracked-vacuum`, whose rules are only in the policies.
- The policies alone (3,400 tokens) fit in a window easily. The cost in
  EX 2 comes from the past cases.
- The past cases come from templates (`support/generate.py`), so many look
  alike. That helps the near miss and makes the documents less real.
- The indexes are not committed (`exercises/index/`). The first search
  builds them: about 20 seconds on a laptop, longer on a small codespace.
  The notebook downloads the embedding model before that.
- Agno applies a metadata filter (`filters=`) after the search in LanceDB,
  so a filtered search can return fewer passages than asked, or none. That
  is why `1-rag/knowledge.py` has one index per kind of document.
- Agno's `MarkdownChunking` needs the `unstructured` package (44 packages).
  `support/chunking.py` has a small chunker by heading in its place.
- The index build prints warning lines from LanceDB. They do no harm.
