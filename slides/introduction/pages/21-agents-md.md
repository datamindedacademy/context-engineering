---
layout: default
outline: 21
label: 'Extras'
class: sm
clicks: 4
notes: introduction/notes/21-agents-md.md
diagram:
  file:
    name: AGENTS.md
    where: in the project folder
    lines: ["## Dev environment tips", "## Testing instructions", "## PR instructions"]
  loads: read at the start
  window:
    cap: CONTEXT WINDOW
    base: [instructions, AGENTS.md, tool list, request]
  call: tool call
  result: tool result
  every: [read again, at every turn]
  rule: Every line costs at every turn. Keep what most turns need.
---

# AGENTS.md

<IntroAgentsFile />
