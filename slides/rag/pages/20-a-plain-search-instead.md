---
layout: default
outline: 20
label: 'When to use RAG, or not'
class: sm
clicks: 3
notes: rag/notes/20-a-plain-search-instead.md
diagram:
  query: { cap: QUERY, text: order 2050 }
  meaning:
    cap: SEARCH BY MEANING
    rows:
      - "1st · price drop"
      - "2nd · price drop"
      - "3rd · price drop"
    more: "…"
    hit: "about 60th · return · order 2050"
  plain:
    cap: PLAIN SEARCH
    hit: "1st · return · order 2050"
  say: "An exact match needs no index: a text search, a query, a filter."
---

# Exact names need a plain search

<RagPlainSearch />

