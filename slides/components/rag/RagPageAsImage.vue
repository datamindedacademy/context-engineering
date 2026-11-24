<!-- RAG, Extras, "Search a page as an image". A scanned page with a table (drawn, no values) on the left; two ways to index it to its right; a published result on the far right.
  State 01: the page and its cap. Clicks: 1 AS TEXT: an arrow to "read the text" (white box, navy outline) and an arrow to the loose text (the table's cells in one row of dashes, the header's navy dashes first), with a coral note: the rows are lost; 2 AS AN IMAGE: an arrow to the same page, small, cut into patches (a violet grid over it) and an arrow to the vectors (small violet squares), with two notes; the text lane dims; 3 the result: the page image's score (violet, large) over the best text pipeline's (grey), with the cap and a note.
  diagram: page { cap }, text { cap, step, note }, image { cap, note, keep }, result { cap, image { value, label }, text { value, label }, note: [2 lines] }. -->
<script setup lang="ts">
import { useDg } from '../../composables/useDg'
const { t, clicks, now } = useDg()
const COLS = [16, 62, 108]
// the table read as text: its 15 cells in one row, the header cells (navy) first, in the widths of the table's cells
const DASH = Array.from({ length: 15 }, (_, k) => (k % 3 === 0 ? 24 : 18))
// the scanned page (full size), and the same page small, under the patch grid
const SMALL = { x: 236, y: 180, w: 170 * 0.42, h: 236 * 0.42 }
const PAGES = [{ x: 0, y: 40, s: 1 }, { x: SMALL.x, y: SMALL.y, s: 0.42 }]
</script>

<template>
  <svg class="dg" viewBox="0 0 868 296">
    <text x="0" y="24" class="dg-cap">{{ t.page.cap }}</text>
    <g v-for="(p, n) in PAGES" :key="'p' + n" v-show="n === 0 || clicks >= 2" :transform="`translate(${p.x} ${p.y}) scale(${p.s}) translate(0 -40)`">
      <rect x="0" y="40" width="170" height="236" rx="4" vector-effect="non-scaling-stroke" style="fill:#fff; stroke:#b4b2c6; stroke-width:1.5" />
      <rect x="16" y="58" width="96" height="10" rx="2" style="fill:#080635" />
      <rect x="16" y="80" width="138" height="5" rx="2" style="fill:#b4b2c6" />
      <rect x="16" y="92" width="110" height="5" rx="2" style="fill:#b4b2c6" />
      <rect x="16" y="114" width="138" height="120" vector-effect="non-scaling-stroke" style="fill:none; stroke:#8a88a3; stroke-width:1.2" />
      <path v-for="k in 4" :key="'r' + k" :d="`M16 ${114 + k * 24} H154`" vector-effect="non-scaling-stroke" style="stroke:#b4b2c6; stroke-width:1" />
      <path d="M62 114 V234 M108 114 V234" vector-effect="non-scaling-stroke" style="stroke:#b4b2c6; stroke-width:1" />
      <g v-for="r in 5" :key="'c' + r">
        <rect v-for="(cx, c) in COLS" :key="c" :x="cx + 8" :y="114 + (r - 1) * 24 + 10" :width="c === 0 ? 24 : 18" height="5" rx="2" :style="{ fill: r === 1 ? '#080635' : '#8a88a3' }" />
      </g>
      <rect x="16" y="250" width="124" height="5" rx="2" style="fill:#b4b2c6" />
    </g>

    <DgStep :at="1" :cap="t.text.cap" :cx="236" :cy="40" after="dim">
      <DgArrow d="M178 120 C 204 120, 204 74, 228 74" :tone="now(1) ? 'violet' : 'navy'" />
      <DgSlab :x="236" :y="54" :w="112" :h="40" tone="ink" :label="t.text.step" :size="15" />
      <DgArrow d="M352 74 H376" :tone="now(1) ? 'violet' : 'navy'" />
      <rect x="384" y="54" width="232" height="40" rx="5" style="fill:#fff; stroke:#b4b2c6; stroke-width:1.5" />
      <rect v-for="(w, k) in DASH" :key="k" :x="394 + DASH.slice(0, k).reduce((a, b) => a + b + 5, 0) * 0.5" y="72" :width="w * 0.5" height="5" rx="2" :style="{ fill: k < 3 ? '#080635' : '#8a88a3' }" />
      <text x="384" y="118" class="dg-b" style="font-size:15px; fill:#c2412a">{{ t.text.note }}</text>
    </DgStep>

    <DgStep :at="2" :cap="t.image.cap" :cx="236" :cy="166">
      <DgArrow d="M178 196 C 204 196, 204 232, 228 232" :tone="now(2) ? 'violet' : 'navy'" />
      <path v-for="k in 5" :key="'h' + k" :d="`M${SMALL.x} ${SMALL.y + k * SMALL.h / 6} h${SMALL.w}`" style="stroke:#543edc; stroke-width:1.2; opacity:0.55" />
      <path v-for="k in 3" :key="'v' + k" :d="`M${SMALL.x + k * SMALL.w / 4} ${SMALL.y} v${SMALL.h}`" style="stroke:#543edc; stroke-width:1.2; opacity:0.55" />
      <DgArrow d="M316 230 H376" :tone="now(2) ? 'violet' : 'navy'" />
      <g v-for="r in 4" :key="'q' + r">
        <rect v-for="c in 8" :key="c" :x="384 + (c - 1) * 16" :y="196 + (r - 1) * 16" width="11" height="11" rx="2" :style="{ fill: now(2) ? '#543edc' : '#080635', opacity: 0.25 + ((r * 3 + c * 5) % 7) / 10 }" />
      </g>
      <text x="520" y="214" class="dg-note">{{ t.image.note }}</text>
      <text x="384" y="288" class="dg-b" :style="{ fontSize: '15px', fill: now(2) ? '#543edc' : '#080635' }">{{ t.image.keep }}</text>
    </DgStep>

    <DgStep :at="3" :cap="t.result.cap" :cx="690" :cy="40">
      <path d="M672 30 V276" style="stroke:#dcdbe8; stroke-width:1.5" />
      <text x="690" y="112" class="dg-serif" style="font-size:54px; fill:#543edc">{{ t.result.image.value }}</text>
      <text x="692" y="138" class="dg-b" style="font-size:15px; fill:#543edc">{{ t.result.image.label }}</text>
      <text x="690" y="200" class="dg-serif" style="font-size:36px; fill:#8a88a3">{{ t.result.text.value }}</text>
      <text x="692" y="224" class="dg-note">{{ t.result.text.label }}</text>
      <text v-for="(l, j) in t.result.note" :key="'n' + j" x="692" :y="256 + j * 18" class="dg-note">{{ l }}</text>
    </DgStep>
  </svg>
</template>
