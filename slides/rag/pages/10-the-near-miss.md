---
layout: default
outline: 10
label: 'How RAG works'
class: sm
clicks: 3
notes: rag/notes/10-the-near-miss.md
diagram:
  query: { cap: "QUERY, OVER THE POLICIES", text: can I return a sweater that is too small }
  cap: CLOSEST CHUNKS
  results:
    - { n: 1, text: "If a size does not fit, the customer can return the item and order another size.", hit: "return the item", src: "policy: clothing sizes" }
    - { n: 7, text: "You can return most items within 30 days of delivery … Tags must still be attached.", hit: "30 days of delivery", src: "policy: returns" }
  miss: "Close in meaning, but no time limit: a near miss."
---

# The closest chunk is not always the answer

<RagNearMiss />
