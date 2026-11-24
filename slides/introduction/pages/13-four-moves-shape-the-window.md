---
layout: default
outline: 13
label: 'Context engineering'
class: sm
clicks: 4
notes: introduction/notes/13-four-moves-shape-the-window.md
diagram:
  window:
    cap: CONTEXT WINDOW
    base: [instructions, tool list, ticket]
  history: order history
  turns: [tool call, tool result]
  order: last month's order
  notes: case notes
  result: side task result
  moves:
    - name: Load it just in time
      line: [bring in only what, the step needs]
      ticket: the tool returns one order
    - name: Write it outside
      line: ["keep the facts outside,", read them back when needed]
      ticket: [the facts go to, the case notes]
    - name: Shrink what is there
      line: [cut what the window, already holds]
      ticket: old turns are cleared
    - name: Isolate it
      line: ["do it in its own window,", take back only the result]
      ticket: [a side task reads, the whole history]
---

# Four moves shape the window

<IntroFourMoves />
