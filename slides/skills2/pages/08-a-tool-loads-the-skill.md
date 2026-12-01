---
layout: default
outline: 8
label: 'How skills work'
class: sm
clicks: 3
notes: skills2/notes/08-a-tool-loads-the-skill.md
diagram:
  outside: OUTSIDE THE WINDOW
  skills:
    - { name: refund, line: an item arrived broken }
    - { name: late-parcel, line: a parcel is late }
    - { name: return, line: send an item back }
  window:
    cap: CONTEXT WINDOW
    instr: instructions
    descs: skill descriptions
    tools: tool list
    request: request
    call: 'load_skill("refund")'
    result: tool result
    body: the body of SKILL.md
  labels:
    descs: one line per skill
    call: a tool call
    result: the body of SKILL.md
---

# The agent loads a skill with a tool call

<SkvLoad />
