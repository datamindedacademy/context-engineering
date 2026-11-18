---
layout: default
outline: 22
label: 'Whatever you use'
clicks: 3
diagram:
  window: CONTEXT WINDOW
  base:
    - instructions
    - tool list
    - trip request
  result:
    - about 200 options
    - matching rows
    - short form
    - the answer
  tool:
    name: search_flights
    filter:
      cap: FILTER
      before: none
      after: 'no flights before 08:00'
    limit:
      cap: LIMIT
      before: none
      after: 20, paged
    format:
      cap: FORMAT
      before: full
      after: concise
  filtered: filtered, limited
  share:
    value: '~⅓'
    note: of the tokens
  code:
    label: code
    note: add up, sort, check
  outside: the rows stay outside
notes: introduction/notes/22-give-back-only-what-the-step-needs.md
---

# Give back only what the step needs

<IntroGiveBack />

<p v-click="2" class="sm-src">Anthropic, Writing effective tools for agents, 2025</p>
