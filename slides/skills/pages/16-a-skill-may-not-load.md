---
layout: default
outline: 16
label: 'When to use a skill, or not'
class: sm
clicks: 3
notes: skills/notes/16-a-skill-may-not-load.md
diagram:
  ticket: ["“The vacuum cleaner from", "order 5150 arrived with a", "cracked dust container.", "I want a refund.”"]
  customer: Ines Martens
  agent: support agent
  window:
    cap: CONTEXT WINDOW
    base: [instructions, tool list, ticket]
  descs: [broken-item, double-charge, late-parcel, missing-item, return]
  skill:
    cap: NOT LOADED THIS TIME
    file: broken-item/SKILL.md
    step: ['6. Refund amount above the', 'refund limit: do not refund.']
  call: refund(5150, 189.00)
  danger: ['189 euro, above the limit', nothing in the window says stop]
  result: [refused, above 100 euro per ticket]
  held: [the refund tool refuses, 'a check in code, on every ticket']
---

# A step that must always hold can't depend on a skill loading

<SkillMayNotLoad />
