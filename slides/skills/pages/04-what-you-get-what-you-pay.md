---
layout: default
outline: 4
label: 'The problem'
class: sm
clicks: 2
notes: skills/notes/04-what-you-get-what-you-pay.md
diagram:
  flow:
    ticket: { cap: TICKET, lines: ['“… I''d like my', 'money back.”'] }
    desc: { cap: DESCRIPTION, lines: ['… or asks for', 'money back.'] }
    proc: { cap: THE BODY, lines: ["the team's steps", and the reply form] }
    hit: money back
    match: matches
    loads: loads
  get:
    cap: WHAT IT PROVIDES
    items:
      - { b: "The team's steps on every such ticket" }
      - { b: Only one line per skill up front }
      - { b: One file to change when steps change }
  pay:
    cap: WHAT TO KEEP IN MIND
    items:
      - { b: The description must match the ticket }
      - { b: Every load reads the whole body }
      - { b: It may not load on every ticket }
---

# The team's steps load if the description matches

<SkillTradeOff />
