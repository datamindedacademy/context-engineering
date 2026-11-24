---
layout: default
outline: 4
label: 'What the agent sees'
class: sm
clicks: 4
notes: introduction/notes/04-the-whole-window-is-reread.md
diagram:
  model: model
  harness: [harness, runs the tool]
  reads: reads
  call: tool call
  result: tool result
  window:
    cap: CONTEXT WINDOW
    base: [instructions, tool list, user message]
  turn: [tool call, tool result]
  reply: reply
  who:
    ticket: written by the user
    call: written by the model
    result: returned by the tool
    reply: written by the model
  reread: ["the whole window,", every turn]
  keeps: [the model keeps nothing, between calls]
---

# The whole window is reread every turn

<IntroWholeWindow />
