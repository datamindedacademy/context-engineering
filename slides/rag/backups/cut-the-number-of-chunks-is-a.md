---
layout: default
outline: 9
label: 'Retrieval quality'
clicks: 2
---

# The number of chunks is a budget decision

<svg class="dg" viewBox="0 0 868 380">
  <text x="20" y="22" class="dg-note">illustrative sizes</text>
  <text x="434" y="36" text-anchor="middle" class="dg-cap">CONTEXT WINDOW</text>
  <rect x="300" y="50" width="268" height="290" rx="12" class="dg-window"/>
  <g class="dg-slab"><rect x="314" y="300" width="240" height="30" rx="5"/><text x="434" y="320" text-anchor="middle">instructions</text><rect x="314" y="266" width="240" height="30" rx="5"/><text x="434" y="286" text-anchor="middle">tool list</text></g>
  <g class="dg-slab-s"><rect x="314" y="238" width="240" height="24" rx="5"/><text x="434" y="255" text-anchor="middle">messages</text></g>
  <rect v-for="i in 20" :key="i" x="314" :y="237 - i * 9" width="240" height="7" rx="2" :style="{ opacity: i <= [5, 10, 20][$clicks] ? 1 : 0, fill: i > [0, 5, 10][$clicks] ? '#ece9fc' : '#efeef4', stroke: i > [0, 5, 10][$clicks] ? '#543edc' : '#b4b2c6', strokeWidth: 1.2, transition: 'opacity 0.4s, fill 0.4s, stroke 0.4s' }"/>
  <path d="M584 192 h8 V235 h-8" class="dg-line" :class="$clicks === 0 ? 'v' : 'g'"/>
  <text x="606" y="219" class="dg-b" style="font-size:17px" :style="{ fill: $clicks === 0 ? '#543edc' : '#8a88a3' }">top-k = 5</text>
  <g v-click="1">
    <path d="M584 147 h8 V190 h-8" class="dg-line" :class="$clicks === 1 ? 'v' : 'g'"/>
    <text x="606" y="174" class="dg-b" style="font-size:17px" :style="{ fill: $clicks === 1 ? '#543edc' : '#8a88a3' }">+5, top-k = 10</text>
    <text x="20" y="150" class="dg-b" style="font-size:17px">each step up:</text>
    <g :style="{ fill: $clicks === 1 ? '#080635' : '#8a88a3', transition: 'fill 0.4s' }">
      <text x="20" y="174" style="fill:inherit;font-size:14px">more recall</text>
      <text x="20" y="196" style="fill:inherit;font-size:14px">more distractors</text>
      <text x="20" y="218" style="fill:inherit;font-size:14px">more tokens</text>
    </g>
  </g>
  <g v-click="2">
    <path d="M584 57 h8 V145 h-8" class="dg-line v"/>
    <text x="606" y="106" class="dg-b dg-violet" style="font-size:17px">+10, top-k = 20</text>
    <text x="20" y="268" class="dg-serif dg-violet" style="font-size:22px">Retrieve many, rank them,</text>
    <text x="20" y="294" class="dg-serif dg-violet" style="font-size:22px">pass on few.</text>
    <text x="20" y="322" class="dg-note">one test: top 20 found the right</text>
    <text x="20" y="340" class="dg-note">chunk more often than 10 or 5</text>
  </g>
</svg>

<!--
Top-k is the number of chunks that go to the model: how many cards you lay on the desk. For the rental car question: five chunks of the policy, or twenty? Here the window holds 5 chunks.

[click] 5 more chunks enter: 10. Each step up gives more chunks: higher recall, more distractors, more tokens.

[click] 10 more enter: 20. The earlier chunks stay, so the window fills. In one published test, the top 20 held the right chunk more often than the top 10 or the top 5. That test counted failed retrievals, not the quality of the answers. The Introduction showed that a fuller window lowers quality. So each extra chunk raises the chance that the answer is in the window, and costs attention and budget. The right number depends on your data and your model. Measure it. Retrieve many, rank them, and pass on as few as your quality needs. Sources: https://www.anthropic.com/news/contextual-retrieval and https://www.pinecone.io/learn/series/rag/rerankers/ So far every document was text. The traveller also has photos from past trips, scanned pages and tables. The embedding idea from earlier works for images too.
-->
