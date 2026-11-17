---
layout: default
outline: 22
label: 'Whatever you use'
clicks: 4
---

# The map, filled in

<IxMap grey>
  <g v-click="1">
    <rect x="128" y="208" width="200" height="28" rx="14" :style="{ fill: '#fff', stroke: $clicks === 1 ? '#543edc' : '#b4b2c6', strokeWidth: 1.5 }"/>
    <text x="228" y="227" text-anchor="middle" class="dg-b" :style="{ fill: $clicks === 1 ? '#543edc' : '#8a88a3' }">Load it just in time</text>
  </g>
  <g v-click="2">
    <g v-for="(t, i) in ['Write it outside', 'Shrink what is there', 'Isolate it']" :key="t">
      <rect x="538" :y="206 + i * 30" width="184" height="24" rx="12" :style="{ fill: '#fff', stroke: $clicks === 2 ? '#543edc' : '#b4b2c6', strokeWidth: 1.5 }"/>
      <text x="630" :y="223 + i * 30" text-anchor="middle" class="dg-b" :style="{ fill: $clicks === 2 ? '#543edc' : '#8a88a3' }">{{ t }}</text>
    </g>
  </g>
  <g v-click="3">
    <g v-for="p in [{ t: 'say what and when', x: 212, w: 148 }, { t: 'return only what\'s needed', x: 368, w: 202 }, { t: 'measure', x: 578, w: 80 }]" :key="p.t">
      <rect :x="p.x" y="336" :width="p.w" height="26" rx="13" :style="{ fill: '#fff', stroke: $clicks === 3 ? '#543edc' : '#b4b2c6', strokeWidth: 1.5 }"/>
      <text :x="p.x + p.w / 2" y="354" text-anchor="middle" class="dg-b" :style="{ fontSize: '14px', fill: $clicks === 3 ? '#543edc' : '#8a88a3' }">{{ p.t }}</text>
    </g>
  </g>
  <g v-click="4">
    <text x="228" y="262" text-anchor="middle" class="dg-b dg-violet">Skills · RAG · MCP</text>
    <text x="730" y="283" class="dg-b dg-violet">Subagents</text>
  </g>
</IxMap>

<!--
Back to the picture from the start: what the agent sees, the two arrows, and the scale in the middle.

[click] On the arrow in, more of what the task needs: load it just in time. Your own data, brought in when a step needs it.

[click] On the arrow out, less of what it doesn't: write it outside, shrink what is there, and isolate it in a window of its own.

[click] And three things hold whatever you use. The first: say what each thing does and when to use it. The second: return only what the step needs. The third: measure on your own tasks. Just enough, the point in the middle, you don't find by reasoning. You find it by measuring.

[click] The rest of the course is where you will meet these moves in real technology. Skills: procedures that wait outside the window and load just in time, found by their description. RAG: your documents, searched, with only the passages that answer brought in. MCP: the standard way tools and the data of your systems get in, each with its description. Subagents: isolation, a second window that hands back a short result. [speaker: confirm the order of the chapters and which one comes next] First: skills. Where does a procedure live, and what does it cost to keep it in front of the agent?
-->
