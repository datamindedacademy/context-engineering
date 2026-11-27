---
layout: default
outline: 19
label: 'When to use RAG, or not'
class: sm
clicks: 2
notes: rag/notes/19-the-prompt-instead.md
diagram:
  window:
    cap: CONTEXT WINDOW
    base: [instructions, tool list, ticket]
    call: "tool call: search"
    result: a passage, with its source
  prompt:
    cap: IN THE INSTRUCTIONS
    doc: when to hand over
    docNote: "one page: the 100 euro limit"
    slab: the hand-over rules
    why: ["short, rarely changes", every ticket checks it]
  index:
    cap: BEHIND A SEARCH
    box: index
    docs: [policies, past cases]
    why: ["large, changes often", one passage per ticket]
---

# Small, stable documents go in the instructions

<RagPromptOrIndex />
