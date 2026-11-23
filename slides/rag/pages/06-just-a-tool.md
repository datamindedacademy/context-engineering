---
layout: default
outline: 6
label: 'How RAG works'
class: sm
clicks: 3
notes: rag/notes/06-just-a-tool.md
diagram:
  window:
    cap: CONTEXT WINDOW
    base: [instructions, tool list, ticket, tool call, tool result]
  tool: TOOL
  fn: [function, search]
  fnNote: [the harness runs it, over the documents]
  tag: [name + description, "search: find passages"]
  desc: read at every step
  call: [input, a query]
  result: [result, "passages, each with its source"]
  passage: passage
  source: source
---

# To the model, RAG is one more tool: it writes the query and sees only the passages

<RagJustATool />
