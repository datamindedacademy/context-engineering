---
layout: default
outline: 20
label: 'Extras'
class: sm
clicks: 4
notes: rag/extras/notes/20-three-questions-decide.md
diagram:
  start: a text the agent needs
  yes: "yes"
  no: "no"
  questions:
    - { q: ["General, for", every ticket?], way: the instructions, eg: "role, steps, tone" }
    - { q: [Found by exact, names or fields?], way: a plain search, eg: a past case by its number }
    - { q: [Can you keep, an index current?], way: "an index: RAG", eg: "policies, past cases" }
  last:
    way: [the agent searches, the files itself]
    note: ["searches and reads, turn by turn,", nothing to keep current]
  say: Start with the cheapest way that still finds the answer.
---

# Three questions decide if you need an index

<RagThreeQuestions />
