---
layout: default
outline: 14
label: 'Designing a good skill'
class: sm
clicks: 3
notes: skills/notes/14-rare-cases-wait-outside.md
diagram:
  file: refund/SKILL.md
  body:
    - '# Refund'
    - '1. Find the order. …'
    - '2. Run refund_facts.py …'
    - '3. More than 30 days: …'
  rare:
    - '4. An item of 150 euro or'
    - '   more must come back first.'
    - '   Ask for a photo of the'
    - '   damage, … and stop.'
  pointer:
    - '4. An item of 150 euro or more:'
    - '   read the reference, … stop.'
  tail:
    - '5. … Above 100 euro: …'
    - '6. … keeps the item. …'
    - '## The reply …'
  ref: item-of-150-euro-or-more.md
  refLines:
    - '# An item of 150 euro or more'
    - 'The item must come back'
    - 'before the store refunds it.'
    - '1. Ask for a photo of the …'
  tickets:
    - { main: 'Headphones, earbuds', note: about 90 and 60 euro }
  rareTicket: { main: Vacuum cleaner, note: about 190 euro }
  unread:
    main: not read
    note: by these tickets, so it costs nothing
  read:
    main: read
    note: only by the ticket that needs it
---

# Move rare cases to references

<SkillRareCases />
