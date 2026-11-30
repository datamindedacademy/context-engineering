---
layout: default
outline: 9
label: 'How RAG works'
class: sm
clicks: 2
notes: rag/notes/09-keyword-search-misses.md
diagram:
  query: ["“How long do I have", "to send an item back?”"]
  hit: back
  wrong:
    src: BACKORDERS
    lines: [Items on backorder ship when, they are back in stock.]
    count: 1 shared word
  right:
    src: RETURNS
    lines: [You can return most items, within 30 days of delivery.]
    count: 0 shared words
  words: SEARCH BY EXACT WORDS
  meaning: SEARCH BY MEANING
---

# A keyword search misses the answer when the words differ

<RagMeaningWords />
