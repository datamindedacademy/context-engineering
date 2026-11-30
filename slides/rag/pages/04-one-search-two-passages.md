---
layout: default
outline: 4
label: 'The problem'
class: sm
clicks: 3
notes: rag/notes/04-one-search-two-passages.md
diagram:
  ticket: ["“The merino sweater I bought", "last month is too small.", "Can I send it back?”"]
  agent: support agent
  window:
    cap: CONTEXT WINDOW
    base: [instructions, tool list, ticket]
    call: tool call
  docs: POLICIES · PAST CASES
  search: one search
  back: 3 passages
  passages:
    - "returns: 30 days, with tags"
    - "labels: free, by email"
    - "past case: return accepted"
  name: RETRIEVAL AUGMENTED GENERATION (RAG)
  line: the model answers from your own documents
---

# Retrieval Augmented Generation (RAG): the agent searches your documents

<RagOneSearch />
