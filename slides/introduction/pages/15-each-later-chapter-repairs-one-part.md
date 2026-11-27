---
layout: default
outline: 15
label: 'An example'
class: sm
clicks: 4
notes: introduction/notes/15-each-later-chapter-repairs-one-part.md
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
      line: ["the store's rules:", only the passages a ticket needs]
      to: [passages]
    - chapter: MCP
      moves: load it just in time
      line: ["few tools, small results:", "one order, not the history"]
      to: [tools, history]
    - chapter: Skills
      moves: write it outside, load it just in time
      line: ["the team's procedure,", only when a ticket needs it]
      to: [procedure]
    - chapter: Subagents
      moves: isolate it
      line: [work that reads many records, "in its own window: findings come back"]
      to: [findings]
---

# Each later chapter repairs one part of this window

<IntroChapterRepairs />
