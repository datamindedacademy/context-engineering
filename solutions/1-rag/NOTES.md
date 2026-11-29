# RAG: notes for trainers

**Solutions** in this folder: `search.py` (two search tools as plain functions,
up to advanced A; it replaces the skeleton `exercises/1-rag/search.py`) and
`instructions.md` (for `exercises/1-rag/instructions.md`). No solutions for
advanced B, C and D. The notebook has its answer folded inside.

**Learners connect their work in `1-rag/agent.py`.** The imports are ready
there, and TODO marks show where each exercise goes. `exercises/1-rag/hints.md`
holds the solution of each exercise.

**`knowledge.py` is short.** It holds the chunking, the embedding model and
the vector database (`table(name)`), and one TODO: the `Knowledge` over the
table `documents`. The housekeeping (filling the three tables, the command
line) is in `support/index.py`. `search.py` builds its own `Knowledge` over
the table `policies`.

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

**Measured with `anthropic/claude-haiku-5.5`, 26 November 2026**, on
`sweater-return`, three runs per line:

| Exercise | What happened |
| --- | --- |
| The bare agent | Does not know the rule, and says so. |
| EX 2, every document | Right (one run). About 31,000 tokens in the instructions. |
| EX 3, Agno's search | The model writes a query about the rule, not the ticket. Right in 2 of 3. One run said 14 days. Some runs search up to five times. |
| EX 4, the plain tool over the policies | Right in 3 of 3: the model reads `"status": "archived"` in the JSON. About 1,500 tokens per result. |
| EX 5, the solution's tool | Right in 3 of 3, two or three searches of about 460 tokens each. In 2 of 3 the reply adds that it must check the delivery date: the agent has no shipment tool in this chapter. |

So the old page breaks EX 3 only some of the time, and EX 5 is about the
cost and the form of the result more than about a wrong answer. The
"Expect" parts of the README say so.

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
  is why there is one table per kind of document.
- Agno's `MarkdownChunking` needs the `unstructured` package (44 packages).
  `support/chunking.py` has a small chunker by heading in its place.
- The index build prints warning lines from LanceDB. They do no harm.
