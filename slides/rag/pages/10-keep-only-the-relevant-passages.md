---
layout: default
outline: 10
label: 'Knob 3'
clicks: 4
---

# Keep only the relevant passages

<RagPipe :knob="3" small />

<svg class="dg" viewBox="0 0 868 380">
  <defs>
    <marker id="arr-r10" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#080635"/></marker>
    <marker id="arrv-r10" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#543edc"/></marker>
    <marker id="arrg-r10" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#b4b2c6"/></marker>
  </defs>
  <g class="dg-slab"><rect x="0" y="36" width="120" height="44" rx="8"/><text x="60" y="63" text-anchor="middle" class="dg-b">retriever</text></g>
  <path d="M120 58 H386" class="dg-line" marker-end="url(#arr-r10)"/>
  <g style="fill:#fff;stroke:#080635;stroke-width:1.5"><rect x="170" y="44" width="28" height="20" rx="3"/><rect x="175" y="49" width="28" height="20" rx="3"/><rect x="180" y="54" width="28" height="20" rx="3"/></g>
  <text x="194" y="96" text-anchor="middle" style="font-size:14px">passages</text>
  <IxGlyph kind="agent" :x="420" :y="58" :s="2.2" />
  <text x="420" y="18" text-anchor="middle" class="dg-b">generator</text>
  <g v-click="1">
    <g :class="{ 'dg-dim': $clicks > 1 }">
    <text x="0" y="134" :class="$clicks === 1 ? 'dg-cap dg-violet' : 'dg-cap'">RERANKING</text>
    <g style="fill:#efeef4;stroke:#b4b2c6;stroke-width:1"><rect v-for="i in 8" :key="i" x="0" :y="138 + i * 12" width="80" height="8" rx="2"/></g>
    <path d="M88 152 L118 172 M88 240 L118 222" class="dg-line g"/>
    <g :class="$clicks === 1 ? 'dg-slab-v' : 'dg-slab'">
      <rect x="124" y="160" width="170" height="24" rx="5"/><text x="132" y="177" style="font-size:14px">passport · current</text>
      <rect x="124" y="190" width="170" height="24" rx="5"/><text x="132" y="207" style="font-size:13px">saved guide · entry rules</text>
    </g>
    <rect x="124" y="232" width="170" height="24" rx="5" style="fill:#fff;stroke:#b4b2c6;stroke-width:1.5"/>
    <text x="132" y="249" style="font-size:14px;fill:#8a88a3">passport · old</text>
    <path d="M120 223 H294" class="dg-line g dash" style="stroke-width:1.5"/>
    <text x="0" y="278" class="dg-note">reads the question and</text>
    <text x="0" y="296" class="dg-note">each passage together</text>
    <text x="0" y="330" class="dg-serif" :style="{ fill: $clicks === 1 ? '#543edc' : '#8a88a3', transition: 'fill 0.4s' }">2.9% → 1.9%</text>
    <text x="150" y="328" class="dg-note">failed retrievals</text>
    </g>
  </g>
  <g v-click="2">
    <g :class="{ 'dg-dim': $clicks > 2 }">
    <text x="300" y="134" :class="$clicks === 2 ? 'dg-cap dg-violet' : 'dg-cap'">COMPRESSION</text>
    <rect x="300" y="146" width="276" height="120" rx="6" style="fill:#fff;stroke:#b4b2c6;stroke-width:1.5"/>
    <text x="314" y="167" class="dg-b" style="font-size:14px">trip file · last Lisbon trip</text>
    <g style="fill:#e4e3ec"><rect x="314" y="178" width="240" height="6" rx="3"/><rect x="314" y="190" width="200" height="6" rx="3"/><rect x="314" y="228" width="230" height="6" rx="3"/><rect x="314" y="240" width="180" height="6" rx="3"/><rect x="314" y="252" width="214" height="6" rx="3"/></g>
    <rect x="306" y="200" width="264" height="22" rx="3" :style="{ fill: $clicks === 2 ? '#ece9fc' : '#efeef4', transition: 'fill 0.4s' }"/>
    <text x="314" y="216" class="dg-b" style="font-size:14px" :style="{ fill: $clicks === 2 ? '#543edc' : '#080635', transition: 'fill 0.4s' }">We loved the area below the castle.</text>
    </g>
  </g>
  <g v-click="3">
    <text x="614" y="134" :class="$clicks === 3 ? 'dg-cap dg-violet' : 'dg-cap'">CORRECTIVE RETRIEVAL</text>
    <rect x="614" y="150" width="210" height="28" rx="5" style="fill:#fff;stroke:#b4b2c6;stroke-width:1.5"/>
    <text x="630" y="169" style="font-size:14px;fill:#8a88a3">saved guide · tram routes</text>
    <circle cx="614" cy="150" r="11" :style="{ fill: $clicks === 3 ? '#543edc' : '#b4b2c6', stroke: '#fff', strokeWidth: 2, transition: 'fill 0.4s' }"/><path d="M609 145 L619 155 M619 145 L609 155" style="stroke:#fff;stroke-width:2.2;stroke-linecap:round"/>
    <path d="M824 164 H850 V114 H60 V86" class="dg-line dash" :class="$clicks === 3 ? 'v' : 'g'" :marker-end="$clicks === 3 ? 'url(#arrv-r10)' : 'url(#arrg-r10)'"/>
    <text x="300" y="106" class="dg-note">every grade low: search again</text>
  </g>
  <g v-click="4">
    <text x="868" y="316" text-anchor="end" class="dg-serif dg-violet" style="font-size:28px">Search wide, pass on few.</text>
  </g>
</svg>

<p v-click="1" class="sm-src">Anthropic, Introducing Contextual Retrieval, 2024<span v-click="3"> · Yan et al., Corrective Retrieval Augmented Generation, 2024</span></p>

<!--
Knob three decides which passages from that list earn a place in the window.

[click] Reranking orders the candidates against the question. A fast search returns many candidates, say 150, and a reranker keeps the best 20. An embedding is made before the question exists. A reranker reads the question and each passage together, so it ranks more accurately, and it is slower. Even without the date field, the reranker catches the old passport. The current passport rises to the top, and the old one falls. The librarian now reads each card next to the request before she lays it down. In the model provider's test, reranking took failed retrievals from 2.9 to 1.9 in a hundred.

[click] Compression keeps only the part of a passage that answers. The trip file of the last Lisbon trip is long, and one line in it matters: we loved the area below the castle. Only that line goes on, as if marked with a highlighter.

[click] Corrective retrieval grades each passage before it goes on. The search for the entry rules also brought back a saved guide on tram routes. It gets a low grade and goes out. When every passage gets a low grade, the pipeline searches again, or searches somewhere else (https://arxiv.org/abs/2401.15884).

[click] How many passages to pass on is a budget decision. In the provider's test, the top 20 held the right passage more often than the top 10 or the top 5. That test counted failed retrievals and did not score the answers, and a fuller window lowers quality. So search wide, pass on few, and measure the number on your own questions. Knob three moves the trade-off between the two goals: the wide search finds the answer more often, and only a few passages reach the window. Source: https://www.anthropic.com/news/contextual-retrieval Each of the three knobs of the retriever added one step to the same published test.
-->
