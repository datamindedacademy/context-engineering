---
layout: default
outline: 15
label: 'Designing a good RAG'
class: sm
clicks: 3
notes: rag/notes/15-refining.md
diagram:
  query: { cap: "QUERY, OVER THE POLICIES", text: can I return a sweater that is too small }
  wide:
    cap: SEARCH WIDE
    note: the closest 20 policy chunks
    rows:
      - { n: 1, label: "clothing sizes" }
      - { n: 2, label: "items of 150 euro or more" }
      - { n: 3, label: "clothing care" }
      - { n: 7, label: "returns · 30 days, tags" }
  reranker:
    label: reranker
    note: [reads the query and, each passage together]
  kept:
    cap: KEEP THE BEST FEW
    note: three passages reach the window
    was: was
    rows:
      - { was: 1, label: "clothing sizes" }
      - { was: 3, label: "clothing care" }
      - { was: 7, label: "returns · 30 days, tags" }
---

# Refining: search wide, keep the best few

<RagRefining />
