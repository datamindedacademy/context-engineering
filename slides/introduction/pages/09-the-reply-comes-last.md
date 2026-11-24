---
layout: default
outline: 9
label: 'Why more context makes answers worse'
class: sm
clicks: 2
notes: introduction/notes/09-the-reply-comes-last.md
diagram:
  ticket: ["“The headphones I ordered", "last month arrived broken.”"]
  customer: Lena Vos, a long-time customer
  agent: support agent
  window:
    cap: CONTEXT WINDOW
    base: [instructions, tool list, ticket]
    call: read_orders(customer)
    history: order history
  right: [last month's order, the one the ticket needs]
  reply: [reply written, when the window is fullest]
  quote: ["“Sorry the headphones you bought", "in December 2022 arrived broken.”"]
  hit: December 2022
  wrong: [the 2022 order, an older look-alike]
---

# The reply comes last

<IntroReplyLast />
