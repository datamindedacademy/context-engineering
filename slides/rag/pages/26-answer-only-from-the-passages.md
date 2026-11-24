---
layout: default
outline: 26
label: 'Extras'
class: sm
clicks: 3
notes: rag/notes/26-answer-only-from-the-passages.md
diagram:
  window:
    cap: CONTEXT WINDOW
    base: [instructions, tool list, ticket]
    call: tool call
    query: a query about returns
    passages: ["returns: 30 days, with tags", "labels: free, by email"]
  cap: IN THE INSTRUCTIONS
  rules:
    - { text: Answer only from the passages. }
    - { text: Name the source of each claim. }
    - { text: "Not in the passages? Search again, or say so.", note: "a missing rule becomes a search, not a guess" }
---

# Tell the agent to answer only from the passages, or search again

<RagOnlyFromPassages />
