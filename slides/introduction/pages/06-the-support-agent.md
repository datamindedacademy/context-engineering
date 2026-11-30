---
layout: default
outline: 6
label: 'Why more context makes answers worse'
class: sm
clicks: 3
notes: introduction/notes/06-the-support-agent.md
diagram:
  store: THE STORE
  storeNote: an online store
  agent: support agent
  customer: customer
  ticket: [TICKET, "“I want a refund for", "the broken headphones", "I bought last month.”"]
  steps: [read the ticket, find the order, write the reply]
  tool: orders tool
  call: read_orders(customer)
  returns: reads the customer's orders
---

# The support agent answers the store's tickets

<IntroSupportAgent />
