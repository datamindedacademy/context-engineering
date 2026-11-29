---
layout: default
outline: 21
label: 'When to use RAG, or not'
class: sm
clicks: 4
notes: rag/notes/21-back-to-the-ticket.md
diagram:
  ticket: ["“The merino sweater I bought", "last month is too small.", "Can I send it back?”"]
  agent: support agent
  window:
    cap: CONTEXT WINDOW
    base: [instructions, tool list, ticket]
    calls: ["“return window for clothing”", "“sweater too small, return”"]
    results: ["returns · Jan 2026: 30 days", "3 past cases · 14 days"]
    reply: reply
  notes:
    - [the query names the rule, no archived page]
    - [past cases kept the old rule, the policy wins, the reply keeps their form]
  reply:
    cap: REPLY
    lines: ["“You can send it back", "within 30 days of delivery,", "with the tags still attached.", "A colleague will email you", "a free return label.”"]
  missing:
    cap: IN NO DOCUMENT
    items: [the delivery date, sending the label]
---

# The agent now answers from the current policy

<RagBackToTicket />
