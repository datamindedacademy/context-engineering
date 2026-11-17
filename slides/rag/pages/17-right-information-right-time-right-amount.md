---
layout: default
outline: 17
label: 'Course close'
clicks: 3
---

# Right information, right time, right amount

<svg class="dg" viewBox="0 0 868 380">
  <IxGlyph kind="head" tone="grey" :x="44" :y="90" :s="1.8" />
  <text x="44" y="134" text-anchor="middle" class="dg-note">traveller</text>
  <g class="ix-done">
    <rect x="90" y="56" width="390" height="84" rx="8" class="ix-tag"/><rect x="90" y="56" width="4" height="84" class="ix-bar"/>
    <text x="112" y="90" class="dg-serif" style="font-size:20px">Plan a 4-day trip to Lisbon in May</text>
    <text x="112" y="120" class="dg-serif" style="font-size:20px">for two people, for at most 1,500 euro.</text>
  </g>
  <text x="0" y="200" class="dg-cap">REMEMBER</text>
  <g v-click="1">
    <g :class="{ 'ix-done': $clicks > 1 }">
      <text x="0" y="236" class="dg-violet" style="font-size:17px"><tspan class="dg-b">Right information:</tspan> what answers, from documents you trust.</text>
    </g>
  </g>
  <g v-click="2">
    <g :class="{ 'ix-done': $clicks > 2 }">
      <text x="0" y="276" class="dg-violet" style="font-size:17px"><tspan class="dg-b">Right time:</tspan> when the step needs it.</text>
    </g>
  </g>
  <g v-click="3">
    <text x="0" y="316" class="dg-violet" style="font-size:17px"><tspan class="dg-b">Right amount:</tspan> what the answer needs, no more.</text>
  </g>
  <rect x="550" y="40" width="280" height="300" rx="10" class="ix-card"/>
  <text x="572" y="70" class="dg-cap">ITINERARY</text>
  <text x="572" y="106" :class="{ 'dg-b': $clicks === 3 }" :style="{ fill: $clicks === 3 ? '#543edc' : '#8a88a3', transition: 'fill 0.4s' }">flights</text>
  <text x="572" y="138" :class="{ 'dg-b': $clicks === 1 || $clicks === 3 }" :style="{ fill: $clicks === 1 || $clicks === 3 ? '#543edc' : '#8a88a3', transition: 'fill 0.4s' }">hotel</text>
  <text x="572" y="170" style="fill:#8a88a3">day 1</text>
  <text x="572" y="202" style="fill:#8a88a3">day 2</text>
  <text x="572" y="234" style="fill:#8a88a3">day 3</text>
  <text x="572" y="266" style="fill:#8a88a3">day 4</text>
  <text x="572" y="320" style="fill:#8a88a3">total cost</text>
  <path d="M664 102 H724" class="dg-line" :class="{ g: $clicks !== 3, v: $clicks === 3 }"/>
  <text x="664" y="138" :class="{ 'dg-b': $clicks === 1 || $clicks === 3 }" :style="{ fill: $clicks === 1 || $clicks === 3 ? '#543edc' : '#8a88a3', transition: 'fill 0.4s' }">below the castle</text>
  <g class="dg-line g"><path d="M664 166 H696"/><path d="M664 198 H688"/><path d="M664 230 H704"/><path d="M664 262 H684"/></g>
  <path d="M572 290 H808" class="dg-line g"/>
  <text x="664" y="320" class="dg-b" :style="{ fill: $clicks === 3 ? '#543edc' : '#8a88a3', transition: 'fill 0.4s' }">within 1,500 euro</text>
  <g v-click="1">
    <rect x="372" y="150" width="170" height="22" rx="4" class="ix-tag"/>
    <text x="457" y="166" text-anchor="middle" class="dg-note" style="font-size:13px">trip file · last Lisbon trip</text>
    <path d="M542 161 L566 136" class="dg-line g"/>
  </g>
  <g v-click="2">
    <rect x="372" y="180" width="170" height="22" rx="4" :style="{ fill: $clicks === 2 ? '#ece9fc' : '#f3f3f7', transition: 'fill 0.4s' }"/>
    <text x="457" y="196" text-anchor="middle" class="dg-b" :style="{ fill: $clicks === 2 ? '#543edc' : '#8a88a3', fontSize: '13px' }">planning skill: search first</text>
    <path d="M542 191 L566 140" class="dg-line g"/>
  </g>
</svg>

<!--
The trip request comes back, in grey, next to its itinerary. Give an agent the right information, at the right time, in the right amount. When the course began, the trip planner could not fill this itinerary. Each chapter of the course filled one part of it. The shortlist and the trip file kept the 1,500 euro in view from the first search. The planning skill gave the procedure, and its budget check the total cost. Each search ran in a subagent and came back as a shortlist of three, out of about 200 options. The flights and the hotel came from the providers, as MCP servers. The area and the kind of hotel came from the trip files of past trips, through retrieval. The window the course started with is now built.

[click] Right information means the passages that answer, and only from documents that someone the traveller trusts added. The hotel row comes from the traveller's own trip file, with its source.

[click] Right time means loaded when the step needs it. The planning skill loaded when the trip request came in, and its new line searched the travel documents before the hotel search.

[click] Right amount means as much as the answer needs. Retrieval searched wide and passed on a few passages, never all the travel documents. Manus ends its article on context engineering with the thought that the agentic future will be built one context at a time (https://manus.im/blog/Context-Engineering-for-AI-Agents-Lessons-from-Building-Manus).
-->
