---
layout: default
outline: 7
label: 'Why not everything'
clicks: 3
---

# Turn 30: everything is in the window

<svg class="dg" viewBox="0 0 868 380">
  <rect x="46" y="30" width="194" height="310" rx="12" class="dg-window"/>
  <text x="143" y="362" text-anchor="middle" class="dg-cap">TURN 30</text>
  <g class="dg-slab-s">
    <rect x="60" y="310" width="166" height="24" rx="5"/><text x="143" y="327" text-anchor="middle">instructions</text>
    <rect x="60" y="282" width="166" height="24" rx="5"/><text x="143" y="299" text-anchor="middle">tool list</text>
    <rect x="60" y="256" width="166" height="22" rx="5"/><text x="143" y="272" text-anchor="middle">question</text>
    <rect x="60" y="234" width="166" height="18" rx="5"/><text x="143" y="248" text-anchor="middle">tool call</text>
    <rect x="60" y="194" width="166" height="36" rx="5"/><text x="143" y="217" text-anchor="middle">result</text>
    <rect x="60" y="172" width="166" height="18" rx="5"/><text x="143" y="186" text-anchor="middle">tool call</text>
    <rect x="60" y="102" width="166" height="66" rx="5"/><text x="143" y="140" text-anchor="middle">result</text>
  </g>
  <IxGlyph kind="agent" :x="610" :y="190" :s="2.6" />
  <text x="610" y="250" text-anchor="middle" class="dg-b">model</text>
  <g v-click="1">
    <g class="dg-slab-s"><rect v-for="i in 7" :key="i" x="60" :y="92 - 9 * (i - 1)" width="166" height="6" rx="3"/></g>
    <path d="M256 38 h8 V98 h-8" class="dg-line" :class="$clicks > 1 ? 'g' : 'v'"/>
    <text x="280" y="80" class="dg-b" style="font-size:17px" :style="{ fill: $clicks > 1 ? '#8a88a3' : '#543edc' }">turn after turn</text>
    <text x="280" y="102" class="dg-note">nothing leaves</text>
  </g>
  <g v-click="2">
    <rect x="76" y="152" width="134" height="6" rx="3" :style="{ fill: $clicks > 2 ? '#b4b2c6' : '#543edc' }"/>
    <path d="M228 155 C 244 155, 252 186, 268 186" class="dg-line" :class="$clicks > 2 ? 'g' : 'v'"/>
    <text x="280" y="184" class="dg-b" style="font-size:17px" :style="{ fill: $clicks > 2 ? '#8a88a3' : '#543edc' }">the finding</text>
    <text x="280" y="206" class="dg-note">said once, now deep in the pile</text>
  </g>
  <g v-click="3">
    <path d="M58 30 H228" style="stroke:#fc6b51;stroke-width:4;stroke-linecap:round"/>
    <g class="dg-slab-c" transform="rotate(-5 143 20)"><rect x="63" y="6" width="160" height="28" rx="5"/><text x="143" y="25" text-anchor="middle">next result</text></g>
    <text x="280" y="22" class="dg-b" style="font-size:17px;fill:#c2412a">the limit</text>
    <text x="280" y="44" class="dg-note">nothing more fits</text>
  </g>
</svg>

<!--
Why not put everything in? You don't even have to try: the loop puts everything in by itself, turn after turn. Here is the window from before, the same desk with the same three turns on it.

[click] Go forward to turn thirty of a long task. Result after result has piled up on top: files, search results, logs. Nothing has left.

[click] Somewhere in there is the thing that matters now: one line in that long file from turn three, the finding. Said once, and now deep in the pile.

[click] And at some point the stack reaches the ceiling: the next result simply doesn't fit. But the trouble starts long before that. You have probably seen it: the agent overlooks something you told it, picks the wrong tool, loses the thread. The right page is still on the desk, under thirty others. Is that just a feeling, or has someone measured it?
-->
