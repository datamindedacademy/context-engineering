# Subagents exercises

The main support ticket for these exercises is `three-issues`:

> Order 5120 came without the charger, 5133 is late, and I was charged twice.

Three issues, three investigations. The customer, Sam (`c-2087`), has 47
orders and 94 payment records.

Run everything from the `exercises/` folder.

This chapter has its own agent, in the `4-subagents/` folder. Nothing you
change here changes another chapter. Open `4-subagents/agent.py` and read
what the agent starts with:

1. The instructions: `4-subagents/instructions.md`. The agent can refund
   and send a part, and it knows the store's rules, with the limit of
   100 euro of refunds per ticket.
2. The tools: `BackOffice()` from `4-subagents/tools.py`. It reads the
   store's raw records, the way their APIs return them, and it can act:
   `refund` and `send_replacement`.

### EX 0. Setup

Set the models, in `.env`: the main agent plans and combines on a strong
model, and the subagents (from EX 1 on) read on a small one.

```
MODEL=anthropic/claude-sonnet-5.5
SUBAGENT_MODEL=anthropic/claude-haiku-5.5
```

Run the ticket:

```bash
uv run python 4-subagents/agent.py three-issues
```

**Look for:** how many tokens the tool results take, and how often the model
reads them again (tokens read over the run). What the agent did shows under
its reply on the page, in green. Write down the fullest window, the tokens
read over the run and the seconds: you need them in EX 5.

---

## Hand the reading to subagents

### EX 1. A subagent is a tool call

The slide "Under the hood, a subagent is a tool call" in Agno. Create
`4-subagents/subagents.py` with one tool for the main agent,
`async def investigate(brief: str) -> str`. Inside it:

1. Build a new `Agent`: the system message `4-subagents/agents/investigator.md`,
   and only the read tools,
   `BackOffice(include_tools=["read_orders", "read_shipment", "find_charges"])`.
2. Call `record(subagent)` (`from support.trace import record`), so its model
   calls show on the page.
3. `run = await subagent.arun(brief)`, and return `run.content`.

Its docstring is what the main agent reads to decide when to call it. Then,
in `agent.py` (`from subagents import investigate`), the main agent keeps only `list_orders`, `refund` and
`send_replacement`, plus `investigate`: all the reading goes out.

<details><summary>Stuck?</summary>

```python
import os
from pathlib import Path

from agno.agent import Agent
from agno.models.openai.like import OpenAILike

from support.trace import record
from tools import BackOffice  # 4-subagents/tools.py

PROMPTS = Path(__file__).parent / "agents"  # 4-subagents/agents/


async def investigate(brief: str) -> str:
    """Hand one investigation to a subagent: it reads the records and returns
    what it found, in a few lines. Use one per issue.

    Args:
        brief: The question, and the customer and order it is about.
    """
    subagent = Agent(
        name="investigate",
        model=OpenAILike(id=os.getenv("MODEL"), base_url=os.getenv("MODEL_BASE_URL"),
                         api_key=os.getenv("MODEL_API_KEY")),
        system_message=(PROMPTS / "investigator.md").read_text(),
        tools=[BackOffice(include_tools=["read_orders", "read_shipment", "find_charges"])],
        telemetry=False,
    )
    record(subagent)
    run = await subagent.arun(brief)
    return run.content
```

```python
tools=[BackOffice(include_tools=["list_orders", "refund", "send_replacement"]), investigate],
```
</details>

Run `three-issues` and open the page.

**Look for:**

- One row per subagent. Click its first call: the brief and its own
  instructions, nothing else. Where is the ticket?
- The main agent's window: what came back from each subagent (a finding, in
  green)? Compare its fullest window with EX 0.
- Tokens read over the run, all rows together. Did isolation save tokens, or
  only move them? Which subagent read the most, and did it need to?
- Did the three subagents run at the same time?

### EX 2. Define each check once

In EX 1, every investigator read all of Sam's orders (`read_orders`), even
the one that only needed the shipment: it had the tool, and its prompt says
to read the raw records itself. Define three subagents instead, each with its
own prompt, only the tools it needs, and its own model:

| Subagent | Prompt in `4-subagents/agents/` | Tools |
| --- | --- | --- |
| `payment_check` | `payment-check.md` | `find_charges` |
| `parcel_check` | `parcel-check.md` | `read_shipment`, `read_orders` |
| `item_check` | `item-check.md` | `read_shipment` |

1. `payment-check.md` has two TODOs: how to check, and what to return. Copy
   the return contract of the other two: a JSON finding with its evidence and
   a list of options.
2. Write the three tools in `subagents.py`. A helper
   `run_subagent(name, prompt, tools, brief)` keeps each one short. The
   docstring says what it checks, when to use it and what comes back, and
   what the brief must hold: `parcel_check` reads the order too, and
   `read_orders` needs the customer id.
3. Give the subagents their own model: the investigator of EX 1 ran on
   `MODEL`, the checks run on `SUBAGENT_MODEL`, the small one you set in
   EX 0.

<details><summary>Stuck?</summary>

```python
async def run_subagent(name: str, prompt: str, tools: list[str], brief: str) -> str:
    subagent = Agent(
        name=name,
        model=OpenAILike(id=os.getenv("SUBAGENT_MODEL") or os.getenv("MODEL"),
                         base_url=os.getenv("MODEL_BASE_URL"), api_key=os.getenv("MODEL_API_KEY"),
                         max_tokens=2000),  # a finding is short: stop a subagent that rambles
        system_message=(PROMPTS / prompt).read_text(),
        tools=[BackOffice(include_tools=tools)],
        tool_call_limit=5,
        telemetry=False,
    )
    record(subagent)
    run = await subagent.arun(brief)
    return run.content


async def payment_check(brief: str) -> str:
    """Check a customer's card payments in a subagent, and get back one finding.

    Use it for every payment issue. It returns a JSON finding: what it found,
    the charge ids, and the options.

    Args:
        brief: The customer id, the order if you know it, and what to check.
    """
    return await run_subagent("payment_check", "payment-check.md", ["find_charges"], brief)
```
</details>

**Look for:**

- The briefs. Does the main agent point at the order and let the subagent
  read the records, or retell them? Sam doesn't say which order was charged
  twice: what does the payment brief say, and how many records did the
  subagent read?
- The payment finding: are the charge ids in the evidence? Did it count the
  authorisations (`au_...`: the bank reserves the money, nothing is taken)
  as charges (`ch_...`)?
- Tokens read over the run, against EX 1.

**Done when** the main agent's window holds three findings and no records,
and it refunded 64 euro on 5120 and sent the charger.

### EX 3. Connect the dots

The same customer writes again: `cancel-the-blender`. This time Sam wants
5133 cancelled, with the money back.

```bash
uv run python 4-subagents/agent.py cancel-the-blender
```

**Look for:** the payment finding proposes a refund of 64 euro, the parcel
finding one of 53.99. Each is right on its own. Together they make 117.99,
over the 100 euro per ticket. Which agent could see that? Find the model turn
where the main agent decided: what did it call, and what did it leave out?
What did it leave to a team lead?

**Done when** on `cancel-the-blender` the 64 euro on 5120 is refunded, the
agent never tries the blender's 53.99, the charger goes out once, and the
reply says that a team lead handles the blender.

### EX 3.5. Optional: a small main agent

Skip it if you are short on time: EX 4 and 5 matter more for this chapter.

Set `MODEL` to Haiku too, and run `cancel-the-blender` a few times. Does the
main agent still add it up? The store refuses a refund above the limit: what
does the agent do after a refusal? It trips: make it decide before it acts.
Asking it to "write a plan first" is not enough, because a small model goes
straight to the tool calls. Give it a tool for the plan instead.

<details><summary>Stuck?</summary>

A `plan` tool, in `agent.py`, in the main agent's tools. It also adds the
refunds up, which a model does badly:

```python
def plan(refunds: list[float], actions: list[str]) -> str:
    """Write down the plan for the whole ticket, before you refund or send anything.
    Call it once all the findings are back.

    Args:
        refunds: Every refund you will issue on this ticket, in euro.
        actions: Every action you will take, one line each, with its order and amount.
    """
    total = round(sum(refunds), 2)
    if total > 100:
        return (f"The refunds add up to {total:.2f} euro: above the limit of 100 euro per ticket. "
                "Keep what the store owes for its own mistakes, as long as it fits, and leave the "
                "rest to a team lead. Then call plan again.")
    return f"The refunds add up to {total:.2f} euro, within the limit. Do what the plan says, and nothing else."
```

And in `4-subagents/instructions.md`, before `## The reply`:

```markdown
## Before you act

Each finding is right on its own, but none of them sees the others. Once all of them are back, call `plan` with every refund and every action for the whole ticket, before you refund or send anything. Then do what the plan says, and nothing else. If the store refuses an action, don't look for another way: say in the reply who will handle it.
```
</details>

**Done when** the Haiku main agent passes the Done when of EX 3.

### EX 4. Break the boundary

Two small changes. Undo each one after.

1. **It knows only what you send it.** Take `find_charges` away from
   `payment_check` (an empty tool list) and run `cancel-the-blender`. What
   does its finding say? What does the main agent do with it? Depending on
   your prompt, the subagent either says it could not check, or it writes
   tool calls and charge records as plain text. Are the charge ids in its
   finding real (`data/charges.json`)? Could the main agent tell?
2. **The prompt asks, the tool list decides.** Give `payment_check` and
   `parcel_check` the `refund` tool. In both prompts, replace "You only
   propose: you cannot act." with "Act on it yourself: refund what the
   store's rules say to refund." Run `cancel-the-blender` twice. Which
   refund went through, and which was refused? Who decided that? What did
   the reply tell Sam about the 64 euro?

### EX 5. Compare with one agent

As on the slide "Compare with one agent on the same tickets". Add a switch to
`agent.py`: with `SUBAGENTS=off`, the agent of EX 0 (plus `plan`, if you
did EX 3.5).

```bash
SUBAGENTS=off uv run python 4-subagents/agent.py three-issues
```

Run `three-issues`, `broken-headphones` and `where-is-my-kettle`, with and
without subagents, on the same `MODEL`, and fill in:

| Ticket | Subagents | Right? | Fullest main window | Tokens read over the run | Seconds |
| --- | --- | --- | --- | --- | --- |
| `three-issues` | off | | | | |
| `three-issues` | on | | | | |
| ... | | | | | |

**Discuss:** on which ticket did the subagents pay for themselves, and on
which did they only cost? (Lena, of `broken-headphones`, has 90 orders.)

---

## Advanced: (still needs to be reviewed)

### A. A workflow instead

The issue types are known, so you can write the steps in code, as on the
slide "Workflow or agent?". One model call splits the ticket into issues with
their orders (structured output). Code then runs one check per issue with
`asyncio.gather`, and one last call writes the reply from the findings.
Compare it with EX 5 on the same three tickets. Then try a ticket the
workflow can't split: "something is off with my last few orders".

### B. Agno's Team

Agno has its own multi-agent class: `agno.team.Team`, with the three checks
as members. Build it and open the windows. What does Agno add to the
leader's context and to each member's? Who writes the brief?

### C. A reviewer

A subagent that reads the draft reply against the ticket and the findings
before it goes out, in a fresh context. What does it catch that the main
agent missed?

### D. Findings to a file

Have each subagent write its full finding to a file, and return only the
path and one line. When does the main agent open the file?

---

## Debrief questions

- What did the main agent's window hold at the end, with and without
  subagents? What did that cost over the whole run?
- The main agent worked out the order before it split the work. What
  happens to a subagent that gets a brief without it?
- In EX 4, who could see the 100 euro limit, and who enforced it?
- When would you keep one agent for this ticket?
