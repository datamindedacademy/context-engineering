---
layout: default
outline: 9
label: 'How skills work'
class: sm
clicks: 2
notes: skills2/notes/09-progressive-disclosure.md
diagram:
  levels:
    - { cap: LEVEL 1, part: NAME AND DESCRIPTION, when: always }
    - { cap: LEVEL 2, part: THE BODY OF SKILL.MD, when: when a request matches }
    - { cap: LEVEL 3, part: REFERENCES AND SCRIPTS, when: when a step needs one }
---

# Progressive disclosure: each part loads only when needed

<SkvLevels />
