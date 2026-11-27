---
layout: default
outline: 2
label: 'The problem'
class: sm
clicks: 2
notes: rag/notes/02-paste-it-all-in.md
diagram:
  ticket: ["“The merino sweater I bought", "last month is too small.", "Can I send it back?”"]
  agent: support agent
  window:
    cap: CONTEXT WINDOW
    base: [instructions, tool list, ticket]
    policies: policies
    cases: past cases
  size: ["about 31,000 tokens", every policy and past case]
  passage: [one passage answers, "30 days, tags attached"]
---

# Pasting it all in buries the answer

<RagPasteAll />
