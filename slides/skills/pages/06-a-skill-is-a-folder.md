---
layout: default
outline: 6
label: 'How skills work'
class: sm
clicks: 3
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
    - rows: [references/]
      none: this skill has none
      main: Longer documents
      note: optional, read only when a step needs them
---

# A skill is a folder: SKILL.md, plus scripts and references

<SkillFolder />
