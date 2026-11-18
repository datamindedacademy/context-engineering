---
layout: default
outline: 8
label: 'How a skill loads'
clicks: 2
diagram:
  window: CONTEXT WINDOW
  instructions: instructions
  preferences: preferences
  sections: [planning steps, itinerary format, adding up the costs, multi-city trips, trips with children]
  tools: tool list
  question: [Is it warm in, Lisbon in May?]
  every: read on every turn
  description: skill description
  became: five sections became one line
  free: free for the task
  compare:
    instructions:
      cap: INSTRUCTIONS
      when: every message
      who: nobody decides
    skill:
      cap: SKILL
      when: when a trip request matches
      who: the agent decides
notes: skills/notes/08-five-sections-one-description.md
---

# Five sections, one description

<SkillFiveSections />
