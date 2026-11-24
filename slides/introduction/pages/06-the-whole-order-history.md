---
layout: default
outline: 6
label: 'What the agent sees'
class: sm
clicks: 3
notes: introduction/notes/06-the-whole-order-history.md
diagram:
  ticket: ["“The headphones I ordered", "last month arrived broken.”"]
  customer: Lena Vos, a long-time customer
  agent: support agent
  window:
    cap: CONTEXT WINDOW
    base: [instructions, tool list, ticket (user message)]
    call: read_orders(customer)
    history: order history
  size: [about 90 orders, "about 15,000 tokens"]
  needed: [last month's order, the one the ticket needs]
  rest: [the other orders stay, reread every turn]
---

# The tool returns every order

<IntroOrderHistory />
