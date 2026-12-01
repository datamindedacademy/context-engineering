---
layout: default
outline: 13
label: 'Designing a good skill'
class: sm
clicks: 2
notes: skills2/notes/13-isolate-computation-in-a-script.md
diagram:
  file: refund/SKILL.md
  title: '# Refund'
  first: 1. Find the order.
  words:
    - 2. Find the delivery date.
    - 3. Count the days since delivery.
    - 4. Add the price and the fee.
  run: 2. Run scripts/refund_facts.py.
  last: 3. Write the reply.
  computes: the model computes
  outside: OUTSIDE THE WINDOW
  script: refund_facts.py
  enters: ONLY THIS ENTERS THE WINDOW
  output: ['delivered: 03 March 2026', 'days since delivery: 15']
---

# Isolate computation in a script that the skill calls

<SkvScript />
