---
layout: default
outline: 7
label: 'Why is context so important?'
class: sm
clicks: 3
notes: introduction/notes/07-the-window-is-limited.md
diagram:
  window:
    cap: CONTEXT WINDOW
    base: [instructions, tool list, user message]
    call: tool call
    result: tool result
    free: what is left
  size: FIXED SIZE
  facts:
    - It has a fixed size
    - Everything the agent does goes into it
    - The model reads all of it at every step
  gold: Treat it like gold.
---

# The context window is limited: treat it like gold

<IntroWindowLimited />
