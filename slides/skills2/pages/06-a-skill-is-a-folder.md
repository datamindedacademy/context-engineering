---
layout: default
outline: 6
label: 'How skills work'
class: sm
clicks: 2
notes: skills2/notes/06-a-skill-is-a-folder.md
diagram:
  folder: refund/
  required: REQUIRED
  optional: OPTIONAL
  parts:
    - { name: SKILL.md, main: the instructions }
    - { name: scripts/, main: code to run }
    - { name: references/, main: text to read when needed }
    - { name: assets/, main: templates and files }
  where:
    cap: WHERE IT LIVES
    places: [in the repo, in your home folder]
---

# A skill is a folder with a SKILL.md

<SkvFolderTree />
