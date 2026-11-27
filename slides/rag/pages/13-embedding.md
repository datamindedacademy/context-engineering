---
layout: default
outline: 13
label: 'Designing a good RAG'
class: sm
clicks: 3
notes: rag/notes/13-embedding.md
diagram:
  cap: THE INDEX, AS ONE EMBEDDING MODEL PLACES IT
  groups:
    - { name: payments }
    - { name: late parcels }
    - { name: returns }
    - { name: sizes and care }
  query: can I return a sweater that is too small
  answer: "returns · 7th"
  miss: "size guide · 1st"
  note: [An embedding places by topic., Sweater and size pull to sizes.]
  rule: ["Models differ, and so do the results:", "choose for your language, and test it."]
---

# Embedding: the model decides what is close

<RagEmbedding />
