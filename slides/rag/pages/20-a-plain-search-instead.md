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
  say: "For an exact match, use a text search, a query or a filter."
---

# For exact names and numbers, use a plain search

<RagPlainSearch />

