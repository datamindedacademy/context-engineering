---
layout: default
outline: 2
label: 'What the agent sees'
clicks: 4
diagram:
  traveller: traveller
  request:
    - Plan a 4-day trip to Lisbon in May
    - for two people, for at most 1,500 euro.
  toModel: trip request
  toTraveller: itinerary
  model: model
  ask: asks for a tool
  tools: [search_flights, search_hotels]
  harness: HARNESS
  harnessNote: runs the tools
  cantAct: Can't act
  result: tool result
  limits: [Doesn't know your data, Frozen in time]
  agent: TRIP PLANNER
  agentNote: the agent
  again: [again, and again]
  memory: Keeps no memory
notes: introduction/notes/02-an-agent-is-a-model-in-a-loop.md
---

# An agent is a model in a loop

<IntroAgentLoop />
