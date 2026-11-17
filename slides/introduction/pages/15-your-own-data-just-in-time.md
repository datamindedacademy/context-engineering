---
layout: default
outline: 15
label: 'Four strategies'
clicks: 4
---

# Your own data, just in time

<svg class="dg" viewBox="0 0 868 380">
  <defs>
    <marker id="arrv-16" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#543edc"/></marker>
    <marker id="arrg-16" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#b4b2c6"/></marker>
  </defs>
  <text x="434" y="36" text-anchor="middle" class="dg-cap">CONTEXT WINDOW</text>
  <rect x="344" y="50" width="180" height="232" rx="12" class="dg-window" style="stroke:#b4b2c6"/>
  <g class="dg-slab-s"><rect x="356" y="244" width="156" height="28" rx="5"/><text x="434" y="263" text-anchor="middle">instructions</text><rect x="356" y="212" width="156" height="28" rx="5"/><text x="434" y="231" text-anchor="middle">tool list</text><rect x="356" y="184" width="156" height="24" rx="5"/><text x="434" y="201" text-anchor="middle">question</text></g>
  <IxGlyph v-for="d in [[104, 214], [140, 214], [176, 214], [104, 252], [140, 252], [176, 252]]" :key="d.join()" kind="doc" :x="d[0]" :y="d[1]" :s="1.2" />
  <IxGlyph v-for="x in [140, 176]" :key="x" kind="doc" :tone="$clicks >= 3 ? 'violet' : 'navy'" :x="x" :y="176" :s="1.2" />
  <IxGlyph kind="doc" :x="104" :y="176" :s="1.2" />
  <text x="140" y="304" text-anchor="middle" class="dg-b" style="font-size:17px">your documents</text>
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
  </g>
  <g v-click="4">
    <text x="548" y="226" class="dg-b dg-violet" style="font-size:17px">It has to know the data is there,</text>
    <text x="548" y="250" class="dg-b dg-violet" style="font-size:17px">and when to look</text>
  </g>
</svg>

<!--
Remember two characteristics of the model from the very start: it doesn't know your data, and it is frozen in time. Your documents, your tables, how your team does things, anything that happened after its training: it can only use that if you bring it into the window. That is what using your own context means. The question is how.

[click] All of it, up front? That is the pile we just spent a whole part on: too much.

[click] Instead, a step in the task needs something, and the agent calls a tool to look for it. Sometimes it knows where to look, like a file path. Often it doesn't, so it searches your documents.

[click] And only the few pieces that match come into the window, right then. That is the move: just in time. One model provider describes agents that keep lightweight identifiers, like file paths, stored queries and web links, and use them to load data into the window at runtime. Like a filing cabinet next to the desk: a folder comes out only when the job needs it, and the desk stays far from full. You will meet the best-known way to do this, searching your documents, in the RAG chapter.

[click] The price: the agent has to know that the data is there, and when to look. The same provider warns that without proper guidance, an agent can fail to identify key information. That is what the labels on the drawers are for, and they are the subject of the last part of this chapter. That move brings things in. The other three deal with what piles up.
-->
