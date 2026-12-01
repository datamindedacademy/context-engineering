---
layout: default
outline: 20
label: 'Exercise'
class: sm
clicks: 2
notes: skills2/notes/20-exercise.md
diagram:
  ticket:
    cap: THE TICKET
    text: "“My headphones arrived broken. I'd like my money back.”"
  tests:
    cap: AND THE TEST TICKETS
    ids: [where-is-my-kettle, silent-earbud, sweater-return, cracked-vacuum]
  steps:
    cap: THE STEPS, IN 3-SKILLS/
    rows:
      - { icon: five, text: Five procedures in the instructions }
      - { icon: folder, text: 'Connect the skill, with Agno' }
      - { icon: desc, text: Repair the description }
      - { icon: ref, text: The 150 euro step to a reference }
      - { icon: script, text: A script for the exact work }
  viewer:
    main: 'Watch in the viewer: runs/view.html'
    cmd: uv run python -m support.view
    note: 'the tokens of each block, and what each ticket loads'
---

# Exercise: the refund procedure as a skill

<SkillExercise />
