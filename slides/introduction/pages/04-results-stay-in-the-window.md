---
layout: default
outline: 4
label: 'What the agent sees'
class: sm
clicks: 4
notes: introduction/notes/04-results-stay-in-the-window.md
diagram:
  model: model
  harness: [harness, runs the tool]
  reads: reads
  call: tool call
  result: tool result
  window:
    cap: CONTEXT WINDOW
    base: [instructions, tool list, ticket]
  turn: [tool call, tool result]
  turns: [TURN 1, TURN 2, TURN 3]
  reread: reread every turn
---

# Results stay in the window

<IntroResultsStay />
