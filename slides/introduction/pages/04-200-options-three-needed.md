---
layout: default
outline: 4
label: 'What the agent sees'
clicks: 3
---

# 200 options, three needed

<svg class="dg" viewBox="0 0 868 380">
  <g class="dg-slab-s" style="font-size:13px">
    <rect x="16" y="310" width="120" height="24" rx="5"/><text x="76" y="326" text-anchor="middle" style="font-size:13px">instructions</text>
    <rect x="16" y="282" width="120" height="24" rx="5"/><text x="76" y="298" text-anchor="middle" style="font-size:13px">tool list</text>
    <rect x="16" y="256" width="120" height="22" rx="5"/><text x="76" y="271" text-anchor="middle" style="font-size:13px">trip request</text>
    <rect x="16" y="234" width="120" height="18" rx="5"/><text x="76" y="247" text-anchor="middle" style="font-size:13px">search_flights</text>
    <rect x="16" y="194" width="120" height="36" rx="5" :style="{ stroke: $clicks === 0 ? '#543edc' : '#b4b2c6', strokeWidth: 2 }"/><text x="76" y="216" text-anchor="middle" style="font-size:13px">search result</text>
    <rect x="16" y="172" width="120" height="18" rx="5"/><text x="76" y="185" text-anchor="middle" style="font-size:13px">search_hotels</text>
    <rect x="16" y="102" width="120" height="66" rx="5" :style="{ stroke: $clicks === 3 ? '#543edc' : 'none', strokeWidth: 2 }"/><text x="76" y="139" text-anchor="middle" style="font-size:13px">search result</text>
  </g>
  <path d="M138 194 L176 58 M138 230 L176 324" class="dg-line g"/>
  <text x="176" y="28" class="dg-cap">SEARCH RESULT</text>
  <text x="176" y="48" class="dg-b">search_flights</text>
  <rect x="176" y="58" width="190" height="266" rx="8" class="ix-card"/>
  <g style="fill:#e4e3ec">
      <g><rect x="188" y="70" width="110" height="6" rx="3"/><rect x="316" y="70" width="38" height="6" rx="3"/></g>
      <g><rect x="188" y="82.5" width="110" height="6" rx="3"/><rect x="316" y="82.5" width="38" height="6" rx="3"/></g>
      <g :style="{ fill: $clicks >= 1 ? '#543edc' : '#e4e3ec', transition: 'fill 0.4s' }"><rect x="188" y="95" width="110" height="6" rx="3"/><rect x="316" y="95" width="38" height="6" rx="3"/></g>
      <g><rect x="188" y="107.5" width="110" height="6" rx="3"/><rect x="316" y="107.5" width="38" height="6" rx="3"/></g>
      <g><rect x="188" y="120" width="110" height="6" rx="3"/><rect x="316" y="120" width="38" height="6" rx="3"/></g>
      <g :style="{ fill: $clicks >= 1 ? '#543edc' : '#e4e3ec', transition: 'fill 0.4s' }"><rect x="188" y="132.5" width="110" height="6" rx="3"/><rect x="316" y="132.5" width="38" height="6" rx="3"/></g>
      <g><rect x="188" y="145" width="110" height="6" rx="3"/><rect x="316" y="145" width="38" height="6" rx="3"/></g>
      <g :style="{ fill: $clicks >= 1 ? '#543edc' : '#e4e3ec', transition: 'fill 0.4s' }"><rect x="188" y="157.5" width="110" height="6" rx="3"/><rect x="316" y="157.5" width="38" height="6" rx="3"/></g>
      <g><rect x="188" y="170" width="110" height="6" rx="3"/><rect x="316" y="170" width="38" height="6" rx="3"/></g>
      <g><rect x="188" y="182.5" width="110" height="6" rx="3"/><rect x="316" y="182.5" width="38" height="6" rx="3"/></g>
      <g><rect x="188" y="195" width="110" height="6" rx="3"/><rect x="316" y="195" width="38" height="6" rx="3"/></g>
      <g><rect x="188" y="207.5" width="110" height="6" rx="3"/><rect x="316" y="207.5" width="38" height="6" rx="3"/></g>
      <g><rect x="188" y="220" width="110" height="6" rx="3"/><rect x="316" y="220" width="38" height="6" rx="3"/></g>
      <g><rect x="188" y="232.5" width="110" height="6" rx="3"/><rect x="316" y="232.5" width="38" height="6" rx="3"/></g>
      <g><rect x="188" y="245" width="110" height="6" rx="3"/><rect x="316" y="245" width="38" height="6" rx="3"/></g>
      <g><rect x="188" y="257.5" width="110" height="6" rx="3"/><rect x="316" y="257.5" width="38" height="6" rx="3"/></g>
      <g style="opacity:0.8"><rect x="188" y="270" width="110" height="6" rx="3"/><rect x="316" y="270" width="38" height="6" rx="3"/></g>
      <g style="opacity:0.6"><rect x="188" y="282.5" width="110" height="6" rx="3"/><rect x="316" y="282.5" width="38" height="6" rx="3"/></g>
      <g style="opacity:0.4"><rect x="188" y="295" width="110" height="6" rx="3"/><rect x="316" y="295" width="38" height="6" rx="3"/></g>
      <g style="opacity:0.2"><rect x="188" y="307.5" width="110" height="6" rx="3"/><rect x="316" y="307.5" width="38" height="6" rx="3"/></g>
  </g>
  <text x="271" y="348" text-anchor="middle" class="dg-note">about 200 options</text>
  <g v-click="1">
    <g class="dg-line" :class="$clicks > 1 ? 'g' : 'v'" style="stroke-width:1.5"><path d="M358 98 L392 132"/> <path d="M358 135.5 L392 132"/> <path d="M358 160.5 L392 132"/></g>
    <text x="400" y="137" class="dg-b" style="font-size:17px" :style="{ fill: $clicks > 1 ? '#8a88a3' : '#543edc' }">the three worth comparing</text>
  </g>
  <g v-click="2">
    <path d="M374 170 h8 V314 h-8" class="dg-line g"/>
    <text x="400" y="238" class="dg-b" style="font-size:17px" :style="{ fill: $clicks > 2 ? '#8a88a3' : '#543edc' }">the rest</text>
    <text x="400" y="260" class="dg-note">reread on every turn</text>
  </g>
  <g v-click="3">
    <text x="640" y="28" class="dg-cap">SEARCH RESULT</text>
    <text x="640" y="48" class="dg-b">search_hotels</text>
    <rect x="640" y="58" width="190" height="266" rx="8" class="ix-card"/>
    <g style="fill:#e4e3ec">
      <g><rect x="652" y="70" width="110" height="6" rx="3"/><rect x="780" y="70" width="38" height="6" rx="3"/></g>
      <g><rect x="652" y="82.5" width="110" height="6" rx="3"/><rect x="780" y="82.5" width="38" height="6" rx="3"/></g>
      <g><rect x="652" y="95" width="110" height="6" rx="3"/><rect x="780" y="95" width="38" height="6" rx="3"/></g>
      <g><rect x="652" y="107.5" width="110" height="6" rx="3"/><rect x="780" y="107.5" width="38" height="6" rx="3"/></g>
      <g><rect x="652" y="120" width="110" height="6" rx="3"/><rect x="780" y="120" width="38" height="6" rx="3"/></g>
      <g><rect x="652" y="132.5" width="110" height="6" rx="3"/><rect x="780" y="132.5" width="38" height="6" rx="3"/></g>
      <g><rect x="652" y="145" width="110" height="6" rx="3"/><rect x="780" y="145" width="38" height="6" rx="3"/></g>
      <g><rect x="652" y="157.5" width="110" height="6" rx="3"/><rect x="780" y="157.5" width="38" height="6" rx="3"/></g>
      <g><rect x="652" y="170" width="110" height="6" rx="3"/><rect x="780" y="170" width="38" height="6" rx="3"/></g>
      <g><rect x="652" y="182.5" width="110" height="6" rx="3"/><rect x="780" y="182.5" width="38" height="6" rx="3"/></g>
      <g><rect x="652" y="195" width="110" height="6" rx="3"/><rect x="780" y="195" width="38" height="6" rx="3"/></g>
      <g><rect x="652" y="207.5" width="110" height="6" rx="3"/><rect x="780" y="207.5" width="38" height="6" rx="3"/></g>
      <g><rect x="652" y="220" width="110" height="6" rx="3"/><rect x="780" y="220" width="38" height="6" rx="3"/></g>
      <g><rect x="652" y="232.5" width="110" height="6" rx="3"/><rect x="780" y="232.5" width="38" height="6" rx="3"/></g>
      <g><rect x="652" y="245" width="110" height="6" rx="3"/><rect x="780" y="245" width="38" height="6" rx="3"/></g>
      <g><rect x="652" y="257.5" width="110" height="6" rx="3"/><rect x="780" y="257.5" width="38" height="6" rx="3"/></g>
      <g style="opacity:0.8"><rect x="652" y="270" width="110" height="6" rx="3"/><rect x="780" y="270" width="38" height="6" rx="3"/></g>
      <g style="opacity:0.6"><rect x="652" y="282.5" width="110" height="6" rx="3"/><rect x="780" y="282.5" width="38" height="6" rx="3"/></g>
      <g style="opacity:0.4"><rect x="652" y="295" width="110" height="6" rx="3"/><rect x="780" y="295" width="38" height="6" rx="3"/></g>
      <g style="opacity:0.2"><rect x="652" y="307.5" width="110" height="6" rx="3"/><rect x="780" y="307.5" width="38" height="6" rx="3"/></g>
    </g>
    <text x="735" y="352" text-anchor="middle" class="dg-b dg-violet">hotel search: about 200 more</text>
  </g>
</svg>

<!--
This is the flight search result from that pile, opened up. It is a list of about two hundred flights, each with its times and its price. Two hundred is a number we chose for the example; nobody measured it.

[click] The agent reads all two hundred once, to find the three worth comparing for this traveller. After that, it needs only those three.

[click] It never uses the rest again. They stay on the pile, and the model rereads all of them on every turn that follows. It is like printing the whole timetable to find three trains and leaving the printout on the desk for the rest of the task.

[click] That was one search. The hotel search puts about two hundred more options on the desk, so two searches leave about four hundred. The pile keeps growing, and it can't grow forever.
-->
