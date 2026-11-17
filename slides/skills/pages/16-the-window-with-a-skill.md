---
layout: default
outline: 16
label: 'Trust and limits'
clicks: 2
---

# The window with a skill

<svg class="dg" viewBox="0 0 868 380">
  <g v-click="1">
    <g :style="{ fill: $clicks === 1 ? '#543edc' : '#8a88a3', transition: 'fill 0.4s' }">
      <text x="30" y="150" class="dg-serif" style="font-size:22px;fill:inherit">Only the description</text>
      <text x="30" y="178" class="dg-serif" style="font-size:22px;fill:inherit">stays in the window.</text>
      <text x="30" y="232" class="dg-serif" style="font-size:22px;fill:inherit">Exact work</text>
      <text x="30" y="260" class="dg-serif" style="font-size:22px;fill:inherit">goes in a script.</text>
    </g>
  </g>
  <text x="397" y="20" text-anchor="middle" class="dg-cap">CONTEXT WINDOW</text>
  <rect x="300" y="30" width="194" height="310" rx="12" class="dg-window"/>
  <g :class="$clicks >= 1 ? 'dg-slab' : 'dg-slab-s'"><rect x="314" y="300" width="166" height="28" rx="5"/><text x="397" y="319" text-anchor="middle">instructions</text><rect x="314" y="274" width="166" height="22" rx="5"/><text x="397" y="290" text-anchor="middle" style="font-size:14px">preferences</text></g>
  <g class="dg-slab-s" :style="{ opacity: $clicks >= 1 ? 0 : 1, transform: $clicks >= 1 ? 'translateX(60px)' : 'none', transition: 'opacity 0.6s, transform 0.6s' }"><g v-for="(t, i) in ['planning steps', 'itinerary format', 'adding up the costs', 'multi-city trips', 'trips with children']" :key="t"><rect x="314" :y="242 - i * 32" width="166" height="28" rx="5"/><text x="397" :y="261 - i * 32" text-anchor="middle" style="font-size:14px">{{ t }}</text></g></g>
  <g :style="{ transform: $clicks >= 1 ? 'translateY(134px)' : 'none', transition: 'transform 0.7s 0.3s' }">
    <g :class="$clicks >= 1 ? 'dg-slab' : 'dg-slab-s'"><rect x="314" y="88" width="166" height="22" rx="5"/><text x="397" y="104" text-anchor="middle" style="font-size:14px">tool list</text></g>
    <g class="dg-slab-s"><rect x="314" y="62" width="166" height="22" rx="5"/><text x="397" y="78" text-anchor="middle" style="font-size:14px">trip request</text></g>
  </g>
  <path d="M510 62 h8 V328 h-8" vector-effect="non-scaling-stroke" class="dg-line" :class="$clicks === 1 ? 'v' : 'g'" :style="{ transformBox: 'fill-box', transformOrigin: 'bottom', transform: $clicks >= 1 ? 'scaleY(0.4962)' : 'none', transition: 'transform 0.7s 0.3s, stroke 0.4s' }"/>
  <text x="534" y="272" class="dg-b" style="font-size:17px" :style="{ fill: $clicks === 1 ? '#543edc' : '#8a88a3', transition: 'fill 0.4s' }">read on every turn</text>
  <g v-click="1">
    <g :class="$clicks === 1 ? 'dg-slab-v' : 'dg-slab-s'"><rect x="314" y="248" width="166" height="22" rx="5"/><text x="397" y="264" text-anchor="middle" style="font-size:14px">skill description</text></g>
    <text x="534" y="294" class="dg-note">kept small</text>
    <text v-if="$clicks === 1" x="397" y="116" text-anchor="middle" class="dg-note">free for the task</text>
  </g>
  <g v-click="2">
    <g class="dg-slab-v"><rect x="314" y="126" width="166" height="66" rx="5"/><text x="397" y="164" text-anchor="middle" style="font-size:14px">search result · flights</text><rect x="314" y="42" width="166" height="80" rx="5"/><text x="397" y="87" text-anchor="middle" style="font-size:14px">search result · hotels</text></g>
    <path d="M510 42 h8 V192 h-8" class="dg-line v"/>
    <text x="534" y="114" class="dg-b dg-violet" style="font-size:17px">the work of the task</text>
    <text x="534" y="136" class="dg-note">still fills the window</text>
    <text x="848" y="350" text-anchor="end" class="dg-cap dg-violet">NEXT · SUBAGENTS</text>
  </g>
</svg>

<!--
This is the trip planner's window before that skill, in grey: the instructions with the five sections, the tool list and the trip request. The model reads all of it on every turn.

[click] With a trip request on top, the skill takes the five sections out in the same way, and one line of description stays. What the model reads on every turn shrinks to what every message needs: the instructions with the preferences, the description and the tool list. The steps and the files come in only when a trip request needs them, and the script runs outside and sends back only the total. Only the description stays in the window, and exact work goes in a script.

[click] The skill tells the agent how to plan. The reading of the search results still happens in this one window. The search results land here one after the other, flights, then hotels, and fill the space the skill freed. The agent keeps a shortlist of each, but a shortlist shrinks a search result only after the whole result has landed here and been read. The next chapter gives the agent a third search, for activities, and then three search results of about two hundred options each land in one window.
-->
