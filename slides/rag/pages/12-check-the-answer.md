---
layout: default
outline: 12
label: 'Knob 5'
clicks: 3
diagram:
  retriever: retriever
  generator: generator
  answer: answer
  reflect:
    cap: SELF-REFLECTION
    answer: Your passport expired in 2024.
    source: passport · old
    note: its only source
  rule:
    - "After each search: relevant? enough to answer?"
    - "If not: what is missing? Search again."
  agentic:
    cap: AGENTIC RAG
    loop: again
notes: rag/notes/12-check-the-answer.md
---

# Check the answer

<RagPipe :knob="5" small />
<RagCheckAnswer />

<p v-click="1" class="sm-src">Asai et al., Self-RAG, 2023</p>
