---
layout: default
outline: 22
label: 'Whatever you use'
clicks: 3
---

# Give back only what the step needs

<svg class="dg" viewBox="0 0 868 380">
  <defs>
    <marker id="arr-23" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#080635"/></marker>
    <marker id="arrv-23" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#543edc"/></marker>
    <marker id="arrg-23" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#b4b2c6"/></marker>
  </defs>
  <text x="434" y="36" text-anchor="middle" class="dg-cap">CONTEXT WINDOW</text>
  <rect x="344" y="50" width="180" height="232" rx="12" class="dg-window" style="stroke:#b4b2c6"/>
  <g class="dg-slab-s"><rect x="356" y="244" width="156" height="28" rx="5"/><text x="434" y="263" text-anchor="middle">instructions</text><rect x="356" y="212" width="156" height="28" rx="5"/><text x="434" y="231" text-anchor="middle">tool list</text><rect x="356" y="184" width="156" height="24" rx="5"/><text x="434" y="201" text-anchor="middle">trip request</text></g>
  <g :class="$clicks >= 1 ? 'dg-slab-v' : 'dg-slab-s'">
    <rect x="356" :y="[60, 132, 150, 156][$clicks]" width="156" :height="[120, 48, 30, 24][$clicks]" rx="5" style="transition: y 0.5s, height 0.5s"/>
    <g v-if="$clicks === 0"><g v-for="y in [68, 77, 86, 95, 140, 149, 158, 167]" :key="y"><rect x="370" :y="y" width="86" height="4" rx="2" style="fill:#dcdbe8"/><rect x="466" :y="y" width="32" height="4" rx="2" style="fill:#dcdbe8"/></g></g>
    <text x="434" :y="[125, 161, 170, 173][$clicks]" text-anchor="middle">{{ ['about 200 options', 'matching rows', 'short form', 'the answer'][$clicks] }}</text>
  </g>
  <rect x="572" y="190" width="280" height="136" rx="8" class="ix-tag"/><rect x="572" y="190" width="4" height="136" class="ix-bar" style="fill:#b4b2c6"/>
  <text x="594" y="220" class="dg-b" style="font-size:17px">search_flights</text>
  <text x="594" y="252" class="dg-cap">FILTER</text>
  <text x="676" y="252" :class="$clicks === 1 ? 'dg-b dg-violet' : $clicks ? '' : 'dg-note'">{{ $clicks >= 1 ? 'no flights before 08:00' : 'none' }}</text>
  <text x="594" y="280" class="dg-cap">LIMIT</text>
  <text x="676" y="280" :class="$clicks === 1 ? 'dg-b dg-violet' : $clicks ? '' : 'dg-note'">{{ $clicks >= 1 ? '20, paged' : 'none' }}</text>
  <text x="594" y="308" class="dg-cap">FORMAT</text>
  <text x="676" y="308" :class="$clicks === 2 ? 'dg-b dg-violet' : $clicks > 2 ? '' : 'dg-note'">{{ $clicks >= 2 ? 'concise' : 'full' }}</text>
  <path v-if="$clicks < 3" :d="`M564 250 C 540 250, 548 ${[120, 156, 165][$clicks]}, 530 ${[120, 156, 165][$clicks]}`" :class="['dg-line', $clicks ? 'v' : 'g']" :marker-end="$clicks ? 'url(#arrv-23)' : 'url(#arrg-23)'"/>
  <g v-click="1">
    <text x="320" y="104" text-anchor="end" class="dg-b" :style="{ fill: $clicks > 1 ? '#8a88a3' : '#543edc' }">filtered, limited</text>
  </g>
  <g v-click="2">
    <text x="214" y="202" text-anchor="end" class="dg-serif" :style="{ fontSize: '34px', fill: $clicks === 2 ? '#543edc' : '#8a88a3' }">~⅓</text>
    <text x="320" y="198" text-anchor="end" class="dg-b" :style="{ fill: $clicks === 2 ? '#543edc' : '#8a88a3' }">of the tokens</text>
  </g>
  <g v-click="3">
    <rect x="572" y="60" width="280" height="70" rx="8" class="ix-tag"/><rect x="572" y="60" width="4" height="70" class="ix-bar" style="fill:#080635"/>
    <g transform="translate(602 95)" class="dg-line"><path d="M-6 -6 L0 0 L-6 6 M4 6 H12"/></g>
    <text x="628" y="90" class="dg-b" style="font-size:17px">code</text>
    <text x="628" y="112" class="dg-note">add up, sort, check</text>
    <path d="M712 186 V140" class="dg-line" marker-end="url(#arr-23)"/>
    <path d="M564 95 C 540 95, 548 168, 530 168" class="dg-line v" marker-end="url(#arrv-23)"/>
    <text x="320" y="262" text-anchor="end" class="dg-b dg-violet">the rows stay outside</text>
  </g>
</svg>

<p v-click="2" class="sm-src">Anthropic, Writing effective tools for agents, 2025</p>

<!--
Whatever a tool returns goes into the window, and it stays there for every later turn. Here is search_flights handing back everything it found, about two hundred options, and it fills the window.

[click] So shape what comes back. Filter it to what the step asked for, limit how much, and hand it over a page at a time. On the desk, the tool hands over one folder from the cabinet. In practice that is a setting on the tool: a filter, here no flights before 08:00 from the preferences, and a default limit, say twenty rows, with the next page when the agent asks for it. The shortlist is a different move: it shrinks a search result after it has landed, and a setting on the tool shapes the result before it lands. A setting is mechanical. A filter can drop the early flights, and only the model can pick the three that fit this traveller.

[click] Let the agent ask for a short form, too. In one provider's own example, a tool that could answer in a concise form used about a third of the tokens. A result that is still too big goes to a file, with only a reference in the window, as in shrinking the pile.

[click] Some work doesn't need the model at all: counting, adding up, sorting, checking a format. That goes in code. Code does it the same way every time, the rows stay outside, and only the answer comes in. One provider's guidance sums it up for every part of the context: keep it informative, yet tight. Pick your noisiest tool, look at what one call returns, and check how much of it the next step used. How tight is right for your agent, you can't know in advance.
-->
