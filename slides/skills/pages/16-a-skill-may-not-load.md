---
layout: default
outline: 16
label: 'When to use a skill, or not'
class: sm
clicks: 3
notes: skills/notes/16-a-skill-may-not-load.md
diagram:
  ticket: ["“The vacuum cleaner", "arrived with a cracked", "dust container.", "I want a refund.”"]
  agent: support agent
  window:
    cap: CONTEXT WINDOW
    instr: instructions
    sub: with one line per skill
    ticket: ticket
  descs: [broken-item, double-charge, late-parcel, missing-item, return]
  skill:
    cap: NOT LOADED THIS TIME
    file: broken-item/SKILL.md
    step: ['6. Refund amount above the', 'refund limit: do not refund.']
  call: refund(about 190 euro)
  danger: [above the limit, nothing in the window says stop]
  result: [refused, above 100 euro per ticket]
  held: [the refund tool refuses, 'a check in code, on every ticket']
---

# A must-hold step can't depend on a skill

<SkillMayNotLoad />
