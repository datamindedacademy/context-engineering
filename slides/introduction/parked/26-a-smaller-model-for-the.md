---
layout: default
outline: 26
label: 'Keep it lean'
clicks: 3
---

# A smaller model for the side task

<svg class="dg" viewBox="0 0 868 380">
  <defs>
    <marker id="arrg-26" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#b4b2c6"/></marker>
  </defs>
  <IxGlyph kind="agent" tone="grey" :x="32" :y="14" :s="1" />
  <text x="52" y="19" class="dg-cap" style="fill:#8a88a3">MAIN AGENT</text>
  <rect x="20" y="32" width="828" height="100" rx="12" class="dg-window" style="stroke:#b4b2c6"/>
  <path d="M60 78 H730" class="dg-line g"/>
  <circle v-for="x in [130, 310, 490, 670]" :key="x" :cx="x" cy="78" r="9" fill="#b4b2c6"/>
  <path d="M310 88 V146" class="dg-line g"/>
  <rect x="226" y="146" width="168" height="44" rx="8" class="ix-tag" style="stroke:#b4b2c6;stroke-width:1.5"/>
  <IxGlyph kind="doc" tone="grey" :x="250" :y="168" :s="1.1" />
  <text x="270" y="173" style="fill:#8a88a3">simple side task</text>
  <path d="M310 190 V236" class="dg-line g dash" marker-end="url(#arrg-26)"/>
  <g class="dg-slab-s"><rect x="344" y="200" width="66" height="24" rx="5"/><text x="377" y="217" text-anchor="middle">brief</text></g>
  <rect x="240" y="246" width="260" height="122" rx="12" class="dg-window" style="stroke:#b4b2c6"/>
  <text x="226" y="290" text-anchor="end" class="dg-cap" style="fill:#8a88a3">SUBAGENT</text>
  <text x="226" y="310" text-anchor="end" class="dg-note">its own window</text>
  <path d="M506 300 C 600 300, 520 200, 492 96" class="dg-line g" marker-end="url(#arrg-26)"/>
  <g v-click="1">
    <IxGlyph kind="agent" :x="790" :y="82" :s="3" />
    <text x="790" y="158" text-anchor="middle" class="dg-b">large model</text>
    <g transform="translate(754 170)" style="fill:none;stroke:#080635;stroke-width:1.5;stroke-linejoin:round"><path d="M0 0 H56 L72 17 L56 34 H0 Z"/><circle cx="10" cy="17" r="3"/></g>
    <text x="796" y="192" text-anchor="middle" class="dg-b" style="font-size:14px">price</text>
    <IxGlyph kind="agent" :tone="$clicks >= 2 ? 'navy' : 'violet'" :x="286" :y="306" :s="1.33" />
    <text x="312" y="311" class="dg-b" :style="{ fill: $clicks >= 2 ? '#080635' : '#543edc' }">small model</text>
    <g transform="translate(420 297) scale(0.5)" :style="{ fill: 'none', stroke: $clicks >= 2 ? '#080635' : '#543edc', strokeWidth: 3, strokeLinejoin: 'round' }"><path d="M0 0 H56 L72 17 L56 34 H0 Z"/><circle cx="10" cy="17" r="3"/></g>
  </g>
  <g v-click="2">
    <path d="M290 198 V240 M330 198 V240 M284 206 H336" :style="{ stroke: $clicks >= 3 ? '#080635' : '#543edc', strokeWidth: 3, strokeLinecap: 'round', fill: 'none' }"/>
    <text x="272" y="214" text-anchor="end" class="dg-b" :style="{ fill: $clicks >= 3 ? '#080635' : '#543edc' }">good enough</text>
    <text x="272" y="234" text-anchor="end" class="dg-b" :style="{ fill: $clicks >= 3 ? '#080635' : '#543edc' }">for this task?</text>
  </g>
  <g v-click="3">
    <text x="700" y="270" text-anchor="middle" class="dg-serif dg-violet">Start large.</text>
    <text x="700" y="302" text-anchor="middle" class="dg-serif dg-violet">Try smaller.</text>
    <text x="700" y="334" text-anchor="middle" class="dg-serif dg-violet">Measure.</text>
  </g>
</svg>

<!--
A side task with a clear brief is often simple: find this, summarise that.

[click] Simple work can go to a smaller model: faster, and many times cheaper. At two large providers, the published price of the large model is forty to a hundred times that of the small one, as of November 2026.

[click] But only if the small model is good enough for the task. One provider's own measurements show both outcomes. In one setup, smaller subagents cost about a third less and scored about the same. In another, they cut the cost by a third and how often it solved the task by four points out of a hundred.

[click] The advice that comes with those numbers: start with the most capable model, then try a smaller one, and measure whether the result still holds. A study of such setups adds that the quality of the whole depends mostly on the main agent's model, not on the subagents' models. That covers subagents. There is a simpler place to put things than a second agent: a file.
-->
