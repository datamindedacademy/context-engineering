# Skills exercises (draft)

Three levels. Everyone does simple and medium; advanced is for extra time,
pick one of the three options.

| Level | What you do | Time | After which slides |
| --- | --- | --- | --- |
| Simple | Watch the agent act its own way, then put every procedure in the instructions | ~15 min | Problem |
| Medium | Turn one procedure into a skill that loads when a ticket needs it | ~30 min | The solution |
| Advanced | Move the exact steps into a script, repair a description, or test with a fresh reader | ~20 min+ | Design a good one |

The ticket for most of it is `broken-headphones`:

> My headphones from order 4417 arrived broken. I'd like my money back.

The support team handles a broken item the same way every time: delivery
date from shipping, the limits from the policy, then refund, return or hand
over, and a reply of four sentences. That is a **procedure**. The
**policy** says what the store allows; the procedure says how the team
handles the case, step by step.

## What you get

| Path | What it is | Yours? |
| --- | --- | --- |
| `procedures/` | The support team's five procedures, as they wrote them | no |
| `mcp_servers/actions.py` | The payments and returns server: charges, refund, return label, replacement | no |
| `agent/skills.py` | A skeleton for the skills: the list and the tool that loads one | yes |
| `agent/skills/` | Your skills, one folder each | yes |

## Before you start

The agent of this chapter has what the earlier chapters gave it: the search
over the policies and past cases (RAG), and the orders and shipping servers
(MCP). If yours is not there yet, copy `solutions/rag/tools.py` to
`agent/tools.py`, `solutions/mcp/agent.py` to `agent/agent.py` and
`solutions/mcp/shipping.py` to `mcp_servers/shipping.py`.

Then give the agent the power to act:

1. In `agent/agent.py`, connect the actions server, and keep your search
   tools next to the servers:

   ```python
   from agent.tools import make_tools
   ```

   ```python
   MCPTools(command="python -m mcp_servers.actions"),
   *make_tools(store or Store()),  # search_policies, search_past_cases
   ```

   If your `make_tools` still returns `read_orders`, take it out: the
   orders come from the orders server now.

2. In `agent/instructions.md`, replace the section "What you can do": the
   agent can now refund, create a return label and send a replacement.

---

## Simple: its own way, then everything in the instructions

### 1. Run the same ticket three times

```bash
uv run python -m agent broken-headphones
```

Three times. Reload `runs/view.html` and compare the three runs.

**Look for:**

- The tool calls. Did every run read the delivery date? Did every run
  search the policy before it refunded? Did every run refund the same
  amount?
- The three replies, side by side. Same order of sentences? Same length?
  Would a customer think they come from one team?

### 2. Type the procedure into the ticket

Start a chat and paste the ticket and `procedures/broken-item.md` as one
message:

```bash
uv run python -m agent --chat
```

It works. Now imagine three colleagues who each type the procedure from
memory, for every ticket.

### 3. Put all five procedures in the instructions

In `agent/agent.py`, after `INSTRUCTIONS = ...`:

```python
for page in sorted((EXERCISES / "procedures").glob("*.md")):
    INSTRUCTIONS += "\n\n" + page.read_text()
```

Run `broken-headphones`, then `where-is-my-kettle`.

**Look for:**

- The instructions before the ticket arrives: five new blocks. How many
  tokens together?
- `where-is-my-kettle` needs none of the five. What did it read anyway, at
  every call? Tokens read over the run, compared with before?
- The team has five procedures today. What does this cost with fifty?

Take the three lines out again.

**Done when** you can say what a procedure in the instructions costs for a
ticket that does not need it.

---

## Medium: one procedure as a skill

A skill is a folder with a `SKILL.md`. The agent always reads one line
about it: the description. It reads the rest only when it loads the skill.

### 1. Write the skill

Make `agent/skills/broken-item/SKILL.md`. It starts with the front matter,
then the procedure:

```markdown
---
name: broken-item
description: ...
---

(the steps of procedures/broken-item.md)
```

The description is the only part the model sees before it decides. Say what
the skill does **and when to use it**, in the words a ticket would use.

### 2. List the skills in the instructions

Open `agent/skills.py` and do TODO 1: `skill_list()` returns a `## Skills`
section with one line per skill. Then add it to the instructions in
`agent/agent.py`:

```python
from agent.skills import make_skill_tools, skill_list

INSTRUCTIONS = INSTRUCTIONS.rstrip() + "\n\n" + skill_list()
```

### 3. Write the tool that loads a skill

Do TODO 2 in `agent/skills.py`: `load_skill(name)` returns the body of the
`SKILL.md`. Its docstring tells the model when to call it. Add the tool to
the agent:

```python
*make_skill_tools(),
```

### 4. Run it

Run `broken-headphones`.

**Look for:**

- The `Skills` block in the instructions. How many tokens? This is what
  every call pays.
- The call to `load_skill`. At which step? The procedure is its tool
  result: how many tokens, and in which calls is it in the window?
- The steps. Did the agent follow them in order? Is the reply four
  sentences, in the team's order?

Run `where-is-my-kettle`. The skill must **not** load.

**Done when:**

- `broken-headphones`: the skill loads, the agent refunds 89 euro once, and
  the reply has the team's form;
- `where-is-my-kettle`: no call to `load_skill`;
- you can say what the skill costs for a ticket that does not need it,
  compared with simple step 3.

### 5. Run it three times again

As in simple step 1. Are the three runs the same now? What still differs?

---

## Advanced: pick one

### A. A script for the exact steps

Step 4 of the procedure counts days, and step 6 adds amounts. A model does
both badly some of the time. A script does both right every time, and its
code never enters the window: only what it prints does.

1. Write `agent/skills/broken-item/scripts/refund_facts.py`. It takes an
   order number and prints the delivery date, the days since delivery, the
   item price, the shipping fee paid and the refund amount. `Store()` gives
   you `order()`, `shipment()` and `today`.
2. Do TODO 3 in `agent/skills.py`: the tool that runs a script of a skill.
3. Change the procedure in `SKILL.md`: which steps does the script replace?
   Tell the agent when to run it and what it prints.
4. Run `broken-headphones`. Find the script's output on the page. How many
   tokens is it? How many tokens would the script's code be?

**Discuss:** the script prints numbers and decides nothing. The limits stay
in the policy, and the order of the steps in the skill. Why not put all
three in the script?

### B. A skill that does not load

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
4. Add a second skill from `procedures/return.md`. Run `sweater-return`
   and `silent-earbud`. Does each ticket load its own skill, and only that
   one?

**Done when** the four tickets `broken-headphones`, `silent-earbud`,
`sweater-return` and `where-is-my-kettle` each load the right skill or
none.

### C. A fresh reader tests the skill

You wrote the skill, so you read into it what you meant. A reader without
your context reads what it says.

1. Run `cracked-vacuum`: a broken item of 189 euro. The right resolution
   is a photo, a return label, no refund, and a hand-over to a colleague.
2. Read every step the agent took. Where did it leave the procedure? For
   each place: is the step missing, unclear, or did the agent not read it?
3. Swap skill folders with a neighbour. Run their skill on
   `broken-headphones` and `cracked-vacuum`, and tell them where the agent
   went wrong.
4. Make your skill shorter. Take out every line the model would do right
   without it, and run both tickets again after each cut.

**Done when** both tickets end with the right resolution, and you cannot
cut another line without breaking one of them.

---

## Debrief questions

- What does one skill cost before a ticket arrives? What did the five
  procedures in the instructions cost?
- Who decides that a skill loads? What does that decision depend on?
- The procedure says "search the policies for the limits" and holds no
  number. What happens to a skill that says "30 days" when the policy
  changes?
- Which steps of the procedure are judgement, and which are exact? Where
  does each kind belong?
- `cracked-vacuum` is one issue. What happens to the window with a ticket
  that has three? (Next chapter.)

---

## Notes for trainers (not for students)

**Solutions** are in `solutions/skills/`: `agent.py`, `tools.py`,
`skills.py`, `instructions.md` and `skills/broken-item/` with its script
(medium, and advanced A). No solutions for advanced B and C.

**Sizes** (measured, no model involved): the five procedures are about
1,000 tokens together; `broken-item` alone is about 340. The solution's
`Skills` section is about 140 tokens with one skill, and the body it loads
about 300. The script's output is about 90 tokens.

**The facts of the tickets** (from `refund_facts.py` of the solution):

| Ticket | Order | Delivered | Days | Refund amount | Right resolution |
| --- | --- | --- | --- | --- | --- |
| `broken-headphones` | 4417 | 3 March | 15 | 89.00 | refund 89 euro, keep the item |
| `silent-earbud` | 5144 | 9 March | 9 | 59.00 | refund 59 euro, keep the item |
| `cracked-vacuum` | 5150 | 13 March | 5 | 189.00 | photo, return label, no refund, team lead |

**Not tested with a model.** The servers, the skill loader, the script and
the wiring of the solution agent are tested. No agent run was made: check
every "Done when" with the course model before the first session. Two
things to watch: whether a small model loads the skill at all, and whether
`silent-earbud` fails with a plain description (advanced B needs it to).

**Why a hand-written loader.** Agno 3.2.1 has its own skills
(`agno.skills.Skills`, `LocalSkills`). We do not use it here: with about 30
lines of their own, students see each of the moves in the viewer (the list
in the instructions, the load as a tool call, the body as a tool result).
Agno's version was not tried in this setup.

**Known gaps:**

- The actions server has its own store, as every server does. `python -m
  agent` prints the actions of its own store, so it does not list a refund
  made through the server. The refund is on the page, as a tool call and
  its result.
- Five procedures of about 200 tokens each make a small bill. The point of
  simple step 3 is the shape of the cost (every call, every ticket), and the
  question about fifty procedures.
- A skill's script runs with the student's own access, with no sandbox.
  This is the one sentence on security of slide 17: read a skill before you
  install it.
