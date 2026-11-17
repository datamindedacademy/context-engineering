---
layout: default
outline: 9
label: 'Knob 2'
clicks: 3
---

# Search in the right direction

<RagPipe :knob="2" small />

<svg class="dg" viewBox="0 0 868 380">
  <defs>
    <marker id="arr-r9" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#080635"/></marker>
    <marker id="arrv-r9" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#543edc"/></marker>
  </defs>
  <rect x="0" y="150" width="230" height="56" rx="8" style="fill:#fff;stroke:#b4b2c6;stroke-width:1.5"/>
  <text x="16" y="173" class="dg-b">Can I travel to Japan</text>
  <text x="16" y="194" class="dg-b">with my passport?</text>
  <path d="M230 178 H554" class="dg-line" marker-end="url(#arr-r9)" :style="{ opacity: $clicks > 0 ? 0 : 1, transition: 'opacity 0.4s' }"/>
  <g class="dg-slab"><rect x="560" y="76" width="300" height="166" rx="10"/></g>
  <text x="576" y="102" class="dg-b">retriever</text>
  <g v-click="1">
    <text x="270" y="102" :class="$clicks === 1 ? 'dg-cap dg-violet' : 'dg-cap'">QUERY REWRITING</text>
    <path d="M230 178 C 252 178, 248 130, 268 130 M230 178 C 252 178, 248 226, 268 226" class="dg-line" :class="{ v: $clicks === 1 }"/>
    <g :class="$clicks === 1 ? 'dg-slab-v' : 'dg-slab'">
      <rect x="270" y="116" width="252" height="28" rx="6"/><text x="284" y="135" style="font-size:14px">current passport, date of expiry</text>
      <rect x="270" y="212" width="180" height="28" rx="6"/><text x="284" y="231" style="font-size:14px">entry rules for Japan</text>
    </g>
  </g>
  <g v-click="2">
    <text x="500" y="182" text-anchor="middle" :class="$clicks === 2 ? 'dg-cap dg-violet' : 'dg-cap'">ROUTING</text>
    <IxGlyph kind="doc" :x="604" :y="134" :s="1.4" />
    <IxGlyph kind="doc" tone="grey" :x="604" :y="174" :s="1.4" />
    <IxGlyph kind="doc" :x="604" :y="214" :s="1.4" />
    <text x="628" y="139" class="dg-b">identity papers</text>
    <text x="628" y="179" style="fill:#8a88a3">past trips</text>
    <text x="628" y="219" class="dg-b">saved guides</text>
    <text x="560" y="264" class="dg-note">or a provider, over MCP</text>
    <path d="M522 130 C 552 130, 560 134, 584 134" class="dg-line" :class="{ v: $clicks === 2 }" :marker-end="$clicks === 2 ? 'url(#arrv-r9)' : 'url(#arr-r9)'"/>
    <path d="M450 226 C 520 226, 540 214, 584 214" class="dg-line" :class="{ v: $clicks === 2 }" :marker-end="$clicks === 2 ? 'url(#arrv-r9)' : 'url(#arr-r9)'"/>
  </g>
  <g v-click="3">
    <text x="270" y="276" class="dg-cap dg-violet">HYBRID SEARCH</text>
    <g class="dg-slab-v">
      <rect x="270" y="286" width="150" height="24" rx="5"/><text x="345" y="303" text-anchor="middle" style="font-size:14px">by meaning</text>
      <rect x="270" y="316" width="150" height="24" rx="5"/><text x="345" y="333" text-anchor="middle" style="font-size:14px">by exact words</text>
    </g>
    <path d="M420 298 C 450 298, 450 313, 480 313 M420 328 C 450 328, 450 313, 480 313" class="dg-line v"/>
    <g style="fill:#ece9fc;stroke:#543edc;stroke-width:1.2"><rect x="484" y="292" width="70" height="9" rx="2"/><rect x="484" y="304" width="70" height="9" rx="2"/><rect x="484" y="316" width="70" height="9" rx="2"/><rect x="484" y="328" width="70" height="9" rx="2"/></g>
    <text x="576" y="318" class="dg-note">a passport number,</text>
    <text x="576" y="338" class="dg-note">a country name</text>
    <text x="0" y="306" class="dg-serif dg-violet">3.7% → 2.9%</text>
    <text x="0" y="328" class="dg-note">failed retrievals</text>
  </g>
</svg>

<p v-click="3" class="sm-src">Anthropic, Introducing Contextual Retrieval, 2024</p>

<!--
Knob two works on the question before the search. Here it is the visa question.

[click] Query rewriting turns the question into what to look for. The model rewrites the visa question as two searches: the date of expiry of the current passport, and the entry rules for Japan. The itinerary question splits too, into what the traveller liked on past trips and the hotels in that area. The second search needs the area from the first, and a fixed pipeline runs both at once, so that chain waits for the agent.

[click] Routing sends each search to the right source. The passport search goes to the identity papers, and the entry rules to the saved guides; the past trips stay out of it. A search for hotels open now goes to the hotels provider over MCP. The librarian does both jobs: she turns the request into the words of the catalogue, and walks to the right drawer.

[click] Hybrid search runs two searches at once and merges the lists. One searches by meaning. The other, keyword search, scores a passage by the rare words it shares with the question, which helps with a passport number or a country name. In the space, a shared word put the passport-control line far away; for an exact term, the shared word is the useful part. In the model provider's test, adding keyword search took failed retrievals from 3.7 to 2.9 in a hundred (https://www.anthropic.com/news/contextual-retrieval). The search now returns a long list, longer than the model should read.
-->
