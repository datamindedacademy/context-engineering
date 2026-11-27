---
layout: default
outline: 2
label: 'Part 1 of 3 · What the agent sees'
class: sm
clicks: 3
notes: introduction/notes/02-instructions.md
diagram:
  window:
    cap: CONTEXT WINDOW
  block: instructions
  rows: [system prompt, AGENTS.md]
  holds: [role, rules, tone and format]
  file: AGENTS.md
  levels:
    - [home folder, every project]
    - [repo, this project]
    - [subfolder, that folder]
  every: read at every turn
---

# Instructions tell the model its job

<IntroInstructions />
