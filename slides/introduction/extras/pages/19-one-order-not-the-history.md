---
layout: default
outline: 19
label: 'Extras'
class: sm
clicks: 4
notes: introduction/extras/notes/19-one-order-not-the-history.md
diagram:
  before: [BEFORE, read_orders(customer)]
  after: [NOW, "read_orders(customer, item, month)"]
  tool: orders tool
  history: [about 90 orders, "about 15,000 tokens"]
  find: [finds the order in code, by item and month]
  order: [one order, last month's order]
  move: Load it just in time
---

# One order, not the history

<IntroOneOrder />
