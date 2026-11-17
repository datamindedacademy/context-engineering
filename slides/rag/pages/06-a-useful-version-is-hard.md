---
layout: default
outline: 6
label: 'The core idea'
clicks: 2
---

# A useful version is hard

<div style="position: relative">
<svg class="dg" viewBox="0 0 868 380">
  <g :class="{ 'ix-done': $clicks > 0 }">
    <rect x="0" y="206" width="340" height="32" rx="6" class="ix-tag"/><rect x="0" y="206" width="4" height="32" class="ix-bar"/>
    <text x="18" y="227" class="dg-b">Can I travel to Japan with my passport?</text>
    <rect x="0" y="246" width="320" height="24" rx="4" :style="{ fill: '#fff', stroke: $clicks > 0 ? '#b4b2c6' : '#543edc', strokeWidth: 2 }"/>
    <text x="12" y="263" style="font-size:14px">passport · Date of expiry 02 JUN 2024</text>
    <g :style="{ fill: '#fff', stroke: $clicks > 0 ? '#b4b2c6' : '#080635', strokeWidth: 1.5 }">
      <rect x="0" y="276" width="320" height="24" rx="4"/><rect x="0" y="306" width="320" height="24" rx="4"/>
    </g>
    <text x="12" y="293" style="font-size:14px">saved guide · entry rules</text>
    <text x="12" y="323" style="font-size:14px">visa · earlier trip</text>
    <rect x="0" y="338" width="320" height="32" rx="6" style="fill:#fff;stroke:#b4b2c6;stroke-width:1.5"/>
    <text x="14" y="359" class="dg-b">Your passport expired in 2024.</text>
  </g>
  <g v-click="1">
    <g :class="{ 'ix-done': $clicks > 1 }">
      <rect x="388" y="206" width="312" height="50" rx="6" class="ix-tag"/><rect x="388" y="206" width="4" height="50" class="ix-bar"/>
      <text x="406" y="226" class="dg-b">Give me an itinerary that fits</text>
      <text x="406" y="246" class="dg-b">my preferences from my past trips.</text>
      <text x="388" y="280" class="dg-note">one search</text>
      <g :style="{ fill: '#fff', stroke: $clicks > 1 ? '#b4b2c6' : '#080635', strokeWidth: 1.5 }">
        <rect x="388" y="290" width="186" height="22" rx="4"/><rect x="388" y="318" width="186" height="22" rx="4"/><rect x="388" y="346" width="186" height="22" rx="4"/>
      </g>
      <text x="400" y="306" style="font-size:14px">the area below the castle</text>
      <text x="400" y="334" style="font-size:14px">small family hotel</text>
      <text x="400" y="362" style="font-size:14px">too many hills</text>
      <rect x="588" y="270" width="280" height="92" rx="10" class="ix-card"/>
      <text x="610" y="300" class="dg-cap">ITINERARY</text>
      <text x="610" y="336">hotel</text>
      <path d="M702 332 H828" class="dg-line g dash"/>
    </g>
  </g>
  <g v-click="2">
    <text x="0" y="12" class="dg-cap dg-violet">TWO CHALLENGES</text>
  </g>
</svg>
<div style="position: absolute; left: 228px; top: 0; width: 640px"><RagPipe grey bare :halves="$clicks >= 2 ? 'violet' : false" /></div>
</div>

<!--
The pipeline comes back in grey. The visa question gets three passages back: the old passport first, then the entry rules and the visa papers. The generator does what the passages say: your passport expired in 2024. The near miss of the Introduction now comes out of a search: a passage on the right subject that gives the wrong answer.

[click] The itinerary question needs several lookups in a row: what the traveller liked on past trips, in which area, and which hotels are there now. The plain pipeline searches once and hands the generator three good passages. Nothing turns them into a hotel that exists now, and the generator cannot ask for a second search. The itinerary stays empty.

[click] The two questions fail in two places. The visa question failed in the search, because the retriever brought back the wrong passport. The itinerary failed after the search: the generator had good passages and could do nothing more with them. So the pipeline has two challenges: the retriever must find the most relevant passages, and the generator must make good use of them. The plain pipeline is the generalist librarian: every request gets one lookup, done the same way, whether it is a quick fact or a question with several steps. A specialist knows the collection, chains lookups and decides where to look next. Later in this chapter the trip planner becomes that specialist. The pipeline has five places where you can act on these two challenges.
-->
