---
layout: default
outline: 15
label: 'An example'
class: sm
clicks: 2
notes: introduction/notes/15-every-order-goes-in.md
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

# Every order goes in, the reply comes last

<IntroWrongReply />
