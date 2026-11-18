---
layout: default
outline: 1
label: 'What the agent sees'
clicks: 3
diagram:
  pill: WHAT IF
  traveller: traveller
  request:
    - Plan a 4-day trip to Lisbon in May
    - for two people, for at most 1,500 euro.
  card:
    cap: ITINERARY
    rows: [flights, hotel, day 1, day 2, day 3, day 4]
    total: total cost
  fit:
    cap: MUST FIT
    tags: [the dates, "the 1,500 euro", preferences]
    note: "no flights before 08:00 · vegetarian · walks a lot"
  planner: trip planner
  plannerNote: the agent
notes: introduction/notes/01-a-trip-request.md
---

# A trip request

<IntroTripRequest />
