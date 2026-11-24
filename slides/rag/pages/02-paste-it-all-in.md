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
  size: [about 45 policy pages, about 200 past cases, "about 25,000 tokens"]
  passage: [the passage that answers, "30 days, tags attached"]
  lookalike: [two look-alikes beside it, "size guide · holiday returns"]
  turn: [read again on every turn, past cases grow with every ticket]
---

# Pasting it all in buries the answer

<RagPasteAll />
