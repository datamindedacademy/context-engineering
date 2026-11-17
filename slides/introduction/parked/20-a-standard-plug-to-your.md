---
layout: default
outline: 20
label: 'Keep it lean'
clicks: 4
---

# A standard plug to your systems

<svg class="dg" viewBox="0 0 868 380">
  <defs>
    <marker id="arrg-20" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#b4b2c6"/></marker>
    <marker id="arrv-20" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#543edc"/></marker>
  </defs>
  <IxGlyph kind="agent" tone="grey" :x="38" :y="180" :s="1.8" />
  <text x="38" y="230" text-anchor="middle" class="dg-note">model</text>
  <path d="M52 158 C 60 116, 84 104, 108 104" class="dg-line g" marker-end="url(#arrg-20)"/>
  <path d="M108 252 C 80 252, 62 236, 58 204" class="dg-line g" marker-end="url(#arrg-20)"/>
  <rect x="116" y="80" width="166" height="190" rx="14" class="dg-frame"/>
  <text x="116" y="68" class="dg-cap" style="fill:#8a88a3">HARNESS</text>
  <g class="dg-slab-s">
    <rect x="130" y="100" width="138" height="36" rx="6"/><text x="199" y="123" text-anchor="middle">search</text>
    <rect x="130" y="157" width="138" height="36" rx="6"/><text x="199" y="180" text-anchor="middle">read a file</text>
    <rect x="130" y="214" width="138" height="36" rx="6"/><text x="199" y="237" text-anchor="middle">run a query</text>
  </g>
  <g v-click="1">
    <g class="dg-slab">
      <rect x="660" y="84" width="196" height="52" rx="8"/>
      <rect x="660" y="154" width="196" height="52" rx="8"/>
      <rect x="660" y="224" width="196" height="52" rx="8"/>
    </g>
    <g style="fill:none;stroke:#080635;stroke-width:2;stroke-linecap:round;stroke-linejoin:round">
      <path d="M680 103 L673 110 L680 117 M694 103 L701 110 L694 117"/>
      <rect x="675" y="171" width="24" height="18" rx="3"/><path d="M680 178 H694 M680 183 H689"/>
      <ellipse cx="687" cy="243" rx="10" ry="4"/><path d="M677 243 V257 A10 4 0 0 0 697 257 V243 M677 250 A10 4 0 0 0 697 250"/>
    </g>
    <text x="712" y="115">code repository</text>
    <text x="712" y="185">ticket tracker</text>
    <text x="712" y="255">database</text>
  </g>
  <g v-click="2">
    <path d="M284 180 C 380 180, 380 110, 450 110 M504 110 H658 M284 180 H450 M504 180 H658 M284 180 C 380 180, 380 250, 450 250 M504 250 H658" class="dg-line g"/>
    <g v-for="y in [110, 180, 250]" :key="y" style="fill:#fff;stroke:#080635;stroke-width:2;stroke-linejoin:round">
      <rect x="452" :y="y - 13" width="28" height="26" rx="5"/>
      <path :d="`M480 ${y - 6} H490 M480 ${y + 6} H490`" style="fill:none"/>
      <rect x="492" :y="y - 15" width="10" height="30" rx="2"/>
    </g>
    <text x="477" y="80" text-anchor="middle" class="dg-b dg-violet" style="font-size:17px">MCP</text>
  </g>
  <g v-click="3">
    <g v-for="y in [110, 180, 250]" :key="y">
      <path :d="`M290 180 C 380 180, 380 ${y}, 448 ${y}`" class="dg-line v" marker-start="url(#arrv-20)" marker-end="url(#arrv-20)"/>
      <path :d="`M506 ${y} H654`" class="dg-line v" marker-start="url(#arrv-20)" marker-end="url(#arrv-20)"/>
    </g>
    <g transform="translate(700 324)">
      <rect width="160" height="38" rx="19" style="fill:#ece9fc"/>
      <path d="M14 19 H42" class="dg-line v" marker-end="url(#arrv-20)"/>
      <rect x="46" y="8" width="18" height="22" rx="3" style="fill:#fff;stroke:#080635;stroke-width:1.5"/>
      <text x="74" y="24" class="dg-b dg-violet">brings in</text>
    </g>
  </g>
  <g v-click="4">
    <g v-for="y in [110, 180, 250]" :key="y" class="dg-slab">
      <rect x="522" :y="y - 30" width="34" height="14" rx="3"/>
      <rect x="562" :y="y - 30" width="34" height="14" rx="3"/>
      <rect x="602" :y="y - 30" width="34" height="14" rx="3"/>
    </g>
    <text x="579" y="72" text-anchor="middle" class="dg-note">tools</text>
    <rect x="300" y="282" width="60" height="90" rx="6" class="dg-window"/>
    <g class="dg-slab"><rect x="308" y="350" width="44" height="14" rx="2"/><rect x="308" y="332" width="44" height="14" rx="2"/><rect x="308" y="314" width="44" height="14" rx="2"/></g>
    <text x="374" y="322" class="dg-note">each list sits in the window</text>
    <text x="374" y="342" class="dg-note">from the start</text>
  </g>
</svg>

<!--
Remember two of the model's characteristics: it can't act, and it doesn't know your data. The facts live in your systems.

[click] The code repository, the ticket tracker, the database. The tools in our loop don't build themselves: behind "run a query" sits code someone wrote for one particular database. Every system needs its own tools, built again for every agent that wants to use it.

[click] MCP, the Model Context Protocol, is an open standard for exactly that. A system offers its tools through one standard plug, and any agent can plug in. Like a power socket: you build the connector once.

[click] Now the loop can reach in: look up a ticket, read the repository, run a query. This brings in what the task needs.

[click] And the price, which you have already seen: every plug adds its tools to the list that sits in the window from the start. Ten systems, ten lists. The MCP chapter measures that. Not everything the agent needs lives in a system with tools, though. A lot of it is in documents, far too many to read.
-->
