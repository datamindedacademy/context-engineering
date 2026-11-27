---
layout: default
outline: 9
label: 'How RAG works'
class: sm
clicks: 2
notes: rag/notes/09-an-embedding-is-a-vector.md
diagram:
  text: refund
  model: embedding model
  vector: "[-0.048, -0.023, 0.041, …]"
  vectorNote: a vector of 384 numbers
  map:
    cap: "THE NOTEBOOK'S WORDS: CLOSE IN MEANING, CLOSE TOGETHER"
  words: [refund, money back, reimbursement, parcel, package, delivery, sweater, jacket, t-shirt, kettle, toaster, blender, work, water cooler, amazon, complaint]
  similarity:
    cap: "SIMILARITY: HOW CLOSE TWO VECTORS POINT"
    pairs:
      - { a: refund · money back, v: 0.76 }
      - { a: "“Can I send it back?” · the returns rule", v: 0.63 }
      - { a: refund · kettle, v: 0.51 }
    low: "1 is the same direction; with this model, unrelated texts score about 0.5"
---

# An embedding turns a text into a vector

<RagVector />
