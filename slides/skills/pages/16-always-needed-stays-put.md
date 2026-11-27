---
layout: default
outline: 16
label: 'When to use a skill, or not'
class: sm
clicks: 3
notes: skills/notes/16-always-needed-stays-put.md
diagram:
  window:
    cap: CONTEXT WINDOW
    instr: instructions
    sub: with one line per skill
    ticket: ticket
  descs: [refund, double-charge, late-parcel, missing-item, return]
  every:
    cap: EVERY TICKET NEEDS
    rows:
      - 'the job, in four steps'
      - a short and plain reply
      - today's date
  some:
    cap: ONLY SOME TICKETS NEED
    file: refund/SKILL.md
    rows:
      - the steps for a broken item
      - a reply in four sentences
    note: read only when a ticket matches
  ask: 'Ask of every line: does every ticket need it?'
---

# What all tickets need stays in the instructions

<SkillEveryTicket />
