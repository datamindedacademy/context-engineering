---
layout: default
outline: 4
label: 'The core idea'
clicks: 3
diagram:
  rule: [Your passport must be valid for three months, after the day you leave.]
  model: embedding model
  vector: '0.021, −0.047, 0.113, …'
  clusters: [GETTING AROUND, PAST TRIPS, ENTRY AND PAPERS]
  chunks:
    - passport control is slow
    - tram routes
    - the area below the castle
    - too many hills
    - small family hotel
    - entry rules · Japan
    - passport · old
    - visa · earlier trip
    - passport · current
  farNote: shares a word, lands far away
  question: question
  topk: top-k = 3
notes: rag/notes/04-the-retriever-searches-by-meaning.md
---

# The retriever searches by meaning

<RagEmbeddingSpace />
