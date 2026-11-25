# Skills: notes for trainers

**Solutions** in this folder: `skills_agent.py` (what the chapter connects to
the agent; it replaces `exercises/3-skills/skills_agent.py`) and
`skills/broken-item/` with its script and its two references (up to EX 5).
The skeletons the learners start from are `exercises/3-skills/skills/broken-item/SKILL.md`
(the procedure, with the description as a TODO) and `exercises/3-skills/refund_facts.py`.
No solutions for EX 6 and the advanced options.

**Independent of the other chapters.** The solution runs on the bare agent.
The script reads the delivery date from the store itself, and the limits
are in the skill. With the RAG search or the MCP servers connected, the
skill's line "if you can search the policies, check the limits there" makes
the agent use them. The chapters do not get in each other's way: each one
connects its work in its own file.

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
fails with a plain description (EX 3 needs it to).

**EX 6 is not tested.** It follows the opencode documentation
(`opencode.ai/docs/skills`): skills in `.opencode/skills/<id>/SKILL.md`,
found from the current folder upward, loaded with the `skill` tool, with
`scripts/` and `references/` next to `SKILL.md`. Run it once in the
codespace before the session. The script imports `support`, so opencode
must run it with the project's Python (`uv run python ...`).

**Known gaps:**

- The agent cannot act in this chapter: no refund tool, no return label.
  The instructions say a colleague carries out what the reply says. The old
  draft had an actions server; it is not ported.
- The instructions already hold the rule for broken items ("Store rules").
  The skill repeats "30 days". This is on purpose a debrief question.
- Agno runs a script through its first line (`#!/usr/bin/env python3`) and
  makes the file executable. Under `uv run` that is the project's Python.
  Not tested on Windows.
- A skill's script runs with the learner's own access, with no sandbox.
- With a full `system_message`, Agno does not add the skill list itself.
  That is why EX 2 puts `skills.get_system_prompt_snippet()` in `instructions`
by hand.
