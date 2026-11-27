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
    calls:
      - { q: "“return window for clothing”", tool: search_policies }
      - { q: "“sweater too small, return”", tool: search_past_cases }
    results:
      - { label: "returns · Jan 2026: 30 days", sub: and 4 more policy pages }
      - { label: "3 cases of 2024 and 2025", sub: "the old rule: 14 days" }
    reply: reply
  notes:
    - [the query names the rule, no archived page, a source and a date on each]
    - [past cases kept the old rule, the policy wins, the reply keeps their form]
  reply:
    cap: REPLY
    lines: ["“You can send it back", "within 30 days of delivery,", "with the tags still attached.", "A colleague will email you", "a free return label.”"]
  missing:
    cap: IN NO DOCUMENT
    items: [when was the order delivered?, "the label itself: an action"]
---

# Back to the ticket: the rule and the case

<RagBackToTicket />
