---
layout: default
outline: 14
label: 'How RAG works'
class: sm
clicks: 3
notes: rag/notes/14-just-a-tool.md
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

# For an agent, RAG is a search tool

<RagJustATool />
