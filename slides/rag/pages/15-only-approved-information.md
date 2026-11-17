---
layout: default
outline: 15
label: 'In the agent'
clicks: 3
---

# Only approved information

<svg class="dg" viewBox="0 0 868 380">
  <defs>
    <marker id="arrg-r15" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#b4b2c6"/></marker>
  </defs>
  <g class="ix-done">
    <g transform="translate(64 34) scale(0.5)">
      <rect x="-5" y="-60" width="10" height="120" rx="3" style="fill:#b4b2c6"/>
      <IxGlyph kind="doc" tone="grey" :x="-110" :y="-28" :s="1.6" />
      <path d="M-84 -28 H96" class="dg-line g" marker-end="url(#arrg-r15)"/>
      <IxGlyph kind="doc" tone="grey" :x="-110" :y="30" :s="1.6" />
      <path d="M-84 30 H-14" class="dg-line g" marker-end="url(#arrg-r15)"/>
    </g>
    <text x="0" y="88" class="dg-note">only the approved information</text>
  </g>
  <g transform="translate(0 -24)">
  <g style="fill:#dcdbe8">
    <g v-for="r in 10" :key="r"><circle v-for="c in 14" :key="c" :cx="8 + (c - 1) * 16" :cy="130 + (r - 1) * 16" r="4"/></g>
  </g>
  <text x="0" y="306" class="dg-b" style="font-size:17px">an index</text>
  <text x="0" y="328" class="dg-note">millions of texts</text>
  <path d="M232 214 H310" class="dg-line g" marker-end="url(#arrg-r15)"/>
  <text x="320" y="110" class="dg-cap">WINDOW</text>
  <rect x="320" y="120" width="180" height="180" rx="12" class="dg-window"/>
  <g class="dg-slab-s">
    <rect x="332" y="262" width="156" height="26" rx="5"/><text x="410" y="280" text-anchor="middle" style="font-size:14px">instructions</text>
    <rect x="332" y="230" width="156" height="26" rx="5"/><text x="410" y="248" text-anchor="middle" style="font-size:14px">passage</text>
    <rect x="332" y="198" width="156" height="26" rx="5"/><text x="410" y="216" text-anchor="middle" style="font-size:14px">passage</text>
  </g>
  <g v-click="1">
    <g :style="{ opacity: $clicks > 2 ? 0.5 : 1, transition: 'opacity 0.4s' }">
      <g style="fill:#fc6b51;stroke:#fff;stroke-width:1.5">
        <circle cx="40" cy="146" r="6"/><circle cx="152" cy="178" r="6"/><circle cx="88" cy="226" r="6"/><circle cx="200" cy="242" r="6"/><circle cx="24" cy="258" r="6"/>
      </g>
      <text x="560" y="150" class="dg-b" style="font-size:17px;fill:#c2412a">5 poisoned texts</text>
    </g>
    <text x="560" y="172" class="dg-note">for one target question</text>
  </g>
  <g v-click="2">
    <g :style="{ opacity: $clicks > 2 ? 0.5 : 1, transition: 'opacity 0.4s' }">
      <g class="dg-slab-c"><rect x="332" y="166" width="156" height="26" rx="5"/><text x="410" y="184" text-anchor="middle" style="font-size:14px">poisoned text</text></g>
      <text x="556" y="262" class="dg-serif" style="font-size:72px;fill:#c2412a">90%</text>
    </g>
    <text x="560" y="292" class="dg-b" style="font-size:17px">attack success rate</text>
  </g>
  </g>
  <g v-click="3">
    <text x="434" y="334" text-anchor="middle" class="dg-serif dg-violet" style="font-size:22px">Whoever can add a document can write into the window.</text>
  </g>
</svg>

<p v-click="1" class="sm-src">Zou et al., PoisonedRAG, USENIX Security 2025</p>

<!--
The gate card of the two goals comes back, small, in the corner: only documents that someone you trust added. Under it is an index of millions of texts, and the window that its passages enter.

[click] One published attack added five texts for each target question to such an index (https://arxiv.org/abs/2402.07867). Each text is written to be retrieved for its question, and then carries content that changes the answer. It is a stranger slipping folders into the cabinet, each labelled to match one question.

[click] The poisoned text reaches the window, and the model gave the attacker's chosen answer about nine times in ten. The model can't reliably tell a retrieved instruction from a real one: the same risk as the ticket in the MCP chapter and the skill from an unknown author.

[click] Whoever can add a document can write into the window. Defence starts before a document enters the index. Control who can add documents, filter them at indexing, and limit what the agent can do after it reads. An agent that searches on its own and then acts does more damage than one that only answers.
-->
