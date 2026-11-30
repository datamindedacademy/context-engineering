---
layout: default
outline: 3
label: 'Part 1 of 3 · What the agent sees'
class: sm
clicks: 3
notes: introduction/notes/03-the-harness.md
diagram:
  harness: HARNESS
  model: model
  window:
    cap: CONTEXT WINDOW
    base: [instructions, user message]
    note: what the model reads
  reads: reads
  tools:
    cap: TOOLS
    items: [look up, act, compute]
    note: what the harness runs
  calls: asks for
  agent: A model in a harness is an agent.
---

# The harness adds a context window and tools

<IntroHarness />
