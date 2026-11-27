---
layout: default
outline: 19
label: 'When to use a skill, or not'
class: sm
clicks: 4
notes: skills/notes/19-back-to-the-ticket.md
diagram:
  tickets:
    - lines: ["“My headphones arrived", "broken. I'd like my", "money back.”"]
    - lines: ["“I opened the earbuds I ordered this", "month and the left one makes no", "sound at all. What can you do?”"]
  rows:
    - cap: SKILL
      mono: true
      cells: [broken-item, broken-item]
      notes: ['', no “broken” in the ticket]
    - cap: FACTS
      cells: ['2 weeks after delivery', 'about 1 week after delivery']
    - cap: RESOLUTION
      cells: ['refund about 90 euro, keep the item', 'refund about 60 euro, keep the item']
    - cap: REPLY
      cells:
        - [Sorry, Refunded in full, Keep them, Money within a week]
        - [Sorry, Refunded in full, Keep them, Money within a week]
---

# Back to the ticket: both follow the procedure

<SkillBothTickets />
