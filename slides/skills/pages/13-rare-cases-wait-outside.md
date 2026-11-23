---
layout: default
outline: 13
label: 'Designing a good skill'
class: sm
clicks: 3
notes: skills/notes/13-rare-cases-wait-outside.md
diagram:
  file: broken-item/SKILL.md
  body:
    - '# Broken item'
    - '1. Find the order. …'
    - '2. Run refund_facts.py …'
    - '…'
    - '7. Refund the refund amount …'
    - '## The reply'
    - 'Four sentences at most, …'
  rare:
    - '## Sold by a partner'
    - 'Pass the ticket to the'
    - 'partner, and tell the'
    - 'customer.'
  pointer:
    - 'Sold by a partner: read'
    - 'references/partner-items.md'
  ref: references/partner-items.md
  tickets:
    - { main: Headphones, note: '“arrived broken”' }
    - { main: Earbuds, note: '“makes no sound at all”' }
    - { main: Vacuum cleaner, note: '“a cracked dust container”' }
  rareTicket: { main: Sold by a partner, note: a rare ticket }
  pill: WHAT IF
  unread:
    main: never read
    note: by these tickets, so it costs nothing
  read:
    main: read
    note: only by the ticket that needs it
---

# Move rare cases to references, so most tickets never read them

<SkillRareCases />
