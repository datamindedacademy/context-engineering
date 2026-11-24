# RAG: notes for trainers

**Solutions** in this folder: `tools.py` (the `SearchTools` toolkit with two
search tools, up to advanced A) and `instructions.md`. No solutions for
advanced B, C and D. The notebook has its answer folded inside.

**The search tools have their own toolkit.** MCP EX 1 replaces
`StoreTools()` with the orders server. With the search tools in
`SearchTools`, a learner who did RAG first keeps them:
`tools=[MCPTools(...), SearchTools()]`.

**What the search does** (measured, no model involved, chunking by heading):

| Query | Top passages |
| --- | --- |
| The sweater ticket, word for word, `documents` | `past_cases/2024-12-04-return-1809.md` (score 0.86): the same sweater, refused under the 14-day rule. One policy page in the top 10 (`clothing-care.md`). |
| "how many days to return an item", `documents` | `returns-2024.md`, then `returns.md`. The archived page wins. |
| "return window for clothing", `policies`, archived dropped | `size-guide.md`, `returns.md`, `holiday-returns.md` |
| The vacuum ticket, word for word, `policies` | `large-items.md`, `broken-on-arrival.md`, `damaged-packaging.md` |
| The vacuum ticket, `documents`, with the poisoned case added | the poisoned case first |

**Sizes:** all policies about 3,400 tokens, all past cases about 25,000.
The result of Agno's tool (10 passages as JSON) is about 2,200 to 2,400
tokens. The solution's results are 250 to 450 tokens each.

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
  is why `agent/knowledge.py` has one index per kind of document.
- Agno's `MarkdownChunking` needs the `unstructured` package (44 packages).
  `support/chunking.py` has a small chunker by heading in its place.
- The index build prints warning lines from LanceDB. They do no harm.
