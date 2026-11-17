---
layout: default
outline: 1
label: 'The problem'
clicks: 4
---

# Two questions the trip planner can't answer

<svg class="dg" viewBox="0 0 868 380">
  <g class="ix-pill"><rect x="784" y="0" width="84" height="24" rx="12"/><text x="826" y="16" text-anchor="middle">WHAT IF</text></g>
  <IxGlyph kind="agent" :x="44" :y="56" :s="1.6" />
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
  <g v-click="1">
    <IxGlyph kind="head" :x="44" :y="150" :s="1.8" />
    <text x="44" y="194" text-anchor="middle" class="dg-note">traveller</text>
    <g :class="{ 'ix-done': $clicks > 2 }">
      <rect x="90" y="122" width="400" height="56" rx="8" class="ix-tag"/><rect x="90" y="122" width="4" height="56" class="ix-bar"/>
      <text x="112" y="145" class="dg-b" style="font-size:17px">Can I travel to Japan</text>
      <text x="112" y="168" class="dg-b" style="font-size:17px">with my passport?</text>
      <rect x="90" y="186" width="400" height="52" rx="8" style="fill:#fff;stroke:#b4b2c6;stroke-width:1.5"/>
      <text x="112" y="208">It depends on your nationality.</text>
      <text x="112" y="229">Check the entry rules.</text>
      <text x="90" y="256" class="dg-note">a general guess, from training</text>
    </g>
  </g>
  <g v-click="2">
    <IxGlyph kind="doc" :tone="$clicks > 2 ? 'grey' : 'navy'" :x="578" :y="138" :s="1.5" />
    <IxGlyph kind="doc" :tone="$clicks > 2 ? 'grey' : 'navy'" :x="578" :y="184" :s="1.5" />
    <g :class="{ 'ix-done': $clicks > 2 }">
      <text x="604" y="144" class="dg-b" style="font-size:17px">passport</text>
      <text x="604" y="190" class="dg-b" style="font-size:17px">saved guide · entry rules</text>
    </g>
    <text x="556" y="230" class="dg-note">never seen in training</text>
  </g>
  <g v-click="3">
    <g :class="{ 'ix-done': $clicks > 3 }">
      <rect x="90" y="270" width="400" height="56" rx="8" class="ix-tag"/><rect x="90" y="270" width="4" height="56" class="ix-bar"/>
      <text x="112" y="293" class="dg-b" style="font-size:17px">Give me an itinerary that fits</text>
      <text x="112" y="316" class="dg-b" style="font-size:17px">my preferences from my past trips.</text>
      <text x="604" y="294" class="dg-b" style="font-size:17px">trip files of past trips</text>
    </g>
    <IxGlyph kind="doc" :tone="$clicks > 3 ? 'grey' : 'navy'" :x="578" :y="292" :s="1.5" />
    <text x="604" y="316" class="dg-note">never seen in training</text>
  </g>
  <g v-click="4">
    <rect x="90" y="342" width="214" height="30" rx="5" class="ix-tag"/><rect x="90" y="342" width="4" height="30" class="ix-bar"/>
    <text x="106" y="362" class="dg-b">Doesn't know your data</text>
    <rect x="318" y="342" width="164" height="30" rx="5" class="ix-tag"/><rect x="318" y="342" width="4" height="30" class="ix-bar"/>
    <text x="334" y="362" class="dg-b">Keeps no memory</text>
  </g>
</svg>

<!--
This is the trip planner as the MCP chapter left it. It keeps a shortlist and a trip file. It has the planning skill, with the budget check. It sends each search to a subagent. And it reaches five providers as MCP servers: flights, hotels, calendar, weather and maps. The trip planner is a what-if, as in the rest of the course.

[click] The traveller is thinking about a later trip, and asks: "Can I travel to Japan with my passport?" The model answers from what it learned in training and from what is in its window. Neither holds this traveller's passport, so the answer is a general guess: it depends on your nationality, check the entry rules. A wrong yes is expensive. The traveller is turned back at the border.

[click] The answer is in two of the traveller's own files: the passport, and a guide with the entry rules that the traveller saved. The model has never seen either. None of the providers holds them. The planning skill holds the procedure, and no papers.

[click] The second question is about the Lisbon trip: "Give me an itinerary that fits my preferences from my past trips." The instructions already say vegetarian and walks a lot. The past trips say more: which area the traveller liked, and what kind of hotel. The traveller has been to Lisbon before, and that trip left its trip file and its itinerary on disk. The trip file the agent writes for this trip joins them when the trip is over.

[click] Tags from the loop come back here. The model doesn't know your data. And it keeps no memory: the last trip was another conversation, and its trip file sits on disk, outside the window. The passport, the visa papers, the saved guides and the trip files of past trips together are the travel documents. They are private to the traveller, like a company's documents, and they grow with every trip. Training a model on them is slow, and they change after every trip. The simplest fix is to put all the travel documents in the window.
-->
