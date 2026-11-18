---
layout: default
outline: 1
label: 'The problem'
clicks: 4
diagram:
  pill: WHAT IF
  traveller: traveller
  cap: ITINERARY
  first:
    request:
      - Plan a 4-day trip to Lisbon in May
      - for two people, for at most 1,500 euro.
    steps:
      - "Steps: flights first, then a hotel near the plan,"
      - one plan per day, add up the costs.
      - "Format: a table per day, the total at the bottom."
    label: first trip
    rows: [flights, hotel, day 1, day 2, day 3, day 4]
    total: total cost
    value: within 1,500 euro
  next:
    request: Plan a 4-day trip to Lisbon in May …
    steps:
      - "Steps: flights, then a hotel close to the sights,"
      - a day-by-day plan, costs at the end.
      - "Format: one list for the whole trip."
    label: next trip
    rows: [hotel, flights, days 1 to 4]
    total: total cost
    value: no total
  different: a different itinerary
notes: skills/notes/01-the-steps-in-every-trip-request.md
---

# The steps, in every trip request

<SkillTripRequests />
