---
layout: default
outline: 2
label: 'The problem'
class: sm
clicks: 3
notes: rag/notes/02-paste-it-all-in.md
diagram:
  ticket: ["“The merino sweater I bought", "last month is too small.", "Can I send it back?”"]
  customer: Jonas Peeters
  agent: support agent
  window:
    cap: CONTEXT WINDOW
    base: [instructions, tool list, ticket]
    policies: policies
    cases: past cases
  size: [44 policy pages, about 200 past cases, "about 25,000 tokens"]
  passage: [the passage that answers, "30 days, tags attached"]
  lookalike: [two look-alikes beside it, "archived: 14 days · 2024 case: refused"]
  turn: [read again on every turn, past cases grow with every ticket]
---

# Pasting every policy and past case in buries the one passage that answers

<RagPasteAll />

<p class="sm-src" v-click="1">Course exercise, the store's policies and past cases, 2026</p>
