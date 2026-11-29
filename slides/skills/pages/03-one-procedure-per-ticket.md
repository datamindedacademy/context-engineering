---
layout: default
outline: 3
label: 'The problem'
class: sm
clicks: 3
notes: skills/notes/03-one-procedure-per-ticket.md
diagram:
  ticket: ["“My headphones arrived", "broken. I'd like my", "money back.”"]
  agent: support agent
  window:
    cap: CONTEXT WINDOW
    instr: instructions
    sub: with one line per skill
    ticket: ticket
  descs: [refund, double-charge, late-parcel, missing-item, return]
  match: its description matches
  call: get_skill_instructions
  proc: refund procedure
  enters: only this procedure enters
  name: AGENT SKILLS
  line: Each procedure waits on disk until a ticket needs it.
---

# A skill loads only the procedure a ticket needs

<SkillOneProcedure />
