---
layout: default
outline: 17
label: 'Four moves'
clicks: 3
diagram:
  goal:
    cap: GOAL
    lines:
      - Keep the trip planner's decisions
      - for later
  window: CONTEXT WINDOW
  base:
    - instructions
    - tool list
    - question
  turn:
    - tool call
    - tool result
  plan: plan, decisions
  notes:
    label: notes
    lines:
      - plan, progress,
      - decisions
  step: for this step
  next:
    cap: NEXT CONVERSATION
    base: instructions
    notes: notes
  result:
    cap: RESULT
    line: The window stays small, and the notes outlast it
notes: introduction/notes/17-write-it-outside-the-window.md
---

# Write it outside the window

<IntroWriteOutside />
