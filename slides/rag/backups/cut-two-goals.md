---
layout: default
outline: 3
label: 'The problem'
clicks: 2
---

# Two goals

<svg class="dg" viewBox="0 0 868 380">
  <defs>
    <marker id="arr-r3" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#080635"/></marker>
    <marker id="arrg-r3" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#b4b2c6"/></marker>
  </defs>
  <text x="434" y="28" text-anchor="middle" class="dg-cap">GOAL</text>
  <g :class="{ 'ix-done': $clicks > 0 }">
    <IxGlyph kind="doc" :tone="$clicks > 0 ? 'grey' : 'navy'" :x="210" :y="124" :s="3.2" />
    <circle cx="240" cy="156" r="15" :style="{ fill: $clicks > 0 ? '#b4b2c6' : '#543edc', stroke: '#fff', strokeWidth: 3, transition: 'fill 0.4s' }"/>
    <path d="M233 156 L238 161 L248 150" style="fill:none;stroke:#fff;stroke-width:3;stroke-linecap:round;stroke-linejoin:round"/>
    <rect x="236" y="70" width="64" height="24" rx="4" style="fill:#f3f3f7;stroke:#b4b2c6;stroke-width:1.2"/>
    <text x="268" y="87" text-anchor="middle" class="dg-note">source</text>
    <text x="210" y="216" text-anchor="middle" class="dg-b" style="font-size:19px">The correct information</text>
    <text x="210" y="240" text-anchor="middle" class="dg-note">the current passport</text>
  </g>
  <g v-click="1">
    <g :class="{ 'ix-done': $clicks > 1 }">
      <g transform="translate(650 124)">
        <rect x="-5" y="-60" width="10" height="120" rx="3" :style="{ fill: $clicks > 1 ? '#b4b2c6' : '#080635', transition: 'fill 0.4s' }"/>
        <IxGlyph kind="doc" :tone="$clicks > 1 ? 'grey' : 'navy'" :x="-110" :y="-28" :s="1.6" />
        <path d="M-84 -28 H96" class="dg-line" :class="{ g: $clicks > 1 }" :marker-end="$clicks > 1 ? 'url(#arrg-r3)' : 'url(#arr-r3)'"/>
        <IxGlyph kind="doc" tone="grey" :x="-110" :y="30" :s="1.6" />
        <path d="M-84 30 H-14" class="dg-line g" marker-end="url(#arrg-r3)"/>
        <text x="-136" y="-23" text-anchor="end" class="dg-note">someone you trust</text>
        <text x="-136" y="35" text-anchor="end" class="dg-note">a stranger</text>
      </g>
      <text x="650" y="216" text-anchor="middle" class="dg-b" style="font-size:19px">Only the approved information</text>
      <text x="650" y="240" text-anchor="middle" class="dg-note">documents someone you trust added</text>
    </g>
  </g>
  <g v-click="2">
    <text x="434" y="292" text-anchor="middle" class="dg-cap">TRADE-OFF</text>
    <text x="434" y="326" text-anchor="middle" class="dg-serif dg-violet">A wider search finds more,</text>
    <text x="434" y="358" text-anchor="middle" class="dg-serif dg-violet">and lets more in.</text>
  </g>
</svg>

<!--
The first goal is that the correct information enters the window. Correct means the passage that answers the question, current, with its source. An expired passport is a travel document too, and for the visa question it is the wrong one.

[click] The second is that only the approved information enters. Approved means a document that someone you trust added: the traveller, or a source the traveller chose. A text that a stranger slipped into the travel documents must never reach the answer.

[click] A wider search serves the first goal and puts both at risk. It finds the answer more often. It also lets more in: more near misses, more budget spent, and more documents that can reach the window, including a text that a stranger wrote to change the answer. The first goal needs a search that finds the right passage. Start with the simplest one.
-->
