---
layout: default
outline: 17
label: 'Designing a good RAG'
class: sm
clicks: 3
notes: rag/notes/17-fewer-failed-retrievals.md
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

# One test: two thirds fewer failed retrievals

<RagFailedRetrievals />

<p class="sm-src">Source: Anthropic, <a href="https://www.anthropic.com/news/contextual-retrieval">Introducing Contextual Retrieval</a>, Sep 2024</p>
