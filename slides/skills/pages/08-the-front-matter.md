---
layout: default
outline: 8
label: 'How skills work'
class: sm
clicks: 4
notes: skills/notes/08-the-front-matter.md
diagram:
  cap: refund/SKILL.md
  fm: FRONT MATTER
  front:
    - 'name: refund'
    - 'description: Use it when the customer writes'
    - '  the word refund or asks for money back.'
  body:
    - '# Refund'
    - 'How the team handles a customer who …'
    - '1. Find the order. …'
  groups:
    - cap: THE STANDARD REQUIRES
      tags:
        - { main: name, mono: true, note: a short id }
        - { main: description, mono: true, note: what it does and when to use it }
    - cap: THE STANDARD ALLOWS
      tags:
        - { main: ["license, compatibility,", "metadata, allowed-tools"], mono: true }
    - cap: ONE CODING AGENT ADDS
      tags:
        - { main: "who may invoke it, and more", note: extensions to the standard }
---

# SKILL.md opens with a name and a description

<SkillFrontMatter />
