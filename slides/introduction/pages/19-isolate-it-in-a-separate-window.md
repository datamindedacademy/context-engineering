---
layout: default
outline: 19
label: 'Four moves'
clicks: 5
diagram:
  goal:
    cap: GOAL
    lines:
      - Read many hotel reviews
      - and keep the window small
  window: CONTEXT WINDOW
  base:
    - instructions
    - tool list
    - question
    - tool call
    - tool result
  reading: all that reading
  brief: brief
  agent: SECOND AGENT
  full: full of reviews
  knows: knows only its brief
  short: short result
  result:
    cap: RESULT
    line: Only a short result comes back
  cost:
    value: '3–10×'
    note: more tokens than one agent
notes: introduction/notes/19-isolate-it-in-a-separate-window.md
---

# Isolate it in a separate window

<IntroIsolate />

<p v-click="5" class="sm-src">Anthropic, Building multi-agent systems, 2026</p>
