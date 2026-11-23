---
layout: default
outline: 1
label: 'The problem'
class: sm
clicks: 3
notes: rag/notes/01-the-generic-reply.md
diagram:
  ticket: ["“The merino sweater I bought", "last month is too small.", "Can I send it back?”"]
  customer: Jonas Peeters
  agent: support agent
  window:
    cap: CONTEXT WINDOW
    base: [instructions, tool list, ticket]
    reply: reply
  reply:
    cap: REPLY
    lines: ["“Most stores take clothing back", "within 14 days. Please check", "the store's return policy.”"]
  store:
    cap: THIS STORE
    rule: 30 days, tags attached
    ruleSrc: "policy: returns"
    case: the team emails a free return label
    caseSrc: "past case: a return accepted in January"
---

# The agent answers the ticket from stores in general, not from this store

<RagGenericReply />
