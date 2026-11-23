---
layout: default
outline: 22
label: 'When to use RAG, or not'
class: sm
clicks: 3
notes: rag/notes/22-test-it-on-your-own-tickets.md
diagram:
  stack: [past cases, closed in 2026]
  cols: [CLOSED TICKET, EXPECTED POLICY, IN THE TOP 3]
  rows:
    - { ticket: [I was charged twice for my order.], page: "policy: payments", found: true, rank: 1st }
    - { ticket: [My parcel with the bluetooth speaker is late.], page: "policy: late delivery", found: true, rank: 1st }
    - { ticket: [I don't need the e-reader after all., How do I send it back?], page: "policy: returns", found: false, rank: below 10th }
  score:
    n: 22 of 30
    note: [the policy came back in the top 3, the ticket word for word as the query]
    miss: "returns: 0 of 3"
---

# Test on your own closed tickets that the right passage comes back

<RagTestTickets />

<p class="sm-src" v-click="2">Course exercise, search over the store's policies, 2026</p>
