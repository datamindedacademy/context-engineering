---
layout: default
outline: 1
label: 'The problem'
class: sm
clicks: 3
notes: rag/notes/01-the-generic-reply.md
diagram:
  ticket: ["“The merino sweater I bought", "last month is too small.", "Can I send it back?”"]
  agent: support agent
  window:
    cap: CONTEXT WINDOW
    base: [instructions, tool list, ticket]
    reply: reply
  reply:
    cap: REPLY
    lines: ["“Most stores take clothing back", "within 14 days. Please check", "the store's return policy.”"]
  training:
    slab: training
    note: nothing of this store
  store:
    cap: THIS STORE
    rule: 30 days, tags attached
    ruleSrc: "policy: returns"
    case: the team emails a free return label
    caseSrc: "past case: a return accepted in January"
---

# The model knows only its training, not this store

<RagGenericReply />
