---
layout: default
outline: 10
label: 'Scripts'
clicks: 3
diagram:
  judgement:
    cap: PROCEDURE IN SKILL.MD
    head: depends on context
    note:
      - "planning: which area fits 'walks a lot',"
      - which hotel of the shortlist
  script:
    cap: CODE IN SCRIPTS/
    head: the same every time
    note: add up the costs, compare with the 1,500 euro
    name: budget_check.py
    out: total
  loop:
    - "over the 1,500 euro:"
    - pick another hotel, run again
notes: skills/notes/10-judgement-or-script.md
---

# Judgement or script

<SkillJudgementOrScript />

<p class="sm-src">Anthropic, Skill authoring best practices, 2026</p>
