---
layout: default
outline: 15
label: 'In the agent'
clicks: 2
diagram:
  planner: trip planner
  tools:
    - shortlist · trip file
    - planning skill
    - subagents
    - MCP servers
  search: search_travel_documents
  traveller: traveller
  visa:
    - Can I travel to Japan
    - with my passport?
  itinerary:
    - Give me an itinerary that fits
    - my preferences from my past trips.
  answer:
    - Yes. Your passport is valid until March 2031.
    - The guide asks for three months after you leave.
  sources:
    - passport · current
    - saved guide · entry rules
  card:
    rows: [flights, hotel, day 1, day 2, day 3, day 4]
    area: below the castle
    total: total cost
  tripFile: trip file · last Lisbon trip
notes: rag/notes/15-the-two-questions-answered.md
---

# The two questions, answered

<RagQuestionsAnswered />
