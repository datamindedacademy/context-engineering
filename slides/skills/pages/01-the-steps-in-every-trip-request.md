---
layout: default
outline: 1
label: 'The problem'
clicks: 4
---

# The steps, in every trip request

<svg class="dg" viewBox="0 0 868 380">
  <g class="ix-pill"><rect x="784" y="0" width="84" height="24" rx="12"/><text x="826" y="16" text-anchor="middle">WHAT IF</text></g>
  <IxGlyph kind="head" :x="22" :y="60" :s="1.5" />
  <text x="22" y="96" text-anchor="middle" class="dg-note">traveller</text>
  <g class="ix-done">
    <rect x="52" y="34" width="348" height="62" rx="8" class="ix-tag"/><rect x="52" y="34" width="4" height="62" class="ix-bar"/>
    <text x="70" y="60" class="dg-serif" style="font-size:17px">Plan a 4-day trip to Lisbon in May</text>
    <text x="70" y="84" class="dg-serif" style="font-size:17px">for two people, for at most 1,500 euro.</text>
  </g>
  <g v-click="1">
    <g :class="{ 'ix-done': $clicks > 1 }">
      <rect x="52" y="96" width="348" height="74" :style="{ fill: $clicks > 1 ? '#f3f3f7' : '#ece9fc', transition: 'fill 0.4s' }"/>
      <text x="70" y="118" class="dg-violet" style="font-size:14px">Steps: flights first, then a hotel near the plan,</text>
      <text x="70" y="138" class="dg-violet" style="font-size:14px">one plan per day, add up the costs.</text>
      <text x="70" y="158" class="dg-violet" style="font-size:14px">Format: a table per day, the total at the bottom.</text>
    </g>
  </g>
  <g v-click="2">
    <text x="412" y="48" class="dg-note">first trip</text>
    <g transform="translate(412 60) scale(0.8)">
      <rect x="0" y="0" width="280" height="300" rx="10" class="ix-card"/>
      <g :class="{ 'ix-done': $clicks > 2 }">
        <text x="22" y="30" :class="$clicks === 2 ? 'dg-cap dg-violet' : 'dg-cap'">ITINERARY</text>
        <text x="22" y="66">flights</text><text x="22" y="98">hotel</text><text x="22" y="130">day 1</text>
        <text x="22" y="162">day 2</text><text x="22" y="194">day 3</text><text x="22" y="226">day 4</text>
        <text x="22" y="280">total cost</text>
        <text x="114" y="280" class="dg-b">within 1,500 euro</text>
      </g>
      <path d="M22 250 H258" class="dg-line g"/>
      <g class="dg-line" :class="{ g: $clicks > 2 }"><path d="M114 62 H174"/><path d="M114 94 H204"/><path d="M114 126 H146"/><path d="M114 158 H138"/><path d="M114 190 H154"/><path d="M114 222 H134"/></g>
    </g>
  </g>
  <g v-click="3">
    <g class="ix-done">
      <rect x="52" y="200" width="348" height="34" rx="8" class="ix-tag"/><rect x="52" y="200" width="4" height="34" class="ix-bar"/>
      <text x="70" y="223" class="dg-serif" style="font-size:17px">Plan a 4-day trip to Lisbon in May …</text>
    </g>
    <g :class="{ 'ix-done': $clicks > 3 }">
      <rect x="52" y="234" width="348" height="74" :style="{ fill: $clicks > 3 ? '#f3f3f7' : '#ece9fc', transition: 'fill 0.4s' }"/>
      <text x="70" y="256" class="dg-violet" style="font-size:14px">Steps: flights, then a hotel close to the sights,</text>
      <text x="70" y="276" class="dg-violet" style="font-size:14px">a day-by-day plan, costs at the end.</text>
      <text x="70" y="296" class="dg-violet" style="font-size:14px">Format: one list for the whole trip.</text>
    </g>
  </g>
  <g v-click="4">
    <text x="644" y="48" class="dg-note">next trip</text>
    <g transform="translate(644 60) scale(0.8)">
      <rect x="0" y="0" width="280" height="300" rx="10" class="ix-card"/>
      <text x="22" y="30" class="dg-cap dg-violet">ITINERARY</text>
      <text x="22" y="66">hotel</text><text x="22" y="98">flights</text><text x="22" y="130">days 1 to 4</text>
      <text x="22" y="280">total cost</text>
      <path d="M22 250 H258" class="dg-line g"/>
      <g class="dg-line"><path d="M114 62 H204"/><path d="M114 94 H174"/><path d="M114 126 H246"/></g>
      <path d="M114 276 H160" class="dg-line v dash"/>
      <text x="172" y="280" class="dg-b dg-violet">no total</text>
    </g>
    <text x="644" y="330" class="dg-b dg-violet" style="font-size:16px">a different itinerary</text>
  </g>
</svg>

<!--
The traveller has one trip request: plan a 4-day trip to Lisbon in May for two people, for at most 1,500 euro. The trip planner is still a made-up example. It can search flights and hotels, keeps a shortlist after each search, and writes its decisions to the trip file, trip.md, with a file tool.

[click] The traveller wants the agent to plan the same way every time: flights first, then a hotel near the plan, one plan per day, then add up the costs. And they want the itinerary in one format: a table per day, with the total at the bottom. So they type all of that under the trip request. These fixed steps and the format are the planning procedure.

[click] The agent follows what it reads, and the itinerary comes back as asked: a table per day, with the total cost at the bottom.

[click] For the next trip, the traveller types the procedure again, from memory. The words come out a little different: a hotel close to the sights, costs at the end, one list for the whole trip.

[click] The agent follows these words too, so this itinerary comes out different: the hotel first, the four days in one list, and no total. Every trip request carries its own version of the procedure, and every version gives its own itinerary. It is like writing the same page out by hand for every trip, a little different each time. In this example the traveller also builds the trip planner. So the first fix is to write the procedure once, in the instructions.
-->
