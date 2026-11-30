---
layout: default
outline: 3
label: 'The problem'
class: sm
clicks: 2
notes: rag/notes/03-paste-it-all-in.md
diagram:
  ticket: ["“The merino sweater I bought", "last month is too small.", "Can I send it back?”"]
  agent: support agent
  window:
    cap: CONTEXT WINDOW
    base: [instructions, tool list, ticket]
    policies: policies
    cases: past cases
  size: "about 31,000 tokens"
  passage: one passage answers
---

# With every document in the window, the answer is hard to find

<RagPasteAll />
