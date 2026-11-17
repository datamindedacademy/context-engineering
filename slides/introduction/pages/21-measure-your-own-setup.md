---
layout: default
outline: 21
label: 'Whatever you use'
clicks: 4
---

# Measure your own setup

<svg class="dg" viewBox="0 0 868 380">
  <g :class="{ 'ix-done': $clicks >= 4 }">
    <g v-click="1">
      <text x="40" y="40" class="dg-note">one team's coding evals, 2026 · tasks passed</text>
      <path d="M40 260 H410" class="dg-line g"/>
      <rect x="60" y="170" width="60" height="90" rx="4" style="fill:#b4b2c6"/>
      <rect x="140" y="90" width="60" height="170" rx="4" :style="{ fill: $clicks === 1 ? '#543edc' : '#b4b2c6', transition: 'fill 0.4s' }"/>
      <text x="90" y="158" text-anchor="middle" class="dg-serif" style="font-size:26px;fill:#8a88a3">53%</text>
      <text x="170" y="78" text-anchor="middle" class="dg-serif" :style="{ fontSize: '26px', fill: $clicks === 1 ? '#543edc' : '#8a88a3' }">100%</text>
      <text x="90" y="282" text-anchor="middle" class="dg-note">no docs</text>
      <text x="170" y="282" text-anchor="middle" class="dg-note">docs index</text>
      <text x="130" y="304" text-anchor="middle" class="dg-b">their tasks</text>
    </g>
    <g v-click="2">
      <g v-for="x in [250, 330]" :key="x">
        <rect :x="x" y="90" width="60" height="170" rx="4" :style="{ fill: 'none', stroke: $clicks === 2 ? '#543edc' : '#b4b2c6', strokeWidth: 1.5, strokeDasharray: '6 5' }"/>
        <text :x="x + 30" y="186" text-anchor="middle" class="dg-serif" :style="{ fontSize: '30px', fill: $clicks === 2 ? '#543edc' : '#8a88a3' }">?</text>
      </g>
      <text x="280" y="282" text-anchor="middle" class="dg-note">before</text>
      <text x="360" y="282" text-anchor="middle" class="dg-note">after</text>
      <text x="320" y="304" text-anchor="middle" :class="$clicks === 2 ? 'dg-b dg-violet' : 'dg-b'">your tasks</text>
    </g>
    <g v-click="3">
      <text x="480" y="80" :class="$clicks === 3 ? 'dg-b dg-violet' : 'dg-note'">20–50 tasks, from real failures</text>
      <text x="700" y="114" text-anchor="middle" class="dg-cap">BEFORE</text>
      <text x="790" y="114" text-anchor="middle" class="dg-cap">AFTER</text>
      <g v-for="(m, i) in ['success', 'tokens', 'turns', 'cost']" :key="m">
        <text x="480" :y="144 + i * 36" class="dg-b">{{ m }}</text>
        <rect x="664" :y="126 + i * 36" width="72" height="26" rx="5" style="fill:#f3f3f7;stroke:#dcdbe8;stroke-width:1"/>
        <rect x="754" :y="126 + i * 36" width="72" height="26" rx="5" style="fill:#f3f3f7;stroke:#dcdbe8;stroke-width:1"/>
      </g>
    </g>
  </g>
  <g v-click="4">
    <text x="434" y="350" text-anchor="middle" class="dg-serif dg-violet" style="font-size:28px">Concepts from the course. Numbers from your own case.</text>
  </g>
</svg>

<!--
The third thing: measure. Everything in this chapter is a strategy, not a recipe. There is no setting you can copy that is right for every agent. The team behind one production agent ends its write-up like this: none of what we've shared here is universal truth, but these are the patterns that worked for us.

[click] Here is one team's measurement on their own tasks: coding against a framework the model had not seen in training. With no documentation, its agent passed about half the tasks. With a small docs index in a file it reads at the start, all of them. Those are their tasks.

[click] Now your tasks. Would the same change help there? A study of coding agents across many repositories tried the same kind of file on general tasks: it did not generally improve success, and it raised the cost by over a fifth. [verify: preprint] The same kind of change, two results. Which one is yours? You only know by trying it on your own tasks.

[click] So build a small set of your own. Twenty to fifty simple tasks, taken from real failures, is a great start, according to one provider's guidance on testing agents. Early on, each change makes a clear difference, so a small set is enough. Run each task more than once, because the model does not answer the same way every time. Then count four things, before and after: how many tasks succeed, how many tokens it used, how many turns it took, and what it cost. A change that raises success but doubles the cost is a decision, not a win. [speaker: your team's own before-and-after on one change, if you have one]

[click] Concepts from the course; numbers from your own case. Here is something for Monday: collect twenty to fifty tasks from your agent's real failures, and run the same scorecard before and after every change. [speaker: name the course that covers evaluation, if there is one] Let's put everything back on the map.
-->
