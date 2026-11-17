---
layout: default
outline: 3
label: 'How a skill loads'
clicks: 4
---

# The procedure moves out of the window

<svg class="dg" viewBox="0 0 868 380">
  <text x="143" y="20" text-anchor="middle" class="dg-cap">CONTEXT WINDOW</text>
  <rect x="46" y="30" width="194" height="310" rx="12" class="dg-window"/>
  <g class="dg-slab-s"><rect x="60" y="300" width="166" height="28" rx="5"/><text x="143" y="319" text-anchor="middle">instructions</text></g>
  <g class="dg-slab-s"><rect x="60" y="274" width="166" height="22" rx="5"/><text x="143" y="290" text-anchor="middle" style="font-size:14px">preferences</text></g>
  <g class="dg-slab-s" :style="{ transform: $clicks >= 1 ? 'translate(420px, -40px)' : 'none', opacity: $clicks >= 1 ? 0 : 1, transition: 'transform 0.7s, opacity 0.7s' }"><g v-for="(t, i) in ['planning steps', 'itinerary format', 'adding up the costs', 'multi-city trips', 'trips with children']" :key="t"><rect x="60" :y="242 - i * 32" width="166" height="28" rx="5"/><text x="143" :y="261 - i * 32" text-anchor="middle" style="font-size:14px">{{ t }}</text></g></g>
  <g class="dg-slab-s" :style="{ transform: `translateY(${$clicks >= 2 ? 134 : $clicks >= 1 ? 160 : 0}px)`, transition: 'transform 0.7s' }"><rect x="60" y="88" width="166" height="22" rx="5"/><text x="143" y="104" text-anchor="middle" style="font-size:14px">tool list</text></g>
  <g v-click="1">
    <text x="630" y="70" text-anchor="middle" class="dg-cap">ON DISK · TRIP-PLANNING/</text>
    <IxGlyph v-for="x in [510, 570, 630, 690, 750]" :key="x" kind="doc" :tone="$clicks === 1 ? 'navy' : 'grey'" :x="x" :y="136" :s="1.7" />
    <rect x="470" y="162" width="320" height="8" rx="3" style="fill:#e4e3ec;stroke:#b4b2c6;stroke-width:1.5"/>
    <text x="630" y="200" text-anchor="middle" class="dg-note">waiting until a trip needs them</text>
  </g>
  <g v-click="2">
    <g :class="$clicks === 2 ? 'dg-slab-v' : 'dg-slab-s'"><rect x="60" y="248" width="166" height="22" rx="5"/><text x="143" y="264" text-anchor="middle" style="font-size:14px">skill description</text></g>
    <path d="M232 259 H256" class="dg-line g"/>
    <text x="266" y="256" class="dg-b" :style="{ fill: $clicks === 2 ? '#543edc' : '#8a88a3' }">one line</text>
    <text x="266" y="278" class="dg-note">always in the window</text>
  </g>
  <g v-click="3">
    <text x="630" y="236" text-anchor="middle" class="dg-cap" :class="{ 'dg-violet': $clicks === 3 }">GOAL</text>
    <text x="630" y="266" text-anchor="middle" class="dg-serif" style="font-size:26px">There when a trip needs it</text>
    <rect x="530" y="280" width="200" height="28" rx="14" style="fill:#fff;stroke:#543edc;stroke-width:1.5"/>
    <text x="630" y="299" text-anchor="middle" class="dg-b dg-violet">Load it just in time</text>
  </g>
  <g v-click="4">
    <text x="630" y="336" text-anchor="middle" class="dg-cap">TRADE-OFF</text>
    <text x="630" y="360" text-anchor="middle" class="dg-b dg-violet" style="font-size:17px">The description must say when to load.</text>
  </g>
</svg>

<!--
This is the window with the instructions and all five sections in them, now in grey.

[click] Move the five sections out of the window, to disk, into one folder: trip-planning. They wait there until a trip needs them. The preferences stay, because they hold for every trip.

[click] In their place goes one line: a description of the skill. That line is always in the window. A skill is a procedure kept on disk, with only a short description of it in the window, and the agent loads the rest when a trip request needs it. In the filing cabinet next to the desk, the skill is a drawer and its description is the label on the drawer.

[click] The goal of this chapter: the planning procedure is there when a trip needs it, and the traveller never types it. Of the four moves, this is the one called load it just in time.

[click] Only the description stays in the window, so it must say what the skill does and when to use it. A vague label on a drawer means the drawer never gets opened.
-->
