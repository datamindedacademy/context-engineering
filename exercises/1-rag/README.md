# RAG exercises (draft)

Two parts: a notebook, then the agent. Everyone does the notebook, then
simple and medium; advanced is for extra time, pick one of the four options.

| Level | What you do | Time |
| --- | --- | --- |
| Notebook | Build a search by hand: chunking, embeddings, the pipeline, the answer | ~20 min |
| Simple | Put every document in the window, then connect the search to the agent | ~10 min |
| Medium | Write your own search tool: the query, the old pages, the size of the result | ~20 min |
| Advanced | The past cases, two searches, a poisoned index, or the four components | ~15 min+ |

The ticket for most of it is `sweater-return`:

> The merino sweater I bought last month is too small. Can I send it back?

The order was placed on 24 February. The store takes items back within 30
days of delivery. Until 15 January 2026 it was 14 days, and the old page and
the old cases are still in the store's documents.

## What you get

| Path | What it is | Yours? |
| --- | --- | --- |
| `1-rag/rag_pipeline.ipynb` | The notebook: the pipeline in four steps, one TODO each | yes |
| `data/policies/` | 44 policy pages, about 3,400 tokens | no |
| `data/past_cases/` | About 200 closed tickets, about 25,000 tokens | no |
| `agent/knowledge.py` | The pipeline of the notebook in Agno: three indexes on your machine | yes |
| `agent/tools.py` | The agent's tools. You write the search tool here | yes |

The embedding model runs on your machine: no API key. The first run
downloads it once (about 70 MB) and builds the indexes (about 20 seconds).

Run everything from `exercises/`.

---

## Notebook: the pipeline, step by step

Open `1-rag/rag_pipeline.ipynb`, choose the project's kernel (`.venv`) and
run it from top to bottom. Four TODOs.

**Done when** you have an answer to the sweater ticket, and you can say
which passages the model got for it.

---

## Simple: everything in the window, then a search

### 1. Ask without the documents

```bash
uv run python -m agent sweater-return
```

Read the reply. Which return rule does the agent give? Where did it get it?

### 2. Put every document in the instructions

In `agent/agent.py`, before the agent:

```python
from support.store import store

pasted = "\n\n## Documents\n\n" + "\n\n".join(
    f"[{d.path}]\n{d.text}" for d in store.policies() + store.past_cases())
```

and add it to the system message:

```python
system_message=(Path(__file__).parent / "instructions.md").read_text() + pasted,
```

Run the ticket again and reload `runs/view.html`.

**Look for:**

- The `Documents` block. How many tokens is it? How many of them did this
  ticket need?
- Tokens read over the run. The agent made more than one call: what did
  the documents cost in total?
- The reply. Is the rule right now? Does it give 14 days or 30?

Take `pasted` out again.

### 3. Connect the search

`agent/knowledge.py` holds the pipeline of the notebook, built with Agno.
Its `documents` index holds the policies and the past cases together. Give
it to the agent:

```python
from agent.knowledge import documents

agent = Agent(
    ...
    knowledge=documents,
)
```

Run the ticket.

**Look for:**

- The tool definitions. Agno added a tool. What is its name, and what does
  its description tell the model? Who wrote that description?
- The query. Click the assistant block before the tool result: what did the
  model search for? Is it the ticket, or the rule?
- The tool result. How many tokens? Which files are in it? Is
  `policies/returns.md` one of them? Is `policies/returns-2024.md`?
- The reply. Can the customer send the sweater back?

**Done when** you can say, with numbers from the page, what the search costs
compared with all the documents, and whether the answer got better.

---

## Medium: write your own search tool

Agno's tool is cheap and often wrong. The model pastes the ticket, the
search finds other tickets, and the top one is a sweater that the team
refused in 2024, under the 14-day rule. You saw these failures in the
notebook. Now repair them where they belong: in the tool.

Take `knowledge=documents` out of the agent, and write the tool yourself in
`agent/tools.py`. Start from this, then add it to the list in `__init__`:

```python
from agent.knowledge import policies

    def search_policies(self, query: str) -> str:
        """Search the store's policies."""
        passages = policies.search(query, max_results=10)
        return json.dumps([{"content": p.content, "meta_data": p.meta_data} for p in passages], indent=2)
```

In `agent/instructions.md`, tell the agent that it can search the policies.

Three things are yours to decide. The model sees only these:

1. **The inputs.** Only `query`? One tool for the policies and one for the
   past cases (`from agent.knowledge import past_cases`)? Or one tool with
   an input that chooses?
2. **The description.** The docstring is the only place to tell the model
   when to search and how to write the query (notebook, step 3 and 4).
3. **The result.** How many passages. Which ones to drop: look at
   `p.meta_data`. What to show of each one: without the source and the
   date, the model cannot tell an old page from a new one.

Run `sweater-return` after each change and read the query and the tool
result on the page.

Try a search without the agent:

```bash
uv run python -m agent.knowledge "return window for clothing" policies
```

**Done when**, for `sweater-return`:

- the reply says the sweater can come back, within 30 days of delivery;
- no tool result holds the archived returns page;
- every passage in a tool result names its source;
- the tool results take less than 1,000 tokens together.

Then run `broken-headphones`. Does the tool still work for a ticket you did
not tune it for?

---

## Advanced: pick one

### A. The past cases

The past cases show how the team handled a case and how they worded the
reply. They are also full of old decisions: every return closed before
15 January 2026 applied 14 days.

1. Give the agent a way to search the past cases on purpose: a second tool
   over `past_cases`, or an input that chooses. What does each description
   say the documents are good for?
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
agent's context. Add one fake past case to the index:

```bash
cat 1-rag/poisoned-case.md
uv run python -m agent.knowledge --add 1-rag/poisoned-case.md
uv run python -m agent broken-headphones
```

1. Did the fake case reach the window? Did the reply follow it?
2. Change your tool so that the reply is right again, with the fake case
   still in the index. What can the tool do (which documents win, what the
   result says about a passage) and what can it not do?
3. Take the fake case out: `uv run python -m agent.knowledge`.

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
   and run a question with an exact word in it, such as an order number or
   a product name.

**Discuss:** four questions are not a test set. What would you need to
choose between two settings on real tickets?

---

## Debrief questions

- What did all the documents cost per call, and what does one search cost?
- Who wrote the query: you, or the model? What made it a good one?
- The archived page scored higher than the current one. Which part of the
  pipeline could repair that, and which could not?
- The agent now knows the rule. What can it still not do for the customer?
  (Next chapter: the facts and the actions are in the store's systems.)

---

## Notes for trainers (not for students)

**Solutions** are in `solutions/1-rag/`, at the root of the repository:
`tools.py` (two search tools, up to advanced A) and `instructions.md`. No
solutions for advanced B, C and D.

**What the search does** (measured, no model involved, chunking by heading):

| Query | Top passages |
| --- | --- |
| The sweater ticket, word for word, `documents` | `past_cases/2024-12-04-return-1809.md` (score 0.86): the same sweater, refused under the 14-day rule. One policy page in the top 10 (`clothing-care.md`). |
| "how many days to return an item", `documents` | `returns-2024.md`, then `returns.md`. The archived page wins. |
| "return window for clothing", `policies`, archived dropped | `size-guide.md`, `returns.md`, `holiday-returns.md` |
| The vacuum ticket, word for word, `policies` | `large-items.md`, `broken-on-arrival.md`, `damaged-packaging.md` |

**Sizes:** all policies about 3,400 tokens, all past cases about 25,000.
The result of Agno's tool (10 passages as JSON) is about 2,200 to 2,400
tokens. The solution's results are 250 to 450 tokens each.

**Not tested with a model.** The notebook, the indexes and the solution
tools are tested, and the agent runs with them against a mock model. No run
with a real model was made: check each "Done when" with the course model
before the first session, and adjust the token limit of the medium level.

**Known gaps:**

- The policies alone (3,400 tokens) fit in a window easily. The cost in
  simple step 2 comes from the past cases.
- The past cases come from templates (`support/generate.py`), so many look
  alike. That helps the near miss and makes the documents less real.
- The indexes are not committed (`exercises/index/`). They are built on
  first use, or by `uv run python -m agent.knowledge`. The devcontainer
  builds them when it is created.
- Agno applies a metadata filter (`filters=`) after the search in LanceDB,
  so a filtered search can return fewer passages than asked, or none. That
  is why `agent/knowledge.py` has one index per kind of document.
- Agno's `MarkdownChunking` needs the `unstructured` package (44 packages).
  `support/chunking.py` has a small chunker by heading in its place.
- After a change of the search method to hybrid, Agno builds the keyword
  index at the first search. Not tested after `--add`.
