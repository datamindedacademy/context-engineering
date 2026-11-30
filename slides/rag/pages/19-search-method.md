---
layout: default
outline: 19
label: 'Designing a good RAG'
class: sm
clicks: 3
notes: rag/notes/19-search-method.md
diagram:
  query: { cap: QUERY, text: final sale }
  meaning:
    cap: SEARCH BY MEANING
    rows: ["past case: towels, cheaper now", "policy: outlet items", "past case: gloves, cheaper now"]
  words:
    cap: KEYWORD SEARCH
    rows: ["policy: outlet items"]
  merged:
    cap: HYBRID SEARCH
    rows: ["policy: outlet items", "past case: towels, cheaper now", "past case: gloves, cheaper now"]
---

# Search method: combine meaning and keywords

<RagSearchMethod />
