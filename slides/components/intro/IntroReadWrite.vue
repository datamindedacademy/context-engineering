<!-- Introduction, Extras, "How much an agent reads". A unit chart of one agent task: what the model writes (one square) against what it reads (a hundred squares).
  State 01: the unit (a note). Caps under the squares. Clicks: 1 WRITES: one violet square; 2 READS: a 10 x 10 grid fills row by row, the ratio in violet and the reason under it (the written square turns navy).
  diagram: unit, wrote (cap), read (cap), ratio, why: [2 lines]. -->
<script setup lang="ts">
import { useDg } from '../../composables/useDg'
const { t, clicks, now } = useDg()
const S = 22, G = 5, GX = 400, GY = 24
</script>

<template>
  <svg class="dg" viewBox="0 0 868 340">
    <text x="200" y="24" text-anchor="middle" class="dg-note">{{ t.unit }}</text>

    <DgStep :at="1">
      <text x="200" :y="GY + 10 * (S + G) + 22" text-anchor="middle" class="dg-cap" :class="{ 'dg-violet': now(1) }">{{ t.wrote }}</text>
      <rect :x="200 - S / 2" :y="GY + 9 * (S + G)" :width="S" :height="S" rx="3"
        :style="{ fill: now(1) ? '#ece9fc' : '#e8e8f0', stroke: now(1) ? '#543edc' : '#080635', strokeWidth: 1.5, transition: 'fill 0.4s, stroke 0.4s' }" />
    </DgStep>

    <DgStep :at="2">
      <text :x="GX + (10 * (S + G) - G) / 2" :y="GY + 10 * (S + G) + 22" text-anchor="middle" class="dg-cap dg-violet">{{ t.read }}</text>
      <template v-for="r in 10" :key="r">
        <rect v-for="c in 10" :key="c" :x="GX + (c - 1) * (S + G)" :y="GY + (10 - r) * (S + G)" :width="S" :height="S" rx="3"
          :style="{ fill: '#ece9fc', stroke: '#543edc', strokeWidth: 1.5, opacity: clicks >= 2 ? 1 : 0, transition: `opacity 0.15s ${((r - 1) * 0.08).toFixed(2)}s` }" />
      </template>
      <text :x="GX + 10 * (S + G) + 20" :y="GY + 110" class="dg-b dg-violet" style="font-size:22px">{{ t.ratio }}</text>
      <text v-for="(l, i) in t.why" :key="i" :x="GX + 10 * (S + G) + 20" :y="GY + 140 + i * 20" class="dg-note">{{ l }}</text>
    </DgStep>
  </svg>
</template>
