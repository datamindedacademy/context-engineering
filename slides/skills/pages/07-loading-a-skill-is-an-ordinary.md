---
layout: default
outline: 7
label: 'How a skill loads'
clicks: 3
diagram:
  alt: "Anthropic's figure Skills and the context window, cropped to the conversation: the user asks Claude to fill out a PDF. Claude says it will use the PDF skill, calls Bash to cat /mnt/skills/pdf/SKILL.md, gets the contents, then calls Bash to cat forms.md and gets its contents."
  read:
    cap: A TOOL THAT RUNS CODE
    text: reads SKILL.md
  follow:
    cap: THEN
    text: follows the link to forms.md
  takeaway: A skill enters the window as a tool result.
notes: skills/notes/07-loading-a-skill-is-an-ordinary.md
---

# Loading a skill is an ordinary file read

<SkillFileRead />

<p class="sm-src">Anthropic, Equipping agents for the real world with Agent Skills, 2025</p>
