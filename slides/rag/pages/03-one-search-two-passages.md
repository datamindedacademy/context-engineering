---
layout: default
outline: 3
label: 'The problem'
class: sm
clicks: 3
notes: rag/notes/03-one-search-two-passages.md
diagram:
  ticket: ["“The merino sweater I bought", "last month is too small.", "Can I send it back?”"]
  agent: support agent
  window:
    cap: CONTEXT WINDOW
    base: [instructions, tool list, ticket]
    call: tool call
    query: a query about returns
  docs: POLICIES · PAST CASES
  search: one search
  back: [3 passages, with sources]
  passages:
    - "returns: 30 days, with tags"
    - "labels: free, by email"
    - "past case: return accepted"
  name: RETRIEVAL-AUGMENTED GENERATION
  line: the model answers from your own documents
---

# One search brings in what the ticket needs

<RagOneSearch />
