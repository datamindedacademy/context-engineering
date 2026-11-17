---
layout: default
outline: 16
label: 'Four moves'
clicks: 4
---

# Your own data, just in time

<svg class="dg" viewBox="0 0 868 380">
  <defs>
    <marker id="arrv-16" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#543edc"/></marker>
    <marker id="arrg-16" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#b4b2c6"/></marker>
  </defs>
  <text x="0" y="16" class="dg-cap" :class="{ 'dg-violet': $clicks === 0 }">GOAL</text>
  <text x="0" y="40" class="dg-b" style="font-size:17px">Use the traveller's own documents</text>
  <text x="434" y="36" text-anchor="middle" class="dg-cap">CONTEXT WINDOW</text>
  <rect x="344" y="50" width="180" height="232" rx="12" class="dg-window" style="stroke:#b4b2c6"/>
  <g class="dg-slab-s"><rect x="356" y="244" width="156" height="28" rx="5"/><text x="434" y="263" text-anchor="middle">instructions</text><rect x="356" y="212" width="156" height="28" rx="5"/><text x="434" y="231" text-anchor="middle">tool list</text><rect x="356" y="184" width="156" height="24" rx="5"/><text x="434" y="201" text-anchor="middle">question</text></g>
  <IxGlyph v-for="d in [[104, 214], [140, 214], [176, 214], [104, 252], [140, 252], [176, 252]]" :key="d.join()" kind="doc" tone="grey" :x="d[0]" :y="d[1]" :s="1.2" />
  <IxGlyph v-for="x in [140, 176]" :key="x" kind="doc" :tone="$clicks === 3 ? 'violet' : 'grey'" :x="x" :y="176" :s="1.2" />
  <IxGlyph kind="doc" tone="grey" :x="104" :y="176" :s="1.2" />
  <text x="140" y="304" text-anchor="middle" class="dg-b" style="font-size:17px;fill:#8a88a3">your documents</text>
  <g v-click="1">
    <path d="M200 214 H332" class="dg-line g dash" marker-end="url(#arrg-16)"/>
    <path d="M254 200 L282 228 M282 200 L254 228" class="dg-line g" style="stroke-width:3"/>
    <text x="268" y="252" text-anchor="middle" class="dg-note">too much</text>
  </g>
  <g v-click="2">
    <path d="M338 168 H204" :class="$clicks === 2 ? 'dg-line v dash' : 'dg-line g dash'" :marker-end="$clicks === 2 ? 'url(#arrv-16)' : 'url(#arrg-16)'"/>
    <g :class="$clicks === 2 ? 'dg-slab-v' : 'dg-slab-s'"><rect x="356" y="158" width="156" height="22" rx="5"/><text x="434" y="174" text-anchor="middle">search</text></g>
    <text x="548" y="174" class="dg-b" :style="{ fill: $clicks === 2 ? '#543edc' : '#8a88a3', fontSize: '17px' }">a step needs something</text>
  </g>
  <g v-click="3">
    <path d="M182 156 C 214 88, 290 102, 334 102" :class="$clicks === 3 ? 'dg-line v' : 'dg-line g'" :marker-end="$clicks === 3 ? 'url(#arrv-16)' : 'url(#arrg-16)'"/>
    <text x="250" y="76" text-anchor="middle" class="dg-b" :style="{ fill: $clicks === 3 ? '#543edc' : '#8a88a3' }">only what matches</text>
    <g :class="$clicks === 3 ? 'dg-slab-v' : 'dg-slab-s'"><rect x="356" y="132" width="156" height="20" rx="4"/><text x="434" y="146.5" text-anchor="middle" style="font-size:13px">matching piece</text><rect x="356" y="108" width="156" height="20" rx="4"/><text x="434" y="122.5" text-anchor="middle" style="font-size:13px">matching piece</text></g>
    <text x="434" y="308" text-anchor="middle" class="dg-cap" :class="{ 'dg-violet': $clicks === 3 }">RESULT</text>
    <text x="434" y="332" text-anchor="middle" class="dg-b" :style="{ fill: $clicks === 3 ? '#543edc' : '#080635', fontSize: '17px' }">Only what a step needs comes in</text>
  </g>
  <g v-click="4">
    <text x="548" y="226" class="dg-b dg-violet" style="font-size:17px">It must know where to look,</text>
    <text x="548" y="250" class="dg-b dg-violet" style="font-size:17px">and when</text>
  </g>
</svg>

<!--
Loading it just in time fills a gap. The model doesn't know your data, and its training stopped at some date. For the trip planner, your data is the traveller's own travel documents: passport and visa papers, saved guides, and the trip files and itineraries of past trips. The goal is to let the agent use them, and it can only use what is in the window.

[click] Putting all of them in up front fills the window, and more to read gives worse answers.

[click] Instead, when a step in the task needs something, the agent calls a tool to look for it. Sometimes it knows where to look, like a file path. Often it doesn't, so it searches the documents.

[click] Only the few pieces that match come into the window, at the step that needs them, and the rest stays outside. On the desk, this is the filing cabinet next to it: a folder comes out only when the job needs it, and the desk stays far from full. One model provider describes agents that keep lightweight identifiers, like file paths, stored queries and web links, and use them to load data into the window at runtime. Later in the course you will meet one way to do this when the documents are many.

[click] In return, the agent has to know where the data is, and when to look. The same provider warns that without proper guidance, an agent can fail to identify key information. The labels on the drawers handle that, and they come in the last part of this chapter. This move brings things in. The other three deal with what piles up.
-->
