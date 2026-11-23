---
layout: default
outline: 8
label: 'Why more context makes answers worse'
class: sm
clicks: 2
notes: introduction/notes/08-the-reply-comes-last.md
diagram:
  ticket: ["“The headphones I ordered", "last month arrived broken.”"]
  customer: Lena Vos, a customer since 2019
  agent: support agent
  window:
    cap: CONTEXT WINDOW
    base: [instructions, tool list, ticket]
    call: read_orders(c-1042)
    history: order history
  right: [order 4417, the one the ticket needs]
  reply: [reply written, when the window is fullest]
  quote: ["“Sorry your headphones from", "order 1794 arrived broken.”"]
  wrong: ["order 1794, December 2022", "one of 3 older look-alikes"]
---

# The reply comes last

<IntroReplyLast />
