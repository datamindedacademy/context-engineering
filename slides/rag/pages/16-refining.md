---
layout: default
outline: 16
label: 'Designing a good RAG'
class: sm
clicks: 4
notes: rag/notes/16-refining.md
diagram:
  query: { cap: "QUERY, OVER THE POLICIES", text: can I return a sweater that is too small }
  wide:
    cap: SEARCH WIDE
    rows:
      - { n: 1, label: "returns, archived · 14 days", old: true }
      - { n: 2, label: "size guide" }
      - { n: 3, label: "items of 150 euro or more" }
      - { n: 4, label: "clothing care" }
      - { n: 8, label: "returns · 30 days, tags" }
  filter: "dropped: archived"
  reranker: reranker
  kept:
    cap: KEEP THE BEST FEW
    was: was
    rows:
      - { was: 2, label: "size guide" }
      - { was: 4, label: "clothing care" }
      - { was: 8, label: "returns · 30 days, tags" }
---

# Refining: retrieve many chunks, keep the best

<RagRefining />
