---
layout: default
outline: 9
label: 'How skills work'
class: sm
clicks: 2
notes: skills/notes/09-a-script-runs-outside-the-window.md
diagram:
  window:
    cap: CONTEXT WINDOW
    base: [instructions, tool list, ticket]
  desc: description
  body: SKILL.md body
  call: refund_facts.py 4417
  script: refund_facts.py
  code: [store = Store(), order = store.order(…), 'print(f"order: …")']
  outside: [runs outside the window, its code never enters]
  output: ["order: 4417", "delivered: 03 March 2026", "days since delivery: 15", …]
  back: [only the output comes back, a few lines]
---

# A script runs outside the window; only its output comes back

<SkillScript />
