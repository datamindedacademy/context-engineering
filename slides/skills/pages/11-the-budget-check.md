---
layout: default
outline: 11
label: 'Scripts'
clicks: 4
diagram:
  doc: trip.md
  script: budget_check.py
  window: CONTEXT WINDOW
  items:
    - instructions
    - preferences
    - skill description
    - tool list
    - trip request
    - SKILL.md
    - itinerary-format.md
  run:
    call: run scripts/budget_check.py
    note: a tool that runs code
  outside:
    cap: STAYS OUTSIDE
    note: 0 tokens
  result:
    lines:
      - total, and the gap
      - to the 1,500 euro
    note: a few tokens
  card:
    rows: [flights, hotel, day 1, day 2, day 3, day 4]
    total: total cost
    value: added up in code
  from: from the budget check
notes: skills/notes/11-the-budget-check.md
---

# The budget check

<SkillBudgetCheck />

<p class="sm-src">Anthropic, Equipping agents for the real world with Agent Skills, 2025</p>
