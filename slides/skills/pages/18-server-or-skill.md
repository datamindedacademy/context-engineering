---
layout: default
outline: 18
label: 'When to use a skill, or not'
class: sm
clicks: 3
notes: skills/notes/18-server-or-skill.md
diagram:
  service: returns system
  heads: [MCP server, skill + CLI or API]
  rows:
    - cap: IN THE WINDOW
      cells: [all tool definitions, one line per skill]
      win: 1
    - cap: TO SET UP
      cells: [a server to run and connect, a SKILL.md and the CLI]
      win: 1
    - cap: WORKS IN
      cells: ['any client, also a chat app', agents with a shell]
      win: 0
    - cap: SIGNS IN AS
      cells: [each user, the keys on the machine]
      win: 0
  say: With a shell and one set of keys, a skill with a CLI is enough.
---

# A skill with a CLI can replace an MCP server

<SkillServerOrSkill />
