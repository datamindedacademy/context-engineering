---
layout: default
outline: 4
label: 'The problem'
class: sm
clicks: 1
notes: rag/notes/04-what-you-get-what-you-pay.md
diagram:
  get:
    cap: WHAT YOU GET
    items:
      - { b: A small window, s: only the passages the step needs }
      - { b: A source on every passage, s: the reply can name its rule }
      - { b: Grows without filling the window, s: "more past cases, the same few passages" }
  pay:
    cap: WHAT YOU PAY
    items:
      - { b: The search decides, s: "what it misses, the agent never sees" }
      - { b: An index to keep current, s: rebuild it when documents change }
      - { b: Whoever writes to it, s: writes into the window }
---

# RAG keeps the window small, and the search decides what the agent knows

<RagGetPay />
