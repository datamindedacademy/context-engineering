---
layout: default
outline: 19
label: 'When to use a skill, or not'
class: sm
clicks: 3
notes: skills/notes/19-test-with-another-agent.md
diagram:
  front: '“The vacuum cleaner…”'
  own: [your own tickets, and how you handled them]
  build: [one agent, helps you write the skill]
  skill: SKILL.md
  test: [another agent, 'fresh: only the skill and one ticket']
  one: one ticket
  steps:
    - find the order
    - run refund_facts.py
    - must the item come back?
  guess: [it guesses here, that line of the skill is unclear, 'fix it, run the tickets again']
---

# Build a skill with one agent, test it with another

<SkillBuildTest />
