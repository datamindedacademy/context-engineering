---
layout: default
outline: 10
label: 'How RAG works'
class: sm
clicks: 2
notes: rag/notes/10-a-text-becomes-a-vector.md
diagram:
  text: refund
  model: embedding model
  vector: ["[-0.048, -0.023, 0.041,", " -0.008, -0.004, -0.031, …]"]
  vectorNote: 384 numbers
  squeeze: 2 NUMBERS FOR THE PLOT
  xy: "x = -0.36   y = 0.24"
  points:
    - { w: refund, x: -0.362, y: 0.242, side: r, dy: 18 }
    - { w: money back, x: -0.303, y: 0.258, side: r, dy: -12 }
    - { w: kettle, x: 0.305, y: 0.152, side: l }
---

# An embedding turns a text into a vector

<RagVector />
