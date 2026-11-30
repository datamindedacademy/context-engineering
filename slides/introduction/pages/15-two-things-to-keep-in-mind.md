---
layout: default
outline: 15
label: 'Context engineering'
class: sm
clicks: 1
notes: introduction/notes/15-two-things-to-keep-in-mind.md
diagram:
  code: code
  output: output
  before: BEFORE
  after: AFTER
  runs:
    before: [false, true, true, false, false]
    after: [true, true, false, true, true]
  cards:
    - b: Do in code what needs no model
      lines: ["Sort, filter, count: one right answer.", "Only the output enters the window."]
    - b: Evaluate after each change
      lines: ["Run the same tasks before and after.", "Keep the change if the set gets better."]
---

# For every method: two things to keep in mind

<IntroTwoPractices />
