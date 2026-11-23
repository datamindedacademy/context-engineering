---
layout: default
outline: 18
label: 'When to use a skill, or not'
class: sm
clicks: 4
notes: skills/notes/18-back-to-the-ticket.md
diagram:
  tickets:
    - lines: ["“My headphones from order 4417", "arrived broken. I'd like", "my money back.”"]
      customer: Lena Vos
    - lines: ["“I opened the earbuds I ordered this", "month and the left one makes no", "sound at all. What can you do?”"]
      customer: Ines Martens
  rows:
    - cap: SKILL
      mono: true
      cells: [broken-item, broken-item]
      notes: ['', no “broken” in the ticket]
    - cap: FACTS
      cells: ['delivered 3 March, 15 days ago', 'delivered 9 March, 9 days ago']
    - cap: RESOLUTION
      cells: ['refund 89 euro, keep the item', 'refund 59 euro, keep the item']
    - cap: REPLY
      cells:
        - [Sorry, Refunded 89 euro, Keep them, Money in 5 working days]
        - [Sorry, Refunded 59 euro, Keep them, Money in 5 working days]
---

# Back to the ticket: both tickets follow the team's procedure

<SkillBothTickets />
