---
layout: default
outline: 21
label: 'When to use RAG, or not'
class: sm
clicks: 2
notes: rag/notes/21-the-prompt-instead.md
diagram:
  window:
    cap: CONTEXT WINDOW
    base: [instructions, tool list, ticket]
    call: "tool call: search"
    result: a passage, with its source
  prompt:
    cap: GENERAL INSTRUCTIONS
    chips: [role, steps of the job, tone]
    slab: the job
  index:
    cap: DOMAIN KNOWLEDGE
    box: index
    docs: [policies, past cases]
---

# The instructions hold the job, the index holds domain knowledge

<RagPromptOrIndex />
