---
layout: default
outline: 11
label: 'How RAG works'
class: sm
clicks: 2
notes: rag/notes/11-similar-meaning-close-vectors.md
diagram:
  words: [refund, money back, reimbursement, parcel, package, delivery, sweater, jacket, t-shirt, kettle, toaster, blender, work, water cooler, amazon, complaint]
  similarity:
    cap: SIMILARITY
    note: one number for two vectors
    pairs:
      - { a: refund, b: money back, v: 0.76 }
      - { a: refund, b: kettle, v: 0.51 }
---

# Texts with a similar meaning have similar vectors

<RagVectorMap />
