# Skills: notes for trainers

**Solutions** in this folder: `agent.py` (the agent with skills) and
`skills/refund/` with its two references and its script (up to EX 5). The
learners start from `exercises/3-skills/skills/refund/SKILL.md` (the
procedure, with a bad description on purpose) and
`exercises/3-skills/refund_facts.py`. `exercises/3-skills/hints.md` holds
the solution of each exercise. No solutions for the advanced options.

**The skill is general.** It is the team's refund procedure. The references
add to it: one for an item of 150 euro or more, one for a customer who had
a broken item before (order 3118 of Ines Martens has that note; she sent
`cracked-vacuum` and `silent-earbud`).

**The agent reads shipments.** `tools.py` has `read_orders` and
`read_shipment`, so every exercise can reach the right resolution before
the script exists. The script (EX 5) then replaces two large tool results
with a few lines.

**Measured with `anthropic/claude-haiku-5.5`, 26 November 2026**, three runs
per line unless stated:

| Exercise | What happened |
| --- | --- |
| EX 1, five procedures in the instructions | The replies were right and in the team's form in 16 of 16 runs, also with lines added to make the procedures disagree. The model takes the procedure that fits. So EX 1 shows the cost, not a wrong answer. |
| EX 2 and 3, the bad description ("Use it when the customer writes the word refund or asks for money back.") | `broken-headphones` loaded the skill 3 of 3. `silent-earbud` 1 of 3 (wanted: 3). `sweater-return` 3 of 3 (wanted: 0). `where-is-my-kettle` 0 of 3. |
| EX 3, the solution's description | `broken-headphones` and `silent-earbud` 3 of 3. `where-is-my-kettle` 0 of 3. `sweater-return` loaded it in 1 or 2 of 3: the model loads it to be sure. |
| EX 4 and 5, the whole solution | `cracked-vacuum` loaded both references 3 of 3, with the right reply. `silent-earbud` loaded `earlier-broken-item.md` 3 of 3. `broken-headphones` ran the script 3 of 3 and replied right, but opened a reference to check in about half of the runs (5 of 8), also with a line that says to read a reference only when a step sends you to it. |

A plain description such as "The refund procedure. Use it when a customer
asks for a refund." loads for `silent-earbud` every time: the model is
generous. That is why the skeleton's description names words to match.

**Sizes** (measured, no model involved):

| What | Tokens |
| --- | --- |
| The five procedures in the instructions | about 1,000 |
| Agno's text about skills in the instructions, without any skill | about 300 |
| Agno's three skill tools (definitions) | about 500 |
| The solution's skill body, as a tool result | about 450 |
| The script's output | about 120 |

Agno's fixed part (about 800 tokens) is close to the five procedures. With
one skill, the skill does not win on tokens. It wins as the number of
procedures grows. Say this in the debrief.

**The facts of the tickets** (from the solution's `refund_facts.py`):

| Ticket | Order | Delivered | Days | Refund amount | Right resolution |
| --- | --- | --- | --- | --- | --- |
| `broken-headphones` | 4417 | 3 March | 15 | 89.00 | refund 89 euro, keep the item |
| `silent-earbud` | 5144 | 9 March | 9 | 59.00 | refund 59 euro, keep the item, voucher |
| `cracked-vacuum` | 5150 | 13 March | 5 | 189.00 | photo, return label, no refund yet, voucher |

**Known gaps:**

- The Skills slides still tell the story of a `broken-item` skill.
- Advanced C (opencode) is not tested. It follows `opencode.ai/docs/skills`.
- The agent cannot act in this chapter: no refund tool, no return label.
  The instructions say a colleague carries out what the reply says.
- The instructions already hold the rule for broken items ("Store rules").
  The skill repeats "30 days". This is on purpose a debrief question.
- Agno runs a script through its first line (`#!/usr/bin/env python3`).
  Under `uv run` that is the project's Python. Not tested on Windows.
- A skill's script runs with the learner's own access, with no sandbox.
- With a full `system_message`, Agno does not add the skill list itself.
  That is why EX 2 adds `skills.get_system_prompt_snippet()` by hand.
