---
layout: default
outline: 13
label: 'In the agent'
clicks: 4
diagram:
  traveller: traveller
  request: trip request
  itinerary: itinerary
  model: model
  ask: asks for a tool
  result: tool result
  again: [again, and again]
  harness: HARNESS
  tools: [file tool, runs code, subagents, clients]
  mcp: MCP SERVERS
  servers: [flights · hotels · calendar, weather · maps]
  search: [search_travel_documents, "(query)"]
  custom: ["a custom tool,", the five knobs inside]
  returns: { pre: returns only the, key: relevant, post: passages }
  skill: planning skill
  skillNote: when to search
  chain:
    - "past trips: what we liked"
    - "saved guides: that area"
    - hotel search, in that area
  takeaway: [Search results are tool results., They spend budget too.]
notes: rag/notes/13-the-agent-decides-when-to-search.md
---

# The agent decides when to search

<RagAgentSearch />
