<!-- RAG, "Fewer failed retrievals". A published result redrawn as three growing bars: how many fewer retrievals failed than with search by meaning alone, as each component is added. The bars are the reductions the source states; the failure rates and what a failed retrieval is are in the notes. No corner pipeline and no numbered markers (removed 27 November 2026: they were not explained on the slide). Since the polish of 29 November 2026 the bars are taller (up to 204) and the labels 17px.
  State 01: the cap, which names the starting point (search by meaning alone). Clicks: 1 to 3 one bar each, violet at its click, grey after (done), with its value above it (navy after its click) and its label under it, centred on the bar.
  diagram: cap, bars: [{ label, value (a number, in %) }] (three), unit. -->
<script setup lang="ts">
import { computed } from 'vue'
import { useDg } from '../../composables/useDg'
const { t, now, clicks } = useDg()
const BASE = 282
const X = [190, 444, 698]
const BW = 150
const max = computed(() => Math.max(...t.value.bars.map((b: any) => Number(b.value))))
const h = (v: number) => (Number(v) / max.value) * 204
// each bar is violet at its click, grey after (done); its value and label stay navy
const fill = (i: number) => (now(i + 1) ? '#543edc' : '#b4b2c6')
const ink = (i: number) => (now(i + 1) ? '#543edc' : '#080635')
const shown = (i: number) => clicks.value >= i + 1
</script>

<template>
  <svg class="dg" viewBox="0 0 868 322">
    <text x="0" y="14" class="dg-cap">{{ t.cap }}</text>
    <path :d="`M0 ${BASE} H868`" style="stroke:#b4b2c6; stroke-width:1.5" />

    <g v-for="(b, i) in t.bars" :key="i" :style="{ opacity: shown(i) ? 1 : 0, transition: 'opacity 0.4s' }">
      <rect :x="X[i] - BW / 2" :y="BASE - h(b.value)" :width="BW" :height="h(b.value)" rx="4" :style="{ fill: fill(i), transition: 'fill 0.4s' }" />
      <text :x="X[i]" :y="BASE - h(b.value) - 12" text-anchor="middle" class="dg-serif" :style="{ fontSize: '28px', fill: ink(i) }">{{ b.value }}{{ t.unit }}</text>
      <text :x="X[i]" :y="BASE + 34" text-anchor="middle" class="dg-b" :style="{ fontSize: '17px', fill: ink(i) }">{{ b.label }}</text>
    </g>
  </svg>
</template>
