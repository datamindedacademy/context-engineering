<!-- RAG, Extras, "A long window against RAG". A published result redrawn as three horizontal bars: the average score of one model on long-document tasks, three ways to give it the document; a column on the right gauges the tokens each way reads.
  State 01: the cap, the TOKENS cap and the first row (the whole document in the window): bar navy, its gauge full. Clicks: 1 the RAG row, violet at its click, grey after: its bar and an empty gauge with its words (its share is not on the slide); 2 the route row, violet: its bar and its gauge filled to its share. Each row: a bold label on the left, the bar, its value at its end, the gauge (an 80 px grey track, filled to share) with its words under it. A dashed grey line at the first bar's value runs down to the RAG row from click 1, to the route row from click 2.
  diagram: cap, max (the value of a full bar), tokens (cap), bars: [{ label, cost (words under the gauge), share (0 to 1, none for an empty gauge), value }] (three). -->
<script setup lang="ts">
import { useDg } from '../../composables/useDg'
const { t, clicks, now } = useDg()
const ROW = [44, 124, 204]
const X0 = 300
const W = 360
const GX = 760
const GW = 80
const len = (v: number) => (v / (t.value.max ?? 50)) * W
const tone = (i: number) => (i === 0 ? '#080635' : now(i) ? '#543edc' : '#b4b2c6')
</script>

<template>
  <svg class="dg" viewBox="0 0 868 270">
    <text x="0" y="20" class="dg-cap">{{ t.cap }}</text>
    <text :x="GX" y="20" class="dg-cap">{{ t.tokens }}</text>
    <DgStep :at="1">
      <path :d="`M${X0 + len(t.bars[0].value)} ${ROW[0] + 52} V${clicks >= 2 ? ROW[2] + 56 : ROW[1] + 56}`" style="stroke:#b4b2c6; stroke-width:1.5; stroke-dasharray:5 4" />
    </DgStep>
    <DgStep v-for="(b, i) in t.bars" :key="i" :at="i" :appear="i > 0">
      <text x="0" :y="ROW[i] + 34" class="dg-b" :style="{ fontSize: '17px', fill: i > 0 && !now(i) ? '#8a88a3' : '#080635' }">{{ b.label }}</text>
      <rect :x="X0" :y="ROW[i] + 6" :width="len(b.value)" height="44" rx="4" :style="{ fill: tone(i), transition: 'fill 0.4s' }" />
      <text :x="X0 + len(b.value) + 12" :y="ROW[i] + 37" class="dg-serif" :style="{ fontSize: '26px', fill: i > 0 && !now(i) ? '#8a88a3' : tone(i) }">{{ b.value }}</text>
      <rect :x="GX" :y="ROW[i] + 16" :width="GW" height="10" rx="3" style="fill:#e9e8f0" />
      <rect v-if="b.share" :x="GX" :y="ROW[i] + 16" :width="GW * b.share" height="10" rx="3" :style="{ fill: tone(i), transition: 'fill 0.4s' }" />
      <text :x="GX" :y="ROW[i] + 46" class="dg-note">{{ b.cost }}</text>
    </DgStep>
  </svg>
</template>
