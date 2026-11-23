---
layout: default
outline: 3
label: 'The problem'
class: sm
clicks: 3
notes: skills/notes/03-one-procedure-per-ticket.md
diagram:
  ticket: ["“My headphones from order 4417", "arrived broken. I'd like", "my money back.”"]
  customer: Lena Vos
  agent: support agent
  window:
    cap: CONTEXT WINDOW
    base: [instructions, tool list, ticket]
  descs: [broken-item, double-charge, late-parcel, missing-item, return]
  match:
    - broken-item
    - 'its description matches:'
    - '“arrived broken, damaged or defective”'
  call: load_skill(broken-item)
  proc: [broken-item procedure, steps and reply form]
  enters: [the procedure enters, only for this ticket]
  name: AGENT SKILLS
  history: Created by Anthropic in 2025. Now an open standard that OpenAI, Microsoft and Google support.
---

# A skill loads each procedure only for the ticket that needs it

<SkillOneProcedure />
