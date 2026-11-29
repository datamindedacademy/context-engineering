<!-- RAG, "Chunking". Why chunk, and two choices you make. Left: one page that splits into three numbered chunks. Middle: the vectors as points on a pale plane, in the look of the chapter's map ("An embedding turns a text into a vector", "Embedding"): the question a violet point near the top right; the whole page one point in the middle, blurred (a grey halo: it averages many ideas), far from the question (a long dashed grey line); the three chunks as separate numbered points, chunk 2 (the one that answers) close to the question (a short violet line): a chunk gets closer to the question than the whole page. Right: two small choices, neutral (no method is marked better): where to cut (fixed size, by heading) and what the search returns (the chunk, or its whole document). The pipeline small in the corner, chunking lit. Redrawn 29 November 2026 (presenter): no method marked better, no sub text.
  State 01: the page and the plane with the question. Clicks: 1 the page's point and its dashed line to the question, 2 the chunks, their points and the short line from chunk 2 to the question, 3 where to cut, 4 what the search returns. The part of the current click is violet, then navy.
  diagram: plane (the plane's cap), question, page (the two point labels), cut { cap, options: [2 labels] }, back { cap, options: [2 labels] }. -->
<script setup lang="ts">
import { useDg } from '../../composables/useDg'
const { t, now } = useDg()
const NAVY = '#080635', VIOLET = '#543edc', GREY = '#b4b2c6'
// the page: three sections, each a heading and two lines
const SECT = [124, 166, 208]
// the chunks: one card per section
const CHUNK = [112, 162, 212], CH = 38, ANSWER = 1
// the plane and its points: the question, the chunks, and the page (the average of its chunks)
const Q = [410, 92]
const PTS = [[262, 272], [436, 130], [244, 150]]
const PAGE = [Math.round((PTS[0][0] + PTS[1][0] + PTS[2][0]) / 3), Math.round((PTS[0][1] + PTS[1][1] + PTS[2][1]) / 3)]
// the small choices on the right
const RX = [504, 690]
const ink = (n: number) => (now(n) ? VIOLET : NAVY)
</script>

<template>
  <RagPipeline small lit="chunking" />
  <svg class="dg" viewBox="0 0 868 340">
    <!-- the page -->
    <rect x="0" y="110" width="80" height="140" rx="6" :style="{ fill: '#fff', stroke: NAVY, strokeWidth: 1.5 }" />
    <g v-for="(y, k) in SECT" :key="k">
      <rect x="10" :y="y" width="40" height="6" rx="3" :style="{ fill: NAVY }" />
      <rect x="10" :y="y + 13" width="60" height="4" rx="2" :style="{ fill: GREY }" />
      <rect x="10" :y="y + 22" width="48" height="4" rx="2" :style="{ fill: GREY }" />
    </g>

    <!-- the plane, with the question -->
    <rect x="212" y="30" width="252" height="300" rx="12" style="fill:#f3f3f7" />
    <text x="228" y="56" class="dg-cap">{{ t.plane }}</text>
    <circle :cx="Q[0]" :cy="Q[1]" r="8" :style="{ fill: VIOLET }" />
    <text :x="Q[0]" :y="Q[1] - 18" text-anchor="middle" class="dg-b" :style="{ fontSize: '15px', fill: VIOLET }">{{ t.question }}</text>

    <!-- 1 · the whole page: one point in the middle, blurred, far from the question -->
    <g v-click="1">
      <DgArrow :d="`M${Q[0]} ${Q[1]} L${PAGE[0]} ${PAGE[1]}`" tone="grey" dash :head="false" />
      <circle :cx="PAGE[0]" :cy="PAGE[1]" r="22" :style="{ fill: GREY, opacity: 0.45 }" />
      <circle :cx="PAGE[0]" :cy="PAGE[1]" r="8" :style="{ fill: now(1) ? VIOLET : NAVY }" />
      <text :x="PAGE[0]" :y="PAGE[1] + 40" text-anchor="middle" class="dg-b" :style="{ fontSize: '15px', fill: ink(1) }">{{ t.page }}</text>
    </g>

    <!-- 2 · the chunks: one point each; chunk 2 lands next to the question -->
    <g v-click="2">
      <DgArrow d="M84 180 H98" :tone="now(2) ? 'violet' : 'navy'" />
      <g v-for="(y, k) in CHUNK" :key="k">
        <rect x="104" :y="y" width="88" :height="CH" rx="5"
          :style="{ fill: k === ANSWER && now(2) ? '#ece9fc' : '#fff', stroke: k === ANSWER && now(2) ? VIOLET : NAVY, strokeWidth: 1.5 }" />
        <rect x="114" :y="y + 9" width="36" height="6" rx="3" :style="{ fill: NAVY }" />
        <rect x="114" :y="y + 21" width="50" height="4" rx="2" :style="{ fill: GREY }" />
        <rect x="114" :y="y + 28" width="40" height="4" rx="2" :style="{ fill: GREY }" />
        <text x="180" :y="y + 24" text-anchor="middle" class="dg-b" style="font-size:14px">{{ k + 1 }}</text>
        <circle :cx="PTS[k][0]" :cy="PTS[k][1]" r="7" :style="{ fill: k === ANSWER && now(2) ? VIOLET : NAVY }" />
        <text :x="PTS[k][0] + 12" :y="PTS[k][1] + 5" text-anchor="start" class="dg-b" style="font-size:14px">{{ k + 1 }}</text>
      </g>
      <DgArrow :d="`M${Q[0]} ${Q[1]} L${PTS[ANSWER][0]} ${PTS[ANSWER][1]}`" tone="violet" :head="false" :width="2.5" />
    </g>

    <path d="M482 100 V330" style="stroke:#d6d5e2; stroke-width:1.5; stroke-dasharray:5 5" />

    <!-- choice 1 · where to cut: fixed size, or by heading -->
    <g v-click="3">
      <text :x="RX[0]" y="112" class="dg-cap" :class="{ 'dg-violet': now(3) }">{{ t.cut.cap }}</text>
      <g v-for="(x, o) in RX" :key="o">
        <rect :x="x" y="126" width="52" height="72" rx="4" :style="{ fill: '#fff', stroke: GREY, strokeWidth: 1.5 }" />
        <rect v-for="k in 6" :key="k" :x="x + 8" :y="126 + 10 + (k - 1) * 10" :width="(k - 1) % 3 === 0 ? 24 : 36" :height="(k - 1) % 3 === 0 ? 5 : 4" rx="2"
          :style="{ fill: (k - 1) % 3 === 0 ? NAVY : GREY }" />
        <path v-for="(y, j) in (o === 0 ? [150, 174] : [163])" :key="j" :d="`M${x - 6} ${y} H${x + 58}`" :style="{ stroke: ink(3), strokeWidth: 2, strokeDasharray: '5 3' }" />
        <text :x="x + 70" y="167" style="font-size:16px" :style="{ fill: ink(3) }">{{ t.cut.options[o] }}</text>
      </g>
    </g>

    <!-- choice 2 · what the search returns: the chunk, or its whole document -->
    <g v-click="4">
      <text :x="RX[0]" y="234" class="dg-cap" :class="{ 'dg-violet': now(4) }">{{ t.back.cap }}</text>
      <g v-for="(x, o) in RX" :key="o">
        <rect :x="x" y="248" width="52" height="78" rx="5" class="dg-window" />
        <rect v-if="o === 0" :x="x + 6" y="305" width="40" height="14" rx="3" :style="{ fill: '#ece9fc', stroke: ink(4), strokeWidth: 1.5 }" />
        <template v-else>
          <rect :x="x + 6" y="262" width="40" height="57" rx="3" style="fill:#e8e8f0" />
          <rect v-for="k in 3" :key="k" :x="x + 11" :y="268 + (k - 1) * 8" width="26" height="3.5" rx="1.75" :style="{ fill: GREY }" />
          <rect :x="x + 9" y="294" width="34" height="13" rx="3" :style="{ fill: '#ece9fc', stroke: ink(4), strokeWidth: 1.5 }" />
        </template>
        <text :x="x + 70" y="292" style="font-size:16px" :style="{ fill: ink(4) }">{{ t.back.options[o] }}</text>
      </g>
    </g>
  </svg>
</template>
