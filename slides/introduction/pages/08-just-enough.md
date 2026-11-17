---
layout: default
outline: 8
label: 'What the agent sees'
clicks: 3
---

# Just enough

<IxMap :show="$clicks" :lit="[[], ['in'], ['out'], ['scale']][$clicks]" />

<!--
In the centre is the context window with its pile, drawn simply: what the agent sees at one turn.

[click] The first side is more of what the task needs: you get the right things into the window.

[click] The second side is less of what it doesn't. Every page you add to help competes with everything else on the desk, and too much in the window can make the agent work worse. The next part shows how.

[click] The two sides pull against each other, so you look for a balance. With too little in the window, the model is back to not knowing your data, and it guesses. With too much, it gets lost. For the trip planner, too little means it guesses a flight it never searched; too much means four hundred options, and it gets lost. Just enough is the target, and where it sits depends on the task. The harm of too little is clear. The window holds hundreds of pages, though. So why not put everything in?
-->
