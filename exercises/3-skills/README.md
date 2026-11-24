# Skills exercises (draft)

You write one skill and make it grow: first the procedure, then a better
description, then a script, then references. Everyone does steps 1 to 3;
steps 4 and 5 and the extras are the levels.

| Step | What you do | Time |
| --- | --- | --- |
| 1. The problem | Watch the agent act its own way, then put every procedure in the instructions | ~10 min |
| 2. Write the skill | Turn one procedure into a skill that loads when a ticket needs it | ~20 min |
| 3. The description | Make the skill load for a ticket that never says "broken" | ~10 min |
| 4. A script | Move the exact work (dates, sums) into a script of the skill | ~15 min |
| 5. References | Move the rare cases into files that load only when needed | ~15 min |
| Extras | A second skill, or a fresh reader | ~15 min+ |

The ticket for most of it is `broken-headphones`:

> My headphones from order 4417 arrived broken. I'd like my money back.

The support team handles a broken item the same way every time: the
delivery date, the limits, then refund, return or hand over, and a reply of
four sentences. That is a **procedure**. A **policy** says what the store
allows; a procedure says how the team handles one kind of case, step by
step.

## What you get

| Path | What it is | Yours? |
| --- | --- | --- |
| `3-skills/procedures/` | The support team's five procedures, as they wrote them | no |
| `agent/skills/` | Your skills, one folder each. You create it | yes |
| `agent/agent.py` | The agent. You connect the skills here | yes |

Run everything from `exercises/`.

## Before you start

These exercises work with the agent of any chapter. You do not need the
search of the RAG chapter or the servers of the MCP chapter. If your agent
has them, keep them: the agent then checks the rules in the policies and
reads the delivery date from the shipping system, and the skill tells it in
which order.

---

## 1. The problem: its own way, then everything in the instructions

### Run the same ticket three times

```bash
uv run python -m agent broken-headphones
```

Three times. Reload `runs/view.html` and compare the three runs.

**Look for:**

- The steps. Did every run look for the delivery date? Did every run name
  the same amount?
- The three replies, side by side. Same order of sentences? Same length?
  Would a customer think they come from one team?

### Put all five procedures in the instructions

In `agent/agent.py`, before the agent:

```python
procedures = "".join(
    "\n\n" + page.read_text() for page in sorted(Path("3-skills/procedures").glob("*.md")))
```

and add `+ procedures` to the system message. Run `broken-headphones`, then
`where-is-my-kettle`.

**Look for:**

- The instructions before the ticket arrives: five new blocks. How many
  tokens together?
- `where-is-my-kettle` needs none of the five. What did it read anyway, at
  every call?
- The team has five procedures today. What does this cost with fifty?

Take `procedures` out again.

**Done when** you can say what a procedure in the instructions costs for a
ticket that does not need it.

---

## 2. Write the skill

A skill is a folder with a `SKILL.md`. The agent always reads one line
about it: the description. It reads the rest only when it loads the skill.

### Write it

Make `agent/skills/broken-item/SKILL.md`. It starts with the front matter,
then the procedure:

```markdown
---
name: broken-item
description: ...
---

(the steps of 3-skills/procedures/broken-item.md)
```

The name is the name of the folder. The description is the only part the
model sees before it decides. Say what the skill does **and when to use
it**.

### Connect it

In `agent/agent.py`:

```python
from agno.skills import LocalSkills, Skills

skills = Skills(loaders=[LocalSkills("agent/skills")])
```

and in the agent, two changes:

```python
system_message=(Path(__file__).parent / "instructions.md").read_text() + "\n" + skills.get_system_prompt_snippet(),
skills=skills,
```

The first puts the list of skills in the instructions. The second gives the
agent the tools that load a skill.

### Run it

Run `broken-headphones`.

**Look for:**

- The instructions. Agno added blocks about skills. Find your description.
  How many tokens is the list, and how much of it is yours? This is what
  every call pays.
- The tool definitions. Agno added three tools. What does each one load?
- The call to `get_skill_instructions`. The procedure is its tool result:
  how many tokens, and in which calls is it in the window?
- The reply. Is it four sentences, in the team's order?

Run `where-is-my-kettle`. The skill must **not** load.

**Done when:**

- `broken-headphones`: the skill loads, and the reply has the team's form;
- `where-is-my-kettle`: no call to `get_skill_instructions`;
- you can say what the skill costs for a ticket that does not need it,
  compared with the five procedures in the instructions.

---

## 3. The description

Run `silent-earbud`:

> I opened the earbuds I ordered this month and the left one makes no sound
> at all. What can you do?

The customer never says "broken", gives no order number, and asks for
nothing.

1. Did the skill load? If it did not: the model decided from one line.
   Read that line as the model does, with only this ticket next to it.
2. Repair the description, not the instructions. Run the ticket again.
3. Now check the other side: `sweater-return` and `where-is-my-kettle`
   must still not load it. A description that matches everything is
   instructions again.

**Done when** `broken-headphones` and `silent-earbud` load the skill, and
`sweater-return` and `where-is-my-kettle` do not.

---

## 4. A script for the exact work

The procedure counts days and adds amounts. A model does both badly some of
the time. A script does both right every time, and its code never enters
the window: only what it prints does.

The script also gets the facts itself. The delivery date is in the shipping
system, and the agent has no tool for it unless you did the MCP chapter.

1. Write `agent/skills/broken-item/scripts/refund_facts.py`. It takes an
   order number and prints the delivery date, the days since delivery, the
   item price, the shipping fee paid and the refund amount. Start from:

   ```python
   #!/usr/bin/env python3
   import sys
   from support.store import store

   order = store.order(sys.argv[1])
   shipment = store.shipment(order["order_id"])
   print(order)
   print(shipment)
   print(store.today)
   ```

   The first line matters: Agno runs the file as a program. Try it by hand:

   ```bash
   uv run python agent/skills/broken-item/scripts/refund_facts.py 4417
   ```

2. Change the procedure in `SKILL.md`: which steps does the script replace?
   Tell the agent when to run it, with which argument, and what it prints.
3. Run `broken-headphones`. Find the call to `get_skill_script` and its
   result on the page. How many tokens is the output? How many tokens would
   the script's code be?

**Done when**, for `broken-headphones`, the reply says the customer gets 89
euro back and can keep the headphones, and the days and the amount come
from the script.

**Discuss:** the script prints numbers and decides nothing. The order of
the steps stays in the skill. Why not put the decision in the script too?

---

## 5. References for the rare cases

Most broken items end the same way: refund, keep the item. Two cases are
rare and need more words: an item of 150 euro or more must come back first,
and an item delivered more than 30 days ago goes to the warranty. Every
ticket that loads the skill reads those words today.

1. Move each rare case to its own file in
   `agent/skills/broken-item/references/`, for example
   `item-must-come-back.md`. Write there what to do and what the reply says.
2. In `SKILL.md`, keep one line per case: when it applies, and which
   reference to read.
3. Run `broken-headphones` (89 euro, 15 days): no reference must load. How
   many tokens is the skill's body now?
4. Run `cracked-vacuum` (189 euro): the reference must load.

**Done when:**

- `broken-headphones` loads the skill and no reference;
- `cracked-vacuum` loads the reference, and the reply asks for a photo, says
  the vacuum cleaner must come back, and does not promise the refund.

**Discuss:** your skill now has three levels: the description, the body,
the references and the script. Who decides that each one loads, and from
which words?

---

## Extras: pick one

### A. A second skill

1. Add a skill from `3-skills/procedures/return.md`.
2. Run `sweater-return` and `silent-earbud`. Does each ticket load its own
   skill, and only that one?
3. If one ticket loads both: which words in the two descriptions overlap?

**Done when** the four tickets `broken-headphones`, `silent-earbud`,
`sweater-return` and `where-is-my-kettle` each load the right skill or
none.

### B. A fresh reader tests the skill

You wrote the skill, so you read into it what you meant. A reader without
your context reads what it says.

1. Read every step the agent took for `cracked-vacuum`. Where did it leave
   the procedure? For each place: is the step missing, unclear, or did the
   agent not read it?
2. Swap skill folders with a neighbour. Run their skill on
   `broken-headphones` and `cracked-vacuum`, and tell them where the agent
   went wrong.
3. Make your skill shorter. Take out every line the model would do right
   without it, and run both tickets again after each cut.

**Done when** both tickets end with the right resolution, and you cannot
cut another line without breaking one of them.

---

## Debrief questions

- What does one skill cost before a ticket arrives? What did the five
  procedures in the instructions cost? When does the skill win?
- Who decides that a skill loads? What does that decision depend on?
- The skill says "30 days" and "150 euro". What happens to it when the
  policy changes? Where should those numbers live?
- Which steps of the procedure are judgement, and which are exact? Where
  does each kind belong?
- A skill's script runs on your machine, with your access. What do you do
  before you install a skill that someone else wrote?

---

## Notes for trainers (not for students)

**Solutions** are in `solutions/3-skills/`, at the root of the repository:
`agent.py` (the bare agent with skills) and `skills/broken-item/` with its
script and its two references (up to step 5). No solutions for the extras.

**Independent of the other chapters.** The solution runs on the bare agent.
The script reads the delivery date from the store itself, and the limits
are in the skill. With the RAG search or the MCP servers connected, the
skill's line "if you can search the policies, check the limits there" makes
the agent use them.

**Sizes** (measured, no model involved):

| What | Tokens |
| --- | --- |
| The five procedures in the instructions | about 1,030 |
| Agno's text about skills in the instructions, without any skill | about 300 |
| One skill in the list (the solution's description) | about 140 |
| Agno's three skill tools (definitions) | about 500 |
| The solution's skill body, as a tool result | about 450 |
| The script's output | about 120 |
| One reference | about 150 |

Agno's fixed part (about 800 tokens) is close to the five procedures. With
one skill, the skill does not win on tokens for a ticket that needs no
procedure. It wins as the number of procedures grows: each new skill adds
one description. Say this in the debrief; it is the honest answer to "when
does the skill win?".

**The facts of the tickets** (from `refund_facts.py` of the solution):

| Ticket | Order | Delivered | Days | Refund amount | Right resolution |
| --- | --- | --- | --- | --- | --- |
| `broken-headphones` | 4417 | 3 March | 15 | 89.00 | refund 89 euro, keep the item |
| `silent-earbud` | 5144 | 9 March | 9 | 59.00 | refund 59 euro, keep the item |
| `cracked-vacuum` | 5150 | 13 March | 5 | 189.00 | photo, return label, no refund, team lead |

**Not tested with a model.** The skill, the script, the references and the
solution agent are tested against a mock model that calls the three skill
tools in order. No run with a real model was made: check every "Done when"
with the course model before the first session. Two things to watch:
whether a small model loads the skill at all, and whether `silent-earbud`
fails with a plain description (step 3 needs it to).

**Known gaps:**

- The agent cannot act in this chapter: no refund tool, no return label.
  The reply says what will happen and that a colleague follows up. The old
  draft had an actions server; it is not ported.
- Agno runs a script through its first line (`#!/usr/bin/env python3`) and
  makes the file executable. Under `uv run` that is the project's Python.
  Not tested on Windows.
- A skill's script runs with the learner's own access, with no sandbox.
- With a full `system_message`, Agno does not add the skill list itself.
  That is why step 2 adds `skills.get_system_prompt_snippet()` by hand.
