---
layout: default
outline: 6
label: 'How a skill loads'
clicks: 3
diagram:
  disk: ON DISK · TRIP-PLANNING/
  files:
    format: itinerary-format.md
    skill: SKILL.md
    multi: multi-city.md
    children: children.md
    script: scripts/budget_check.py
  window: CONTEXT WINDOW
  stack:
    instructions: instructions
    preferences: preferences
    description: skill description
    tools: tool list
    request: trip request
  level1:
    cap: LEVEL 1
    note: always, about 100 tokens per skill
  level2:
    cap: LEVEL 2
    notes: [the trip request matches, "under 5,000 tokens"]
  level3:
    cap: LEVEL 3
    notes: [loaded only when, SKILL.md points to it]
  never:
    head: never loaded
    note: one city, no children
notes: skills/notes/06-progressive-disclosure.md
---

# Progressive disclosure

<SkillProgressiveDisclosure />

<p class="sm-src">Anthropic, Agent Skills overview, 2026</p>
