---
layout: default
outline: 3
label: 'The problem'
class: sm
clicks: 3
notes: rag/notes/03-the-generic-reply.md
diagram:
  ticket: ["“The merino sweater I bought", "last month is too small.", "Can I send it back?”"]
  agent: support agent
  window:
    cap: CONTEXT WINDOW
    base: [instructions, tool list, ticket]
    reply: reply
  reply:
    cap: REPLY
    lines: ["“Of course. We refund the", "sweater and the shipping, and", "collect it at your home for free.”"]
  store:
    cap: "THE STORE'S POLICY"
    rules:
      - "Shipping is not refunded"
      - "No pickup at home"
---

# An LLM only knows about its training data

<RagGenericReply />
