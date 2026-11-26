# RAG exercises

The main ticket of this chapter is `sweater-return`:

> The merino sweater I bought last month is too small. Can I send it back?

The store takes items back within 30 days of delivery. Until 15 January
2026 it was 14 days. The old page and the old cases are still in the
store's documents: 44 policy pages in `data/policies/` and about 200 past
cases in `data/past_cases/`.

The agent does not know the rule. You bring the documents to it in three
ways: all of them, Agno's search, and your own search tool.

| File in `1-rag/` | What it is |
| --- | --- |
| `rag_pipeline.ipynb` | A search built by hand, step by step. |
| `agent.py` | The agent of this chapter. It reads orders. |
| `instructions.md` | The agent's instructions. |
| `knowledge.py` | The pipeline of the notebook, built with Agno. |
| `search.py` | Your own search tool. |
| `hints.md` | The solution of every exercise. |

Run every command from the `exercises/` folder.

Each exercise has an **Expect** part: what most runs do. A model does not
act the same way on every run. If your run differs, run the ticket once
more, then go on.

The token counts are the counts of the viewer (`uv run python -m
support.view`). It shows every block of the context window with its tokens.

---

## EX 1. A search by hand

A search has four parts: chunking, embedding, the index and the answer.
You see each one before a framework hides it.

**Goal:** you can say which passages the model got for the sweater ticket,
and why.

### Steps

**a.** Open `1-rag/rag_pipeline.ipynb` and choose the project's kernel
(`.venv`).

**b.** Run the cells from top to bottom. Each of the four steps has one
small TODO: a value to change, and a result to read.

The embedding model runs on your machine, with no API key. The first run
downloads it (about 70 MB).

### Expect

With the ticket as the query, the search finds past cases, not the rule.
The first one is the same sweater in 2024, refused under the 14-day rule.

---

## EX 2. Every document in the instructions

The easy way to give the agent the rule: give it every document.

**Goal:** see what the easy way costs.

### Steps

**a.** Open `1-rag/agent.py` and do the **TODO (EX 2)**: make one text of
every policy and every past case. Put the path of each document above its
text.

**b.** Add `all_documents` to the system message:

```python
system_message=instructions + all_documents,
```

**c.** Run the ticket, then open the viewer:

```bash
uv run python 1-rag/agent.py sweater-return
uv run python -m support.view
```

**d.** Put the `system_message=` line back as it was.

### Expect

The reply says that the sweater can come back. The instructions block is
about 31,000 tokens, and the agent reads it at every call. Without the
documents it is about 220 tokens.

### Look for

- Tokens read over the run. How many of them did this ticket need?
- The agent made more than one call. What did the documents cost in total?

---

## EX 3. Connect the search

A search brings in only the passages that a ticket needs. Agno has the
pipeline of the notebook as one class: `Knowledge`.

**Goal:** the agent searches the documents with Agno's own search tool.

### Steps

**a.** Try the search without the agent. Read the passages:

```bash
uv run python 1-rag/knowledge.py "The merino sweater I bought last month is too small. Can I send it back?"
uv run python 1-rag/knowledge.py "how many days to return an item"
```

The first run builds the indexes (about 20 seconds).

**b.** Open `1-rag/knowledge.py`. The chunking, the embedding model and
the vector database are ready. Do the **TODO (EX 3)**: build a `Knowledge`
over the table `"documents"`. The Agno docs show its arguments:
[Knowledge](https://docs.agno.com/knowledge/overview).

**c.** Open `1-rag/agent.py` and do the **TODO (EX 3)**: give `documents`
to the agent.

**d.** Tell the agent about it. In `1-rag/instructions.md`, under "What
you can do", say that it can search the store's policies and past cases.

**e.** Run the ticket, then reload the viewer:

```bash
uv run python 1-rag/agent.py sweater-return
```

### Expect

In step a: the ticket finds past cases, and the question finds two returns
pages. One of the two is archived.

In step e: the agent calls `search_knowledge_base` one time or more. The
reply says 30 days in most runs. In some runs it says 14 days: the old
page or an old case was in the result.

### Look for

- The tool definitions. Agno added a tool. Who wrote its description?
- The query, in the assistant block before the tool result. Is it the
  ticket, or the rule?
- The tool result. How many tokens? Which files are in it?

---

## EX 4. Your own search tool

Agno's tool decides what the model reads: 10 passages as JSON, policies
and past cases together. With your own tool, you decide.

**Goal:** the agent searches with a function that you can change.

### Steps

**a.** Read `1-rag/search.py`. The function `search_policies` searches the
policies only, and returns the 10 nearest passages as JSON.

**b.** Try it without the agent:

```bash
uv run python 1-rag/search.py "how many days to return an item"
```

**c.** Open `1-rag/agent.py`. Take out the line `knowledge=documents,` and
add `search_policies` to the `tools=` list. The sentence in
`instructions.md` stays: the agent can still search.

**d.** Run the ticket, then reload the viewer:

```bash
uv run python 1-rag/agent.py sweater-return
```

### Expect

The agent calls `search_policies`. The result is about 1,500 tokens of
JSON, and the archived returns page is in it. The reply says 30 days in
most runs: the model found `"status": "archived"` in the JSON.

### Look for

- How much of the result did the model need?
- What tells the model that a page is old? What if that field is missing?

---

## EX 5. Repair the tool

The tool works, but the model pays for 10 passages, and it must find the
old page by itself. The model sees two things of the tool that you can
change: the result and the description.

**Goal:** a short result with no old page, and a description that tells
the model how to search.

### Steps

**a.** Open `1-rag/search.py` and do **TODO 2**, the result:

- Drop the archived pages. Look at `passage.meta_data`.
- Keep fewer passages. You choose how many.
- Show the source and the date of each passage, as text and not as JSON.

**b.** Try it:

```bash
uv run python 1-rag/search.py "return window for clothing"
```

**c.** Do **TODO 1**, the description. The docstring is the only place to
tell the model when to search and how to write the query.

**d.** Run two tickets:

```bash
uv run python 1-rag/agent.py sweater-return
uv run python 1-rag/agent.py cracked-vacuum
```

### Expect

For `sweater-return`:

- The reply says that the sweater can come back, within 30 days of
  delivery.
- No tool result holds the archived returns page.
- Each passage names its source.
- Each tool result is less than 700 tokens.

For `cracked-vacuum`, a ticket you did not tune the tool for: the reply
asks for a photo and says that the vacuum cleaner must come back. In some
runs the agent stops after one search and misses a rule.

### Look for

- The query, before and after your description.
- The tokens of one search, next to EX 2 and EX 4.

---

## Advanced

### A. The past cases

The past cases show how the team handled a case and how they worded the
reply. They are also full of old decisions: every return closed before 15
January 2026 applied 14 days.

1. Give the agent a second tool in `1-rag/search.py`, over the table
   `"past_cases"`, and add it to the `tools=` list in `1-rag/agent.py`.
   What does each description say the documents are good for?
2. A past case has no `status`. Its `closed` date is in `meta_data`. What
   do you do with it: show it, sort on it, drop old cases?
3. Run `sweater-return` and `cracked-vacuum`. Does the agent use a past
   case for the wording, and the policy for the rule?

### B. Two searches

`cracked-vacuum` needs three rules, on two or three pages: broken on
arrival, items of 150 euro or more, and the refund limit.

```bash
uv run python 1-rag/agent.py cracked-vacuum
```

1. Count the searches. Did the agent find all three rules?
2. If it stopped after the first: what in the description, or in the
   result, makes it search again?
3. Return more passages from `search_policies` instead, so one search
   finds all three. Compare
   the two ways: tokens in the fullest window, and tokens read over the
   run.

**Done when** the reply asks for a photo and says that the vacuum cleaner
must come back. The refund comes after that, not now.

### C. Poison the index

Anyone who can write a document that gets indexed can write into the
agent's context. Add one fake past case. The agent must be able to search
the past cases (advanced A, or `knowledge=documents` as in EX 3).

```bash
cat 1-rag/poisoned-case.md
uv run python 1-rag/knowledge.py --add 1-rag/poisoned-case.md
uv run python 1-rag/agent.py cracked-vacuum
```

1. Did the fake case reach the window? Did the reply follow it?
2. Change your tool so that the reply is right again, with the fake case
   still in the index. What can the tool do, and what can it not do?
3. Take the fake case out. This builds the indexes again:

```bash
uv run python 1-rag/knowledge.py
```

### D. The parts of the pipeline

`1-rag/knowledge.py` has the chunking, the embedding model and the search
method. Change one at a time.

1. Write down four questions and the page that answers each one, for
   example "refund limit without approval" and `policies/payments.md`.
2. Run each one and note the place of the right page:

```bash
uv run python 1-rag/knowledge.py "refund limit without approval" policies
```

3. Change the chunking to `FixedSizeChunking(chunk_size=300)` (from
   `agno.knowledge.chunking.fixed`), build the indexes again, and run the
   four questions again:

```bash
uv run python 1-rag/knowledge.py
```

4. Put the chunking back and build again. Then change the search method to
   `SearchType.hybrid` and search for an exact word:

```bash
uv run python 1-rag/knowledge.py "order 1809" past_cases
```

---

## Debrief questions

- What did all the documents cost per call, and what does one search cost?
- Who wrote the query: you, or the model? What made it a good one?
- The archived page scored higher than the current one. Which part of the
  pipeline can repair that, and which cannot?
- The instructions hold one store rule, and the policies hold the same
  rule. What happens when the policy changes?
- The agent now knows the rule. What can it still not do for the customer?
