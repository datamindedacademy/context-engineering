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
  query: how many days to return an item
  current: "30 days · current"
  archived: "14 days · archived"
  note: [An embedding places by topic., 14 and 30 days sit together.]
  rule: [Choose the model for your language, "and your words, and test it.", Check dates and status in code.]
---

# Embedding: the embedding model decides what counts as close in meaning

<RagEmbedding />
