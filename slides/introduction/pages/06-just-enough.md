---
layout: default
outline: 6
label: 'What the agent sees'
clicks: 3
---

# Just enough

<IxMap :show="$clicks" :lit="[[], ['in'], ['out'], ['scale']][$clicks]" />

<!--
Here is the window again, drawn small: what the agent sees at one turn. You do two things to it to get your task right.

[click] The first: more of what the task needs. Get the right things into the window.

[click] The second: less of what it doesn't. Every page you add to help competes with everything else on the desk. Too much in the window can make the agent work worse, not just cost more. The next part shows how.

[click] So it is a balance. Put too little in, and you are back to a model that doesn't know your data: it guesses. Put too much in, and it gets lost. Just enough is what we are after, and where that sits depends on the task. Too little is easy to believe. But too much? The window is large, hundreds of pages. Why not put everything in?
-->
