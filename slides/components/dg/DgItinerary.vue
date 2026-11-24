<!-- The itinerary card of the running example: a white card, the cap ITINERARY, one row per item, a rule, the total. Use it inside <svg class="dg">.
  x, y: top left. s: scale (1 = 280 x 300). size: font size (15). muted: labels and lines grey (a callback).
  rows: [{ label, value?, line?, hi?, bold? }], drawn 32 apart from the top. value: text right of the label; line: a dash of that width instead.
  hi: true (label and value violet and bold) | 'value' (only the value). bold: value bold when not hi. total: one row of the same shape, under the rule. -->
<script setup lang="ts">
type Row = { label: string, value?: string, line?: number, hi?: boolean | 'value', bold?: boolean }
const p = withDefaults(defineProps<{ x?: number, y?: number, s?: number, size?: number, muted?: boolean, rows: Row[], total?: Row }>(), { x: 0, y: 0, s: 1 })
const GT = '#8a88a3', V = '#543edc'
const fs = () => (p.size ? { fontSize: `${p.size}px` } : {})
const labelStyle = (r: Row) => ({ ...fs(), fill: r.hi === true ? V : p.muted ? GT : undefined, transition: 'fill 0.4s' })
const valueStyle = (r: Row) => ({ ...fs(), fill: r.hi ? V : p.muted ? GT : undefined, transition: 'fill 0.4s' })
const lineTone = (r: Row) => (r.hi ? 'v' : p.muted ? 'g' : '')
</script>

<template>
  <g :transform="`translate(${x} ${y}) scale(${s})`">
    <rect x="0" y="0" width="280" height="300" rx="10" class="ix-card" />
    <text x="22" y="30" class="dg-cap" :style="size ? { fontSize: `${size}px` } : undefined">ITINERARY</text>
    <g v-for="(r, i) in rows" :key="i">
      <text x="22" :y="66 + i * 32" :class="{ 'dg-b': r.hi === true }" :style="labelStyle(r)">{{ r.label }}</text>
      <text v-if="r.value" x="114" :y="66 + i * 32" :class="{ 'dg-b': r.hi || r.bold }" :style="valueStyle(r)">{{ r.value }}</text>
      <path v-else-if="r.line" :d="`M114 ${62 + i * 32} H${114 + r.line}`" class="dg-line" :class="lineTone(r)" />
    </g>
    <template v-if="total">
      <path d="M22 250 H258" class="dg-line g" />
      <text x="22" y="280" :class="{ 'dg-b': total.hi === true }" :style="labelStyle(total)">{{ total.label }}</text>
      <text v-if="total.value" x="114" y="280" :class="{ 'dg-b': total.hi || total.bold }" :style="valueStyle(total)">{{ total.value }}</text>
      <path v-else-if="total.line" :d="`M114 276 H${114 + total.line}`" class="dg-line" :class="lineTone(total)" />
    </template>
  </g>
</template>
