---
layout: default
outline: 14
label: 'Designing a good RAG'
class: sm
clicks: 3
notes: rag/notes/14-hybrid-search.md
diagram:
  query: { cap: QUERY, text: final sale }
  meaning:
    cap: SEARCH BY MEANING
    note: close in meaning
    rows: ["past case: towels, cheaper now", "policy: outlet items", "past case: gloves, cheaper now"]
  words:
    cap: SEARCH BY EXACT WORDS
    note: chunks that hold the words
    rows: ["policy: outlet items"]
    none: no other chunk holds them
  merged:
    cap: HYBRID SEARCH
    note: both lists, merged by rank
    rows: ["policy: outlet items", "past case: towels, cheaper now", "past case: gloves, cheaper now"]
---

# Hybrid search: search by meaning and by exact words, then merge the results

<RagHybridSearch />

<p class="sm-src" v-click="1">Course exercise, search over the store's documents, 2026</p>
