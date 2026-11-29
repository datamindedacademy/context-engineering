<!-- RAG, "What it provides". The trade-off of the method as a 3 x 2 grid: WHAT IT PROVIDES on the left, WHAT TO KEEP IN MIND on the right; each cell a pale tag with a bar, a small drawing and one short bold line (the full sentences are in the notes). SVG. The reference form for a list of text tags (simplification, 29 November 2026).
  Left: a small window with two passages; a passage with its source (doc glyph); many documents, the same small window. Right: a search (magnifier) that misses a passage (a dashed violet slot with "?"); a changed document and the index that must follow it; a person whose document (coral: danger) enters the window.
  State 01: the left column. Clicks: 1 the right column appears and the left one turns grey (said).
  diagram: get { cap, items: [3 short lines] }, pay { cap, items: [3 short lines] } (a line wraps at about 24 characters, two lines at most). -->
<script setup lang="ts">
import { computed } from 'vue'
import { useDg } from '../../composables/useDg'
const { t, clicks } = useDg()
const NAVY = '#080635', VIOLET = '#543edc', GREY = '#b4b2c6', CORAL = '#c2412a'
const COL = [0, 464], ROW = [32, 132, 232], W = 404, H = 84
const leftDone = computed(() => clicks.value >= 1)
// colours of one column: c the system, v look here; a said column is grey
const ink = (done: boolean) => ({ c: done ? GREY : NAVY, v: done ? GREY : VIOLET, fill: done ? '#f3f3f7' : '#ece9fc', text: done ? '#8a88a3' : NAVY })
const L = computed(() => ink(leftDone.value))
const R = ink(false)
// wrap a line at about 24 characters, at a space
const wrap = (s: string) => {
  const out: string[] = []
  let cur = ''
  for (const w of s.split(' ')) {
    if ((cur + ' ' + w).trim().length > 24 && cur) { out.push(cur); cur = w }
    else cur = (cur + ' ' + w).trim()
  }
  if (cur) out.push(cur)
  return out
}
const cx = (c: number) => COL[c] + 66, cy = (r: number) => ROW[r] + H / 2
</script>

<template>
  <svg class="dg" viewBox="0 0 868 320" style="margin-top: 10px">
    <!-- the cells: a pale tag with a bar, the line on the right of the drawing -->
    <template v-for="(c, ci) in [0, 1]" :key="ci">
      <g v-if="ci === 0 || clicks >= 1">
        <text :x="COL[c]" y="14" class="dg-cap" :style="{ fill: ci === 0 ? (leftDone ? '#8a88a3' : VIOLET) : VIOLET }">{{ ci === 0 ? t.get.cap : t.pay.cap }}</text>
        <g v-for="(item, r) in (ci === 0 ? t.get.items : t.pay.items)" :key="r">
          <rect :x="COL[c]" :y="ROW[r]" :width="W" :height="H" rx="6" class="ix-tag" />
          <rect :x="COL[c]" :y="ROW[r]" width="4" :height="H" :style="{ fill: ci === 0 && leftDone ? GREY : VIOLET }" />
          <text v-for="(l, j) in wrap(item)" :key="j" :x="COL[c] + 136" :y="cy(r) + 7 - (wrap(item).length - 1) * 12 + j * 24" class="dg-b"
            :style="{ fontSize: '19px', fill: ci === 0 ? L.text : R.text }">{{ l }}</text>
        </g>
      </g>
    </template>

    <!-- left 1 · a small window: the floor and two passages, the rest free -->
    <g>
      <rect :x="cx(0) - 22" :y="cy(0) - 32" width="44" height="64" rx="5" :style="{ fill: '#fff', stroke: L.c, strokeWidth: 2 }" />
      <rect v-for="k in 2" :key="k" :x="cx(0) - 16" :y="cy(0) + 30 - k * 10" width="32" height="7" rx="2" :style="{ fill: '#e8e8f0', stroke: L.c, strokeWidth: 1.2 }" />
      <rect v-for="k in 2" :key="`p${k}`" :x="cx(0) - 16" :y="cy(0) + 10 - k * 10" width="32" height="7" rx="2" :style="{ fill: L.fill, stroke: L.v, strokeWidth: 1.2 }" />
    </g>
    <!-- left 2 · a passage with its source -->
    <g>
      <rect :x="cx(1 - 1) - 42" :y="cy(1) - 14" width="84" height="28" rx="5" :style="{ fill: L.fill, stroke: L.v, strokeWidth: 1.5 }" />
      <IxGlyph kind="doc" :x="cx(0) - 26" :y="cy(1)" :s="0.62" :tone="leftDone ? 'grey' : 'violet'" />
      <rect :x="cx(0) - 12" :y="cy(1) - 6" width="44" height="4" rx="2" :style="{ fill: L.v, opacity: 0.45 }" />
      <rect :x="cx(0) - 12" :y="cy(1) + 3" width="32" height="4" rx="2" :style="{ fill: L.v, opacity: 0.45 }" />
    </g>
    <!-- left 3 · many documents, the same small window -->
    <g>
      <template v-for="i in 3" :key="i">
        <IxGlyph v-for="j in 2" :key="j" kind="doc" :x="cx(0) - 48 + (i - 1) * 14" :y="cy(2) - 12 + (j - 1) * 24" :s="0.5" :tone="leftDone ? 'grey' : 'navy'" />
      </template>
      <DgArrow :d="`M${cx(0) - 6} ${cy(2)} H${cx(0) + 12}`" :tone="leftDone ? 'grey' : 'navy'" :width="1.5" />
      <rect :x="cx(0) + 18" :y="cy(2) - 24" width="30" height="48" rx="4" :style="{ fill: '#fff', stroke: L.c, strokeWidth: 2 }" />
      <rect :x="cx(0) + 22" :y="cy(2) + 12" width="22" height="7" rx="2" :style="{ fill: L.fill, stroke: L.v, strokeWidth: 1.2 }" />
    </g>

    <g v-click="1">
      <!-- right 1 · the search misses the passage: it never reaches the window -->
      <circle :cx="cx(1) - 32" :cy="cy(0) - 6" r="10" :style="{ fill: 'none', stroke: NAVY, strokeWidth: 2.5 }" />
      <path :d="`M${cx(1) - 39} ${cy(0) + 1} l-9 9`" :style="{ stroke: NAVY, strokeWidth: 3, strokeLinecap: 'round' }" />
      <DgArrow :d="`M${cx(1) - 16} ${cy(0) - 6} H${cx(1) + 2}`" :width="1.5" />
      <IxGlyph kind="doc" :x="cx(1) + 14" :y="cy(0) - 6" :s="0.7" tone="grey" />
      <rect :x="cx(1) + 32" :y="cy(0) - 16" width="18" height="22" rx="2" :style="{ fill: 'none', stroke: VIOLET, strokeWidth: 1.5, strokeDasharray: '3 3' }" />
      <text :x="cx(1) + 41" :y="cy(0) + 1" text-anchor="middle" class="dg-b" style="font-size:14px; fill:#543edc">?</text>
      <!-- right 2 · a changed document, and the index that must follow it -->
      <IxGlyph kind="doc" :x="cx(1) - 36" :y="cy(1)" :s="0.9" tone="violet" />
      <DgArrow :d="`M${cx(1) - 20} ${cy(1)} H${cx(1) - 2}`" :width="1.5" tone="violet" />
      <rect :x="cx(1) + 4" :y="cy(1) - 18" width="46" height="36" rx="5" style="fill:#e8e8f0; stroke:#080635; stroke-width:1.5" />
      <circle v-for="(d, i) in [[14, -8], [28, -4], [40, -10], [18, 8], [34, 9], [38, 2]]" :key="i" :cx="cx(1) + 4 + d[0]" :cy="cy(1) + d[1]" r="2.6" :style="{ fill: NAVY }" />
      <!-- right 3 · whoever writes a document writes into the window (danger) -->
      <IxGlyph kind="head" :x="cx(1) - 40" :y="cy(2)" :s="0.75" />
      <DgArrow :d="`M${cx(1) - 28} ${cy(2)} H${cx(1) - 16}`" :width="1.5" />
      <path :d="`M${cx(1) - 12} ${cy(2) - 13} H${cx(1) + 2} L${cx(1) + 8} ${cy(2) - 7} V${cy(2) + 13} H${cx(1) - 12} Z`" :style="{ fill: '#fff0ec', stroke: '#fc6b51', strokeWidth: 2, strokeLinejoin: 'round' }" />
      <DgArrow :d="`M${cx(1) + 12} ${cy(2)} H${cx(1) + 24}`" :width="1.5" />
      <rect :x="cx(1) + 28" :y="cy(2) - 24" width="26" height="48" rx="4" style="fill:#fff; stroke:#080635; stroke-width:2" />
      <rect :x="cx(1) + 32" :y="cy(2) + 12" width="18" height="7" rx="2" :style="{ fill: '#fff0ec', stroke: '#fc6b51', strokeWidth: 1.5 }" />
    </g>
  </svg>
</template>
