---
layout: default
outline: 9
label: 'Scripts'
clicks: 2
---

# The total is wrong

<svg class="dg" viewBox="0 0 868 380">
  <text x="40" y="30" class="dg-note">first trip</text>
  <g class="ix-done">
    <rect x="40" y="40" width="280" height="300" rx="10" class="ix-card"/>
    <text x="62" y="70" class="dg-cap">ITINERARY</text>
    <text x="62" y="106">flights</text><text x="62" y="138">hotel</text><text x="62" y="170">day 1</text>
    <text x="62" y="202">day 2</text><text x="62" y="234">day 3</text><text x="62" y="266">day 4</text>
    <text x="62" y="320">total cost</text>
  </g>
  <text x="154" y="320" :class="$clicks >= 2 ? 'dg-b dg-violet' : ''" :style="{ fill: $clicks >= 2 ? '#543edc' : '#8a88a3', transition: 'fill 0.4s' }">within 1,500 euro</text>
  <path d="M62 290 H298" class="dg-line g"/>
  <g class="dg-line g"><path d="M154 102 H238"/><path d="M154 134 H280"/><path d="M154 166 H199"/><path d="M154 198 H188"/><path d="M154 230 H210"/><path d="M154 262 H182"/></g>
  <path v-for="(b, i) in [{ y: 102, l: 84, dx: 276 }, { y: 134, l: 126, dx: 360 }, { y: 166, l: 45, dx: 486 }, { y: 198, l: 34, dx: 531 }, { y: 230, l: 56, dx: 565 }, { y: 262, l: 28, dx: 621 }]" :key="b.y" :d="`M154 ${b.y} h${b.l}`" :style="{ fill: 'none', stroke: $clicks >= 2 ? '#b4b2c6' : '#543edc', strokeWidth: $clicks >= 1 ? 12 : 2, opacity: $clicks >= 1 ? 1 : 0, transform: $clicks >= 1 ? `translate(${b.dx + i * 4}px, ${150 - b.y}px)` : 'none', transition: 'transform 0.9s, stroke-width 0.9s, opacity 0.3s, stroke 0.4s' }"/>
  <g v-click="1">
    <text x="430" y="128" class="dg-b" style="font-size:17px" :style="{ fill: $clicks >= 2 ? '#8a88a3' : '#543edc' }">the total cost of the itinerary</text>
  </g>
  <g v-click="2">
    <path d="M300 316 C 380 316, 380 236, 424 236" class="dg-line v dash"/>
    <path d="M430 236 H710" style="fill:none;stroke:#543edc;stroke-width:12"/>
    <text x="430" y="214" class="dg-b dg-violet" style="font-size:17px">the total the model wrote</text>
    <text x="430" y="270" class="dg-note">token by token, without adding up</text>
  </g>
</svg>

<!--
On the first trip, the costs step was only words in the trip request: add up the costs. So the model did the sum itself. This is that itinerary, the one that came back as asked, in grey: every row has a cost, and the total says within the 1,500 euro. The bars stand for the costs; there are no amounts.

[click] Put the costs of the rows end to end, and you get the total cost of the itinerary.

[click] Now look at the total the model wrote. It is shorter. The model did not add anything up. It wrote the total the way it writes everything else, one token after the next, like adding up a long receipt in your head. So a step that is only described in words, in a trip request or in a skill, is still done by the model, and nothing checks the result. If the real total is higher, the itinerary may be over the 1,500 euro, and nothing tells you.
-->
