---
layout: default
outline: 14
label: 'Context engineering'
class: sm
clicks: 4
notes: introduction/notes/14-each-later-chapter-repairs-one-part.md
diagram:
  agent: support agent
  window:
    cap: CONTEXT WINDOW
    base: [instructions, tool list, ticket]
    call: read_orders(customer)
    history: order history
  slots: [passages, procedure, findings]
  parts:
    - chapter: RAG
      moves: Select
      to: [passages]
    - chapter: MCP
      moves: Select
      to: [tools, history]
    - chapter: Skills
      moves: Select
      to: [procedure]
    - chapter: Subagents
      moves: Isolate
      to: [findings]
---

# Each chapter fixes one part of this window

<IntroChapterRepairs />
