# Subagents exercises: what was built and why

Working notes for `exercises/4-subagents/README.md`. Not course content. Supersedes section 3 of
`planning/subagents.md` ("What broke last night?"): the slides use the support agent, so the
exercises do too. Built and tested on 2026-11-24 (OpenRouter, Haiku 5.5 and Sonnet 5.5); not yet
run by a student, not yet tested in a codespace.

## What is where

| File | What |
| --- | --- |
| `exercises/4-subagents/README.md` | EX 0–5, Advanced A–D (not reviewed), debrief |
| `exercises/4-subagents/instructions.md` | the main agent's instructions for the chapter: it can act, store rules, 100 euro limit |
| `exercises/4-subagents/agents/*.md` | subagent prompts: `investigator` (EX 1), `parcel-check`, `item-check`, `payment-check` (TODOs, EX 2) |
| `exercises/4-subagents/tools.py` | the `BackOffice` toolkit: `list_orders`, `read_orders`, `read_shipment`, `find_charges`, `refund`, `send_replacement`; raw JSON except `list_orders` |
| `support/trace.py` | `record(subagent)`: the subagent's model calls get their own lane, no hooks; same name twice gets "name 2" |
| `support/view/*`, `support/blocks.py` | per-lane stats, `brief` block (subagent's first message), `finding` block (main's tool result equal to a subagent's last reply), seconds, actions as green chips |
| `support/generate.py`, `exercises/data/` | an authorisation (`au_...`) before every charge; new ticket `cancel-the-blender`; `store.charges_of` skips authorisations unless asked |
| `exercises/data/policies/late-delivery.md` | more than 3 days late: the customer chooses between waiting (shipping fee back) and cancelling (full refund) |
| `solutions/4-subagents/` | `agent.py` (with `SUBAGENTS=off` switch), `subagents.py`, `payment-check.md`, `instructions.md` (with EX 3's "Before you act") |

## Decisions, and where they diverge from the slides

- **Plain Python tools, not MCP.** Actions must land in the CLI's `store` (the page and the limit per
  ticket), and an MCP server is its own process with its own store. A subagent with `MCPTools` would
  also start a server per run. So the chapter swaps the MCP servers for `BackOffice()`.
- **Raw records.** Sam's orders are ~10k tokens and payments ~9k, so the one-agent window reaches
  ~21k and the isolation shows. `list_orders` (~1.5k) lets the main agent decide the order before it
  splits; without it every run sent `item_check` out without an order, failed, and asked again.
- **Authorisations instead of `tx_88121`.** One per charge, so the payment check has something to
  skip. The slide ids (`tx_88120`, `tx_88175`) are `ch_5120_1`, `ch_5120_2` in the data.
- **The 113 euro trap is a second ticket.** On `three-issues` the policy lets the customer choose,
  so no agent goes over 100. `cancel-the-blender` asks to cancel 5133: 64 + 53.99 = 117.99.
- **Sonnet main, Haiku subagents (EX 2).** With Haiku as main agent, runs tried the 53.99 refund
  after the 64 one, then sent a blender or a toothbrush as a workaround, or sent the charger twice.
  Sonnet as main: 7 of 7 clean. EX 3.5 (optional) asks to switch back to Haiku to see it trip.
- **No opencode step.** The subagents' tools are in-process Python, so opencode has nothing to connect to.

## Measured (one or two runs each, so indicative)

| Ticket | Setup | Main fullest window | Read over the run | Seconds |
| --- | --- | --- | --- | --- |
| `three-issues` | one agent, Haiku | 21.5k | 44k | 10 |
| `three-issues` | EX 1 `investigate`, Haiku | 4.1k | 57–62k | 15–21 |
| `three-issues` | EX 2 checks, Sonnet + Haiku | 4.4k | 37k | 21 |
| `cancel-the-blender` | EX 2 checks, Sonnet + Haiku | 4.3k | 28k | 19 |
| `broken-headphones` | one agent, Sonnet | 39.8k | 81k | 6 |
| `broken-headphones` | EX 2 checks, Sonnet + Haiku | 5.1k | 18k | 12 |
| `where-is-my-kettle` | one agent, Sonnet | 2.2k | 5.6k | 4 |
| `where-is-my-kettle` | EX 2 checks, Sonnet + Haiku | 2.3k | 7.2k | 13 |

EX 4.1 (payment check without tools): the main agent refunded the blender and missed the double
charge. EX 4.2 (subagents may refund, prompt changed): both refund in parallel; the store refuses
whichever comes second. Only giving the tool, without changing the prompt, did not make them act.

## Open

- A student run, and a codespace run.
- Advanced A–D are untested.
- The slides still say `tx_...` and "about 150 records"; the late-delivery rule changed.

## Review fixes (2026-11-24, after a simulated student run)

Measured on OpenRouter, Sonnet 5.5 main + Haiku 5.5 subagents unless said otherwise.

- **EX 3: a `plan(refunds, actions)` tool replaces "write your plan first".** Haiku as main never wrote
  the text plan (its turns with tool calls have no text) and passed "Done when" in 2 of 8 runs; when it
  did write one, it leaked into the reply. With the tool: 7 of 8 clean (the 8th made a refused 0 euro
  "placeholder" refund, no money moved). "Done when" no longer says "no refund is refused".
- **`parcel_check` gets the customer id.** Without it the brief named only the order (4 of 4 runs),
  `read_orders` failed and the finding proposed 0.0. Now the prompt and the README say the brief needs
  it: 3 of 3 runs propose 4.99 / 53.99. Side effect: `parcel_check` reads all of Sam's orders (~15k
  tokens on Haiku) to find one total; a `read_orders(order_id=...)` filter would cut that.
- **`max_tokens=2000` on the subagents.** EX 4.1 with a payment prompt that names `find_charges`: Haiku
  without tools wrote fake tool calls and charge records as text, one run 172k output tokens and 9
  minutes. With the cap: 3 runs of ~25 s, and in 3 of 3 the main agent refunded 64 euro citing a made-up
  charge id. With the solution's prompt (no tool name) the subagent says it could not check. EX 4.1
  lists both outcomes.
- **The store refuses a second replacement** of the same SKU on the same order in one ticket (a Haiku
  run sent the charger twice). Refunds of 0 or less were already refused.
- **GPT-6.2 Sol as main agent: not adopted.** Same list price as Sonnet 5.5; a new OpenRouter account
  gets 20 requests per minute (4 of 6 parallel runs failed with 429); on `cancel-the-blender` it sent
  the 64 euro duplicate to a team lead too (3 of 3), reading "above 100 euro, a team lead approves" as
  "issue nothing".
- **EX 3 split (later the same day).** EX 3 runs on Sonnet and is about who sees the 117.99. The Haiku
  main agent and the `plan` tool moved to an optional EX 3.5: it costs time and is about model size and
  tool design more than subagents. EX 5 adds `plan` to the one agent only if the student did EX 3.5.
- **The store refuses a SKU that is not in the order.** A Haiku main agent sent `send_replacement(5133,
  sku="noop")` right after a refused refund, and the store accepted it.
- **Models set in EX 0.** EX 0 ran on the Haiku of `.env.example`, so a Haiku habit showed up there (an
  empty `refund(5133, 0, "placeholder")` for the issue that needed no action; in one earlier run a
  4.99 "placeholder" refund went through), and its numbers were not comparable with EX 5 on Sonnet. EX 0
  now sets `MODEL` (Sonnet) and `SUBAGENT_MODEL` (Haiku); EX 1's investigator runs on `MODEL`, EX 2
  moves the checks to `SUBAGENT_MODEL`. EX 0 on Sonnet, measured once: 29k fullest window, 60k read, 14 s.
