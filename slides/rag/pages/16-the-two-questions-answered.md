---
layout: default
outline: 16
label: 'In the agent'
clicks: 2
---

# The two questions, answered

<svg class="dg" viewBox="0 0 868 380">
  <IxGlyph kind="agent" tone="grey" :x="44" :y="56" :s="1.6" />
  <text x="44" y="98" text-anchor="middle" class="dg-note">trip planner</text>
  <g class="ix-done">
    <rect x="96" y="40" width="190" height="30" rx="5" class="ix-tag"/><rect x="96" y="40" width="4" height="30" class="ix-bar"/>
    <text x="112" y="60" class="dg-b">shortlist · trip file</text>
    <rect x="296" y="40" width="130" height="30" rx="5" class="ix-tag"/><rect x="296" y="40" width="4" height="30" class="ix-bar"/>
    <text x="312" y="60" class="dg-b">planning skill</text>
    <rect x="436" y="40" width="102" height="30" rx="5" class="ix-tag"/><rect x="436" y="40" width="4" height="30" class="ix-bar"/>
    <text x="452" y="60" class="dg-b">subagents</text>
    <rect x="548" y="40" width="124" height="30" rx="5" class="ix-tag"/><rect x="548" y="40" width="4" height="30" class="ix-bar"/>
    <text x="564" y="60" class="dg-b">MCP servers</text>
  </g>
  <rect x="96" y="78" width="226" height="30" rx="5" class="ix-tag"/><rect x="96" y="78" width="4" height="30" :style="{ fill: $clicks ? '#080635' : '#543edc', transition: 'fill 0.4s' }"/>
  <text x="112" y="98" class="dg-b" :style="{ fill: $clicks ? '#080635' : '#543edc', transition: 'fill 0.4s' }">search_travel_documents</text>
  <IxGlyph kind="head" tone="grey" :x="44" :y="150" :s="1.8" />
  <text x="44" y="194" text-anchor="middle" class="dg-note">traveller</text>
  <g class="ix-done">
    <rect x="90" y="122" width="400" height="56" rx="8" class="ix-tag"/><rect x="90" y="122" width="4" height="56" class="ix-bar"/>
    <text x="112" y="145" class="dg-b" style="font-size:17px">Can I travel to Japan</text>
    <text x="112" y="168" class="dg-b" style="font-size:17px">with my passport?</text>
    <rect x="90" y="270" width="400" height="56" rx="8" class="ix-tag"/><rect x="90" y="270" width="4" height="56" class="ix-bar"/>
    <text x="112" y="293" class="dg-b" style="font-size:17px">Give me an itinerary that fits</text>
    <text x="112" y="316" class="dg-b" style="font-size:17px">my preferences from my past trips.</text>
  </g>
  <g v-click="1">
    <rect x="90" y="186" width="410" height="76" rx="8" style="fill:#fff;stroke:#b4b2c6;stroke-width:1.5"/>
    <g :style="{ fill: $clicks > 1 ? '#080635' : '#543edc', transition: 'fill 0.4s' }">
      <text x="104" y="207" class="dg-b" style="fill:inherit">Yes. Your passport is valid until March 2031.</text>
      <text x="104" y="228" class="dg-b" style="fill:inherit">The guide asks for three months after you leave.</text>
    </g>
    <g style="fill:#f3f3f7;stroke:#b4b2c6;stroke-width:1.2"><rect x="104" y="236" width="128" height="20" rx="4"/><rect x="240" y="236" width="168" height="20" rx="4"/></g>
    <text x="168" y="250" text-anchor="middle" class="dg-note" style="font-size:13px">passport · current</text>
    <text x="324" y="250" text-anchor="middle" class="dg-note" style="font-size:13px">saved guide · entry rules</text>
  </g>
  <g v-click="2">
    <path d="M490 298 C 540 298, 560 158, 616 158" class="dg-line v" style="stroke-width:1.5"/>
    <g transform="translate(606 84) scale(0.8)">
      <rect x="0" y="0" width="280" height="300" rx="10" class="ix-card"/>
      <text x="22" y="30" class="dg-cap" style="font-size:16px">ITINERARY</text>
      <text x="22" y="66" style="font-size:16px">flights</text><text x="22" y="98" class="dg-b dg-violet" style="font-size:16px">hotel</text>
      <text x="22" y="130" style="font-size:16px">day 1</text><text x="22" y="162" style="font-size:16px">day 2</text>
      <text x="22" y="194" style="font-size:16px">day 3</text><text x="22" y="226" style="font-size:16px">day 4</text>
      <text x="22" y="280" style="font-size:16px">total cost</text>
      <path d="M22 250 H258" class="dg-line g"/>
      <text x="114" y="98" class="dg-b dg-violet" style="font-size:16px">below the castle</text>
      <g class="dg-line"><path d="M114 62 H174"/><path d="M114 126 H146"/><path d="M114 158 H138"/><path d="M114 190 H154"/><path d="M114 222 H134"/><path d="M114 276 H160"/></g>
    </g>
    <rect x="606" y="332" width="224" height="24" rx="4" class="ix-tag"/><rect x="606" y="332" width="4" height="24" class="ix-bar"/>
    <text x="620" y="349" class="dg-note">trip file · last Lisbon trip</text>
  </g>
</svg>

<!--
The two questions come back, in grey, with the trip planner and its kit. The kit has one new tool: search_travel_documents.

[click] The visa question gets its answer: yes, the passport is valid until March 2031, and the saved guide asks for three months after the day you leave. The answer names its two sources, the current passport and the saved guide. The old passport stayed out. Three knobs could each stop it: the date field, the reranker and the check on the draft.

[click] The itinerary question ran as a chain of searches and one hotel search. The hotel row now says below the castle, with its source, the trip file of the last Lisbon trip. Both goals hold: each answer is current and has a source, and each source is a document the traveller added. This shows what the method should do; nobody measured it. With the hotel row filled, the itinerary has no empty row left.
-->
