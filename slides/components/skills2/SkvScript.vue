<!-- Skills (draft v2), "Isolate computation in a script that the skill calls". Design advice, in the part "Designing a good skill" (presenter, 1 December 2026): the steps of SKILL.md that compute something leave the words and go into a script. Left: SKILL.md. Right: the script, outside the window, and above it what it prints. The example is the refund skill of the exercise (refund_facts.py).
  State 01: SKILL.md with three steps in words that compute, and their label (the model computes). Clicks: 1 the three steps are struck out; one violet step runs the script, with an arrow to the script in its dashed frame; 2 the script's output, with an arrow up from the script and its cap: only this enters the window.
  diagram: file, title, first, words: [3 lines], run, last, computes, outside (cap), script, enters (cap), output: [2 lines]. -->
<script setup lang="ts">
import { useDg } from '../../composables/useDg'
const { t, now, clicks } = useDg()
const MONO = 'ui-monospace, Menlo, monospace'
const VIOLET = '#543edc', NAVY = '#080635', GREY = '#8a88a3'
const WY = (k: number) => 134 + k * 28
</script>

<template>
  <svg class="dg" viewBox="0 0 868 340">
    <text x="20" y="18" class="dg-note" :style="{ fontFamily: MONO }">{{ t.file }}</text>
    <rect x="20" y="28" width="330" height="300" rx="8" :style="{ fill: '#fff', stroke: NAVY, strokeWidth: 1.5 }" />
    <g :style="{ fontFamily: MONO }">
      <text x="40" y="66" class="dg-b" style="font-size:14px">{{ t.title }}</text>
      <text x="40" y="100" style="font-size:14px">{{ t.first }}</text>
      <g v-for="(l, k) in t.words" :key="k">
        <text x="40" :y="WY(k)" :style="{ fontSize: '14px', fill: clicks >= 1 ? GREY : NAVY, transition: 'fill 0.4s' }">{{ l }}</text>
        <path v-if="clicks >= 1" :d="`M36 ${WY(k) - 5} h${l.length * 8.5 + 8}`" :style="{ stroke: GREY, strokeWidth: 1.5 }" />
      </g>
      <text v-click="1" x="40" :y="WY(3) + 6" class="dg-b" :style="{ fontSize: '14px', fill: VIOLET }">{{ t.run }}</text>
      <text x="40" :y="WY(4) + 12" style="font-size:14px">{{ t.last }}</text>
    </g>
    <path :d="`M360 ${WY(0) - 12} h8 V${WY(2) + 4} h-8`" class="dg-line" :class="now(0) ? 'v' : 'g'" />
    <text x="380" :y="WY(1) + 1" class="dg-b" :style="{ fontSize: '17px', fill: now(0) ? VIOLET : GREY, transition: 'fill 0.4s' }">{{ t.computes }}</text>

    <g v-click="1">
      <DgArrow :d="`M354 ${WY(3) + 1} C 440 ${WY(3) + 1}, 470 250, 542 250`" :tone="now(1) ? 'violet' : 'navy'" />
      <rect x="548" y="186" width="304" height="130" rx="12" class="dg-frame" />
      <text x="564" y="208" class="dg-cap">{{ t.outside }}</text>
      <SkvDoc :x="566" :y="220" :w="92" :h="80" :lines="7" code :tone="now(1) ? 'violet' : 'navy'" />
      <text x="672" y="266" class="dg-b" :style="{ fontSize: '15px', fontFamily: MONO }">{{ t.script }}</text>
    </g>
    <g v-click="2">
      <DgArrow d="M700 180 V128" tone="violet" />
      <text x="548" y="42" class="dg-cap dg-violet">{{ t.enters }}</text>
      <rect x="548" y="52" width="304" height="70" rx="6" :style="{ fill: '#ece9fc', stroke: VIOLET, strokeWidth: 1.5 }" />
      <text v-for="(l, k) in t.output" :key="k" x="566" :y="82 + k * 24" :style="{ fontSize: '14.5px', fontFamily: MONO, fill: VIOLET, fontWeight: 700 }">{{ l }}</text>
    </g>
  </svg>
</template>
