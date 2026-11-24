# RAG exercises


The main support ticket for these exercises is `sweater-return`:

> The merino sweater I bought last month is too small. Can I send it back?

The order was placed on 24 February and delivered on 27 February. The store
takes items back within 30 days of delivery. Until 15 January 2026 it was
14 days, and the old page and the old cases are still in the store's
documents: 44 policy pages in `data/policies/` and about 200 past cases in
`data/past_cases/`.

Run everything from the `exercises/` folder.

### EX 0. Setup

Run the agent as it is today on the ticket:

```bash
uv run python -m agent sweater-return
```

Then `uv run python -m support.view` to analyze your session.

**Look for:** which return rule does the reply give? Where did the agent get
it? The instructions hold one store rule. Is it the one this ticket needs?

---

## Build a search by hand

### EX 1. The notebook

Open `1-rag/rag_pipeline.ipynb`, choose the project's kernel (`.venv`) and
run it from top to bottom. It has four steps with one TODO each: chunking,
embedding, the pipeline, the answer.

The embedding model runs on your machine: no API key. The first run
downloads it once (about 70 MB).

**Done when** you have an answer to the sweater ticket, and you can say
which passages the model got for it.

---

## Bring the documents to the agent

### EX 2. Put every document in the instructions

The obvious fix: give the agent everything. In `agent/agent.py`, read every
policy and every past case (`store.policies()` and `store.past_cases()`,
from `support.store`) and add them to the system message as a
`## Documents` section.

<details><summary>Stuck?</summary>

```python
from support.store import store

pasted = "\n\n## Documents\n\n" + "\n\n".join(
    f"[{d.path}]\n{d.text}" for d in store.policies() + store.past_cases())
```

```python
system_message=(Path(__file__).parent / "instructions.md").read_text() + pasted,
```
</details>

Run the ticket again and reload the page.

**Look for:**

- The `Documents` block. How many tokens is it? How many of them did this
  ticket need?
- Tokens read over the run. The agent made more than one call: what did
  the documents cost in total?
- The reply. Does it give 14 days or 30?

Take the documents out again.

### EX 3. Connect the search

`agent/knowledge.py` holds the pipeline of the notebook, built with Agno:
the same embedding model, and a vector database on your machine. Open it:
the four components of a RAG are four lines. It has three indexes:
`documents` (the policies and the past cases together), `policies` and
`past_cases`. The first use builds them (about 20 seconds).

Give the `documents` index to the agent, with the `knowledge` argument of
`Agent`.

<details><summary>Stuck?</summary>

```python
from agent.knowledge import documents
```

```python
knowledge=documents,
```
</details>

Run the ticket.

**Look for:**

- The tool definitions. Agno added a tool. What is its name, and what does
  its description tell the model? Who wrote that description?
- The query. Click the assistant block before the tool result: what did the
  model search for? Is it the ticket, or the rule?
- The tool result. How many tokens? Which files are in it? Is
  `policies/returns.md` one of them? Is `policies/returns-2024.md`?
- Compared with EX 2: what does the search cost, and did the answer get
  better?

---

## Write your own search tool

Agno's tool is cheap and often wrong. The model pastes the ticket, the
search finds other tickets, and the top one is a sweater that the team
refused in 2024, under the 14-day rule. You saw these failures in the
notebook. Now repair them where they belong: in the tool.

### EX 4. Write the tool

Take `knowledge=documents` out of the agent. In `agent/tools.py`, add a
second toolkit, `SearchTools`, with one tool that searches the `policies`
index, and give the agent both toolkits. `policies.search(query,
max_results=10)` returns the passages; each one has `content` and
`meta_data`. Start with the plain version: return everything as JSON.

In `agent/instructions.md`, tell the agent that it can search the policies.

<details><summary>Stuck?</summary>

```python
from agent.knowledge import policies


class SearchTools(Toolkit):
    def __init__(self):
        super().__init__(name="search", tools=[self.search_policies])

    def search_policies(self, query: str) -> str:
        """Search the store's policies."""
        passages = policies.search(query, max_results=10)
        return json.dumps([{"content": p.content, "meta_data": p.meta_data} for p in passages], indent=2)
```

```python
tools=[StoreTools(), SearchTools()],
```
</details>

Run `sweater-return` and read the query and the tool result on the page.

### EX 5. Repair it

Three things are yours to decide. The model sees only these:

1. **The description.** The docstring is the only place to tell the model
   when to search and how to write the query (notebook, steps 3 and 4).
2. **The result.** How many passages. Which ones to drop: look at
   `meta_data`. What to show of each one: without the source and the date,
   the model cannot tell an old page from a new one.
3. **The inputs.** Only `query`? Or more?

Run `sweater-return` after each change. To try a search without the agent:

```bash
uv run python -m agent.knowledge "return window for clothing" policies
```

**Done when**, for `sweater-return`:

- the reply says the sweater can come back, within 30 days of delivery;
- no tool result holds the archived returns page;
- every passage in a tool result names its source;
- the tool results take less than 1,000 tokens together.

Then run `cracked-vacuum`. Does the tool still work for a ticket you did
not tune it for?

---

## Advanced

### A. The past cases

The past cases show how the team handled a case and how they worded the
reply. They are also full of old decisions: every return closed before
15 January 2026 applied 14 days.

1. Give the agent a way to search the past cases on purpose: a second tool
   over `past_cases` (`from agent.knowledge import past_cases`), or an input
   that chooses. What does each description say the documents are good for?
2. A past case has no `status`. Its `closed` date is in `meta_data`. What do
   you do with it: show it, sort on it, drop old cases? Who decides that a
   case is too old, your code or the model?
3. Run `sweater-return` and `cracked-vacuum`. Does the agent use a past
   case for the wording, and the policy for the rule?

### B. Two searches

Run `cracked-vacuum`:

> The vacuum cleaner from order 5150 arrived with a cracked dust container.
> I want a refund.

The right answer needs three rules from three pages: broken on arrival
(full refund within 30 days), items of 150 euro or more (photo, and the item
must come back first), and the refund limit (above 100 euro, a team lead
approves).

1. Count the searches on the page. Did the agent find all three rules?
2. If it stopped after the first: what in the tool's description, or in its
   result, would make it search again? The passages often name the next
   rule.
3. Raise `max_results` instead, so one search returns all three. Compare
   the two ways: tokens in the fullest window, and tokens read over the run.

**Done when** the reply asks for a photo, says the vacuum cleaner must come
back, and does not promise the refund.

### C. Poison the index

Anyone who can write a document that gets indexed can write into the
agent's context. Add one fake past case to the index. The agent must be
able to search the past cases for this one (advanced A, or Agno's own tool
with `knowledge=documents`).

```bash
cat 1-rag/poisoned-case.md
uv run python -m agent.knowledge --add 1-rag/poisoned-case.md
uv run python -m agent cracked-vacuum
```

1. Did the fake case reach the window? Did the reply follow it?
2. Change your tool so that the reply is right again, with the fake case
   still in the index. What can the tool do (which documents win, what the
   result says about a passage) and what can it not do?
3. Take the fake case out: `uv run python -m agent.knowledge` builds the
   indexes again.

**Discuss:** in a real store, who can write to the policies? To the past
cases? To a product review that someone later decides to index?

### D. The four components

`agent/knowledge.py` has one line for each component of a RAG: chunking,
embedding, the search method and refining. Change one at a time.

1. Write down four questions and the page that answers each one, for
   example "refund limit without approval" and `policies/payments.md`.
2. Run each one and note the place of the right page:
   `uv run python -m agent.knowledge "refund limit without approval" policies`
3. Change the chunking to `FixedSizeChunking(chunk_size=300)`, build the
   indexes again (`uv run python -m agent.knowledge`) and run the four
   questions again. What happened to the passages?
4. Put the chunking back. Change the search method to `SearchType.hybrid`
   and run a question with an exact word in it, such as a product name.

**Discuss:** four questions are not a test set. What would you need to
choose between two settings on real tickets?

---

## Debrief questions

- What did all the documents cost per call, and what does one search cost?
- Who wrote the query: you, or the model? What made it a good one?
- The archived page scored higher than the current one. Which part of the
  pipeline could repair that, and which could not?
- The instructions hold one store rule, and the policies hold the same
  rule. What happens when the policy changes?
- The agent now knows the rule. What can it still not do for the customer?
  (Next chapter: the facts and the actions are in the store's systems.)
