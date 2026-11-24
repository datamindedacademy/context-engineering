# Skills exercises


The main support ticket for these exercises is `broken-headphones`:

> My headphones from order 4417 arrived broken. I'd like my money back.

The support team handles a broken item the same way every time: the
delivery date, the limits, then refund, return or hand over, and a reply of
four sentences. That is a **procedure**. A **policy** says what the store
allows; a procedure says how the team handles one kind of case, step by
step. The team's five procedures are in `3-skills/procedures/`.

You write one skill and make it grow: the procedure, a better description,
a script, references.

These exercises work with the agent of any chapter. You do not need the
search of the RAG chapter or the servers of the MCP chapter. If your agent
has them, keep them: the skill tells the agent in which order to use them.

Run everything from the `exercises/` folder.

### EX 0. Setup

Run the agent as it is today on the ticket, three times:

```bash
uv run python -m agent broken-headphones
```

Then `uv run python -m support.view` to analyze your sessions.

**Look for:**

- The steps. Did every run look for the delivery date? Did every run name
  the same amount?
- The three replies, side by side. Same order of sentences? Same length?
  Would a customer think they come from one team?

---

## The procedures in the instructions

### EX 1. Put all five procedures in the instructions

The obvious fix: tell the agent how the team works. In `agent/agent.py`,
read the five files of `3-skills/procedures/` and add them to the system
message.

<details><summary>Stuck?</summary>

```python
procedures = "".join(
    "\n\n" + page.read_text() for page in sorted(Path("3-skills/procedures").glob("*.md")))
```

```python
system_message=(Path(__file__).parent / "instructions.md").read_text() + procedures,
```
</details>

Run `broken-headphones`, then `where-is-my-kettle`.

**Look for:**

- The instructions before the ticket arrives: five new blocks. How many
  tokens together?
- `where-is-my-kettle` needs none of the five. What did it read anyway, at
  every call?
- The team has five procedures today. What does this cost with fifty?

Take the procedures out again.

---

## Write a skill

A skill is a folder with a `SKILL.md`. The agent always reads one line
about it: the description. It reads the rest only when it loads the skill.

### EX 2. Write the skill and connect it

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
model sees before it decides: say what the skill does **and when to use
it**.

Then connect the skills in `agent/agent.py`, with Agno's `Skills` and
`LocalSkills` (`from agno.skills import LocalSkills, Skills`). Two things
must reach the agent: the list of skills, in the system message
(`skills.get_system_prompt_snippet()`), and the tools that load a skill
(the `skills` argument of `Agent`).

<details><summary>Stuck?</summary>

```python
from agno.skills import LocalSkills, Skills

skills = Skills(loaders=[LocalSkills("agent/skills")])
```

```python
system_message=(Path(__file__).parent / "instructions.md").read_text() + "\n" + skills.get_system_prompt_snippet(),
skills=skills,
```
</details>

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

**Done when** `broken-headphones` loads the skill and the reply has the
team's form, and `where-is-my-kettle` makes no call to
`get_skill_instructions`.

### EX 3. Repair the description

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

## Make the skill grow

### EX 4. A script for the exact work

The procedure counts days and adds amounts. A model does both badly some of
the time. A script does both right every time, and its code never enters
the window: only what it prints does.

The script also gets the facts itself. The delivery date is in the shipping
system, and the agent has no tool for it unless you did the MCP chapter.

1. Write `agent/skills/broken-item/scripts/refund_facts.py`. It takes an
   order number and prints the delivery date, the days since delivery, the
   item price, the shipping fee paid and the refund amount.
   `support.store.store` gives you `order()`, `shipment()` and `today`. The
   first line of the file must be `#!/usr/bin/env python3`: Agno runs the
   file as a program.
2. Try it by hand:

   ```bash
   uv run python agent/skills/broken-item/scripts/refund_facts.py 4417
   ```

3. Change the procedure in `SKILL.md`: which steps does the script replace?
   Tell the agent when to run it, with which argument, and what it prints.

<details><summary>Stuck?</summary>

```python
#!/usr/bin/env python3
import sys
from datetime import datetime

from support.store import store

order = store.order(sys.argv[1])
shipment = store.shipment(order["order_id"])
delivered = next(e for e in shipment["events"] if e["status"] == "delivered")
day = datetime.fromisoformat(delivered["at"]).date()

print(f"delivered: {day:%d %B %Y}")
print(f"days since delivery: {(store.today - day).days}")
print(f"refund amount: {order['total']:.2f} euro")
```
</details>

Run `broken-headphones`. Find the call to `get_skill_script` and its result
on the page.

**Look for:** how many tokens is the output? How many tokens would the
script's code be?

**Done when**, for `broken-headphones`, the reply says the customer gets 89
euro back and can keep the headphones, and the days and the amount come
from the script.

**Discuss:** the script prints numbers and decides nothing. The order of
the steps stays in the skill. Why not put the decision in the script too?

### EX 5. References for the rare cases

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

**Done when** `broken-headphones` loads the skill and no reference, and
`cracked-vacuum` loads the reference and its reply asks for a photo, says
the vacuum cleaner must come back, and does not promise the refund.

**Discuss:** your skill now has three levels: the description, the body,
and the references and the script. Who decides that each one loads, and
from which words?

### EX 6. Same skill, another app

Your skill isn't tied to the agent: `SKILL.md` is an open format, and other
apps read it. opencode, the coding assistant in this codespace, is one. It
looks for skills in `.opencode/skills/`. Copy yours there, from
`exercises/`:

```bash
mkdir -p .opencode/skills
cp -r agent/skills/broken-item .opencode/skills/
opencode
```

"The headphones from order 4417 arrived broken. What do we do?"

**Look for:** opencode loads the skill with its own tool, `skill`. Does it
read the same description? Does it run your script? (In opencode the script
needs the project's Python: `uv run python <path to the script> 4417`.)
You wrote no code for opencode: the skill stayed the same, only the app
changed.

---

## Advanced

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
- The skill says "30 days" and "150 euro", and so do the instructions and
  the policies. What happens when the policy changes? Where should those
  numbers live?
- Which steps of the procedure are judgement, and which are exact? Where
  does each kind belong?
- A skill's script runs on your machine, with your access. What do you do
  before you install a skill that someone else wrote?
