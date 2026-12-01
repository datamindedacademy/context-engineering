# Subagents exercises

The main support ticket for these exercises is `three-issues`:

> Order 5120 came without the charger, 5133 is late, and I was charged twice.

Three issues, three investigations. The customer, Sam (`c-2087`), has 47
orders and 94 payment records.

Run everything from the `exercises/` folder.

The starting agent for this chapter is defined in `4-subagents/agent.py`. It has:

1. The system prompt: `4-subagents/instructions.md`. The agent can refund
   and send a part, and it knows the store's rules: there is a limit of
   100 euro of refunds per ticket.
2. The tools: `BackOffice()` from `4-subagents/tools.py`. It can read the
   store's raw records, and it can act: `refund` and `send_replacement`.

### EX 0. Setup

Set the models, in `.env`: the main agent will use a stronger model, the subagents a smaller one.

```
MODEL=anthropic/claude-sonnet-5.5
SUBAGENT_MODEL=anthropic/claude-haiku-5.5
```

Run the ticket:

```bash
uv run python 4-subagents/agent.py three-issues
```

**Look for:** how many tokens the tool results take, and how often the model
reads them again (tokens read over the run). What actions did the agent take? Write down the fullest window, the tokens
read over the run and the seconds it took: you will need them in EX 5.

---

## Hand the reading to subagents

### EX 1. A subagent is a tool call

In Agno, a subagent is a tool of the main agent that runs a second `Agent`.
`4-subagents/subagents.py` holds the skeleton of your subagent tool, with TODOs.
Fill it in:

1. Build a new `Agent`: the system message `4-subagents/agents/investigator.md`,
   and only the read tools,
   `BackOffice(include_tools=["read_orders", "read_shipment", "find_charges"])`.
2. Write its docstring: it is what the main agent reads to decide when to
   call it.

Then, in `agent.py`, import the tool you just built
(`from subagents import investigate`). The main agent keeps only these tools:
`list_orders`, `refund` and `send_replacement`, plus `investigate`.

```python
tools=[BackOffice(include_tools=["list_orders", "refund", "send_replacement"]), investigate],
```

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
</details>

Run `three-issues` and open the page.

**Look for:**

- One row per subagent. Click its first call: the brief and its own
  instructions, nothing else. Where is the ticket?
- The main agent's window: what came back from each subagent (a finding, in
  green)? Compare its fullest window with EX 0.
- Tokens read over the run, all rows together. Did isolation save tokens, or
  only move them? Which subagent read the most, and did it need to?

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

### EX 3.5 (Optional): a weaker main agent

Set `MODEL` in `.env` to Haiku too, and run `cancel-the-blender` a few
times. Sometimes it gets the ticket right, and sometimes it also tries to
refund the blender's 53.99 euro. The store refuses a refund above the limit:
what does the agent do after a refusal? You can try to prevent this by
making it decide before it acts. Asking it to "write a plan first" is not
enough, because a small model goes straight to the tool calls. Give it a
tool for the plan instead.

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

1. **It knows only what is in its context.** Take `find_charges` away from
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
`agent.py`: with `SUBAGENTS=off`, the main agent is the one agent of EX 0
again. It gets every tool of the back office and no subagents. Keep `plan` in
both cases if you did EX 3.5, so the only difference is the subagents.

```bash
SUBAGENTS=off uv run python 4-subagents/agent.py three-issues
```

<details><summary>Stuck?</summary>

The switch is an environment variable, read where the tools are chosen:

```python
tools=[BackOffice()] if os.getenv("SUBAGENTS") == "off" else [
    BackOffice(include_tools=["list_orders", "refund", "send_replacement"]),
    payment_check,
    parcel_check,
    item_check,
],
```

Add `plan` to both lists if you did EX 3.5.
</details>

Run `three-issues`, `broken-headphones` and `where-is-my-kettle`, with and
without subagents, on the same `MODEL`, and fill in:

| Ticket | Subagents | Right? | Fullest main window | Tokens read over the run | Seconds |
| --- | --- | --- | --- | --- | --- |
| `three-issues` | off | | | | |
| `three-issues` | on | | | | |
| ... | | | | | |

**Discuss:** on which ticket did the subagents pay for themselves, and on
which did they only cost? (Lena, of `broken-headphones`, has 90 orders.)
