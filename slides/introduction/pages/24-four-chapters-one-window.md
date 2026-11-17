---
layout: default
outline: 24
label: 'Whatever you use'
clicks: 4
---

# Four chapters, one window

<svg class="dg" viewBox="0 0 868 380">
  <defs>
    <marker id="arrg-26c" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#b4b2c6"/></marker>
  </defs>
  <g v-for="w in [{ k: 'b', x: 0, cap: 'BEFORE', live: false }, { k: 'a', x: 206, cap: 'AFTER', live: true }]" :key="w.k">
    <g :style="{ opacity: !w.live || $clicks >= 1 ? 1 : 0, transition: 'opacity 0.4s' }">
      <text :x="w.x + 79" y="20" text-anchor="middle" class="dg-cap">{{ w.cap }}</text>
      <rect :x="w.x" y="30" width="158" height="310" rx="12" class="dg-window"/>
      <g v-for="s in [{ k: 'i', t: ['instructions'], y: [272, 304, 304, 304, 304], h: [56, 24, 24, 24, 24], base: 'dg-slab', on: 1 }, { k: 't', t: ['tool list'], y: [244, 276, 276, 276, 276], h: [24, 24, 24, 24, 24], base: 'dg-slab', on: 9 }, { k: 'q', t: ['trip request'], y: [218, 250, 250, 250, 250], h: [22, 22, 22, 22, 22], base: 'dg-slab-s', on: 9 }, { k: 'f', t: ['trip.md'], y: [194, 226, 226, 226, 226], h: [20, 20, 20, 20, 20], base: 'dg-slab-s', on: 9 }, { k: 'r1', t: ['search result', 'shortlist'], y: [154, 186, 200, 200, 200], h: [36, 36, 22, 22, 22], base: 'dg-slab-s', on: 2 }, { k: 'r2', t: ['search result', 'shortlist'], y: [114, 146, 174, 174, 174], h: [36, 36, 22, 22, 22], base: 'dg-slab-s', on: 2 }, { k: 'm', t: ['calendar, weather'], y: [86, 118, 146, 146, 146], h: [24, 24, 24, 24, 24], base: 'dg-slab-s', on: 3, ghost: true }, { k: 'd', t: ['travel documents', 'passages'], y: [58, 90, 118, 118, 118], h: [24, 24, 24, 24, 24], base: 'dg-slab-s', on: 4, ghost: true }]" :key="s.k" :class="$clicks === s.on ? 'dg-slab-v' : s.base">
        <rect :x="w.x + 12" width="134" rx="5" :style="Object.assign({ y: s.y[w.live ? $clicks : 0] + 'px', height: s.h[w.live ? $clicks : 0] + 'px', transition: 'y 0.5s, height 0.5s' }, s.ghost && (!w.live || $clicks < s.on) ? { fill: '#fff', stroke: $clicks === s.on ? '#543edc' : '#b4b2c6', strokeWidth: 1.5, strokeDasharray: '5 4' } : {})"/>
        <text :x="w.x + 79" y="0" text-anchor="middle" :style="Object.assign({ transform: `translateY(${s.y[w.live ? $clicks : 0] + s.h[w.live ? $clicks : 0] / 2 + 5}px)`, fontSize: s.h[w.live ? $clicks : 0] < 26 ? '14px' : '15px', transition: 'transform 0.5s' }, s.ghost && (!w.live || $clicks < s.on) ? { fill: $clicks === s.on ? '#543edc' : '#8a88a3' } : {})">{{ w.live && $clicks >= s.on && s.t[1] ? s.t[1] : s.t[0] }}</text>
      </g>
    </g>
  </g>
  <path v-click="1" d="M166 185 H196" class="dg-line g" marker-end="url(#arrg-26c)"/>
  <g v-for="(r, i) in [{ n: 'SKILLS', m: 'Load it just in time', g: 'The procedure loads only when needed.' }, { n: 'SUBAGENTS', m: 'Isolate it', g: 'Each search reads in its own window.' }, { n: 'MCP', m: 'Load it just in time', g: 'Calendar and weather come in.' }, { n: 'RAG', m: 'Load it just in time', g: 'Only the passages that answer come in.' }]" :key="r.n">
    <g :style="{ opacity: $clicks > i ? 1 : 0, transition: 'opacity 0.4s' }">
      <text x="410" :y="62 + i * 76" class="dg-cap" :style="{ fill: $clicks === i + 1 ? '#543edc' : '#8a88a3' }">{{ r.n }}</text>
      <text x="520" :y="63 + i * 76" class="dg-b" :style="{ fill: $clicks === i + 1 ? '#543edc' : '#8a88a3' }">{{ r.m }}</text>
      <text x="410" :y="94 + i * 76" class="dg-serif" :style="{ fontSize: '22px', fill: $clicks === i + 1 ? '#080635' : '#8a88a3' }">{{ r.g }}</text>
      <path v-if="i < 3" :d="`M410 ${110 + i * 76} H860`" style="stroke:#e4e3ec;stroke-width:1"/>
    </g>
  </g>
</svg>

<!--
Here is the trip planner's window with everything the rest of the course works on, all at once. It keeps its trip file from the repair. There is too much in it. One part is the planning procedure, the fixed steps it follows for every trip, written into its instructions. The other is the search results for flights and hotels: the step that runs each search still puts the whole result in this window once, before it shrinks to a shortlist. And there is too little: the agent can't see the traveller's calendar or the weather, or the traveller's own travel documents. Each of the next four chapters takes one part of this window with one of the four moves, and the window after them builds up on the right.

[click] Skills. The procedure leaves the instructions and comes back only when a trip needs it. That is load it just in time, and the window holds less up front.

[click] Subagents. Heavy reading moves to a window of its own, which is isolate it. Each search reads there, and only a shortlist comes back, so the whole search results never pass through this window.

[click] MCP. The agent gets one standard way to reach your systems and their data, so the calendar and the weather come in when a step needs them. That brings in more of what the task needs.

[click] RAG. The traveller's documents, with the trip files and itineraries of past trips, are too many to put in, so only the passages that answer come in: load it just in time, for your documents. The two windows hold the same agent and the same trip request, with less of what it doesn't need and more of what it does. Whatever each chapter builds, the three principles hold: say what it does and when to use it, give back only what the step needs, and measure on your own tasks. [speaker: confirm the order of the chapters and which one comes next] The first chapter is skills. It shows how that procedure got into the instructions, and it starts before that, with the traveller typing the same planning steps into every trip request.
-->
