---
layout: default
outline: 3
label: 'What the agent sees'
clicks: 4
diagram:
  model: model
  harness: HARNESS
  harnessNote: sends it all, every turn
  turns: [TURN 1, TURN 2, TURN 3]
  stack: [instructions, tool list, trip request, search_flights, search result, search_hotels, search result]
  grows:
    head: grows every turn
    note: ["trip request, calls,", search results]
  start:
    head: there from the start
    note: before the trip request
notes: introduction/notes/03-every-turn-the-model-rereads.md
---

# Every turn, the model rereads everything

<IntroRereads />

<p class="sm-src">Google, Gemini API documentation, function calling, 2026</p>
