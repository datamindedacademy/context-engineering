---
layout: default
outline: 19
label: 'When to use a skill, or not'
class: sm
clicks: 3
notes: skills/notes/19-test-on-your-own-tickets.md
diagram:
  tickets: [broken-headphones, silent-earbud, cracked-vacuum]
  own: [your own tickets, the right resolution known]
  agent: a fresh agent
  window:
    cap: CONTEXT WINDOW
    base: [instructions, tool list, ticket]
    descs: [broken-item]
    body: SKILL.md body
  cap: ITS STEPS
  steps:
    - find the order
    - run refund_facts.py
    - search the policy
    - must the item come back?
  guess: [it guesses here, that line of the skill is unclear]
  fix: fix that line, run the tickets again
---

# Test a skill with a fresh agent on your own tickets

<SkillFreshAgent />
