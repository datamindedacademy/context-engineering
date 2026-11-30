---
layout: default
outline: 12
label: 'How RAG works'
class: sm
clicks: 3
notes: rag/notes/12-the-search-by-meaning.md
diagram:
  question: ["“How long do I have", "to send an item back?”"]
  model: embedding model
  vector: "[-0.052, -0.011, 0.074, …]"
  stack:
    cap: SIMILARITY WITH EVERY CHUNK
    rows:
      - { s: "You can return most items within 30 days of delivery.", v: 0.78 }
      - { s: "Items on backorder ship when they are back in stock.", v: 0.74 }
      - { s: "Support creates a return label for the order.", v: 0.68 }
      - { s: "A tracking link is sent when the carrier picks up the parcel.", v: 0.66 }
      - { s: "Every product has a 2-year legal warranty from the delivery date.", v: 0.55 }
    back: the search returns the most similar
---

# A search by meaning returns the most similar chunks

<RagSimilarity />
