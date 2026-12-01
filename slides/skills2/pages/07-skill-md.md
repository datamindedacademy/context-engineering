---
layout: default
outline: 7
label: 'How skills work'
class: sm
clicks: 3
notes: skills2/notes/07-skill-md.md
diagram:
  file: refund/SKILL.md
  front:
    - 'name: refund'
    - 'description: Handles an item that arrived'
    - '  broken. Use it when a customer …'
  title: '# Refund'
  steps:
    - Find the order.
    - Run scripts/refund_facts.py.
    - 'More than 30 days: say no.'
    - 'Large item: see references/large.md.'
    - Refund. The customer keeps the item.
    - Write the reply in four sentences.
  fm:
    cap: FRONT MATTER
    main: 'name and description: required'
    note: 'optional: license, allowed-tools, …'
  body:
    cap: BODY
    main: 'the steps, in Markdown'
  files: [a script, a reference]
---

# SKILL.md holds a name, a description and the steps

<SkvSkillMd />
