---
layout: default
outline: 7
label: 'How RAG works'
class: sm
clicks: 2
notes: rag/notes/07-meaning-not-words.md
diagram:
  query: ["“send the sweater back”"]
  queryNote: the query
  passage: [You can return most items, within 30 days of delivery.]
  passageHit: return
  passageNote: "policy: returns"
  words: { cap: SEARCH BY EXACT WORDS, note: no word in common }
  meaning: { cap: SEARCH BY MEANING, note: close in meaning }
---

# A search by meaning finds the passage even when the words differ

<RagMeaningWords />
