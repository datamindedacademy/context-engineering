---
layout: default
outline: 12
label: 'Designing a good skill'
class: sm
clicks: 3
notes: skills/notes/12-what-and-when.md
diagram:
  tickets:
    - '“I opened the earbuds … the left one makes no sound at all.”'
    - '“The merino sweater I bought last month is too small. Can I send it back?”'
  hits: [no sound, too small, the size]
  left:
    cap: KEYWORDS ONLY
    lines:
      - 'description: Use it when'
      - '  the customer writes the'
      - '  word refund or asks for'
      - '  money back.'
    verdicts: ['earbuds: not loaded', 'sweater: loaded']
  right:
    cap: WHAT, WHEN, AND NOT FOR
    parts:
      - mark: WHAT
        lines:
          - 'description: How the team handles an item'
          - '  that arrived broken, damaged or faulty, or'
          - '  that does not work (dead, no sound, …).'
      - mark: WHEN
        lines:
          - '  Use it when a customer reports such an item,'
          - '  also when they never say "broken". …'
      - mark: NOT
        lines:
          - '  Do not use it for an item that works, for'
          - '  example a return because of the size. …'
    verdicts: ['earbuds: loads', 'sweater: not loaded']
---

# Say what the skill does and when to use it

<SkillWhatAndWhen />
