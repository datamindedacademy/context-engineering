---
layout: default
outline: 16
label: 'Designing a good RAG'
class: sm
clicks: 3
notes: rag/notes/16-fewer-failed-retrievals.md
diagram:
  cap: "FAILED RETRIEVALS: THE RIGHT CHUNK NOT IN THE TOP 20"
  unit: "%"
  bars:
    - { label: search by meaning alone, value: 5.7 }
    - { label: + chunk context, value: 3.7, mark: 1 }
    - { label: + exact words, value: 2.9, mark: 3 }
    - { label: + reranking, value: 1.9, mark: 4 }
  drop: "−67%"
---

# On one provider's test, these components cut failed retrievals by two thirds

<RagFailedRetrievals />

<p class="sm-src">Anthropic, Introducing Contextual Retrieval, 2024</p>
