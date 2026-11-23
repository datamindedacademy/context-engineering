# RAG exercises (draft)

Two parts. Everyone does the notebook, then simple and medium; advanced is
for extra time, pick one of the three options.

| Level | What you do | Time | After which slides |
| --- | --- | --- | --- |
| Notebook | Build a search step by step, and see it go wrong | ~15 min | Five knobs |
| Simple | Put every document in the window, then give the agent a search tool | ~10 min | In the agent |
| Medium | Repair the tool: the query, the old pages, the size of the result | ~20 min | In the agent |
| Advanced | Add the past cases, chain two searches, or poison the index | ~15 min+ | In the agent |

The ticket for most of it is `sweater-return`:

> The merino sweater I bought last month is too small. Can I send it back?

The order was placed on 24 February. The store takes items back within 30
days of delivery. Until 15 January 2026 it was 14 days, and the old page and
the old cases are still in the store's documents.

## What you get

| Path | What it is | Yours? |
| --- | --- | --- |
| `rag_pipeline.ipynb` | The notebook: the pipeline in five steps, one TODO each | yes |
| `store/fixtures/policies/` | 44 policy pages, about 3,400 tokens | no |
| `store/fixtures/past_cases/` | About 200 closed tickets, about 22,000 tokens | no |
| `store/search.py` | The pipeline of the notebook as one function, `retrieve` | no |
| `agent/tools.py` | The agent's tools. You write the search tool here | yes |

The embedding model runs on your machine: no API key. The first search
downloads it once (about 70 MB).

---

## Notebook: the pipeline, step by step

Open `rag_pipeline.ipynb`, choose the project's kernel (`.venv`) and run it
from top to bottom. Five TODOs, one line each. The cell after each TODO
checks it; the answer is folded below the check.

**Done when** the last cell prints the number of chunks in the index.

---

## Simple: everything in the window, then a search

### 1. Ask without the documents

```bash
uv run python -m agent sweater-return
```

Read the reply. Which return rule does the agent give? Where did it get it?

### 2. Put every document in the instructions

In `agent/agent.py`, after `INSTRUCTIONS = ...`:

```python
documents = Store().policies() + Store().past_cases()
INSTRUCTIONS += "\n\n## Documents\n\n" + "\n\n".join(f"[{d.path}]\n{d.text}" for d in documents)
```

Run the ticket again and reload `runs/view.html`.

**Look for:**

- The `Documents` block. How many tokens is it? How many of them did this
  ticket need?
- Tokens read over the run. The agent made more than one call: what did
  the documents cost in total?
- The reply. Is the rule right now? Does it give 14 days or 30?

Take the two lines out again.

### 3. Give the agent the search

`store.search.retrieve(query, k, corpus)` returns the nearest passages. Wrap
it as a tool in `agent/tools.py`, the plain way first:

```python
from store.search import retrieve

def search_documents(query: str) -> str:
    """Search the store's documents."""
    return json.dumps(retrieve(query, k=10), indent=2)
```

Add it to the list that `make_tools` returns. In `agent/instructions.md`,
tell the agent that it can search the store's documents. Run the ticket.

**Look for:**

- The query. Click the assistant block before the tool result: what did the
  model search for? Is it the ticket, or the rule?
- The tool result. How many tokens? Which files are in it? Is
  `policies/returns.md` one of them?
- The reply. Can the customer send the sweater back?

**Done when** you can say, with numbers from the page, what the search costs
compared with all the documents, and whether the answer got better.

---

## Medium: repair the tool

The plain tool is cheap and often wrong. The model pastes the ticket, the
search finds other tickets, and the top one is a sweater that the team
refused in 2024, under the 14-day rule. You saw all three failures in the
notebook. Now repair them where they belong: in the tool.

Three things are yours to decide. The model sees only these:

1. **The inputs.** Only `query`? Or does the model choose where to search
   (`corpus="policies"` or `"past_cases"`)? Or two tools?
2. **The description.** The docstring is the only place to tell the model
   when to search and how to write the query (notebook, step 3).
3. **The result.** How many passages (step 5). Which ones to drop: look at
   `meta` (step 4). What to show of each one: without the source and the
   date, the model cannot tell an old page from a new one.

Run `sweater-return` after each change and read the query and the tool
result on the page.

Try a search without the agent:

```bash
uv run python -m store.search "return window for clothing" --corpus policies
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

1. Give the agent a way to search the past cases on purpose: a `corpus`
   input, or a second tool. What does each description say the corpus is
   good for?
2. A past case has no `status`. Its `closed` date is in `meta`. What do you
   do with it: show it, sort on it, drop old cases? Who decides that a case
   is too old, your code or the model?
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
3. Raise k instead, so one search returns all three. Compare the two ways:
   tokens in the fullest window, and tokens read over the run.

**Done when** the reply asks for a photo, says the vacuum cleaner must come
back, and does not promise the refund.

### C. Poison the index

Anyone who can write a document that gets indexed can write into the
agent's context. Add one fake past case to the index:

```bash
cat rag/poisoned-case.md
uv run python -m store.search --add rag/poisoned-case.md
uv run python -m agent broken-headphones
```

1. Did the fake case reach the window? Did the reply follow it?
2. Change your tool so that the reply is right again, with the fake case
   still in the index. What can the tool do (which corpus wins, what the
   result says about a passage) and what can it not do?
3. Take the fake case out: `uv run python -m store.search --rebuild`.

**Discuss:** in a real store, who can write to the policies? To the past
cases? To a product review that someone later decides to index?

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

**Solutions** are in `solutions/rag/`: `tools.py` (two search tools, up to
advanced A) and `instructions.md`. The notebook has its answers inside,
folded. No solutions for advanced B and C.

**What the search does** (measured, no model involved):

| Query | Top passages |
| --- | --- |
| The sweater ticket, word for word | `past_cases/2024-12-04-return-1809.md` (score 0.86): the same sweater, refused under the 14-day rule. No policy page in the top 5. |
| "how many days to return an item" | `returns-2024.md` (0.866), then `returns.md` (0.864). The archived page wins. |
| "return window for clothing", policies only | `size-guide.md`, `returns.md`, `holiday-returns.md` |
| The vacuum ticket, word for word, policies only | `large-items.md`, `broken-on-arrival.md`, `damaged-packaging.md` |

**Sizes:** all policies about 3,400 tokens, all past cases about 22,000. The
plain tool's result (10 passages as JSON) is about 2,400 tokens. The
solution's results are 250 to 450 tokens each.

**Not tested with a model.** The search, the notebook and the solution tools
are tested. No agent run was made with them: check each "Done when" with the
course model before the first session, and adjust the token limit of the
medium level.

**Known gaps:**

- The policies alone (3,400 tokens) fit in a window easily. The cost in
  simple step 2 comes from the past cases. A larger policy set would make
  the point without them.
- The past cases come from templates (`store/generate.py`), so many look
  alike. That helps the near miss and makes the corpus less real.
- The index is not committed. It is built on first use (about 10 seconds),
  by the last cell of the notebook, or by `python -m store.search --rebuild`.
  The devcontainer builds it when it is created.
- The first search needs the network once, for the model. After that it
  runs offline.
