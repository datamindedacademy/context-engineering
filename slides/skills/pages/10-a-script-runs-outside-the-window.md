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
    ticket: ticket
    tools: [skill tools]
  desc: description
  body: SKILL.md body
  step: 'step 2 says “run”'
  call: get_skill_script(…)
  script: refund_facts.py
  code: ['order = store.order(…)', 'delivered = …', 'print(f"delivered: …")']
  outside: runs outside the window
  output: ["delivered: 03 March 2026", "days since delivery: 15"]
  back: only the output comes back
---

# Only the output of a script enters the window

<SkillScript />
