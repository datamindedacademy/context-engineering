# Skills exercises

The main ticket of this chapter is `broken-headphones`:

> My headphones from order 4417 arrived broken. I'd like my money back.

The support team handles such a ticket the same way every time. That is a
**procedure**: how the team handles one kind of case, step by step. The
team has five, in `3-skills/procedures/`.

You give the agent the refund procedure as a **skill**, and you make the
skill better in four steps.

| File in `3-skills/` | What it is |
| --- | --- |
| `agent.py` | The agent of this chapter. It reads orders and shipments. |
| `skills/refund/SKILL.md` | The skill. Its body is the refund procedure. |
| `procedures/` | The team's five procedures. |
| `hints.md` | The solution of every exercise. |

Run every command from the `exercises/` folder.

Each exercise has an **Expect** part: what most runs do. A model does not
act the same way on every run. If your run differs, run the ticket once
more, then go on.

The token counts are the counts of the viewer (`uv run python -m
support.view`). It shows every block of the context window with its tokens.

---

## EX 1. The procedures in the instructions

The easy way to teach the agent how the team works: put every procedure in
the instructions.

**Goal:** see what the easy way costs.

### Steps

**a.** Open `3-skills/agent.py`. Change the `system_message=` line to:

```python
system_message=instructions + procedures,
```

**b.** Run two tickets, then open the viewer:

```bash
uv run python 3-skills/agent.py broken-headphones
uv run python 3-skills/agent.py where-is-my-kettle
uv run python -m support.view
```

**c.** Put the `system_message=` line back as it was.

### Expect

The reply to `broken-headphones` has the team's form: four sentences,
signed "The support team". The instructions block is about 1,000 tokens
larger, at every call of both tickets.

### Look for

- `where-is-my-kettle` needs none of the five procedures. In how many
  calls did the model read them?
- The team has five procedures today. What happens with fifty?

---

## EX 2. Connect the skill

The procedures work, but every ticket pays for all of them. A skill puts
one line in the instructions: its description. The agent loads the rest
only when a ticket needs it.

**Goal:** the agent loads the refund procedure for `broken-headphones`, and
not for `where-is-my-kettle`.

### Steps

**a.** Read `3-skills/skills/refund/SKILL.md`. Between the `---` lines are
the name and the description. Below is the body: the refund procedure. Do
not change it yet.

**b.** Open `3-skills/agent.py` and do **TODO 1**: load the skills of
`SKILLS_FOLDER`. The Agno docs show how:
[Loading Skills](https://docs.agno.com/skills/loading-skills).

**c.** Do **TODO 2**. Two things must reach the agent:

- The tools that load a skill: the `skills` argument of `Agent`.
- The list of skills, at the end of the system message:
  `skills.get_system_prompt_snippet()`. We write the full system message
  ourselves, so Agno does not add the list.

**d.** Run two tickets, then reload the viewer:

```bash
uv run python 3-skills/agent.py broken-headphones
uv run python 3-skills/agent.py where-is-my-kettle
```

### Expect

`broken-headphones` makes one call to `get_skill_instructions`, and its
reply has four sentences. `where-is-my-kettle` does not make that call.

### Look for

- The end of the instructions block. Find the description of the skill.
  Every call of every ticket pays for this part.
- The tool definitions. Agno added three tools. What does each one load?
- The result of `get_skill_instructions`. How many tokens is the procedure?

---

## EX 3. Repair the description

The model decides from one line if it loads the skill. The description in
`SKILL.md` is bad on purpose.

**Goal:** the skill loads for each ticket about a broken item, and for no
other ticket.

### Steps

**a.** Run two tickets:

```bash
uv run python 3-skills/agent.py silent-earbud
uv run python 3-skills/agent.py sweater-return
```

`silent-earbud` is a broken item, but the customer never says "broken" or
"refund". `sweater-return` is an item that works.

**b.** Write a new `description` in `3-skills/skills/refund/SKILL.md`. Say
what the skill does and when to use it, in one to three sentences. Use no
colon (`:`) in the text. The Agno docs have examples:
[Creating Skills](https://docs.agno.com/skills/creating-skills).

**c.** Run the four tickets:

```bash
uv run python 3-skills/agent.py broken-headphones
uv run python 3-skills/agent.py silent-earbud
uv run python 3-skills/agent.py sweater-return
uv run python 3-skills/agent.py where-is-my-kettle
```

### Expect

In step a, with the bad description: `silent-earbud` does not load the
skill in most runs, and `sweater-return` loads it in most runs. Both are
wrong.

In step c, with your description: `broken-headphones` and `silent-earbud`
load the skill. `sweater-return` and `where-is-my-kettle` do not.

### Look for

- Read your description as the model does: with only the ticket next to
  it. Which words of the ticket match it?
- If the skill still loads for `sweater-return`: name the cases that the
  skill is not for.

---

## EX 4. References for the special cases

Every ticket that loads the skill reads its whole body. One step is only
for an item of 150 euro or more. Most tickets do not need it.

**Goal:** a special case is in its own file, and the agent reads it only
when the case applies.

### Steps

**a.** Make the file
`3-skills/skills/refund/references/item-of-150-euro-or-more.md`. Move step
4 of the procedure there: what to do, and what the reply says.

**b.** In `SKILL.md`, replace step 4 by one line: when the case applies,
and which reference to read.

**c.** Run two tickets:

```bash
uv run python 3-skills/agent.py broken-headphones
uv run python 3-skills/agent.py cracked-vacuum
```

**d.** If you have time: a reference can also add something to the
procedure. The team has this note:

> A customer who had a broken item before gets more from us. Say sorry
> that it happened a second time, and name the earlier item. Give a
> voucher of 10 euro for the next order: the code comes by email.

An earlier broken item is in the `notes` of the earlier order. Write the
reference `earlier-broken-item.md`, add one line below the steps in
`SKILL.md`, and run:

```bash
uv run python 3-skills/agent.py silent-earbud
```

### Expect

`broken-headphones` (89 euro) loads the skill and no reference. In some
runs the agent opens a reference to be sure. The reply stays the same.
`cracked-vacuum` (189 euro) makes a call to `get_skill_reference`. Its
reply asks for a photo and says that the vacuum cleaner must come back.
The refund comes after that, not now.

After step d: the reply to `silent-earbud` names the coffee maker and
gives the voucher.

### Look for

- The tokens of the skill's body, before and after step b.
- Who decides that a reference loads, and from which words?

---

## EX 5. A script for the exact work

The procedure counts days and adds amounts. A model does that wrong some
of the time. To get the facts, the agent also reads every order of the
customer and the whole shipment. A script does the exact work, and only
what it prints enters the window.

**Goal:** the days and the amounts in the reply come from a script.

### Steps

**a.** Copy the script into the skill:

```bash
mkdir -p 3-skills/skills/refund/scripts
cp 3-skills/refund_facts.py 3-skills/skills/refund/scripts/
```

**b.** Open `3-skills/skills/refund/scripts/refund_facts.py`. The facts
are ready, as variables. Do the **TODO**: print the facts that the
procedure needs, one per line. You choose which ones. Try it by hand:

```bash
uv run python 3-skills/skills/refund/scripts/refund_facts.py 4417
```

An output that works:

```
delivered: 03 March 2026
order: 4417
item: 1 x Over-ear wireless headphones, 89.00 euro each
days since delivery: 15
refund amount (items and shipping fee): 89.00 euro
```

**c.** Change `SKILL.md`. Which steps does the script replace? Tell the
agent to run the script `refund_facts.py` with the order number, and say
what it prints.

**d.** Run the ticket:

```bash
uv run python 3-skills/agent.py broken-headphones
```

### Expect

One call to `get_skill_script` with `execute` set to true. The reply says
that the customer gets 89 euro back and keeps the headphones.

In some runs the agent reads the script and does not run it (`execute` is
false). Then make the step in `SKILL.md` more exact: "run", not "use". In
some runs it still reads the shipment, or opens a reference to be sure.

### Look for

- The tokens of the script's output, next to the tokens of the two tool
  results that it replaces.
- The script prints numbers and decides nothing. Why not put the decision
  in the script too?

---

## Advanced

### A. A second skill

1. Make a skill from `3-skills/procedures/return.md`: a new folder
   `3-skills/skills/return/` with a `SKILL.md`, in the form of the refund
   skill. `agent.py` does not change.
2. Run `sweater-return` and `silent-earbud`. Does each ticket load its own
   skill, and only that one?
3. If one ticket loads both: which words in the two descriptions overlap?

**Done when** `broken-headphones`, `silent-earbud`, `sweater-return` and
`where-is-my-kettle` each load the right skill or none.

### B. A fresh reader tests the skill

You wrote the skill, so you read into it what you meant.

1. Read every step the agent took for `cracked-vacuum`. Where did it leave
   the procedure? Is the step missing, unclear, or did the agent not read
   it?
2. Swap skill folders with a neighbour. Run their skill on
   `broken-headphones` and `cracked-vacuum`, and tell them where the agent
   went wrong.
3. Make your skill shorter. Take out every line the model does right
   without it, and run both tickets after each cut.

**Done when** both tickets end with the right resolution, and you cannot
cut another line.

### C. The same skill in another app

`SKILL.md` is an open format, and other apps read it. opencode, the coding
assistant in this codespace, looks for skills in `.opencode/skills/`:

```bash
mkdir -p .opencode/skills
cp -r 3-skills/skills/refund .opencode/skills/
opencode
```

Ask it: "The headphones from order 4417 arrived broken. What do we do?"

Does it read the same description? Does it run your script? (opencode must
run the script with the project's Python: `uv run python <path> 4417`.)

---

## Debrief questions

- What does one skill cost before a ticket arrives? What did the five
  procedures cost? When does the skill win?
- Who decides that a skill loads? What does that decision depend on?
- The skill says "30 days" and "150 euro", and so do the instructions and
  the policies. What happens when the policy changes?
- Which steps of the procedure are judgement, and which are exact? Where
  does each kind belong?
- A skill's script runs on your machine, with your access. What do you do
  before you install a skill that someone else wrote?
