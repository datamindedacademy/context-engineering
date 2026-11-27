<!-- Skills, "What it provides". The trade-off of the method in Mario's form (Subagents, "Isolation buys a clean context, and costs a handoff"), in the words of the RAG chapter: two columns of tags (sm-tag), WHAT IT PROVIDES on the left, WHAT TO KEEP IN MIND on the right. A strip on top draws the mechanism the title names: the ticket, the description it matches (the shared words violet) and the procedure that loads, left to right with two labelled arrows. HTML columns; the strip is SVG.
  State 01: the strip. Clicks: 1 the left column (its cap violet), 2 the right column; the left column turns grey (said).
  diagram: flow: { ticket: { cap, lines }, desc: { cap, lines }, proc: { cap, lines }, hit (the words the ticket and the description share), match, loads }, get: { cap, items: [{ b, s? }] }, pay: { cap, items: [{ b, s? }] } (three items each, b bold, s an optional short grey line). -->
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
</script>

<template>
  <div>
    <svg class="dg" viewBox="0 0 868 96" style="margin-top: 6px">
      <g v-for="(k, i) in ['ticket', 'desc', 'proc']" :key="k">
        <text :x="BX[i]" :y="BY - 10" class="dg-cap">{{ f[k].cap }}</text>
        <rect :x="BX[i]" :y="BY" :width="BW[i]" :height="BH" rx="8" :class="i === 1 ? 'ix-tag' : 'ix-card'" />
        <rect v-if="i === 1" :x="BX[i]" :y="BY" width="4" :height="BH" class="ix-bar" />
        <text v-for="(l, j) in f[k].lines" :key="j" :x="BX[i] + 16" :y="BY + 27 + j * 21"
          :class="i === 0 ? 'dg-serif' : (i === 2 && j === 0 ? 'dg-b' : '')"
          :style="i === 1 ? MONO : (i === 0 ? { fontSize: '16px' } : { fontSize: j === 0 ? '16px' : '14px', fill: j === 0 ? undefined : '#8a88a3' })">
          <tspan>{{ parts(l)[0] }}</tspan><tspan class="dg-violet dg-b">{{ parts(l)[1] }}</tspan><tspan>{{ parts(l)[2] }}</tspan>
        </text>
      </g>
      <DgArrow :d="`M${BX[0] + BW[0] + 8} ${BY + BH / 2} H${BX[1] - 8}`" tone="violet" />
      <text :x="(BX[0] + BW[0] + BX[1]) / 2" :y="BY + BH / 2 - 8" text-anchor="middle" class="dg-note">{{ f.match }}</text>
      <DgArrow :d="`M${BX[1] + BW[1] + 8} ${BY + BH / 2} H${BX[2] - 8}`" tone="navy" />
      <text :x="(BX[1] + BW[1] + BX[2]) / 2" :y="BY + BH / 2 - 8" text-anchor="middle" class="dg-note">{{ f.loads }}</text>
    </svg>

    <div style="display: grid; grid-template-columns: 1fr 1fr; gap: 48px; margin-top: 22px">
      <div v-click="1">
        <div :class="{ 'ix-done': clicks >= 2 }">
          <div class="ix-cap" :style="{ color: clicks >= 2 ? '#8a88a3' : '#543edc', transition: 'color 0.4s' }">{{ t.get.cap }}</div>
          <div style="display: flex; flex-direction: column; gap: 10px; margin-top: 10px">
            <div v-for="(it, i) in t.get.items" :key="i" class="sm-tag"><b>{{ it.b }}</b><span v-if="it.s">{{ it.s }}</span></div>
          </div>
        </div>
      </div>
      <div v-click="2">
        <div class="ix-cap">{{ t.pay.cap }}</div>
        <div style="display: flex; flex-direction: column; gap: 10px; margin-top: 10px">
          <div v-for="(it, i) in t.pay.items" :key="i" class="sm-tag"><b>{{ it.b }}</b><span v-if="it.s">{{ it.s }}</span></div>
        </div>
      </div>
    </div>
  </div>
</template>
