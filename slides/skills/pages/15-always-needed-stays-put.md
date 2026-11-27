---
layout: default
outline: 15
label: 'When to use a skill, or not'
class: sm
clicks: 3
notes: skills/notes/15-always-needed-stays-put.md
diagram:
  window:
    cap: CONTEXT WINDOW
    instr: instructions
    sub: with one line per skill
    ticket: ticket
  descs: [broken-item, double-charge, late-parcel, missing-item, return]
  every:
    cap: EVERY TICKET NEEDS
    rows:
      - 'the job, in five steps'
      - a short and plain reply
      - today's date
  some:
    cap: ONLY SOME TICKETS NEED
    file: broken-item/SKILL.md
    rows:
      - the steps for a broken item
      - a reply in four sentences
    note: read only when a ticket matches
  ask: 'Ask of every line: does every ticket need it?'
---

# What all tickets need stays in the instructions

<SkillEveryTicket />
