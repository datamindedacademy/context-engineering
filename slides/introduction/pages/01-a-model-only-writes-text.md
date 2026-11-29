---
layout: default
outline: 1
label: 'Part 1 of 3 · What the agent sees'
class: sm
clicks: 3
notes: introduction/notes/01-a-model-only-writes-text.md
diagram:
  model: model
  window:
    cap: CONTEXT WINDOW
    empty: what the harness puts in
  reads: reads
  text: text
  training: training
  next: likely next words
  limits:
    - [It can't act, it only writes text]
    - [It only knows its training data, "which has none of your data"]
    - [It predicts, an exact answer can be wrong]
---

# A model only writes text

<IntroModelAlone />
