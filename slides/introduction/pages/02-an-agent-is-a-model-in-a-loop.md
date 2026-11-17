---
layout: default
outline: 2
label: 'What the agent sees'
clicks: 4
---

# An agent is a model in a loop

<svg class="dg" viewBox="0 0 868 380">
  <defs>
    <marker id="arr-02" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#080635"/></marker>
    <marker id="arrv-02" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#543edc"/></marker>
  </defs>
  <IxGlyph kind="head" :x="50" :y="190" :s="2" />
  <text x="50" y="242" text-anchor="middle" class="dg-note">traveller</text>
  <g class="ix-done" transform="translate(0 262) scale(0.62) translate(-90 -76)">
    <rect x="90" y="76" width="390" height="84" rx="8" class="ix-tag"/><rect x="90" y="76" width="4" height="84" class="ix-bar"/>
    <text x="112" y="110" class="dg-serif" style="font-size:20px">Plan a 4-day trip to Lisbon in May</text>
    <text x="112" y="140" class="dg-serif" style="font-size:20px">for two people, for at most 1,500 euro.</text>
  </g>
  <path d="M88 178 H276" class="dg-line" marker-end="url(#arr-02)"/>
  <text x="182" y="164" text-anchor="middle">trip request</text>
  <path d="M276 204 H88" class="dg-line" marker-end="url(#arr-02)"/>
  <text x="182" y="228" text-anchor="middle">itinerary</text>
  <IxGlyph kind="agent" :x="332" :y="190" :s="2.6" />
  <text x="332" y="250" text-anchor="middle" class="dg-b">model</text>
  <g v-click="1">
    <path d="M362 160 C 424 70, 546 66, 606 120" class="dg-line" :style="{ stroke: $clicks === 3 ? '#543edc' : '#080635' }" :marker-end="$clicks === 3 ? 'url(#arrv-02)' : 'url(#arr-02)'"/>
    <text x="484" y="68" text-anchor="middle">asks for a tool</text>
    <g class="dg-slab">
      <rect x="642" y="122" width="186" height="44" rx="8"/><text x="735" y="149" text-anchor="middle">search_flights</text>
      <rect x="642" y="214" width="186" height="44" rx="8"/><text x="735" y="241" text-anchor="middle">search_hotels</text>
    </g>
    <rect x="620" y="84" width="230" height="212" rx="16" class="dg-frame"/>
    <text x="620" y="70" class="dg-cap" style="fill:#080635">HARNESS</text>
    <text x="704" y="70" class="dg-note">runs the tools</text>
    <g :class="{ 'ix-done': $clicks > 1 }">
      <rect x="290" y="50" width="100" height="30" rx="5" class="ix-tag"/><rect x="290" y="50" width="4" height="30" class="ix-bar"/>
      <text x="306" y="70" class="dg-b">Can't act</text>
    </g>
  </g>
  <g v-click="2">
    <path d="M606 262 C 546 322, 424 318, 362 222" class="dg-line" :style="{ stroke: $clicks === 3 ? '#543edc' : '#080635' }" :marker-end="$clicks === 3 ? 'url(#arrv-02)' : 'url(#arr-02)'"/>
    <text x="484" y="272" text-anchor="middle">tool result</text>
    <g :class="{ 'ix-done': $clicks > 2 }">
      <rect x="448" y="336" width="214" height="30" rx="5" class="ix-tag"/><rect x="448" y="336" width="4" height="30" class="ix-bar"/>
      <text x="464" y="356" class="dg-b">Doesn't know your data</text>
      <rect x="678" y="336" width="146" height="30" rx="5" class="ix-tag"/><rect x="678" y="336" width="4" height="30" class="ix-bar"/>
      <text x="694" y="356" class="dg-b">Frozen in time</text>
    </g>
  </g>
  <g v-click="3">
    <rect x="264" y="30" width="598" height="290" rx="20" :style="{ fill: 'none', stroke: $clicks === 3 ? '#543edc' : '#b4b2c6', strokeWidth: 2, strokeDasharray: '8 6', transition: 'stroke 0.4s' }"/>
    <text x="264" y="20" class="dg-cap" :class="{ 'dg-violet': $clicks === 3 }">TRIP PLANNER</text>
    <text x="400" y="20" class="dg-note">the agent</text>
    <text x="488" y="186" text-anchor="middle" class="dg-serif" :style="{ fill: $clicks === 3 ? '#543edc' : '#8a88a3' }">again</text>
    <text x="488" y="214" text-anchor="middle" class="dg-serif" :style="{ fill: $clicks === 3 ? '#543edc' : '#8a88a3' }">and again</text>
  </g>
  <g v-click="4">
    <rect x="268" y="336" width="164" height="30" rx="5" class="ix-tag"/><rect x="268" y="336" width="4" height="30" class="ix-bar"/>
    <text x="284" y="356" class="dg-b">Keeps no memory</text>
  </g>
</svg>

<!--
Start with the part you know from any chat assistant: the traveller sends the trip request, and the model answers with an itinerary. The model is the component at the centre of everything you will build. It has four characteristics, and each one explains a piece of the loop. [speaker: credit the talk these four come from, if you want to]

[click] First, it can't act. On its own it only writes text: it can describe a flight search, but it can't run one. So it asks for a tool. It writes a short request in a fixed format: which tool, with what input. A tool is an action the model can ask for. The trip planner has two, search_flights and search_hotels. The model never touches your systems itself. The program around the model, the harness, runs the tool. It works like an order form: the model fills in the form, the harness carries out the errand, and the reply comes back as text. You write the harness, or you pick one that someone else wrote. It calls the model, runs the tools the model asks for, and keeps the record of everything so far.

[click] Second and third, it doesn't know your data, and it is frozen in time. It was trained once, on text up to a certain date, and then it stopped. It never saw your company's documents, tables or code, and it never saw today's flights or today's prices. The tool result brings back what the model could not know. It comes back as text, and the harness puts that text in front of the model, after the trip request. That text is all the model gets.

[click] Then the harness calls the model again, with the tool result in front of it, and the model decides on the next step: another tool, or the itinerary. Each pass is one round of the loop. For the trip planner, the rounds go like this: ask for search_flights, read the flights, ask for search_hotels, read the hotels, and when it has what it needs, write the itinerary. A longer task can take dozens of rounds. The model and the harness, running this loop, together are the agent: here, the trip planner.

[click] Fourth, it keeps no memory. Every conversation starts from a blank page. Next week the model will not know this traveller, the flights it picked for them, or that they never fly before 08:00, unless someone puts that in front of it again. This chapter comes back to it: the agent learns to write its decisions to a file, so the next conversation can read them. Later in the course, the agent searches those files as past trips. Inside one task, the model keeps nothing either. From one round of the loop to the next, the harness has to give it everything again.
-->
