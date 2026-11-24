---
layout: default
outline: 21
label: 'When to use RAG, or not'
class: sm
clicks: 4
notes: rag/notes/21-three-questions-decide.md
diagram:
  start: a set of documents
  yes: "yes"
  no: "no"
  questions:
    - { q: [Small and, stable?], way: the prompt, eg: the hand-over rules }
    - { q: [Found by exact, names or fields?], way: a plain search, eg: a past case by its number }
    - { q: [Can you keep, an index current?], way: "an index: RAG", eg: "policies, past cases" }
  last:
    way: [the agent searches, the files itself]
    note: ["searches and reads, turn by turn,", nothing to keep current]
  say: Start with the cheapest way that still finds the answer.
---

# Three questions decide if you need an index

<RagThreeQuestions />
