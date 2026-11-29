<!-- Skills, the chapter's window: the support agent's context window (DgWindow) with only what the chapter's point needs. Used by "The instructions grow", "One procedure per ticket", "Three levels", "A script runs outside the window", "Always needed stays put" and "A skill may not load".
  Use it inside <svg class="dg">. Bottom up: the instructions, drawn as one block that visibly holds its rows (the five procedures, or one line per skill), then the ticket, then more (what the slide adds: a tool call, a procedure, a reference, a script's output).
  x, y, w, h, cap: the frame, as DgWindow. muted: the instructions, its rows and the ticket grey (a callback); more keeps its own tones.
  instr: the label at the top of the instructions block. sub: an optional second line under it (13px), what the rows are. rows: strings or { label, hi, mono, size }: one white row each, top down, inside the block; hi: a click or a list of clicks where the row is violet. rowH (26): their height. mono: all rows in monospace. ticket: the ticket slab's label. tools: an optional DgWindow slab between the instructions and the ticket, for tool definitions (navy by default; "Three levels" shows the skill tools). more: DgWindow slabs.
  Default slot: { s, frame, rows, ix } with s the slab boxes bottom up (as DgWindow: 0 the instructions block, then the tools when given, then the ticket, then more), rows the row boxes top down { x, y, w, h }, ix: the index of each part in s, { instr: 0, tools, ticket, more } (without tools: tools -1, ticket 1, more 2). Slot `slab`: as DgWindow.
  diagram: none of its own; the slide component passes the words. -->
<script setup lang="ts">
import { computed } from 'vue'
import { useDg } from '../../composables/useDg'

type Slab = Record<string, any>
type Row = { label: string, hi?: number | number[], mono?: boolean, size?: number }
const p = withDefaults(defineProps<{
  x?: number, y?: number, w?: number, h?: number, cap?: string, muted?: boolean,
  instr: string, sub?: string, rows?: (string | Row)[], rowH?: number, mono?: boolean, ticket: string, tools?: Slab, more?: Slab[],
}>(), { x: 330, y: 30, w: 210, h: 310, cap: 'CONTEXT WINDOW', rows: () => [], rowH: 26, more: () => [] })
const { clicks } = useDg()

// the header of the instructions block: its label, and the sub line when there is one
const HEAD = computed(() => (p.sub ? 46 : 30))
const R = computed(() => p.rows.map((r) => (typeof r === 'string' ? { label: r } : r) as Row))
const instrH = computed(() => (R.value.length ? HEAD.value + R.value.length * (p.rowH + 4) + 6 : 26))
const slabs = computed(() => [
  { h: instrH.value, tone: p.muted ? 'soft' : 'navy', ...(R.value.length ? {} : { label: p.instr, muted: p.muted }) },
  ...(p.tools ? [{ h: 26, tone: 'navy', ...p.tools }] : []),
  { label: p.ticket, h: 22, ...(p.muted ? { muted: true } : {}) },
  ...p.more,
])
const ix = computed(() => (p.tools ? { instr: 0, tools: 1, ticket: 2, more: 3 } : { instr: 0, tools: -1, ticket: 1, more: 2 }))
const rowBoxes = (b: { x: number, y: number, w: number }) =>
  R.value.map((_, j) => ({ x: b.x + 10, y: b.y + HEAD.value + j * (p.rowH + 4), w: b.w - 20, h: p.rowH }))
const isHi = (r: Row) => !p.muted && r.hi != null && (Array.isArray(r.hi) ? r.hi : [r.hi]).includes(clicks.value)
const rowStyle = (r: Row) => ({
  fontSize: `${r.size ?? (p.mono || r.mono ? 13 : 15)}px`,
  ...(p.mono || r.mono ? { fontFamily: 'ui-monospace, Menlo, monospace' } : {}),
  ...(p.muted ? { fill: '#8a88a3' } : {}),
})
</script>

<template>
  <DgWindow :x="x" :y="y" :w="w" :h="h" :cap="cap" :muted="muted" :slabs="slabs">
    <template #slab="sp"><slot name="slab" v-bind="sp" /></template>
    <template #default="{ s, frame }">
      <g v-if="R.length">
        <text :x="s[0].x + s[0].w / 2" :y="s[0].y + 20" text-anchor="middle" class="dg-b" :style="{ fontSize: '15px', ...(muted ? { fill: '#8a88a3' } : {}) }">{{ instr }}</text>
        <text v-if="sub" :x="s[0].x + s[0].w / 2" :y="s[0].y + 37" text-anchor="middle" style="font-size:13px; fill:#5f5b78">{{ sub }}</text>
        <DgSlab v-for="(b, j) in rowBoxes(s[0])" :key="j" :x="b.x" :y="b.y" :w="b.w" :h="b.h" :tone="isHi(R[j]) ? 'violet' : 'paper'">
          <text :x="b.x + b.w / 2" :y="Math.round(b.y + b.h / 2 + (rowStyle(R[j]).fontSize === '13px' ? 4.5 : 5))" text-anchor="middle" :style="rowStyle(R[j])">{{ R[j].label }}</text>
        </DgSlab>
      </g>
      <slot :s="s" :frame="frame" :rows="rowBoxes(s[0])" :ix="ix" />
    </template>
  </DgWindow>
</template>
