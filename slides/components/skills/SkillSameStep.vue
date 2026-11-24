<!-- Skills, "Deterministic where you can" (Extras). One step of the broken-item procedure, run three times two ways: in words (the model counts, and one run counts from the wrong date) and as a script (the same answer every run).
  State 01: the step (a tag) with the order's dates. Clicks: 1 IN WORDS: three runs, the odd one coral with its note; 2 AS A SCRIPT: the script's call and three runs with the same answer; the words lane turns grey except its wrong run, which stays coral.
  diagram: step: { main, note }, lanes: [{ cap, note, runs: [{ cap, main, odd?, why? }] }] (two lanes, three runs each; odd: the wrong run, coral, with why under it). -->
<script setup lang="ts">
import { useDg } from '../../composables/useDg'
const { t } = useDg()
const LY = [104, 232], RX = [290, 480, 670], RW = 170, RH = 66
const MONO = { fontFamily: 'ui-monospace, Menlo, monospace', fontSize: '14px' }
</script>

<template>
  <svg class="dg" viewBox="0 0 868 340">
    <rect x="40" y="6" width="800" height="62" rx="6" class="ix-tag" />
    <rect x="40" y="6" width="4" height="62" class="ix-bar" />
    <text x="62" y="32" class="dg-b" style="font-size:19px">{{ t.step.main }}</text>
    <text x="62" y="55" class="dg-note">{{ t.step.note }}</text>

    <DgStep v-for="(l, i) in t.lanes" :key="i" v-slot="{ now }" :at="i + 1" after="done" :cap="l.cap" :cx="40" :cy="LY[i] + 28">
      <text x="40" :y="LY[i] + 50" class="dg-note" :style="i === 1 ? MONO : {}">{{ l.note }}</text>
      <g v-for="(r, j) in l.runs" :key="j">
        <rect :x="RX[j]" :y="LY[i]" :width="RW" :height="RH" rx="6"
          :style="r.odd ? { fill: '#fff0ec', stroke: '#fc6b51', strokeWidth: 2 } : { fill: '#fff', stroke: now ? '#080635' : '#b4b2c6', strokeWidth: 1.5 }" />
        <text :x="RX[j] + RW / 2" :y="LY[i] + 24" text-anchor="middle" class="dg-cap">{{ r.cap }}</text>
        <text :x="RX[j] + RW / 2" :y="LY[i] + 52" text-anchor="middle" class="dg-b" style="font-size:22px" :style="r.odd ? { fill: '#c2412a' } : {}">{{ r.main }}</text>
        <text v-if="r.why" :x="RX[j] + RW / 2" :y="LY[i] + RH + 22" text-anchor="middle" class="dg-note" :style="r.odd ? { fill: '#c2412a' } : {}">{{ r.why }}</text>
      </g>
    </DgStep>
  </svg>
</template>
