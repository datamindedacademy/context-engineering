---
layout: default
outline: 7
label: 'How skills work'
class: sm
clicks: 4
notes: skills/notes/07-the-front-matter.md
diagram:
  cap: broken-item/SKILL.md
  fm: FRONT MATTER
  front:
    - 'name: broken-item'
    - 'description: Handle a ticket about an item'
    - '  that arrived broken, damaged or defective,'
    - '  or that does not work out of the box (…).'
    - '  Use it when the customer asks for a refund'
    - '  or a replacement for such an item, also'
    - '  when they never say "broken". Not for a'
    - '  missing part, a late parcel, or a return …'
  body:
    - '# Broken item'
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

# SKILL.md opens with front matter: a name and a description

<SkillFrontMatter />
