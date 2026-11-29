---
layout: default
outline: 7
label: 'How skills work'
class: sm
clicks: 4
notes: skills/notes/07-a-skill-is-a-folder.md
diagram:
  cap: THE SKILL ON DISK
  folder: refund/
  parts:
    - rows: [SKILL.md]
      main: The only file a skill needs
    - rows: [scripts/, refund_facts.py]
      main: 'Optional: code the agent runs'
    - rows: [references/, item-of-150-euro-or-more.md]
      main: 'Optional: read when a step says so'
  where:
    cap: WHERE THE FOLDER LIVES
    places:
      - { main: In the repo }
      - { main: In your home folder }
---

# A skill is a folder with a SKILL.md

<SkillFolder />
