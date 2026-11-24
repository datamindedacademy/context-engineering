---
layout: default
outline: 24
label: 'Extras'
class: sm
clicks: 2
notes: skills/notes/24-deterministic-where-you-can.md
diagram:
  step:
    main: Count the days since delivery
    note: Lena's headphones, backordered · delivered almost 3 weeks after the order
  lanes:
    - cap: IN WORDS
      note: the model counts
      runs:
        - { cap: RUN 1, main: 2 weeks }
        - { cap: RUN 2, main: 2 weeks }
        - { cap: RUN 3, main: 5 weeks, odd: true, why: from the order date }
    - cap: AS A SCRIPT
      note: refund_facts.py
      runs:
        - { cap: RUN 1, main: 2 weeks }
        - { cap: RUN 2, main: 2 weeks }
        - { cap: RUN 3, main: 2 weeks }
---

# A script gives the same count every run

<SkillSameStep />
