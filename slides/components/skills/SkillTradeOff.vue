<!-- Skills, "What you get, what you pay" (titled "The team's steps load if the description matches"). The trade-off of the method in Mario's form (Subagents, "Isolation buys a clean context, and costs a handoff"), in the words of the RAG chapter, as the grid of RagGetPay. A strip on top draws the mechanism the title names: the ticket, the description it matches (the shared words violet) and the body that loads, left to right with two labelled arrows. Under it a 3 x 2 grid: WHAT IT PROVIDES on the left, WHAT TO KEEP IN MIND on the right; each cell a small drawing and a short bold line (the sentences are in the notes). All SVG.
  Left: two tickets, one set of steps; a window with only the thin lines of the skills at its floor, the skills on disk beside it; a person who changes one file. Right: a ticket and a description whose violet words line up; a whole body that fills the window; a skill whose dashed arrow stops before an empty slot (?).
  State 01: the strip. Clicks: 1 the left column (its cap violet), 2 the right column; the left column turns grey (said).
  diagram: flow: { ticket: { cap, lines }, desc: { cap, lines }, proc: { cap, lines }, hit (the words the ticket and the description share), match, loads }, get: { cap, items }, pay: { cap, items } (three items each; an item is one string or one string per line, two lines at most). -->
<script setup lang="ts">
import { computed } from 'vue'
import { useDg } from '../../composables/useDg'
const { t, clicks } = useDg()
const f = computed(() => t.value.flow)
// the strip: three boxes, BX their left edges, BW their widths, from y BY with height BH
const BX = [0, 320, 640], BW = [244, 250, 228], BY = 26, BH = 64
const MONO = { fontFamily: 'ui-monospace, Menlo, monospace', fontSize: '13px' }
const parts = (l: string) => {
  const h = f.value?.hit ?? ''
  const i = h ? l.indexOf(h) : -1
  return i < 0 ? [l, '', ''] : [l.slice(0, i), h, l.slice(i + h.length)]
}
// the baseline of line j of n in a strip box, centred
const lineY = (j: number, n: number) => Math.round(BY + BH / 2 + 6 - (n - 1) * 10.5 + j * 21)

// the grid: two columns (left edges COL), three rows (tops ROW), cells W x H
const NAVY = '#080635', VIOLET = '#543edc', GREY = '#b4b2c6'
const COL = [0, 464], ROW = [28, 106, 184], W = 404, H = 70
const leftDone = computed(() => clicks.value >= 2)
// the colours of one column: c the system, v look here; a said column is grey
const ink = (done: boolean) => ({ c: done ? GREY : NAVY, v: done ? GREY : VIOLET, fill: done ? '#f3f3f7' : '#ece9fc', slab: done ? '#f3f3f7' : '#e8e8f0', text: done ? '#8a88a3' : NAVY, tone: done ? 'grey' : 'navy', vtone: done ? 'grey' : 'violet' } as const)
const L = computed(() => ink(leftDone.value))
const R = ink(false)
const lines = (it: string | string[]) => (Array.isArray(it) ? it : [it])
const cx = (c: number) => COL[c] + 62, cy = (r: number) => ROW[r] + H / 2
</script>

<template>
  <div>
    <svg class="dg" viewBox="0 0 868 96" style="margin-top: 6px">
      <g v-for="(k, i) in ['ticket', 'desc', 'proc']" :key="k">
        <text :x="BX[i]" :y="BY - 10" class="dg-cap">{{ f[k].cap }}</text>
        <rect :x="BX[i]" :y="BY" :width="BW[i]" :height="BH" rx="8" :class="i === 1 ? 'ix-tag' : 'ix-card'" />
        <rect v-if="i === 1" :x="BX[i]" :y="BY" width="4" :height="BH" class="ix-bar" />
        <text v-for="(l, j) in f[k].lines" :key="j" :x="BX[i] + 16" :y="lineY(j, f[k].lines.length)"
          :class="i === 0 ? 'dg-serif' : (i === 2 ? 'dg-b' : '')"
          :style="i === 1 ? MONO : { fontSize: '16px' }">
          <tspan>{{ parts(l)[0] }}</tspan><tspan class="dg-violet dg-b">{{ parts(l)[1] }}</tspan><tspan>{{ parts(l)[2] }}</tspan>
        </text>
      </g>
      <DgArrow :d="`M${BX[0] + BW[0] + 8} ${BY + BH / 2} H${BX[1] - 8}`" tone="violet" />
      <text :x="(BX[0] + BW[0] + BX[1]) / 2" :y="BY + BH / 2 - 8" text-anchor="middle" class="dg-note">{{ f.match }}</text>
      <DgArrow :d="`M${BX[1] + BW[1] + 8} ${BY + BH / 2} H${BX[2] - 8}`" tone="navy" />
      <text :x="(BX[1] + BW[1] + BX[2]) / 2" :y="BY + BH / 2 - 8" text-anchor="middle" class="dg-note">{{ f.loads }}</text>
    </svg>

    <svg class="dg" viewBox="0 0 868 256" style="margin-top: 14px">
      <!-- the cells: a pale tag with a bar, the line right of the drawing -->
      <template v-for="ci in [0, 1]" :key="ci">
        <g v-if="clicks >= ci + 1">
          <text :x="COL[ci]" y="14" class="dg-cap" :style="{ fill: ci === 0 && leftDone ? '#8a88a3' : VIOLET, transition: 'fill 0.4s' }">{{ ci === 0 ? t.get.cap : t.pay.cap }}</text>
          <g v-for="(item, r) in (ci === 0 ? t.get.items : t.pay.items)" :key="r">
            <rect :x="COL[ci]" :y="ROW[r]" :width="W" :height="H" rx="6" class="ix-tag" />
            <rect :x="COL[ci]" :y="ROW[r]" width="4" :height="H" :style="{ fill: ci === 0 && leftDone ? GREY : VIOLET }" />
            <text v-for="(l, j) in lines(item)" :key="j" :x="COL[ci] + 136" :y="cy(r) + 7 - (lines(item).length - 1) * 12 + j * 24" class="dg-b"
              :style="{ fontSize: '19px', fill: ci === 0 ? L.text : R.text, transition: 'fill 0.4s' }">{{ l }}</text>
          </g>
        </g>
      </template>

      <g v-if="clicks >= 1">
        <!-- left 1 · two tickets, one set of steps -->
        <g v-for="k in 2" :key="`t${k}`">
          <rect :x="cx(0) - 50" :y="cy(0) - 23 + (k - 1) * 26" width="26" height="20" rx="3" :style="{ fill: '#fff', stroke: L.c, strokeWidth: 1.5 }" />
          <rect :x="cx(0) - 45" :y="cy(0) - 17 + (k - 1) * 26" width="16" height="2.5" rx="1" :style="{ fill: L.c }" />
          <rect :x="cx(0) - 45" :y="cy(0) - 11 + (k - 1) * 26" width="11" height="2.5" rx="1" :style="{ fill: L.c }" />
          <DgArrow :d="`M${cx(0) - 20} ${cy(0) - 13 + (k - 1) * 26} L${cx(0) + 6} ${cy(0) - 4 + (k - 1) * 8}`" :tone="L.tone" :width="1.5" />
        </g>
        <IxGlyph kind="doc" :x="cx(0) + 26" :y="cy(0)" :s="1.1" :tone="L.vtone" />

        <!-- left 2 · up front, only one thin line per skill at the floor of the window; the skills wait on disk -->
        <rect :x="cx(0) - 34" :y="cy(1) - 30" width="44" height="60" rx="5" :style="{ fill: '#fff', stroke: L.c, strokeWidth: 2 }" />
        <rect :x="cx(0) - 28" :y="cy(1) + 4" width="32" height="20" rx="2" :style="{ fill: L.slab, stroke: L.c, strokeWidth: 1.2 }" />
        <rect v-for="k in 4" :key="`l${k}`" :x="cx(0) - 24" :y="cy(1) + 4 + k * 3.8" width="24" height="1.8" rx="0.9" :style="{ fill: L.c }" />
        <IxGlyph v-for="k in 2" :key="`d${k}`" kind="doc" :x="cx(0) + 30 + (k - 1) * 12" :y="cy(1) - 8 + (k - 1) * 16" :s="0.62" :tone="L.tone" />

        <!-- left 3 · a person changes one file -->
        <IxGlyph kind="head" :x="cx(0) - 30" :y="cy(2)" :s="0.95" :tone="L.tone" />
        <DgArrow :d="`M${cx(0) - 14} ${cy(2)} H${cx(0) + 10}`" :tone="L.tone" :width="1.5" />
        <IxGlyph kind="doc" :x="cx(0) + 28" :y="cy(2)" :s="1.1" :tone="L.vtone" />
      </g>

      <g v-if="clicks >= 2">
        <!-- right 1 · the ticket and the description: their violet words line up -->
        <rect :x="cx(1) - 48" :y="cy(0) - 16" width="40" height="32" rx="4" :style="{ fill: '#fff', stroke: NAVY, strokeWidth: 1.5 }" />
        <rect :x="cx(1) - 42" :y="cy(0) - 8" width="26" height="3" rx="1.5" :style="{ fill: NAVY }" />
        <rect :x="cx(1) - 42" :y="cy(0) + 3" width="18" height="4" rx="2" :style="{ fill: VIOLET }" />
        <DgArrow :d="`M${cx(1) - 4} ${cy(0)} H${cx(1) + 12}`" tone="violet" :width="1.5" />
        <rect :x="cx(1) + 16" :y="cy(0) - 16" width="42" height="32" rx="4" style="fill:#fff; stroke:#b4b2c6; stroke-width:1.2" />
        <rect :x="cx(1) + 16" :y="cy(0) - 16" width="3.5" height="32" :style="{ fill: VIOLET }" />
        <rect :x="cx(1) + 25" :y="cy(0) - 8" width="26" height="3" rx="1.5" :style="{ fill: NAVY }" />
        <rect :x="cx(1) + 25" :y="cy(0) + 3" width="18" height="4" rx="2" :style="{ fill: VIOLET }" />

        <!-- right 2 · every load reads the whole body: it fills the window -->
        <IxGlyph kind="doc" :x="cx(1) - 34" :y="cy(1)" :s="1.1" />
        <DgArrow :d="`M${cx(1) - 18} ${cy(1)} H${cx(1) + 4}`" :width="1.5" />
        <rect :x="cx(1) + 10" :y="cy(1) - 30" width="40" height="60" rx="5" :style="{ fill: '#fff', stroke: NAVY, strokeWidth: 2 }" />
        <rect :x="cx(1) + 15" :y="cy(1) + 16" width="30" height="8" rx="2" style="fill:#e8e8f0; stroke:#080635; stroke-width:1.2" />
        <rect :x="cx(1) + 15" :y="cy(1) - 24" width="30" height="36" rx="2" :style="{ fill: '#ece9fc', stroke: VIOLET, strokeWidth: 1.5 }" />
        <rect v-for="k in 5" :key="`b${k}`" :x="cx(1) + 20" :y="cy(1) - 24 + k * 6" width="20" height="2" rx="1" :style="{ fill: VIOLET, opacity: 0.6 }" />

        <!-- right 3 · it may not load: the dashed arrow stops before the empty slot -->
        <IxGlyph kind="doc" :x="cx(1) - 38" :y="cy(2)" :s="1.1" />
        <path :d="`M${cx(1) - 22} ${cy(2)} H${cx(1) - 4}`" :style="{ stroke: NAVY, strokeWidth: 1.5, strokeDasharray: '3 3', fill: 'none' }" />
        <rect :x="cx(1) + 10" :y="cy(2) - 30" width="40" height="60" rx="5" :style="{ fill: '#fff', stroke: NAVY, strokeWidth: 2 }" />
        <rect :x="cx(1) + 15" :y="cy(2) + 16" width="30" height="8" rx="2" style="fill:#e8e8f0; stroke:#080635; stroke-width:1.2" />
        <rect :x="cx(1) + 15" :y="cy(2) - 22" width="30" height="32" rx="2" :style="{ fill: 'none', stroke: VIOLET, strokeWidth: 1.5, strokeDasharray: '3 3' }" />
        <text :x="cx(1) + 30" :y="cy(2) - 1" text-anchor="middle" class="dg-b" style="font-size:16px; fill:#543edc">?</text>
      </g>
    </svg>
  </div>
</template>
