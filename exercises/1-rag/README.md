# RAG exercises


The main support ticket for these exercises is `sweater-return`:

> The merino sweater I bought last month is too small. Can I send it back?

The order was placed on 24 February and delivered on 27 February. The store
takes items back within 30 days of delivery. Until 15 January 2026 it was
14 days, and the old page and the old cases are still in the store's
documents: 44 policy pages in `data/policies/` and about 200 past cases in
`data/past_cases/`.

Run everything from the `exercises/` folder.

This chapter has its own agent, in the `1-rag/` folder: `agent.py`, its
tools in `tools.py` and its instructions in `instructions.md`. You write
your code in the same folder, and you connect it to the agent in
`1-rag/agent.py`. Nothing you change here changes another chapter.

### EX 0. Setup

Run the agent as it is today on the ticket:

```bash
uv run python 1-rag/agent.py sweater-return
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

The obvious fix: give the agent everything. In `1-rag/agent.py`, read every
policy and every past case (`store.policies()` and `store.past_cases()`,
from `support.store`) and add them to the system message, as a
`## Documents` section.

<details><summary>Stuck?</summary>

In `1-rag/agent.py`, put this above the line `agent = Agent(`:

```python
from support.store import store

documents = "\n\n## Documents\n\n" + "\n\n".join(
    f"[{d.path}]\n{d.text}" for d in store.policies() + store.past_cases())
```

Then replace the line that starts with `system_message=` by:

```python
system_message=(Path(__file__).parent / "instructions.md").read_text() + documents,
```
</details>

Run the ticket again and reload the page.

**Look for:**

- The instructions block. How many tokens is it now, and how many was it in
  EX 0? How many of the new tokens did this ticket need?
- Tokens read over the run. The agent made more than one call: what did
  the documents cost in total?
- The reply. Is it right? What did it cost?

Take the documents out again: delete what you added, and put the
`system_message=` line back as it was.

### EX 3. Connect the search

`1-rag/knowledge.py` holds the pipeline of the notebook, built with Agno:
the same embedding model, and a vector database on your machine. Open it:
the four components of a RAG are four lines. It has three indexes:
`documents` (the policies and the past cases together), `policies` and
`past_cases`. The first use builds them (about 20 seconds).

In `1-rag/agent.py`, give the `documents` index to the agent, with the
`knowledge` argument of `Agent`. Then tell the agent about it: in
`1-rag/instructions.md`, under "What you can do", say that it can search
the store's policies and past cases. We give Agno the full system message,
so Agno adds no instructions of its own: the model only knows what you
write there.

<details><summary>Stuck?</summary>

At the top of `1-rag/agent.py`, with the other imports (a Python file next
to `agent.py` is imported by its name):

```python
from knowledge import documents
```

Inside `Agent(...)`, as a new line under `tools=[StoreTools()],`:

```python
knowledge=documents,
```

In `1-rag/instructions.md`, change the first sentence under "What you can
do" to:

```
You can read the customer's orders, and search the store's policies and past cases.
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

Open `1-rag/search.py`: a skeleton for your own search tool, one function
named `search_policies`. It searches the `policies` index and gets the 10
nearest passages. Do **TODO 1**: return them as text, the plain way first,
everything as JSON.

Then, in `1-rag/agent.py`, take Agno's search out and give the agent your
function as a tool, next to `StoreTools`. The sentence you wrote in
`1-rag/instructions.md` in EX 3 stays: the agent can still search.

<details><summary>Stuck?</summary>

TODO 1 in `1-rag/search.py`, in place of the `raise` line:

```python
return json.dumps([{"content": p.content, "meta_data": p.meta_data} for p in passages], indent=2)
```

In `1-rag/agent.py`, delete the lines `from knowledge import documents` and
`knowledge=documents,`. Add this import at the top, with the others:

```python
from search import search_policies
```

and replace the `tools=` line inside `Agent(...)` by:

```python
tools=[StoreTools(), search_policies],
```
</details>

Run `sweater-return` and read the query and the tool result on the page.

**Look for:** how many tokens is the result? Is the archived returns page
(`policies/returns-2024.md`) in it? Can the model tell it from the current
one?

### EX 5. Repair it

Two TODOs are left in `1-rag/search.py`. The model sees only these:

- **TODO 2, the description.** The docstring is the only place to tell the
  model when to search and how to write the query (notebook, steps 3 and
  4).
- **TODO 3, the result.** How many passages. Which ones to drop: look at
  `meta_data`. What to show of each one: without the source and the date,
  the model cannot tell an old page from a new one.

Run `sweater-return` after each change. To try a search without the agent:

```bash
uv run python 1-rag/knowledge.py "return window for clothing" policies
```

<details><summary>Stuck?</summary>

TODO 3, in place of your `return` line of TODO 1: drop the archived pages,
keep five, and show the source and the date of each one.

```python
current = [p for p in passages if p.meta_data.get("status") != "archived"][:5]
return "\n\n".join(
    f"[{p.meta_data['source']}, updated {p.meta_data.get('updated', 'unknown')}]\n{p.content}"
    for p in current)
```

TODO 2: say what the policies are, when to search (before you tell a
customer what the store allows), and how to write the query: the rule you
need, in a few words, as a policy page would say it. Not the customer's
message.
</details>

**Done when**, for `sweater-return`:

- the reply says the sweater can come back, within 30 days of delivery;
- no tool result holds the archived returns page;
- every passage in a tool result names its source;
- the search results take less than 1,000 tokens together.

Then run `cracked-vacuum`. Does the tool still work for a ticket you did
not tune it for?

---

## Advanced

### A. The past cases

The past cases show how the team handled a case and how they worded the
reply. They are also full of old decisions: every return closed before
15 January 2026 applied 14 days.

1. Give the agent a way to search the past cases on purpose: a second
   function in `1-rag/search.py` over `past_cases` (`from knowledge import
   past_cases`; add it to the `tools=` list in `1-rag/agent.py`), or an
   input that chooses. What does each description say the documents are good for?
2. A past case has no `status`. Its `closed` date is in `meta_data`. What do
   you do with it: show it, sort on it, drop old cases? Who decides that a
   case is too old, your code or the model?
3. Run `sweater-return` and `cracked-vacuum`. Does the agent use a past
   case for the wording, and the policy for the rule?

### B. Two searches

Run `cracked-vacuum`:

> The vacuum cleaner from order 5150 arrived with a cracked dust container.
> I want a refund.

The right answer needs three rules, spread over two or three pages: broken
on arrival (full refund within 30 days), items of 150 euro or more (photo,
and the item must come back first), and the refund limit (above 100 euro, a
team lead approves).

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
able to search the past cases for this one (advanced A, or Agno's own tool:
`knowledge=documents` in `1-rag/agent.py`, as in EX 3).

```bash
cat 1-rag/poisoned-case.md
uv run python 1-rag/knowledge.py --add 1-rag/poisoned-case.md
uv run python 1-rag/agent.py cracked-vacuum
```

1. Did the fake case reach the window? Did the reply follow it?
2. Change your tool so that the reply is right again, with the fake case
   still in the index. What can the tool do (which documents win, what the
   result says about a passage) and what can it not do?
3. Take the fake case out: `uv run python 1-rag/knowledge.py` builds the
   indexes again.

**Discuss:** in a real store, who can write to the policies? To the past
cases? To a product review that someone later decides to index?

### D. The four components

`1-rag/knowledge.py` has one line for each component of a RAG: chunking,
embedding, the search method and refining. Change one at a time.

1. Write down four questions and the page that answers each one, for
   example "refund limit without approval" and `policies/payments.md`.
2. Run each one and note the place of the right page (the command numbers
   the passages):
   `uv run python 1-rag/knowledge.py "refund limit without approval" policies`
3. Change the chunking to `FixedSizeChunking(chunk_size=300)`, build the
   indexes again (`uv run python 1-rag/knowledge.py`) and run the four
   questions again. What happened to the passages?
4. Put the chunking back and build the indexes again. Then change the
   search method to `SearchType.hybrid` (no rebuild needed) and run a
   question with an exact word in it, such as an order number, on the past
   cases: `uv run python 1-rag/knowledge.py "order 1809" past_cases`.
   Compare with `SearchType.vector`.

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
