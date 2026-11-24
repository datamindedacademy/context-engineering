---
layout: default
outline: 20
label: 'When to use RAG, or not'
class: sm
clicks: 3
notes: rag/notes/20-a-plain-search-instead.md
diagram:
  query: { cap: QUERY, text: order 2050, note: "one past case, by its number" }
  meaning:
    cap: SEARCH BY MEANING
    note: the number is a field, not in the text
    rows:
      - "1 · price drop"
      - "2 · price drop"
      - "3 · double charge"
    more: "…"
    hit: "about 90th · return · order 2050"
  plain:
    cap: PLAIN SEARCH
    note: exact match on the order field
    hit: "1 · return · order 2050"
    hitNote: the only case with that number
  say: "An exact match needs no index: a text search, a query, a filter."
---

# Exact names need a plain search

<RagPlainSearch />

