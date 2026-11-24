---
layout: default
outline: 6
label: 'How skills work'
class: sm
clicks: 4
notes: skills/notes/06-a-skill-is-a-folder.md
diagram:
  cap: THE SKILL ON DISK
  folder: broken-item/
  parts:
    - rows: [SKILL.md]
      main: The only file a skill needs
      note: front matter, then the steps in Markdown
    - rows: [scripts/, refund_facts.py]
      main: Code the agent can run
      note: optional
    - rows: [references/, partner-items.md, warranty.md]
      pill: WHAT IF
      main: Longer documents
      note: optional, read only when a step needs them
  where:
    cap: WHERE THE FOLDER LIVES
    places:
      - { main: In the repo, note: "a project skill, for everyone who works in it" }
      - { main: In your home folder, note: "a personal skill, in all your projects" }
---

# A skill is a folder with a SKILL.md

<SkillFolder />
