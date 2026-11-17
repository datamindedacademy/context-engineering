---
layout: default
outline: 18
label: 'Four strategies'
clicks: 4
---

# Isolate it in a separate window

<svg class="dg" viewBox="0 0 868 380">
  <defs>
    <marker id="arrv-19" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#543edc"/></marker>
    <marker id="arrg-19" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#b4b2c6"/></marker>
  </defs>
  <text x="434" y="36" text-anchor="middle" class="dg-cap">CONTEXT WINDOW</text>
  <rect x="344" y="50" width="180" height="232" rx="12" class="dg-window" style="stroke:#b4b2c6"/>
  <g class="dg-slab-s"><rect x="356" y="244" width="156" height="28" rx="5"/><text x="434" y="263" text-anchor="middle">instructions</text><rect x="356" y="212" width="156" height="28" rx="5"/><text x="434" y="231" text-anchor="middle">tool list</text><rect x="356" y="184" width="156" height="24" rx="5"/><text x="434" y="201" text-anchor="middle">question</text><rect x="356" y="158" width="156" height="22" rx="5"/><text x="434" y="174" text-anchor="middle">tool call</text><rect x="356" y="120" width="156" height="34" rx="5"/><text x="434" y="142" text-anchor="middle">result</text></g>
  <g v-if="$clicks === 0">
    <rect x="356" y="60" width="156" height="54" rx="5" class="dg-frame"/>
    <text x="434" y="92" text-anchor="middle" class="dg-note">all that reading</text>
  </g>
  <g v-click="1">
    <path d="M532 250 H640" :class="$clicks === 1 ? 'dg-line v dash' : 'dg-line g dash'" :marker-end="$clicks === 1 ? 'url(#arrv-19)' : 'url(#arrg-19)'"/>
    <rect x="650" y="180" width="130" height="102" rx="12" class="dg-window" :style="{ stroke: $clicks <= 2 ? '#543edc' : '#b4b2c6' }"/>
    <g :class="$clicks === 1 ? 'dg-slab-v' : 'dg-slab-s'"><rect x="662" y="252" width="106" height="20" rx="4"/><text x="715" y="266.5" text-anchor="middle" style="font-size:13px">brief</text></g>
    <text x="715" y="308" text-anchor="middle" :class="$clicks === 1 ? 'dg-cap dg-violet' : 'dg-cap'">SECOND AGENT</text>
  </g>
  <g v-click="2">
    <g :class="$clicks === 2 ? 'dg-slab-v' : 'dg-slab-s'"><rect v-for="y in [238, 224, 210, 196, 182]" :key="y" x="662" :y="y" width="106" height="11" rx="3"/></g>
    <text x="715" y="330" text-anchor="middle" class="dg-note" :style="{ fill: $clicks === 2 ? '#543edc' : '#8a88a3' }">full of its own reading</text>
  </g>
  <g v-click="3">
    <path d="M700 178 C 700 120, 620 108, 536 108" :class="$clicks === 3 ? 'dg-line v' : 'dg-line g'" :marker-end="$clicks === 3 ? 'url(#arrv-19)' : 'url(#arrg-19)'"/>
    <g :class="$clicks === 3 ? 'dg-slab-v' : 'dg-slab-s'"><rect x="356" y="100" width="156" height="16" rx="4"/><text x="434" y="112.5" text-anchor="middle" style="font-size:13px">short result</text></g>
  </g>
  <g v-click="4">
    <text x="24" y="246" class="dg-serif dg-violet" style="font-size:34px">3–10×</text>
    <text x="124" y="244" class="dg-b dg-violet">more tokens than one agent</text>
    <text x="24" y="270" class="dg-note">model provider's guidance, 2026</text>
  </g>
</svg>

<!--
Some work needs a lot of reading: search a codebase, go through a pile of documents. Do that in this window, and all of it lands on the pile.

[click] So the agent hands that work to a second agent, with its own, empty window. It sends a short brief: what to find, and what to bring back.

[click] The second agent does the reading there. Its window fills up with its own work, not ours.

[click] And only one short result comes back and lands on our pile. One model provider describes these helpers exploring with tens of thousands of tokens or more, and returning a condensed summary, often 1,000 to 2,000 tokens. The work is done in another room, at a second desk, and only the report comes back to yours. You will meet this in the Subagents chapter.

[click] There is a price. The second agent knows only its brief: what you leave out of it, it doesn't know. And it costs more: the same provider's guidance says systems with several agents typically use three to ten times more tokens than one agent on the same task. [speaker: confirm this is the research you meant by "you end up paying more"; the other published figure is about fifteen times the tokens of a chat] So those are the four moves. Whichever you use, what decides whether it works?
-->
