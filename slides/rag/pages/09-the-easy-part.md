---
layout: default
outline: 9
label: 'How RAG works'
class: sm
clicks: 3
notes: rag/notes/09-the-easy-part.md
diagram:
  query: { cap: QUERY, text: how many days to return an item }
  cap: CLOSEST CHUNKS
  scoreCap: closeness
  results:
    - { text: You can return most items within 14 days of delivery., hit: "14 days", src: "policy: returns, archived, valid until 15 January 2026", score: "0.866" }
    - { text: You can return most items within 30 days of delivery., hit: "30 days", src: "policy: returns, current", score: "0.864" }
  miss: "The closest chunk is the archived rule: a near miss."
---

# A first RAG is easy to build; the closest chunk is not always the answer

<RagNearMiss />

<p class="sm-src" v-click="1">Course exercise, search over the store's documents, 2026</p>
