---
layout: default
outline: 7
label: 'Why more context makes answers worse'
class: sm
clicks: 2
notes: introduction/notes/07-every-order-goes-in.md
diagram:
  ticket: ["“I want a refund for", "the broken headphones", "I bought last month.”"]
  agent: support agent
  window:
    cap: CONTEXT WINDOW
    base: [instructions, tool list, ticket]
    call: read_orders(customer)
    history: order history
  size: about 90 orders
  reply: reply added last
  quote: ["“These headphones were already", "refunded in December 2022.”"]
  hit: December 2022
  wrong: "a 2022 order: refunded"
  right: last month's order
---

# With every order in the window, the agent picks the wrong one

<IntroWrongReply />
