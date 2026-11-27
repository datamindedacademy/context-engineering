---
layout: default
outline: 17
label: 'When to use a skill, or not'
class: sm
clicks: 3
notes: skills/notes/17-a-skill-may-not-load.md
diagram:
  ticket: ["“The vacuum cleaner", "arrived with a cracked", "dust container.", "I want a refund.”"]
  agent: support agent
  window:
    cap: CONTEXT WINDOW
    instr: instructions
    sub: with one line per skill
    ticket: ticket
  descs: [refund, double-charge, late-parcel, missing-item, return]
  skill:
    cap: SUPPOSE IT DOES NOT LOAD
    file: refund/SKILL.md
    step: ['4. 150 euro or more: no refund', '5. Above 100 euro: no refund']
  call: refund(about 190 euro)
  danger: [above the limit, nothing in the window says stop]
  result: [refused, above 100 euro per ticket]
  held: [the refund tool refuses, 'a check in code, on every ticket']
---

# A must-hold step can't depend on a skill

<SkillMayNotLoad />
