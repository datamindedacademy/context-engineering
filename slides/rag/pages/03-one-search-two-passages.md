---
layout: default
outline: 3
label: 'The problem'
class: sm
clicks: 3
notes: rag/notes/03-one-search-two-passages.md
diagram:
  ticket: ["“The merino sweater I bought", "last month is too small.", "Can I send it back?”"]
  customer: Jonas Peeters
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
  line: a search brings in the passages, the model answers from them
  move: load it just in time
---

# One search brings in what the ticket needs

<RagOneSearch />

<p class="sm-src" v-click="3">Source: Lewis et al., <a href="https://arxiv.org/abs/2005.11401">Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks</a>, May 2020</p>
