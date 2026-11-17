---
layout: default
outline: 10
label: 'Why not everything'
clicks: 4
---

# The middle is read worst

<svg class="dg" viewBox="0 0 868 380">
  <text x="270" y="22" class="dg-note">question-answering experiment, 2023 · right answers by where the answer sat</text>
  <rect x="46" y="30" width="194" height="310" rx="12" style="fill:#fff;stroke:#b4b2c6;stroke-width:2"/>
  <g class="dg-slab-s"><rect v-for="i in 20" :key="i" x="60" :y="324 - 14.5 * (i - 1)" width="120" height="10" rx="3"/></g>
  <g v-if="$clicks >= 1" class="dg-slab-v"><rect x="60" :y="324 - 14.5 * ($clicks === 1 ? 0 : $clicks === 3 ? 19 : 9)" width="120" height="10" rx="3"/></g>
  <path d="M260 30 V340" class="dg-line g"/>
  <g v-click="1">
    <rect x="260" y="320" :width="75.8 * 4.5" height="18" rx="4" :style="{ fill: $clicks === 1 ? '#543edc' : '#e4e3ec', transition: 'fill 0.4s' }"/>
    <text x="613" y="334" class="dg-b" :style="{ fill: $clicks === 1 ? '#543edc' : '#8a88a3' }">first: 76%</text>
  </g>
  <g v-click="2">
    <rect x="260" y="189.5" :width="53.8 * 4.5" height="18" rx="4" :style="{ fill: $clicks === 3 ? '#e4e3ec' : '#543edc', transition: 'fill 0.4s' }"/>
    <text x="530" y="203.5" class="dg-b" :style="{ fill: $clicks === 3 ? '#8a88a3' : '#543edc' }">middle: 54%</text>
  </g>
  <g v-click="3">
    <rect x="260" y="44.5" :width="63.2 * 4.5" height="18" rx="4" :style="{ fill: $clicks === 3 ? '#543edc' : '#e4e3ec', transition: 'fill 0.4s' }"/>
    <text x="556" y="58.5" class="dg-b" :style="{ fill: $clicks === 3 ? '#543edc' : '#8a88a3' }">last: 63%</text>
  </g>
  <g v-click="4">
    <path d="M512.5 34 V344" class="dg-line g dash"/>
    <text x="524" y="126" class="dg-b">no documents: 56%</text>
  </g>
</svg>

<!--
Here is that tall stack again, in grey. In a well-known experiment from 2023, a model had to answer a question from twenty documents, and only one of them held the answer. The researchers moved that one document around. The first document is at the bottom, as in our stack.

[click] With the answer in the first document, the model was right about three times out of four.

[click] With it in the middle, about one time in two.

[click] With it last, a little under two times in three. So the start and the end are read best, and the middle worst.

[click] For comparison: with no documents at all, it was right fifty-six percent of the time. So with the answer sitting in the middle of the pile, it did no better than with no documents at all. That was a 2023 model, so take the shape, not the exact numbers. And remember the finding: it sits right in the middle of the pile. So put what matters most at the start or the end, and keep the pile short, which is what the moves that come next do. The second place you see it is not about where a page sits, but about what it says.
-->
