---
layout: default
outline: 1
label: 'What the agent sees'
clicks: 3
---

# A trip request

<svg class="dg" viewBox="0 0 868 380">
  <defs>
    <marker id="arrv-01" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#543edc"/></marker>
  </defs>
  <g class="ix-pill"><rect x="784" y="0" width="84" height="24" rx="12"/><text x="826" y="16" text-anchor="middle">WHAT IF</text></g>
  <IxGlyph kind="head" :x="44" :y="110" :s="1.8" />
  <text x="44" y="154" text-anchor="middle" class="dg-note">traveller</text>
  <g :class="{ 'ix-done': $clicks > 0 }">
    <rect x="90" y="76" width="390" height="84" rx="8" class="ix-tag"/><rect x="90" y="76" width="4" height="84" class="ix-bar"/>
    <text x="112" y="110" class="dg-serif" style="font-size:20px">Plan a 4-day trip to Lisbon in May</text>
    <text x="112" y="140" class="dg-serif" style="font-size:20px">for two people, for at most 1,500 euro.</text>
  </g>
  <g v-click="1">
    <g transform="translate(603 40) scale(0.94) translate(-550 -40)">
      <rect x="550" y="40" width="280" height="300" rx="10" class="ix-card"/>
      <text x="572" y="70" :class="$clicks === 1 ? 'dg-cap dg-violet' : 'dg-cap'">ITINERARY</text>
      <g>
        <text x="572" y="106">flights</text><text x="572" y="138">hotel</text><text x="572" y="170">day 1</text>
        <text x="572" y="202">day 2</text><text x="572" y="234">day 3</text><text x="572" y="266">day 4</text>
        <text x="572" y="320">total cost</text>
      </g>
      <path d="M572 290 H808" class="dg-line g"/>
      <g class="dg-line g dash">
        <path d="M664 102 H790"/><path d="M664 134 H790"/><path d="M664 166 H790"/><path d="M664 198 H790"/>
        <path d="M664 230 H790"/><path d="M664 262 H790"/><path d="M664 316 H790"/>
      </g>
    </g>
  </g>
  <g v-click="2">
    <text x="90" y="208" :class="$clicks === 2 ? 'dg-cap dg-violet' : 'dg-cap'">MUST FIT</text>
    <g :class="{ 'ix-done': $clicks > 2 }">
      <rect x="90" y="222" width="104" height="32" rx="5" class="ix-tag"/><rect x="90" y="222" width="4" height="32" class="ix-bar"/>
      <text x="106" y="243" class="dg-b">the dates</text>
      <rect x="206" y="222" width="142" height="32" rx="5" class="ix-tag"/><rect x="206" y="222" width="4" height="32" class="ix-bar"/>
      <text x="222" y="243" class="dg-b">the 1,500 euro</text>
      <rect x="360" y="222" width="120" height="32" rx="5" class="ix-tag"/><rect x="360" y="222" width="4" height="32" class="ix-bar"/>
      <text x="376" y="243" class="dg-b">preferences</text>
      <text x="90" y="284" class="dg-note">no flights before 08:00 · vegetarian · walks a lot</text>
    </g>
  </g>
  <g v-click="3">
    <path d="M486 118 H512" class="dg-line v" marker-end="url(#arrv-01)"/>
    <IxGlyph kind="agent" :x="543" :y="118" :s="2.2" />
    <path d="M572 118 H598" class="dg-line v" marker-end="url(#arrv-01)"/>
    <text x="543" y="172" text-anchor="middle" class="dg-b dg-violet">trip planner</text>
    <text x="543" y="192" text-anchor="middle" class="dg-note">the agent</text>
  </g>
</svg>

<!--
This is the agent we follow through the whole course: a trip planner. It is a made-up example, a what-if built to show each idea, and nobody measured it. The traveller is the person who uses it, and you are the people who build it. The traveller types one message, the trip request: plan a 4-day trip to Lisbon in May for two people, for at most 1,500 euro.

[click] What must come back is an itinerary: the flights, the hotel, a plan for each day, and the total cost. Right now it is empty. You have all planned a trip, so you can all judge the answer without knowing anything about agents.

[click] The itinerary has to fit three things: the dates, the 1,500 euro, and the traveller's preferences. Preferences are the facts about the traveller that hold for every trip: no flights before 08:00, vegetarian, walks a lot. The traveller doesn't repeat them in every trip request. You, the builder, give them to the agent once.

[click] Between the trip request and the itinerary sits the agent, the trip planner. It reads the trip request, searches for flights and hotels, reads what the searches return, and then writes the itinerary. In each chapter of the course this agent fails in a new way and gets one new capability to repair it. Inside, the agent is a model that runs in a loop.
-->
