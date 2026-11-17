---
layout: default
outline: 20
label: 'Four moves'
clicks: 4
---

# Shortlist and trip file

<svg class="dg" viewBox="0 0 868 380">
  <defs>
    <marker id="arrv-r21" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#543edc"/></marker>
    <marker id="arrg-r21" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#b4b2c6"/></marker>
  </defs>
  <rect x="46" y="30" width="194" height="310" rx="12" class="dg-window" style="stroke:#b4b2c6"/>
  <text x="143" y="362" text-anchor="middle" class="dg-cap">MANY TURNS LATER</text>
  <g class="dg-slab-s">
    <rect x="60" y="310" width="166" height="24" rx="5"/><text x="143" y="327" text-anchor="middle">instructions</text>
    <rect x="60" y="282" width="166" height="24" rx="5"/><text x="143" y="299" text-anchor="middle">tool list</text>
    <rect x="60" y="256" width="166" height="22" rx="5"/><text x="143" y="272" text-anchor="middle">trip request</text>
    <rect x="60" y="234" width="166" height="18" rx="5"/><text x="143" y="248" text-anchor="middle" style="font-size:13px">search_flights</text>
  </g>
  <g v-for="s in [{ k: 'r1', t: $clicks >= 1 ? 'shortlist' : 'search result', y: $clicks >= 1 ? 216 : 194, h: $clicks >= 1 ? 14 : 36, v: $clicks === 1 }, { k: 'h', t: 'search_hotels', y: $clicks >= 1 ? 194 : 172, h: 18, v: false }, { k: 'r2', t: $clicks >= 1 ? 'shortlist' : 'search result', y: $clicks >= 1 ? 176 : 102, h: $clicks >= 1 ? 14 : 66, v: $clicks === 1 }]" :key="s.k" :class="s.v ? 'dg-slab-v' : 'dg-slab-s'">
    <rect x="60" width="166" rx="4" :style="{ y: s.y + 'px', height: s.h + 'px', transition: 'y 0.5s, height 0.5s' }"/>
    <text x="143" y="0" text-anchor="middle" :style="{ transform: `translateY(${s.y + s.h / 2 + 4.5}px)`, fontSize: s.h < 20 ? '13px' : '15px', transition: 'transform 0.5s' }">{{ s.t }}</text>
  </g>
  <g :class="$clicks === 1 ? 'dg-slab-v' : 'dg-slab-s'">
    <rect v-for="i in 7" :key="i" x="60" width="166" rx="2" :style="{ y: ($clicks >= 1 ? 176 - 7 * i : 101 - 9 * i) + 'px', height: ($clicks >= 1 ? 4 : 6) + 'px', transition: 'y 0.5s, height 0.5s' }"/>
  </g>
  <g v-click="1">
    <text x="290" y="214" class="dg-b" :style="{ fill: $clicks === 1 ? '#543edc' : '#8a88a3' }">shortlist: 3 options,</text>
    <text x="290" y="236" class="dg-b" :style="{ fill: $clicks === 1 ? '#543edc' : '#8a88a3' }">one line of reasons each</text>
    <path d="M248 226 C 268 226, 266 296, 284 296" :class="$clicks === 1 ? 'dg-line v' : 'dg-line g'" :marker-end="$clicks === 1 ? 'url(#arrv-r21)' : 'url(#arrg-r21)'"/>
    <IxGlyph kind="doc" :tone="$clicks === 1 ? 'violet' : 'grey'" :x="306" :y="298" :s="1.6" />
    <text x="334" y="294" class="dg-b" :style="{ fill: $clicks === 1 ? '#543edc' : '#8a88a3' }">full search result</text>
    <text x="334" y="314" class="dg-note">in a file</text>
  </g>
  <g v-click="2">
    <path v-if="$clicks === 2" d="M248 150 C 266 150, 266 118, 282 118" class="dg-line v" marker-end="url(#arrv-r21)"/>
    <text x="290" y="46" :class="$clicks >= 2 ? 'dg-cap dg-violet' : 'dg-cap'">{{ $clicks >= 4 ? 'TRIP FILE · KEPT' : 'TRIP FILE' }}</text>
    <g :style="{ stroke: $clicks <= 3 ? '#543edc' : '#b4b2c6', strokeWidth: 2, strokeLinejoin: 'round', transition: 'stroke 0.4s' }">
      <path d="M290 58 H484 L500 74 V176 H290 Z" style="fill:#fff"/>
      <path d="M484 58 V74 H500" style="fill:none"/>
    </g>
    <g :class="{ 'ix-done': $clicks >= 4 }">
      <text x="308" y="84" class="dg-b" :style="{ fill: $clicks <= 3 ? '#543edc' : undefined }">trip.md</text>
      <text x="308" y="112" :style="{ fill: $clicks === 3 ? '#8a88a3' : undefined }">1,500 euro</text>
      <text x="308" y="138" :class="{ 'dg-b dg-violet': $clicks === 3 }">flight chosen</text>
      <text x="308" y="164" :class="{ 'dg-b dg-violet': $clicks === 3 }">open: hotel area</text>
    </g>
  </g>
  <g v-click="3">
    <path d="M286 90 C 262 90, 258 115, 232 115" :class="$clicks === 3 ? 'dg-line v' : 'dg-line g'" :marker-end="$clicks === 3 ? 'url(#arrv-r21)' : 'url(#arrg-r21)'"/>
    <g :class="$clicks === 3 ? 'dg-slab-v' : 'dg-slab-s'"><rect x="60" y="107" width="166" height="16" rx="4"/><text x="143" y="119.5" text-anchor="middle" style="font-size:13px">decisions · trip.md</text></g>
  </g>
  <g v-click="4">
    <rect x="550" y="40" width="280" height="300" rx="10" class="ix-card"/>
    <text x="572" y="70" class="dg-cap">ITINERARY</text>
    <text x="808" y="70" text-anchor="end" class="dg-cap dg-violet">KEPT</text>
    <g>
      <text x="572" y="106">flights</text><text x="572" y="138">hotel</text><text x="572" y="170">day 1</text>
      <text x="572" y="202">day 2</text><text x="572" y="234">day 3</text><text x="572" y="266">day 4</text>
      <text x="572" y="320">total cost</text>
    </g>
    <path d="M572 290 H808" class="dg-line g"/>
    <g class="dg-line"><path d="M664 102 H724"/><path d="M664 134 H754"/><path d="M664 166 H696"/><path d="M664 198 H688"/><path d="M664 230 H704"/><path d="M664 262 H684"/></g>
    <text x="664" y="320" class="dg-b dg-violet">within the 1,500 euro</text>
  </g>
</svg>

<!--
Here it is, in grey. The search results of every earlier turn are still there, and the model rereads them at every turn.

[click] The first move is shrink what is there. After each search, the agent writes a shortlist: the three best options, with one line of reasons each. To write it, the agent still reads the whole search result once. After that, only the shortlist stays in the window, and the full search result goes to a file, so nothing is lost. This is the kind of shrinking you can undo. On the desk, the timetable printout goes into a drawer, and one page with the three trains worth comparing stays on the desk. The pile drops.

[click] The second is write it outside. For the trip planner, the notebook is a trip file, trip.md. As it works, the agent writes its decisions and open points there: the 1,500 euro, the flight it chose, and what is still open, like the area for the hotel. It writes and reads that file with a file tool you give it.

[click] When a step needs it, say choosing the hotel, the agent reads back the flight it chose and what is still open. The trip request doesn't hold these decisions. They land on top of a short pile. The full search results are in files now, so the 1,500 euro in the trip request gets a better share of the look.

[click] Now the itinerary can come back within the 1,500 euro. When the trip is planned, the trip file and the itinerary stay on disk. The model will not remember this trip, but the next conversation can read them, and later in the course the agent searches them as past trips. Nobody measured this repair, and the last part of this chapter shows how you would. Whether any of these moves works depends on three principles, whatever technology you use.
-->
