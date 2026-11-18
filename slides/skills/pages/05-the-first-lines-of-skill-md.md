---
layout: default
outline: 5
label: 'How a skill loads'
clicks: 2
diagram:
  cap: TRIP-PLANNING/SKILL.MD
  name:
    key: "name:"
    value: trip-planning
  description:
    key: "description:"
    lines:
      - "Plans a trip from a trip request: flights,"
      - hotel, a plan for each day and the total cost. Use when
      - the traveller asks to plan or change a trip.
  seen:
    head: all the agent sees
    note: until a trip request matches
  steps:
    - Search flights, keep a shortlist.
    - Search hotels, keep a shortlist.
  later:
    - Write decisions to trip.md.
    - "Add up the costs: run scripts/budget_check.py."
    - Write the itinerary as in itinerary-format.md.
  procedure:
    head: the procedure
    note: on disk until the skill loads
  own: Leave one afternoon free in every day plan.
  ownLabel:
    head: your own step
    note: every builder writes their own
notes: skills/notes/05-the-first-lines-of-skill-md.md
---

# The first lines of SKILL.md

<SkillMdHead />

<p class="sm-src">Anthropic, Agent Skills overview, 2026</p>
