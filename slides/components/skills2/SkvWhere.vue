<!-- Skills (draft v2), "Facts go in the instructions, tasks in skills, hard rules in code". Three columns, one per place: a small drawing, the place (serif), when the agent gets it (cap), what belongs there.
  State 01: column 1, the instructions. Clicks: 1 a skill, 2 code, 3 the line under the columns. The current column is violet, then navy.
  diagram: cols: [{ name, cap, main }] (three), code (the word in the code box), line. -->
<script setup lang="ts">
import { useDg } from '../../composables/useDg'
const { t, now } = useDg()
const VIOLET = '#543edc', NAVY = '#080635', GREY = '#b4b2c6'
const X = [4, 294, 584], W = 280
const cx = (i: number) => X[i] + W / 2
const ink = (i: number) => (now(i) ? VIOLET : NAVY)
</script>

<template>
  <svg class="dg" viewBox="0 0 868 340">
    <DgStep v-for="(c, i) in t.cols" :key="i" :at="i" :appear="i > 0">
      <rect :x="X[i]" y="6" :width="W" height="244" rx="14" class="dg-frame" :style="{ stroke: now(i) ? VIOLET : GREY, strokeDasharray: 'none', transition: 'stroke 0.4s' }" />
      <text :x="cx(i)" y="150" text-anchor="middle" class="dg-serif" :style="{ fontSize: '26px', fill: ink(i), transition: 'fill 0.4s' }">{{ c.name }}</text>
      <text :x="cx(i)" y="178" text-anchor="middle" class="dg-cap">{{ c.cap }}</text>
      <text :x="cx(i)" y="214" text-anchor="middle" class="dg-b" style="font-size:17px">{{ c.main }}</text>

      <g v-if="i === 0">
        <rect :x="cx(0) - 30" y="26" width="60" height="86" rx="7" class="dg-window" />
        <rect :x="cx(0) - 24" y="78" width="48" height="28" rx="3" :style="{ fill: now(0) ? '#ece9fc' : '#e8e8f0', stroke: ink(0), strokeWidth: 1.5 }" />
        <rect v-for="j in 2" :key="j" :x="cx(0) - 18" :y="86 + (j - 1) * 9" width="36" height="4" rx="2" :style="{ fill: GREY }" />
      </g>
      <g v-else-if="i === 1">
        <SkvFolder :x="cx(1) - 44" :y="34" :w="88" :h="70" :tone="now(1) ? 'violet' : 'navy'" />
        <SkvDoc :x="cx(1) - 15" :y="54" :w="30" :h="38" :lines="3" :tone="now(1) ? 'violet' : 'navy'" />
      </g>
      <g v-else>
        <DgSlab :x="cx(2) - 46" :y="46" :w="92" :h="48" :rx="8" :tone="now(2) ? 'violet' : 'navy'" :label="t.code" bold :size="17" />
      </g>
    </DgStep>
    <text v-click="3" x="434" y="314" text-anchor="middle" class="dg-serif dg-violet" style="font-size:24px">{{ t.line }}</text>
  </svg>
</template>
