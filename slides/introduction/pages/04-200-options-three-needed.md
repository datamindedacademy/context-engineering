---
layout: default
outline: 4
label: 'What the agent sees'
clicks: 3
diagram:
  stack: [instructions, tool list, trip request, search_flights, search result, search_hotels, search result]
  flights:
    cap: SEARCH RESULT
    tool: search_flights
    note: about 200 options
  three: the three worth comparing
  rest: the rest
  restNote: reread on every turn
  hotels:
    cap: SEARCH RESULT
    tool: search_hotels
    note: "hotel search: about 200 more"
notes: introduction/notes/04-200-options-three-needed.md
---

# 200 options, three needed

<IntroTwoHundred />
