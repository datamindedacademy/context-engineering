---
layout: default
outline: 17
label: 'Designing a good RAG'
class: sm
clicks: 3
notes: rag/notes/17-fewer-failed-retrievals.md
diagram:
  cap: FEWER FAILED RETRIEVALS THAN WITH SEARCH BY MEANING ALONE
  unit: "%"
  bars:
    - { label: + chunk context, value: 35 }
    - { label: + exact words, value: 49 }
    - { label: + reranking, value: 67 }
---

# One test: two thirds fewer failed retrievals

<RagFailedRetrievals />

<p class="sm-src">Source: Anthropic, <a href="https://www.anthropic.com/news/contextual-retrieval">Introducing Contextual Retrieval</a>, Sep 2024</p>
