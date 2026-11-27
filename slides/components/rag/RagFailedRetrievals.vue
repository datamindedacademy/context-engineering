<!-- RAG, "Fewer failed retrievals". A published result redrawn as three growing bars: how many fewer retrievals failed than with search by meaning alone, as each component is added. The bars are the reductions the source states; the failure rates it states sit under each bar. No corner pipeline; the bars carry the pipeline's numbered markers (1 chunking, 3 search, 4 reranking).
  State 01: the cap and the starting point under it (search by meaning alone and its failure rate, with what a failed retrieval is). Clicks: 1 to 3 one bar each, violet at its click, grey after (done), with its value above it (navy after its click), its marker and label under it and its failure rate in grey.
  diagram: cap, start: [2 lines: the starting point, what failed means], bars: [{ label, value (a number, in %), rate (the failure rates), mark (the pipeline's marker number) }] (three), unit. -->
<script setup lang="ts">
import { computed } from 'vue'
import { useDg } from '../../composables/useDg'
const { t, now, clicks } = useDg()
const BASE = 244
const X = [190, 444, 698]
const BW = 150
const max = computed(() => Math.max(...t.value.bars.map((b: any) => Number(b.value))))
const h = (v: number) => (Number(v) / max.value) * 130
// each bar is violet at its click, grey after (done); its value and label stay navy
const fill = (i: number) => (now(i + 1) ? '#543edc' : '#b4b2c6')
const ink = (i: number) => (now(i + 1) ? '#543edc' : '#080635')
const shown = (i: number) => clicks.value >= i + 1
</script>

<template>
  <svg class="dg" viewBox="0 0 868 310">
    <text x="0" y="14" class="dg-cap">{{ t.cap }}</text>
    <text x="0" y="42" class="dg-b" style="font-size:16px; fill:#5f5b78">{{ t.start[0] }}</text>
    <text x="0" y="64" class="dg-note">{{ t.start[1] }}</text>
    <path :d="`M0 ${BASE} H868`" style="stroke:#b4b2c6; stroke-width:1.5" />

    <g v-for="(b, i) in t.bars" :key="i" :style="{ opacity: shown(i) ? 1 : 0, transition: 'opacity 0.4s' }">
      <rect :x="X[i] - BW / 2" :y="BASE - h(b.value)" :width="BW" :height="h(b.value)" rx="4" :style="{ fill: fill(i), transition: 'fill 0.4s' }" />
      <text :x="X[i]" :y="BASE - h(b.value) - 12" text-anchor="middle" class="dg-serif" :style="{ fontSize: '28px', fill: ink(i) }">{{ b.value }}{{ t.unit }}</text>
      <circle :cx="X[i] - 66" :cy="BASE + 29" r="12" :style="{ fill: ink(i) }" />
      <text :x="X[i] - 66" :y="BASE + 34" text-anchor="middle" class="dg-b" style="font-size:14px; fill:#fff">{{ b.mark }}</text>
      <text :x="X[i] - 46" :y="BASE + 34" class="dg-b" :style="{ fontSize: '16px', fill: ink(i) }">{{ b.label }}</text>
      <text :x="X[i] - 46" :y="BASE + 58" class="dg-note">{{ b.rate }}</text>
    </g>
  </svg>
</template>
