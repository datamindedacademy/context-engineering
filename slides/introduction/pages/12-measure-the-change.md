---
layout: default
outline: 12
label: 'Context engineering'
class: sm
clicks: 3
notes: introduction/notes/12-measure-the-change.md
diagram:
  cols: [YOUR OWN TASKS, BEFORE THE CHANGE, AFTER THE CHANGE]
  rows:
    - { ticket: the task you fixed, before: false, after: true }
    - { ticket: task 2, before: true, after: true }
    - { ticket: task 3, before: true, after: false }
    - { ticket: task 4, before: false, after: true }
    - { ticket: task 5, before: false, after: true }
  broke: the change broke it
  total: right answers
  say: Keep the change only if the set gets better.
  more: The agent evaluation course goes deeper.
---

# For every move: measure the change

<IntroMeasureChange />
