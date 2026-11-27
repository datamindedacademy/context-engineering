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
    tag:
      b: The rule changed from 14 to 30 days in January
      s: the old page is still in the documents
  steps:
    cap: THE STEPS
    rows:
      - "A search by hand, in a notebook"
      - Every document in the instructions
      - "Agno's search, connected to the agent"
      - Your own search tool over the policies
      - "Repair the tool: its result and its description"
  viewer:
    cap: WATCH IN THE VIEWER
    path: runs/view.html
    rows:
      - the tokens of each block, and over the run
      - the query the model writes
      - the files in each tool result
---

# Exercise: give the support agent a search

<RagExercise />
