---
layout: default
outline: 9
label: 'How skills work'
class: sm
clicks: 3
notes: skills/notes/09-three-levels.md
diagram:
  disk:
    cap: THE PARTS, BY LEVEL
  window:
    cap: CONTEXT WINDOW
    instr: instructions
    sub: with one line per skill
    ticket: ticket
    tools: [skill tools, three definitions]
  levels:
    - disk: name + description
      slab: description
      cap: LEVEL 1
      main: always
      note: with the skill tools, about 800 tokens
    - disk: [SKILL.md body, the steps]
      mono: true
      slab: SKILL.md body
      cap: LEVEL 2
      main: on a match
    - disk: references/, scripts/
      mono: true
      slab: a reference
      cap: LEVEL 3
      main: when a step needs it
      note: a reference, or a script's output
---

# A skill enters the window in three levels

<SkillThreeLevels />
