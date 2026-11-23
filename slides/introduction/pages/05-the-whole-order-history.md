---
layout: default
outline: 5
label: 'What the agent sees'
class: sm
clicks: 3
notes: introduction/notes/05-the-whole-order-history.md
diagram:
  ticket: ["“The headphones I ordered", "last month arrived broken.”"]
  customer: Lena Vos, a customer since 2019
  agent: support agent
  window:
    cap: CONTEXT WINDOW
    base: [instructions, tool list, ticket]
    call: read_orders(c-1042)
    history: order history
  size: [91 orders, "about 15,000 tokens"]
  needed: [order 4417, the one the ticket needs]
  rest: [the other 90 stay, reread every turn]
---

# The tool returns every order

<IntroOrderHistory />
