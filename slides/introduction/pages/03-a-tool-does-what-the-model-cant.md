---
layout: default
outline: 3
label: 'Part 1 of 3 · What the agent sees'
class: sm
clicks: 5
notes: introduction/notes/03-a-tool-does-what-the-model-cant.md
diagram:
  window:
    cap: CONTEXT WINDOW
    base: [instructions, tool list, user message, tool call, tool result, reply to the user]
  tool: TOOL
  fn: function
  fnNote: the harness runs it
  does: [act, look up, compute]
  tag: name + description
  desc: read at every step
  call: input
  result: result
---

# A tool does what the model can't

<IntroToolFunction />
