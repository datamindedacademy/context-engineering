---
layout: default
outline: 5
label: 'How a skill loads'
clicks: 2
---

# The first lines of SKILL.md

<svg class="dg" viewBox="0 0 868 380">
  <text x="40" y="20" class="dg-cap">TRIP-PLANNING/SKILL.MD</text>
  <path d="M40 30 H526 L560 64 V336 H40 Z" style="fill:#fff;stroke:#080635;stroke-width:2;stroke-linejoin:round"/>
  <path d="M526 30 V64 H560" style="fill:none;stroke:#080635;stroke-width:2;stroke-linejoin:round"/>
  <rect x="52" y="42" width="468" height="152" rx="6" :style="{ fill: $clicks === 0 ? '#ece9fc' : '#f3f3f7', transition: 'fill 0.4s' }"/>
  <text x="64" y="66" class="dg-note">---</text>
  <text x="64" y="92"><tspan class="dg-b">name:</tspan> trip-planning</text>
  <text x="64" y="118"><tspan class="dg-b">description:</tspan> Plans a trip from a trip request: flights,</text>
  <text x="64" y="140">hotel, a plan for each day and the total cost. Use when</text>
  <text x="64" y="162">the traveller asks to plan or change a trip.</text>
  <text x="64" y="186" class="dg-note">---</text>
  <path d="M578 42 h8 V194 h-8" class="dg-line" :class="$clicks === 0 ? 'v' : 'g'"/>
  <text x="604" y="110" class="dg-b" style="font-size:17px" :style="{ fill: $clicks === 0 ? '#543edc' : '#8a88a3' }">all the agent sees</text>
  <text x="604" y="132" class="dg-note">until a trip request matches</text>
  <g v-click="1">
    <text x="64" y="220">Search flights, keep a shortlist.</text>
    <text x="64" y="240">Search hotels, keep a shortlist.</text>
    <g :style="{ transform: $clicks < 2 ? 'translateY(-20px)' : 'none', transition: 'transform 0.5s' }">
      <text x="64" y="280">Write decisions to trip.md.</text>
      <text x="64" y="300" class="dg-b" :class="{ 'dg-violet': $clicks === 1 }">Add up the costs: run scripts/budget_check.py.</text>
      <text x="64" y="320">Write the itinerary as in itinerary-format.md.</text>
    </g>
    <path d="M578 206 h8 V328 h-8" class="dg-line" :class="$clicks === 1 ? 'v' : 'g'"/>
    <text x="604" y="314" class="dg-b" style="font-size:17px" :style="{ fill: $clicks === 1 ? '#543edc' : '#8a88a3' }">the procedure</text>
    <text x="604" y="336" class="dg-note">on disk until the skill loads</text>
  </g>
  <g v-click="2">
    <rect x="52" y="246" width="4" height="20" style="fill:#543edc"/>
    <text x="64" y="260" class="dg-b dg-violet">Leave one afternoon free in every day plan.</text>
    <path d="M400 254 H596" class="dg-line v"/>
    <text x="604" y="256" class="dg-b dg-violet" style="font-size:17px">your own step</text>
    <text x="604" y="278" class="dg-note">every builder writes their own</text>
  </g>
</svg>

<p class="sm-src">Anthropic, Agent Skills overview, 2026</p>

<!--
At the top, between two lines of dashes, is the metadata. The name: trip-planning. The description: plans a trip from a trip request, with flights, hotel, a plan for each day and the total cost; use when the traveller asks to plan or change a trip. Until a trip request matches, these lines are all the agent sees of the skill. The format sets limits: a name of at most 64 characters, a description of at most 1,024. Source: https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview.

[click] Below the metadata comes the procedure, step by step. Search flights, keep a shortlist. Search hotels, keep a shortlist. Write decisions to trip.md. Those are the shortlist and the trip file the agent already uses, now written down once. Add up the costs by running the script, scripts/budget_check.py. Then write the itinerary in the format of itinerary-format.md.

[click] And one step is this builder's own: leave one afternoon free in every day plan. It is a step of how to plan; a fact about the traveller, such as vegetarian, stays in the preferences. Another builder's trip-planning skill would not have that line, and would have others. The whole procedure stays on disk until the agent opens the skill.
-->
