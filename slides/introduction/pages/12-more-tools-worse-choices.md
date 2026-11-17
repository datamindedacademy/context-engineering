---
layout: default
outline: 12
label: 'Why not everything'
clicks: 2
---

# More tools, worse choices

<svg class="dg" viewBox="0 0 868 380">
  <defs>
    <marker id="arrg-12" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#b4b2c6"/></marker>
  </defs>
  <g class="dg-slab"><rect x="40" y="20" width="196" height="340" rx="10"/></g>
  <text x="138" y="46" text-anchor="middle" class="dg-b">tool list</text>
  <g v-for="r in 13" :key="r">
    <rect v-for="c in 3" :key="c" :x="56 + (c - 1) * 56" :y="40 + r * 23" width="50" height="16" rx="3" style="fill:#fff;stroke:#b4b2c6;stroke-width:1"/>
  </g>
  <g v-click="1">
    <rect x="112" y="201" width="50" height="16" rx="3" :style="{ fill: $clicks > 1 ? '#efeef4' : '#ece9fc', stroke: $clicks > 1 ? '#8a88a3' : '#543edc', strokeWidth: 1.5 }"/>
    <path d="M164 209 C 200 209, 220 250, 280 250" class="dg-line g"/>
    <text x="288" y="255" class="dg-b" :style="{ fill: $clicks > 1 ? '#8a88a3' : '#543edc' }">the right one</text>
    <text x="290" y="40" class="dg-note">tool-selection experiment, 2025 · right tool picked</text>
    <text x="290" y="170" class="dg-serif" style="font-size:60px" :style="{ fill: $clicks > 1 ? '#8a88a3' : '#080635' }">14%</text>
    <text x="290" y="200" class="dg-b" :style="{ fill: $clicks > 1 ? '#8a88a3' : '#080635' }">all tools in front of it</text>
  </g>
  <g v-click="2">
    <path d="M240 96 H580" class="dg-line g" marker-end="url(#arrg-12)"/>
    <text x="410" y="86" text-anchor="middle" class="dg-note">a search picks one</text>
    <rect x="590" y="80" width="100" height="32" rx="5" style="fill:#ece9fc;stroke:#543edc;stroke-width:2"/>
    <text x="590" y="170" class="dg-serif dg-violet" style="font-size:60px">43%</text>
    <text x="590" y="200" class="dg-b">only that one tool</text>
  </g>
</svg>

<!--
That part is the tool list. Every tool comes with a name and a description, and all of them sit in the window from the very first turn. To use a tool, the model matches your task against those descriptions and picks the one that fits best. With a few tools that do clearly different things, that is easy. Now hand it a menu of hundreds of errands, several with similar names. Several look like a fit, each description gets only a thin share of the look, and the model can pick the one that sounds right but isn't.

[click] In one experiment a model was given the descriptions of all the available tools and had to pick the right one. It picked right about fourteen times out of a hundred.

[click] When a search first narrowed the list down to the one tool most likely to fit, the right tool got used forty-three times out of a hundred, three times as often. Same model, same tasks, fewer tools in front of it. So even our own tool list is context that has to earn its place. Let's put what this part found back on the map.
-->
