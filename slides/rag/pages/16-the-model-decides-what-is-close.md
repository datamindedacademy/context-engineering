---
layout: default
outline: 16
label: 'Designing a good RAG'
class: sm
clicks: 3
notes: rag/notes/16-the-model-decides-what-is-close.md
diagram:
  general:
    cap: A GENERAL MODEL
    miss: 1
  domain:
    cap: A MEDICAL MODEL
    hit: 0
  texts: [heart attack, heartburn, cardiac arrest, acid reflux]
  question: myocardial infarction
---

# Embedding: the model decides what is close

<RagEmbedding />
