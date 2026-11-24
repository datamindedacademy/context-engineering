---
layout: default
outline: 22
label: 'When to use RAG, or not'
class: sm
clicks: 3
notes: rag/notes/22-back-to-the-ticket.md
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
    items: [when was his order delivered?, "the label itself: an action"]
---

# Back to the ticket: the rule and the case

<RagBackToTicket />
