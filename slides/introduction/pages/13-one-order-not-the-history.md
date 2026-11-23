---
layout: default
outline: 13
label: 'Context engineering'
class: sm
clicks: 3
notes: introduction/notes/13-one-order-not-the-history.md
diagram:
  before: [BEFORE, read_orders(c-1042)]
  after: [NOW, "read_orders(c-1042, item, month)"]
  tool: orders tool
  history: [91 orders, "about 15,000 tokens"]
  find: [finds the order in code, by item and month]
  order: [order 4417, "12 Feb 2026", "headphones, 89 euro"]
---

# One order, not the history

<IntroOneOrder />
