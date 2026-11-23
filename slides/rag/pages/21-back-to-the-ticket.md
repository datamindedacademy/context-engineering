---
layout: default
outline: 21
label: 'When to use RAG, or not'
class: sm
clicks: 3
notes: rag/notes/21-back-to-the-ticket.md
diagram:
  ticket: ["“The merino sweater I bought", "last month is too small.", "Can I send it back?”"]
  customer: Jonas Peeters
  agent: support agent
  window:
    cap: CONTEXT WINDOW
    base: [instructions, tool list, ticket]
    call: tool call
    query: a query about returns
    reply: reply
  passages:
    - "returns: 30 days, with tags"
    - "labels: free, by email"
    - "past case: return accepted"
  reply:
    cap: REPLY
    lines: ["“You can send it back", "within 30 days of delivery,", "with the tags still attached.", "A colleague will email you", "a free return label.”"]
  missing:
    cap: IN NO DOCUMENT
    items: [when was order 5011 delivered?, "the label itself: an action"]
---

# Back to the ticket: the agent finds this store's rule and past case

<RagBackToTicket />
