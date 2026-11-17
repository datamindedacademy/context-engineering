---
layout: default
outline: 8
label: 'Knob 1'
clicks: 4
---

# Make the documents easy to search

<RagPipe :knob="1" small />

<svg class="dg" viewBox="0 0 868 380">
  <defs>
    <marker id="arr-r8" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#080635"/></marker>
  </defs>
  <g transform="translate(0 -8)">
  <g v-click="1">
    <g :class="{ 'dg-dim': $clicks > 1 }">
      <text x="0" y="86" :class="$clicks === 1 ? 'dg-cap dg-violet' : 'dg-cap'">CHUNKING</text>
      <rect x="0" y="100" width="58" height="100" rx="4" style="fill:#fff;stroke:#b4b2c6;stroke-width:1.5"/>
      <g style="fill:#e4e3ec"><rect x="8" y="110" width="42" height="5" rx="2"/><rect x="8" y="120" width="34" height="5" rx="2"/><rect x="8" y="141" width="42" height="5" rx="2"/><rect x="8" y="151" width="38" height="5" rx="2"/><rect x="8" y="172" width="42" height="5" rx="2"/><rect x="8" y="182" width="30" height="5" rx="2"/></g>
      <path d="M-6 133 H64 M-6 164 H64" class="dg-line v dash" style="stroke-width:1.5"/>
      <rect x="76" y="134" width="262" height="30" rx="5" style="fill:#fff;stroke:#b4b2c6;stroke-width:1.5"/><rect x="76" y="134" width="4" height="30" style="fill:#543edc"/>
      <text x="90" y="154" style="font-size:14px">We loved the area below the castle.</text>
      <text x="76" y="196" class="dg-serif dg-violet" style="font-size:22px">Which city? Which trip?</text>
    </g>
  </g>
  <g v-click="2">
    <g :class="{ 'dg-dim': $clicks > 2 }">
      <text x="448" y="86" :class="$clicks === 2 ? 'dg-cap dg-violet' : 'dg-cap'">CONTEXT PER CHUNK</text>
      <rect x="448" y="100" width="348" height="54" rx="5" style="fill:#fff;stroke:#b4b2c6;stroke-width:1.5"/><rect x="448" y="100" width="4" height="54" style="fill:#543edc"/>
      <text x="462" y="121" class="dg-b dg-violet" style="font-size:14px">From the trip file of the last Lisbon trip:</text>
      <text x="462" y="143" style="font-size:14px">We loved the area below the castle.</text>
      <text x="448" y="188" class="dg-serif dg-violet">5.7% → 3.7%</text>
      <text x="448" y="210" class="dg-note">failed retrievals (right passage not in top 20)</text>
    </g>
  </g>
  </g>
  <g transform="translate(0 -18)">
  <g v-click="3">
    <g :class="{ 'dg-dim': $clicks > 3 }">
      <text x="0" y="234" :class="$clicks === 3 ? 'dg-cap dg-violet' : 'dg-cap'">INDEXING</text>
      <text x="92" y="234" class="dg-note">once, when the traveller adds a document</text>
      <g class="dg-slab">
        <rect x="0" y="246" width="72" height="34" rx="6"/><text x="36" y="268" text-anchor="middle">chunk</text>
        <rect x="96" y="246" width="72" height="34" rx="6"/><text x="132" y="268" text-anchor="middle">embed</text>
        <rect x="192" y="246" width="72" height="34" rx="6"/><text x="228" y="268" text-anchor="middle">store</text>
      </g>
      <path d="M72 263 H90" class="dg-line" marker-end="url(#arr-r8)"/><path d="M168 263 H186" class="dg-line" marker-end="url(#arr-r8)"/>
      <g style="fill:#f3f3f7;stroke:#b4b2c6;stroke-width:1.2"><rect x="150" y="288" width="62" height="24" rx="4"/><rect x="218" y="288" width="48" height="24" rx="4"/></g>
      <rect x="272" y="288" width="48" height="24" rx="4" :style="{ fill: $clicks === 3 ? '#ece9fc' : '#f3f3f7', stroke: $clicks === 3 ? '#543edc' : '#b4b2c6', strokeWidth: 1.2 }"/>
      <text x="181" y="305" text-anchor="middle" class="dg-note">source</text>
      <text x="242" y="305" text-anchor="middle" class="dg-note">type</text>
      <text x="296" y="305" text-anchor="middle" class="dg-b" :style="{ fill: $clicks === 3 ? '#543edc' : '#8a88a3', fontSize: '14px' }">date</text>
      <path d="M296 312 V331 H196" class="dg-line" :class="$clicks === 3 ? 'v' : 'g'" style="stroke-width:1.5"/>
      <rect x="0" y="318" width="196" height="26" rx="5" style="fill:#fff;stroke:#080635;stroke-width:1.5"/>
      <text x="12" y="336" style="font-size:14px">passport · <tspan class="dg-b">replaced 2024</tspan></text>
    </g>
  </g>
  <g v-click="4">
    <g transform="translate(0 12)">
    <text x="448" y="234" class="dg-cap dg-violet">KNOWLEDGE GRAPH</text>
    <g class="dg-line g"><path d="M570 265 H662"/><path d="M509 278 L548 312"/><path d="M628 312 L688 278"/></g>
    <g style="fill:#fff;stroke:#080635;stroke-width:1.5">
      <rect x="448" y="252" width="122" height="26" rx="5"/><rect x="662" y="252" width="70" height="26" rx="5"/>
      <rect x="488" y="312" width="140" height="26" rx="5"/>
    </g>
    <text x="509" y="270" text-anchor="middle" style="font-size:14px">last Lisbon trip</text>
    <text x="697" y="270" text-anchor="middle" style="font-size:14px">Lisbon</text>
    <text x="558" y="330" text-anchor="middle" style="font-size:14px">below the castle</text>
    <text x="616" y="259" text-anchor="middle" class="dg-note">in</text>
    <text x="668" y="306" class="dg-note">in</text>
    <text x="522" y="306" text-anchor="end" class="dg-note">liked</text>
    </g>
  </g>
  </g>
</svg>

<p v-click="2" class="sm-src">Anthropic, Introducing Contextual Retrieval, 2024</p>

<!--
How you cut, label, index and link the travel documents decides what the retriever can find.

[click] Chunking cuts each document into chunks. Here is the trip file of the last Lisbon trip, cut into index cards. One card reads: we loved the area below the castle. Which city? Which trip? The card does not say, so a question about Lisbon may never find it. Chunk size is a trade-off: a card that is too small cuts a fact in two, and a card that is too big holds two topics and blurs its embedding.

[click] Context per chunk repairs the castle card. Before indexing, a model writes 50 to 100 tokens that place the chunk in its document, and that text is embedded with the chunk: from the trip file of the last Lisbon trip. It is the trip and the year, written on every index card. A failed retrieval is a question whose right passage is not in the top 20 results. In the model provider's test, this step took failed retrievals from 5.7 to 3.7 in a hundred (https://www.anthropic.com/news/contextual-retrieval).

[click] Indexing runs once for each document, when the traveller adds it: the trip file and the itinerary after every trip, the new passport after a renewal. Whatever is indexed can reach the window, so indexing is also where the second goal is kept: in the trip planner, only the traveller adds documents. Each chunk goes through the embedding model and into a store, with fields such as source, type and date. The same embedding model must embed the documents and the questions. The date field marks the old passport as replaced in 2024. A search can then filter on that field and leave out passages marked replaced. An approximate index keeps the search fast over millions of chunks.

[click] A knowledge graph stores things and the links between them: the last Lisbon trip was in Lisbon, the area below the castle is in Lisbon, and on that trip the traveller liked the area. A question with several steps, like the itinerary question, can follow those links, as you would follow string between cards pinned to a board. The documents are ready. The question is the next thing to work on, because the traveller's words rarely say what the search should look for.
-->
