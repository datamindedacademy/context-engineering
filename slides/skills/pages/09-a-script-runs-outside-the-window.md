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
    instr: instructions
    sub: with one line per skill
    ticket: ticket
  desc: description
  body: SKILL.md body
  call: run refund_facts.py
  script: refund_facts.py
  code: [store = Store(), order = store.order(…), 'print(f"order: …")']
  outside: [runs outside the window, its code never enters]
  output: ["delivered: 03 March 2026", "days since delivery: 15 …", …]
  back: [only the output comes back, a few lines]
---

# Only the script's output enters the window

<SkillScript />
