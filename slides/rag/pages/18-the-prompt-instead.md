---
layout: default
outline: 18
label: 'When to use RAG, or not'
class: sm
clicks: 2
notes: rag/notes/18-the-prompt-instead.md
diagram:
  window:
    cap: CONTEXT WINDOW
    base: [instructions, tool list, ticket]
    call: "tool call: search"
    result: a passage, with its source
  prompt:
    cap: IN THE PROMPT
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

# A small, stable set of documents goes straight into the prompt

<RagPromptOrIndex />
