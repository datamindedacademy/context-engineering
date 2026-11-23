<!-- RAG, "Fewer failed retrievals". A published result redrawn as four bars: how often the right chunk was not among those that came back, as each component is added. No corner pipeline; the bars of the tuned components carry the pipeline's numbered markers (1 chunking, 3 search, 4 reranking). State 01: the cap and the first bar (search by meaning alone), grey. Clicks: 1 to 3 one bar each, violet at its click, grey after (done), with its value above it (navy after its click) and its marker and label under it; at click 3 also a dashed grey line at the height of the first bar and the drop (a violet value) above the last bar.
  diagram: cap, bars: [{ label, value (a number, in %), mark (the pipeline's marker number, optional) }] (four), unit, drop. -->
<script setup lang="ts">
import { computed } from 'vue'
import { useDg } from '../../composables/useDg'
const { t, now, clicks } = useDg()
const BASE = 240
const X = [110, 330, 550, 770]
const BW = 120
const max = computed(() => Math.max(...t.value.bars.map((b: any) => Number(b.value))))
const h = (v: number) => (Number(v) / max.value) * 170
// the first bar is the starting point (grey); each other bar is violet at its click, grey after (done); its value and label stay navy
const fill = (i: number) => (i !== 0 && now(i) ? '#543edc' : '#b4b2c6')
const ink = (i: number) => (i === 0 ? '#8a88a3' : now(i) ? '#543edc' : '#080635')
const shown = (i: number) => clicks.value >= i
</script>

<template>
  <svg class="dg" viewBox="0 0 868 312">
    <text x="0" y="14" class="dg-cap">{{ t.cap }}</text>
    <path :d="`M0 ${BASE} H868`" style="stroke:#b4b2c6; stroke-width:1.5" />

    <g v-for="(b, i) in t.bars" :key="i" :style="{ opacity: shown(i) ? 1 : 0, transition: 'opacity 0.4s' }">
      <rect :x="X[i] - BW / 2" :y="BASE - h(b.value)" :width="BW" :height="h(b.value)" rx="4" :style="{ fill: fill(i), transition: 'fill 0.4s' }" />
      <text :x="X[i]" :y="BASE - h(b.value) - 12" text-anchor="middle" class="dg-serif" :style="{ fontSize: '26px', fill: ink(i) }">{{ b.value }}{{ t.unit }}</text>
      <g v-if="b.mark">
        <circle :cx="X[i] - 74" :cy="BASE + 39" r="12" :style="{ fill: ink(i) }" />
        <text :x="X[i] - 74" :y="BASE + 44" text-anchor="middle" class="dg-b" style="font-size:14px; fill:#fff">{{ b.mark }}</text>
      </g>
      <text :x="X[i] - (b.mark ? 54 : 0)" :y="BASE + 44" :text-anchor="b.mark ? 'start' : 'middle'" class="dg-b" :style="{ fontSize: '16px', fill: ink(i) }">{{ b.label }}</text>
    </g>

    <!-- 3 · the drop, measured against the first bar -->
    <g :style="{ opacity: clicks >= 3 ? 1 : 0, transition: 'opacity 0.4s 0.3s' }">
      <path :d="`M${X[0] + BW / 2 + 8} ${BASE - 170} H${X[3] + BW / 2}`" style="stroke:#b4b2c6; stroke-width:1.5; stroke-dasharray:5 4" />
      <text :x="X[3]" :y="BASE - 112" text-anchor="middle" class="dg-serif" style="font-size:30px; fill:#543edc">{{ t.drop }}</text>
    </g>
  </svg>
</template>
