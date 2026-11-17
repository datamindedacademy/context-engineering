---
layout: default
outline: 9
label: 'Why not everything'
clicks: 3
---

# <span style="white-space: nowrap">After many exchanges, everything is in the window</span>

<svg class="dg" viewBox="0 0 868 380">
  <defs>
    <marker id="arr-09" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#b4b2c6"/></marker>
  </defs>
  <rect x="46" y="30" width="194" height="310" rx="12" class="dg-window"/>
  <path d="M250 262 H594" class="dg-line g" marker-end="url(#arr-09)"/>
  <text x="143" y="362" text-anchor="middle" class="dg-cap" :class="{ 'dg-violet': $clicks === 1 }">{{ $clicks === 0 ? 'TURN 3' : 'MANY TURNS LATER' }}</text>
  <g class="dg-slab-s">
    <rect x="60" y="310" width="166" height="24" rx="5"/><text x="143" y="327" text-anchor="middle">instructions</text>
    <rect x="60" y="282" width="166" height="24" rx="5"/><text x="143" y="299" text-anchor="middle">tool list</text>
    <rect x="60" y="256" width="166" height="22" rx="5"/><text x="143" y="272" text-anchor="middle">trip request</text>
    <rect x="60" y="234" width="166" height="18" rx="5"/><text x="143" y="248" text-anchor="middle" style="font-size:13px">search_flights</text>
    <rect x="60" y="172" width="166" height="18" rx="5"/><text x="143" y="186" text-anchor="middle" style="font-size:13px">search_hotels</text>
  </g>
  <g :class="$clicks === 2 ? 'dg-slab-v' : 'dg-slab-s'">
    <rect x="60" y="194" width="166" height="36" rx="5"/><text x="143" y="217" text-anchor="middle">search result</text>
    <rect x="60" y="102" width="166" height="66" rx="5"/><text x="143" y="140" text-anchor="middle">search result</text>
  </g>
  <IxGlyph kind="agent" :x="632" :y="262" :s="2.6" />
  <text x="632" y="322" text-anchor="middle" class="dg-b">model</text>
  <g v-click="1">
    <g :class="$clicks === 2 ? 'dg-slab-v' : 'dg-slab-s'"><rect v-for="i in 7" :key="i" x="60" :y="92 - 9 * (i - 1)" width="166" height="6" rx="3"/></g>
    <g :style="{ opacity: $clicks > 1 ? 0 : 1, transition: 'opacity 0.4s' }">
      <path d="M256 38 h8 V98 h-8" class="dg-line v"/>
      <text x="280" y="64" class="dg-b dg-violet" style="font-size:17px">turn after turn</text>
      <text x="280" y="86" class="dg-note">nothing leaves</text>
    </g>
  </g>
  <g v-click="2">
    <g :class="{ 'dg-dim': $clicks > 2 }">
      <path d="M256 38 h8 V230 h-8" class="dg-line" :class="$clicks > 2 ? 'g' : 'v'"/>
      <text x="280" y="112" class="dg-b" style="font-size:17px" :style="{ fill: $clicks > 2 ? '#8a88a3' : '#543edc' }">earlier search results</text>
      <text x="280" y="134" class="dg-note">their step is long done,</text>
      <text x="280" y="154" class="dg-note">reread at every turn</text>
    </g>
  </g>
  <g v-click="3">
    <path d="M58 30 H228" style="stroke:#fc6b51;stroke-width:4;stroke-linecap:round"/>
    <g class="dg-slab-c" transform="rotate(-5 143 20)"><rect x="53" y="6" width="180" height="28" rx="5"/><text x="143" y="25" text-anchor="middle">next search result</text></g>
    <path d="M246 26 H448" style="fill:none;stroke:#fc6b51;stroke-width:2;stroke-linecap:round"/>
    <text x="460" y="32" class="dg-b" style="font-size:17px;fill:#c2412a">the limit</text>
    <text x="460" y="54" class="dg-note">nothing more fits</text>
    <text x="460" y="76" class="dg-note">answers get worse long before</text>
  </g>
</svg>

<!--
Nobody has to put everything in on purpose. The loop does it, turn after turn. This is the trip planner's context window at turn three.

[click] Many turns later, the agent has kept searching: other dates for the flights, other areas for the hotel. Each search result went on top of the pile, and nothing has left.

[click] Look at what fills the window now: the search results of every earlier turn. Their step is long done. The agent picked its three flights many turns ago, and the model still rereads all two hundred options at every turn. The trip request is still there too, at the bottom of the pile.

[click] At some point the pile reaches the limit, and the next search result doesn't fit. The trouble starts long before that. In our story, the agent now picks a hotel over the 1,500 euro, with the trip request still in the window. If you have run an agent on a long task, you may have seen the same: it drops a rule you gave it at the start. Researchers have measured what more to read does to the answers when the task stays the same.
-->
