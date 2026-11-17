<script setup lang="ts">
// Bar chart for measured values (design/ART-DIRECTION.md 2.10): the key bar in
// the accent with its value, the other bars in --ce-line-off with muted labels.
// One number by default: the value of the key bar (`values="all"` shows every value).
import { computed } from 'vue'
import { monoWidth, textWidth } from '../utils/ce'

interface Bar { label: string, value: number, display?: string, key?: boolean }

const props = withDefaults(defineProps<{
  bars: Bar[]
  unit?: string
  max?: number
  direction?: 'horizontal' | 'vertical'
  width?: number
  height?: number
  title?: string
  values?: 'key' | 'all'
}>(), { unit: '', direction: 'horizontal', width: 868, height: 236, values: 'key' })

const maxV = computed(() => props.max ?? Math.max(...props.bars.map(b => b.value)))
const shownValue = (b: Bar) => b.display ?? `${b.value}${props.unit}`
const showValue = (b: Bar) => props.values === 'all' || b.key
const titleH = computed(() => props.title ? 40 : 0)

// Horizontal: bars share the height
const GAP = 22
const n = computed(() => props.bars.length)
const BAR = computed(() => Math.max(36, Math.min(100, (props.height - titleH.value - (n.value - 1) * GAP) / n.value)))
const labelW = computed(() => Math.min(340, Math.max(...props.bars.flatMap(b => b.label.split('\n').map(l => textWidth(l, 22, 700)))) + 20))
const valueW = computed(() => Math.max(...props.bars.filter(showValue).map(b => monoWidth(shownValue(b), 30))) + 18)
const hRows = computed(() => {
  const x0 = labelW.value
  const span = props.width - x0 - valueW.value
  return props.bars.map((b, i) => {
    const lines = b.label.split('\n')
    return { b, lines, x0, y: titleH.value + i * (BAR.value + GAP), w: Math.max(4, b.value / maxV.value * span) }
  })
})
const hHeight = computed(() => titleH.value + n.value * (BAR.value + GAP) - GAP + 2)

// Vertical
const vCols = computed(() => {
  const slot = props.width / n.value
  const bw = Math.min(140, slot * 0.6)
  const maxLines = Math.max(...props.bars.map(b => b.label.split('\n').length))
  const base = props.height - 12 - maxLines * 26
  const span = base - titleH.value - 44
  return props.bars.map((b, i) => {
    const h = Math.max(4, b.value / maxV.value * span)
    return { b, lines: b.label.split('\n'), cx: slot * i + slot / 2, bw, base, h }
  })
})
</script>

<template>
  <svg
    v-if="direction === 'horizontal'" class="ce-svg ce-bars"
    :width="width" :height="hHeight" :viewBox="`0 0 ${width} ${hHeight}`" role="img" :aria-label="title || 'Bar chart'"
  >
    <text v-if="title" class="ce-b-title" x="0" y="20">{{ title }}</text>
    <g v-for="(r, i) in hRows" :key="i">
      <text class="ce-b-label" :class="{ key: r.b.key }" :x="r.x0 - 16" :y="r.y + BAR / 2 - (r.lines.length - 1) * 13" text-anchor="end">
        <tspan v-for="(l, li) in r.lines" :key="li" :x="r.x0 - 16" :dy="li === 0 ? 0 : 26">{{ l }}</tspan>
      </text>
      <rect class="ce-b-bar" :class="{ key: r.b.key }" :x="r.x0" :y="r.y" :width="r.w" :height="BAR" rx="6" />
      <text v-if="showValue(r.b)" class="ce-b-value" :class="{ key: r.b.key }" :x="r.x0 + r.w + 12" :y="r.y + BAR / 2">{{ shownValue(r.b) }}</text>
    </g>
  </svg>
  <svg
    v-else class="ce-svg ce-bars"
    :width="width" :height="height" :viewBox="`0 0 ${width} ${height}`" role="img" :aria-label="title || 'Bar chart'"
  >
    <text v-if="title" class="ce-b-title" x="0" y="20">{{ title }}</text>
    <g v-for="(c, i) in vCols" :key="i">
      <rect class="ce-b-bar" :class="{ key: c.b.key }" :x="c.cx - c.bw / 2" :y="c.base - c.h" :width="c.bw" :height="c.h" rx="6" />
      <text v-if="showValue(c.b)" class="ce-b-value" :class="{ key: c.b.key }" :x="c.cx" :y="c.base - c.h - 22" text-anchor="middle">{{ shownValue(c.b) }}</text>
      <text class="ce-b-label" :class="{ key: c.b.key }" :x="c.cx" :y="c.base + 22" text-anchor="middle">
        <tspan v-for="(l, li) in c.lines" :key="li" :x="c.cx" :dy="li === 0 ? 0 : 26">{{ l }}</tspan>
      </text>
    </g>
  </svg>
</template>

<style scoped>
.ce-b-title { font-size: 20px; font-weight: 600; fill: var(--ce-ink); }
.ce-b-label { font-size: 22px; font-weight: 500; fill: var(--ce-muted); dominant-baseline: central; }
.ce-b-label.key { font-weight: 700; fill: var(--ce-ink); }
.ce-b-bar { fill: var(--ce-line-off); }
.ce-b-bar.key { fill: var(--ce-accent); }
.ce-b-value { font-family: var(--ce-font-num); font-size: 24px; font-weight: 500; fill: var(--ce-muted); dominant-baseline: central; }
.ce-b-value.key { font-size: 30px; font-weight: 700; fill: var(--ce-accent); }
</style>
