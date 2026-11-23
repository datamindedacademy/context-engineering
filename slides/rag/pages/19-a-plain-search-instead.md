---
layout: default
outline: 19
label: 'When to use RAG, or not'
class: sm
clicks: 3
notes: rag/notes/19-a-plain-search-instead.md
diagram:
  query: { cap: QUERY, text: order 2050, note: "one past case, by its number" }
  meaning:
    cap: SEARCH BY MEANING
    note: the number is a field, not in the text
    rows:
      - "1 · price drop · order 2295"
      - "2 · price drop · order 1196"
      - "3 · double charge · order 2043"
    more: "…"
    hit: "88 · return · order 2050"
  plain:
    cap: PLAIN SEARCH
    note: exact match on the order field
    hit: "1 · return · order 2050"
    hitNote: the only case with that number
  say: "An exact match needs no index: a text search, a query, a filter."
---

# Exact names and fields need a plain search, not an index

<RagPlainSearch />

<p class="sm-src" v-click="1">Course exercise, search over the store's past cases, 2026</p>
