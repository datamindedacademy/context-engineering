---
layout: default
outline: 4
label: 'Conclusions'
class: sm
clicks: 5
notes: frame/notes/04-each-technology-controls-one-part-of-the-window.md
diagram:
  window:
    cap: CONTEXT WINDOW
    base: [instructions, tool list, ticket]
  techs:
    - { name: RAG, slab: passages, line: 'the passages, found by meaning with embeddings', moves: load it just in time }
    - { name: MCP, slab: '', line: 'the tool list: few tools, small results', moves: load it just in time }
    - { name: Skills, slab: procedure, line: 'the procedure, only when a ticket needs it', moves: 'write it outside, load it just in time' }
    - { name: Subagents, slab: findings, line: 'the findings; the reading stays in its own window', moves: isolate it }
---

# Each technology controls one part of the window

<FrameRecap />

<p v-click="5" class="sm-say" style="margin-top: 6px">Context engineering: the right information, at the right time, in the right amount.</p>
