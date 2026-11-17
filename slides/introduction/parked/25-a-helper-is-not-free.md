---
layout: default
outline: 25
label: 'Keep it lean'
clicks: 3
---

# A subagent is not free

<svg class="dg" viewBox="0 0 868 380">
  <defs>
    <marker id="arrg-25" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#b4b2c6"/></marker>
    <marker id="arr-25" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#080635"/></marker>
    <marker id="arrv-25" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#543edc"/></marker>
  </defs>
  <IxGlyph kind="agent" tone="grey" :x="9" :y="22" :s="0.75" />
  <text x="24" y="27" class="dg-cap" style="fill:#8a88a3">MAIN AGENT</text>
  <rect x="0" y="38" width="290" height="44" rx="10" class="dg-window" style="stroke:#b4b2c6"/>
  <path d="M14 60 H276" class="dg-line g"/>
  <circle v-for="x in [39, 102, 165, 228]" :key="x" :cx="x" cy="60" r="6" fill="#b4b2c6"/>
  <path d="M102 66 V122" class="dg-line g dash" marker-end="url(#arrg-25)"/>
  <rect x="70" y="130" width="180" height="168" rx="10" class="dg-window" style="stroke:#b4b2c6"/>
  <path d="M252 200 C 300 190, 290 110, 172 70" class="dg-line g" marker-end="url(#arrg-25)"/>
  <g :class="$clicks >= 1 ? 'dg-slab-s' : 'dg-slab-v'"><rect x="82" y="252" width="156" height="34" rx="5"/><text x="160" y="274" text-anchor="middle">the brief</text><rect x="82" y="212" width="156" height="34" rx="5"/><text x="160" y="234" text-anchor="middle">its tools</text><rect x="82" y="142" width="156" height="64" rx="5"/><text x="160" y="179" text-anchor="middle">what it reads</text></g>
  <text x="160" y="320" text-anchor="middle" class="dg-cap" style="fill:#8a88a3">SUBAGENT</text>
  <text x="160" y="342" text-anchor="middle" class="dg-note">starts from empty</text>
  <g v-click="1"><g :class="{ 'ix-done': $clicks > 1 }">
    <text x="440" y="66" text-anchor="end" class="dg-b">one agent</text>
    <rect x="456" y="50" width="38" height="22" rx="4" :style="{ fill: $clicks > 1 ? '#b4b2c6' : '#080635', transition: 'fill 0.4s' }"/>
    <text x="440" y="114" text-anchor="end" class="dg-b">with subagents</text>
    <rect x="456" y="98" width="380" height="22" rx="4" :style="{ fill: $clicks > 1 ? '#f3f3f7' : '#ece9fc', stroke: $clicks > 1 ? '#e4e3ec' : '#cacdf9', strokeWidth: 1.5, transition: 'all 0.4s' }"/>
    <rect x="456" y="98" width="114" height="22" rx="4" :style="{ fill: $clicks > 1 ? '#b4b2c6' : '#543edc', transition: 'fill 0.4s' }"/>
    <text x="582" y="114" class="dg-b dg-violet">3–10× the tokens</text>
  </g></g>
  <g v-click="2"><g :class="{ 'ix-done': $clicks > 2 }">
    <rect x="340" y="140" width="130" height="70" rx="10" class="dg-window" :style="{ stroke: $clicks > 2 ? '#b4b2c6' : '#080635' }"/>
    <IxGlyph kind="agent" :tone="$clicks > 2 ? 'grey' : 'navy'" :x="405" :y="160" :s="0.9" />
    <g :class="$clicks > 2 ? 'dg-slab-s' : 'dg-slab'"><rect x="352" y="176" width="106" height="24" rx="5"/><text x="405" y="193" text-anchor="middle">brief</text></g>
    <path d="M500 134 V214" class="dg-line g dash"/>
    <rect x="530" y="140" width="130" height="70" rx="10" class="dg-window" :style="{ stroke: $clicks > 2 ? '#b4b2c6' : '#080635' }"/>
    <IxGlyph kind="agent" :tone="$clicks > 2 ? 'grey' : 'navy'" :x="595" :y="160" :s="0.9" />
    <g :class="$clicks > 2 ? 'dg-slab-s' : 'dg-slab'"><rect x="542" y="176" width="106" height="24" rx="5"/><text x="595" y="193" text-anchor="middle">brief</text></g>
    <text x="684" y="170" class="dg-b dg-violet">knows only</text>
    <text x="684" y="190" class="dg-b dg-violet">its brief</text>
    <g :class="$clicks > 2 ? 'dg-slab-s' : 'dg-slab-v'"><rect x="355" y="222" width="100" height="26" rx="5"/><text x="405" y="240" text-anchor="middle">decides A</text><rect x="545" y="222" width="100" height="26" rx="5"/><text x="595" y="240" text-anchor="middle">decides B</text></g>
    <path d="M492 227 L508 243 M508 227 L492 243" class="dg-line g" style="stroke-width:3"/>
    <text x="500" y="266" text-anchor="middle" class="dg-note">don't fit</text>
  </g></g>
  <g v-click="3">
    <text x="340" y="306" class="dg-b">read, search, explore</text>
    <path d="M530 301 H604" class="dg-line v" marker-end="url(#arrv-25)"/>
    <IxGlyph kind="agent" tone="violet" :x="626" :y="301" :s="1" />
    <text x="648" y="306" class="dg-b dg-violet">hand off</text>
    <text x="340" y="356" class="dg-b">decide, write</text>
    <path d="M460 351 C 500 318, 570 318, 604 346" class="dg-line" marker-end="url(#arr-25)"/>
    <path d="M610 351 H700" class="dg-line"/>
    <circle v-for="x in [622, 655, 688]" :key="x" :cx="x" cy="351" r="5" fill="#080635"/>
    <text x="716" y="356" class="dg-b">keep</text>
  </g>
</svg>

<!--
Each subagent starts from an empty window and has to build up its own context: the brief, its tools, everything it reads.

[click] So in total you pay more. One provider's guidance: setups with several agents typically use three to ten times the tokens of a single agent on the same task. [speaker: confirm this is the research you meant by "you end up paying more"; the other published figure is about fifteen times the tokens of a chat]

[click] And a subagent knows only its brief. For a side task that is fine. But split the main line itself over several agents, and each one decides without knowing what the others decided. One team that builds coding agents put it sharply: actions carry implicit decisions, and conflicting decisions carry bad results.

[click] The rule of thumb the builders have converged on: reading can be handed off; deciding and writing stay in one place. So: side tasks out, main line in. And if the side task is simple, does it need the biggest model?
-->
