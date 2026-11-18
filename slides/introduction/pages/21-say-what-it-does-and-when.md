---
layout: default
outline: 21
label: 'Whatever you use'
clicks: 4
diagram:
  model: the model
  does: DOES
  when: USE WHEN
  tools:
    - name: search_flights
      does:
        - searches flights
        - flights on fixed dates
      when: the dates are fixed
    - name: search_fares
      does:
        - searches fares
        - cheapest fares over a month
      when: the dates are flexible
  ask: '?'
  rule: The agent can only choose what it can tell apart.
  same: THE SAME FOR
  others:
    - a document
    - a procedure
    - a brief
notes: introduction/notes/21-say-what-it-does-and-when.md
---

# Say what it does and when to use it

<IntroSayWhat />
