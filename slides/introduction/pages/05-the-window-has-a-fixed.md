---
layout: default
outline: 5
label: 'What the agent sees'
clicks: 4
diagram:
  stack: [instructions, tool list, trip request, search_flights, search result, search_hotels, search result]
  window: CONTEXT WINDOW
  limit: the limit
  tokens: [read, the, doc, ument, ation]
  tokensNote: "tokens: pieces of words"
  pages:
    - 1 page ≈ 1,000 tokens
    - 200K tokens ≈ 200 pages
    - 1M tokens ≈ 1,000 pages
  budget: the budget
  budgetNote: everything counts
notes: introduction/notes/05-the-window-has-a-fixed.md
---

# The window has a fixed size

<IntroFixedSize />

<p class="sm-src">Anthropic, Claude documentation, glossary, 2026</p>
