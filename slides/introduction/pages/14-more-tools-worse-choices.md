---
layout: default
outline: 14
label: 'Why not everything'
clicks: 3
---

# More tools, worse choices

<svg class="dg" viewBox="0 0 868 380">
  <defs>
    <marker id="arrg-14" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#b4b2c6"/></marker>
  </defs>
  <g class="dg-slab"><rect x="100" y="20" width="196" height="318" rx="10"/></g>
  <text x="198" y="44" text-anchor="middle" class="dg-b">tool list</text>
  <g class="dg-slab-s">
    <rect x="114" y="58" width="168" height="20" rx="4" style="fill:#fff"/><text x="198" y="72.5" text-anchor="middle" style="font-size:13px">search_flights</text>
    <rect x="114" y="84" width="168" height="20" rx="4" style="fill:#fff"/><text x="198" y="98.5" text-anchor="middle" style="font-size:13px">search_hotels</text>
  </g>
  <g v-click="1">
    <g v-for="(p, g) in ['fares', 'calendar', 'weather', 'maps']" :key="p">
      <text x="88" :y="135 + g * 56" text-anchor="end" class="dg-note" :style="{ fill: $clicks === 1 ? '#543edc' : '#8a88a3' }">{{ p }}</text>
      <g v-for="r in 2" :key="r">
        <rect v-for="c in 3" :key="c" :x="114 + (c - 1) * 58" :y="120 + g * 56 + (r - 1) * 22" width="52" height="16" rx="3" :style="{ fill: '#fff', stroke: $clicks === 1 ? '#543edc' : '#b4b2c6', strokeWidth: 1 }"/>
      </g>
    </g>
  </g>
  <g v-click="2">
    <rect x="230" y="232" width="52" height="16" rx="3" :style="{ fill: $clicks > 2 ? '#efeef4' : '#ece9fc', stroke: $clicks > 2 ? '#8a88a3' : '#543edc', strokeWidth: 1.5 }"/>
    <path d="M284 240 C 306 240, 312 286, 330 286" class="dg-line g"/>
    <text x="338" y="291" class="dg-b" :style="{ fill: $clicks > 2 ? '#8a88a3' : '#543edc' }">the right one</text>
    <text x="338" y="122" class="dg-note">right tool picked</text>
    <text x="338" y="174" class="dg-serif" style="font-size:60px" :style="{ fill: $clicks > 2 ? '#8a88a3' : '#543edc' }">14%</text>
    <text x="338" y="204" class="dg-b" :style="{ fill: $clicks > 2 ? '#8a88a3' : '#080635' }">all tools in front of it</text>
  </g>
  <g v-click="3">
    <path d="M300 96 H596" class="dg-line g" marker-end="url(#arrg-14)"/>
    <text x="448" y="86" text-anchor="middle" class="dg-note">a search picks one</text>
    <rect x="606" y="80" width="100" height="32" rx="5" style="fill:#ece9fc;stroke:#543edc;stroke-width:2"/>
    <text x="606" y="174" class="dg-serif dg-violet" style="font-size:60px">43%</text>
    <text x="606" y="204" class="dg-b">only that one tool</text>
  </g>
</svg>

<p v-click="2" class="sm-src">Gan and Sun, Mitigating Prompt Bloat in LLM Tool Selection, 2025</p>

<!--
The tool list sits in the window from the first turn, and it grows as the agent grows. Right now the trip planner has two tools, search_flights and search_hotels.

[click] Then you add providers: fares, the traveller's calendar, the weather, maps. Each one brings its own tools, and every tool comes with a name and a description. To use a tool, the model matches the task against all those descriptions and picks the one that fits best. With two tools that do clearly different things, that is easy. With dozens, several with similar names, more than one looks like a fit, each description gets only a thin share of the look, and the model can pick one that sounds right and does the wrong thing. On the desk, the tool list is a long menu of errands.

[click] In one experiment a model was given the descriptions of all the available tools and had to pick the right one. It picked right about fourteen times out of a hundred.

[click] When a search first narrowed the list down to the one tool most likely to fit, the right tool got used forty-three times out of a hundred, three times as often. The model and the tasks stayed the same; only the list got shorter. So every tool on the list costs some of the look. That is why, at the end of this chapter, every tool gets a description the model can tell apart from its neighbours, and why a later chapter connects many providers without putting all their tools in the window up front. Search results, near misses and tools all compete for the same attention, so the work is in choosing what sits in the window.
-->
