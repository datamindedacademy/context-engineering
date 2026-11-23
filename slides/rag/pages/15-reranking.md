---
layout: default
outline: 15
label: 'Designing a good RAG'
class: sm
clicks: 4
notes: rag/notes/15-reranking.md
diagram:
  query: { cap: QUERY, text: how many days to return an item }
  wide:
    cap: SEARCH WIDE
    note: the closest 50 of 249 chunks
    rows:
      - { n: 1, label: "returns, archived · 14 days" }
      - { n: 2, label: "returns, current · 30 days" }
      - { n: 3, label: holiday returns }
      - { n: 26, label: "returns, current · how it works" }
  reranker:
    label: reranker
    note: [reads the query and, each passage together]
  kept:
    cap: KEEP THE BEST FEW
    note: three passages reach the window
    was: was
    stale: "still archived: filter it in code"
    rows:
      - { was: 2, label: "returns, current · 30 days" }
      - { was: 1, label: "returns, archived · 14 days", stale: true }
      - { was: 26, label: "returns, current · how it works" }
---

# Reranking: search wide, then rerank and keep only the best few passages

<RagReranking />

<p class="sm-src" v-click="1">Course exercise, search over the store's documents, reranked with a small open model, 2026</p>
