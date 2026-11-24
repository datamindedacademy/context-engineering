---
layout: default
outline: 5
label: 'What the agent sees'
class: sm
clicks: 3
notes: introduction/notes/05-the-support-agent.md
diagram:
  store: THE STORE
  storeNote: an online store
  agent: support agent
  customer: customer
  ticket: [TICKET, the user message, from a customer]
  steps: [read the ticket, find the order, write the reply]
  tool: orders tool
  call: read_orders(customer)
  returns: reads the customer's orders
---

# The support agent answers the store's tickets

<IntroSupportAgent />
