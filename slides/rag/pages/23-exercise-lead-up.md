---
layout: default
outline: 23
label: 'Exercise'
class: sm
clicks: 2
notes: rag/notes/23-exercise-lead-up.md
diagram:
  ticket:
    cap: THE TICKET
    text: "“The merino sweater I bought last month is too small. Can I send it back?”"
    tag: An old page still says 14 days
  steps:
    cap: THE STEPS
    rows:
      - { icon: notebook, text: 'A search by hand, in a notebook' }
      - { icon: stuffed, text: Every document in the instructions }
      - { icon: search, text: "Agno's search, on the agent" }
      - { icon: tool, text: Your own search tool }
      - { icon: repair, text: Repair its result and description }
  viewer:
    main: 'Watch in the viewer: runs/view.html'
    cmd: uv run python -m support.view
    note: 'the tokens of each block, the query, the files it finds'
---

# Exercise: give the support agent a search

<RagExercise />
