---
layout: default
outline: 12
label: 'Context engineering'
class: sm
clicks: 4
notes: introduction/notes/12-each-later-chapter-repairs-one-part.md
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
      moves: load it just in time
      to: [passages]
    - chapter: MCP
      moves: load it just in time
      to: [tools, history]
    - chapter: Skills
      moves: write it outside, load it just in time
      to: [procedure]
    - chapter: Subagents
      moves: isolate it
      to: [findings]
---

# Each later chapter repairs one part of this window

<IntroChapterRepairs />
