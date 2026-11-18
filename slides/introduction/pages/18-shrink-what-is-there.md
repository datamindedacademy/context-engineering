---
layout: default
outline: 18
label: 'Four moves'
clicks: 4
diagram:
  goal:
    cap: GOAL
    lines:
      - Keep the trip planner going
      - when the window fills
  window: CONTEXT WINDOW
  base:
    - instructions
    - tool list
  stack:
    question: question
    call: tool call
    result: tool result
    reference: reference
    summary: summary
  replace:
    label: 1. Replace with a reference
    note: full result in a file, nothing lost
  summarise:
    label: 2. Summarise
    notes:
      - detail is lost
      - it can go to the file too
  rule:
    - References first,
    - summary last
  result:
    cap: RESULT
    line: The window has room again
notes: introduction/notes/18-shrink-what-is-there.md
---

# Shrink what is there

<IntroShrink />

<p v-click="3" class="sm-src">Philipp Schmid, Context engineering for AI agents: part 2, 2025</p>
