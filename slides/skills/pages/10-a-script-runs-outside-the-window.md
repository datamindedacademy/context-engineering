---
layout: default
outline: 10
label: 'How skills work'
class: sm
clicks: 2
notes: skills/notes/10-a-script-runs-outside-the-window.md
diagram:
  window:
    cap: CONTEXT WINDOW
    instr: instructions
    sub: with one line per skill
    ticket: ticket
    tools: [skill tools, three definitions]
  desc: description
  body: SKILL.md body
  step: ['step 2 says “run”', the script runs; it is not read]
  call: get_skill_script(…)
  script: refund_facts.py
  code: ['order = store.order(…)', 'delivered = …', 'print(f"delivered: …")']
  outside: [runs outside the window, its code never enters]
  output: ["delivered: 03 March 2026", "days since delivery: 15"]
  back: [only the output comes back, a few lines]
---

# Only the script's output enters the window

<SkillScript />
