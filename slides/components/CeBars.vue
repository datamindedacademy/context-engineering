<script setup lang="ts">
// Horizontal bar chart in house style. Grey bars, accent only on the bars under
// discussion (`key`). Every bar is labelled directly, so no legend is needed.
// `gap: true` adds space above a row to start a new group. viewBox = rendered px.
import { computed } from 'vue'

interface Bar { label: string; value: number; key?: boolean; gap?: boolean; note?: string }
const props = withDefaults(defineProps<{ bars: Bar[]; max?: number; unit?: string; decimals?: number; labelWidth?: number; shown?: number }>(),
  { max: 100, unit: '%', decimals: 0, labelWidth: 300, shown: 99 })

const W = 868, ROW = 40, BAR = 28, GAPROW = 16
const plotW = computed(() => W - props.labelWidth - 90)
const rows = computed(() => {
  let y = 0
  return props.bars.map((b, i) => { if (b.gap && i > 0) y += GAPROW; const r = { ...b, i, y }; y += ROW; return r })
})
const H = computed(() => (rows.value.length ? rows.value[rows.value.length - 1].y + ROW : 0))
const fmt = (v: number) => `${v.toFixed(props.decimals)}${props.unit}`
</script>

<template>
  <svg :viewBox="`0 0 ${W} ${H}`" class="ce-bars" role="img" :aria-label="bars.map(b => `${b.label}: ${fmt(b.value)}`).join('; ')">
    <g v-for="r in rows" :key="r.i" :class="['row', { key: r.key, hidden: r.i >= shown }]">
      <title>{{ r.label }}: {{ fmt(r.value) }}</title>
      <text :x="labelWidth - 14" :y="r.y + ROW / 2 + 7" text-anchor="end" class="lab">{{ r.label }}</text>
      <rect :x="labelWidth" :y="r.y + (ROW - BAR) / 2" :width="Math.max(2, (r.value / max) * plotW)" :height="BAR" rx="4" />
      <text :x="labelWidth + (r.value / max) * plotW + 10" :y="r.y + ROW / 2 + 7" class="val">{{ fmt(r.value) }}</text>
    </g>
    <line :x1="labelWidth" :x2="labelWidth" y1="0" :y2="H" class="base" />
  </svg>
</template>

<style scoped>
.ce-bars { display: block; width: 100%; height: auto; }
.lab { font-size: 20px; fill: var(--ce-ink); }
.val { font-size: 20px; font-weight: 700; fill: var(--ce-ink); }
.row rect { fill: var(--ce-line-off); }
.row.key rect { fill: var(--ce-accent); }
.row.key .lab { font-weight: 700; }
.row.hidden { opacity: 0; }
.base { stroke: var(--ce-ink); stroke-width: 2; }
</style>
