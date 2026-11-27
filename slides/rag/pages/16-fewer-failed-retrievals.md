---
layout: default
outline: 16
label: 'Designing a good RAG'
class: sm
clicks: 3
notes: rag/notes/16-fewer-failed-retrievals.md
diagram:
  cap: FEWER FAILED RETRIEVALS THAN AT THE START
  start: ["Start: search by meaning alone, 5.7% failed", "failed: the right chunk is not in the top 20"]
  unit: "%"
  bars:
    - { label: + chunk context, value: 35, rate: "3.7% failed", mark: 1 }
    - { label: + exact words, value: 49, rate: "2.9% failed", mark: 3 }
    - { label: + reranking, value: 67, rate: "1.9% failed", mark: 4 }
---

# One test: two thirds fewer failed retrievals

<RagFailedRetrievals />

<p class="sm-src">Source: Anthropic, <a href="https://www.anthropic.com/news/contextual-retrieval">Introducing Contextual Retrieval</a>, Sep 2024</p>
