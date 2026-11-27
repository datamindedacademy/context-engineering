---
layout: default
outline: 21
label: 'Exercise'
class: sm
clicks: 2
notes: skills/notes/21-exercise.md
diagram:
  ticket:
    cap: THE TICKET
    text: "“My headphones arrived broken. I'd like my money back.”"
  tests:
    cap: AND THE TEST TICKETS
    rows:
      - { id: where-is-my-kettle, note: needs no procedure }
      - { id: silent-earbud, note: 'broken, never says so' }
      - { id: sweater-return, note: an item that works }
      - { id: cracked-vacuum, note: 150 euro or more }
  steps:
    cap: THE STEPS, IN 3-SKILLS/
    rows:
      - { key: EX 1, text: All five procedures in the instructions }
      - { key: EX 2, text: 'Connect the skill in agent.py, with Agno' }
      - { key: EX 3, text: Repair the description }
      - { key: EX 4, text: Move the 150 euro step to a reference }
      - { key: EX 5, text: A script for the exact work }
  watch:
    main: 'Watch in the viewer: runs/view.html'
    cmd: uv run python -m support.view
    note: 'the tokens of each block, the call to get_skill_instructions, and what each ticket loads'
---

# Exercise: the refund procedure as a skill

<SkillExercise />
