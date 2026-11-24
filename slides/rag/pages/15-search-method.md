---
layout: default
outline: 15
label: 'Designing a good RAG'
class: sm
clicks: 3
notes: rag/notes/15-search-method.md
diagram:
  query: { cap: QUERY, text: final sale }
  meaning:
    cap: SEARCH BY MEANING
    note: ["finds: other words, same meaning", "misses: an exact term"]
    rows: ["past case: towels, cheaper now", "policy: outlet items", "past case: gloves, cheaper now"]
  words:
    cap: KEYWORD SEARCH
    note: ["finds: the exact words", "misses: other words for them"]
    rows: ["policy: outlet items"]
    none: no other chunk holds them
  merged:
    cap: HYBRID SEARCH
    note: [both lists, merged by rank]
    rows: ["policy: outlet items", "past case: towels, cheaper now", "past case: gloves, cheaper now"]
---

# Search method: combine meaning and words

<RagSearchMethod />
