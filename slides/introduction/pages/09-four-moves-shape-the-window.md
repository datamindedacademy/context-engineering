---
layout: default
outline: 9
label: 'Context engineering'
class: sm
clicks: 4
notes: introduction/notes/09-four-moves-shape-the-window.md
diagram:
  window:
    cap: CONTEXT WINDOW
    base: [instructions, tool list, user message]
  history: all the data
  turns: [tool call, tool result]
  order: "only what's needed"
  notes: notes
  result: side task result
  moves:
    - name: Load it just in time
      line: [bring in only what, the step needs]
    - name: Write it outside
      line: ["keep the facts outside,", read them back when needed]
    - name: Shrink what is there
      line: [cut what the window, already holds]
    - name: Isolate it
      line: ["do it in its own window,", take back only the result]
---

# Four methods control what is in the window

<IntroFourMoves />
