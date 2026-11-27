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
      peek: ['name: refund', 'description: Use it when …']
    - rows: [scripts/, refund_facts.py]
      main: 'Optional: code the agent runs'
      peek: ['order = store.order(sys.argv[1])', 'print(f"delivered: …")']
    - rows: [references/, item-of-150-euro-or-more.md]
      main: 'Optional: read when a step says so'
      peek: ['# An item of 150 euro or more']
  where:
    cap: WHERE THE FOLDER LIVES
    places:
      - { main: In the repo, note: "a project skill, for everyone who works in it" }
      - { main: In your home folder, note: "a personal skill, in all your projects" }
---

# A skill is a folder with a SKILL.md

<SkillFolder />
