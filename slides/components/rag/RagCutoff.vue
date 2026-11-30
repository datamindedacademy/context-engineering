<!-- RAG, "Every model stops learning at its training cutoff" (30 November 2026). A timeline of well-known models: one row per model, a filled dot at its training cutoff, a hollow dot at its release, a line between them. The dates are the providers' own (the page's source line and the outline card name the pages).
  State 01: the year axis and the rows. Clicks: 1 the gap of one row (the row named by `mark`) turns violet with its label: the months between what the model knows and the day it was released; 2 a violet tag under the chart: your documents are in no training data, at any date.
  diagram: years: [first, last] (the axis, whole years), legend: [cutoff, release], models: [{ name, cutoff: 'YYYY-MM', release: 'YYYY-MM' }] (oldest first), mark (index of the row whose gap is named at click 1), gap (its label), yours: [bold line, grey line]. -->
<script setup lang="ts">
import { computed } from 'vue'
import { useDg } from '../../composables/useDg'
const { t, now, past } = useDg()
const N = '#080635', V = '#543edc', G = '#8a88a3'
const X0 = 200, X1 = 856
const months = (d: string) => { const [y, m] = d.split('-').map(Number); return y * 12 + (m - 1) }
const span = computed(() => [t.value.years[0] * 12, (t.value.years[1] + 1) * 12])
const x = (d: string) => X0 + ((months(d) - span.value[0]) / (span.value[1] - span.value[0])) * (X1 - X0)
const years = computed(() => Array.from({ length: t.value.years[1] - t.value.years[0] + 2 }, (_, i) => t.value.years[0] + i))
const H = computed(() => Math.min(30, 212 / (t.value.models?.length ?? 1)))
const y = (i: number) => 48 + i * H.value
const on1 = computed(() => now(1) || past(1))
</script>

<template>
  <svg class="dg" viewBox="0 0 868 340">
    <!-- the legend -->
    <circle cx="206" cy="8" r="5" :style="{ fill: N }" />
    <text x="218" y="13" style="font-size:14px; fill:#080635">{{ t.legend[0] }}</text>
    <circle cx="366" cy="8" r="5" :style="{ fill: '#fff', stroke: N, strokeWidth: 1.8 }" />
    <text x="378" y="13" style="font-size:14px; fill:#080635">{{ t.legend[1] }}</text>

    <!-- the years -->
    <g v-for="yr in years" :key="yr">
      <path :d="`M${x(yr + '-01')} 28 V${y(t.models.length) - 6}`" style="stroke:#e4e3ec; stroke-width:1" />
      <text v-if="yr <= t.years[1]" :x="(x(yr + '-01') + x(yr + 1 + '-01')) / 2" :y="y(t.models.length) + 12" text-anchor="middle" :style="{ fontSize: '14px', fill: G }">{{ yr }}</text>
    </g>

    <!-- one row per model: its cutoff, its release, the gap between -->
    <g v-for="(m, i) in t.models" :key="i">
      <text x="0" :y="y(i) + 5" :style="{ fontSize: '15px', fontWeight: i === t.mark && on1 ? 700 : 400, fill: i === t.mark && now(1) ? V : N }">{{ m.name }}</text>
      <path :d="`M${x(m.cutoff)} ${y(i)} H${x(m.release)}`" :style="{ stroke: i === t.mark && now(1) ? V : '#b4b2c6', strokeWidth: i === t.mark && on1 ? 4 : 2.5, transition: 'stroke 0.4s' }" />
      <circle :cx="x(m.cutoff)" :cy="y(i)" r="6" :style="{ fill: i === t.mark && now(1) ? V : N, transition: 'fill 0.4s' }" />
      <circle :cx="x(m.release)" :cy="y(i)" r="6" :style="{ fill: '#fff', stroke: i === t.mark && now(1) ? V : N, strokeWidth: 1.8 }" />
    </g>

    <!-- 1 · the gap of one row, named -->
    <DgStep :at="1">
      <text :x="x(t.models[t.mark].release) + 14" :y="y(t.mark) + 5" class="dg-b" :style="{ fontSize: '14px', fill: now(1) ? V : N }">{{ t.gap }}</text>
    </DgStep>

    <!-- 2 · your documents are in no training data -->
    <DgStep :at="2">
      <DgTag :x="0" :y="288" :w="868" :h="50" :lines="t.yours[0]" :size="18" :bar="now(2) ? 'violet' : 'navy'" :hi="now(2)" />
    </DgStep>
  </svg>
</template>
