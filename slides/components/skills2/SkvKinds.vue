<!-- Skills (draft v2), "Three possible uses of a skill". Three columns, no frames, a dashed line between them: a small drawing, the use (serif) and one line. Abstract: no example from a real project, no "workflow", no "the team"; the script is not a use of its own (presenter, 1 December 2026).
  State 01: column 1. Clicks: 1 and 2 one column each. The current column is violet, then navy.
  diagram: cards: [{ cap, main }] (three: a procedure, how to use a tool, knowledge of a source), tool (the word in column 2's box). -->
<script setup lang="ts">
import { useDg } from '../../composables/useDg'
const { t, now } = useDg()
const VIOLET = '#543edc', NAVY = '#080635', GREY = '#b4b2c6'
const cx = (i: number) => 145 + i * 289
const ink = (i: number) => (now(i) ? VIOLET : NAVY)
const tone = (i: number) => (now(i) ? 'violet' : 'navy') as 'violet' | 'navy'
</script>

<template>
  <svg class="dg" viewBox="0 0 868 340">
    <path v-for="x in [289, 579]" :key="x" :d="`M${x} 30 V300`" style="stroke:#d6d5e2; stroke-width:1.5; stroke-dasharray:5 5" />
    <DgStep v-for="(c, i) in t.cards" :key="i" :at="i" :appear="i > 0">
      <text :x="cx(i)" y="226" text-anchor="middle" class="dg-serif" :style="{ fontSize: '26px', fill: ink(i), transition: 'fill 0.4s' }">{{ c.cap }}</text>
      <text :x="cx(i)" y="258" text-anchor="middle" style="font-size:17px">{{ c.main }}</text>

      <g v-if="i === 0">
        <g v-for="j in 3" :key="j">
          <circle :cx="cx(0)" :cy="50 + (j - 1) * 50" r="15" :style="{ fill: now(0) ? '#ece9fc' : '#fff', stroke: ink(0), strokeWidth: 1.5 }" />
          <text :x="cx(0)" :y="56 + (j - 1) * 50" text-anchor="middle" class="dg-b" :style="{ fontSize: '16px', fill: ink(0) }">{{ j }}</text>
          <path v-if="j < 3" :d="`M${cx(0)} ${66 + (j - 1) * 50} v18`" :style="{ stroke: ink(0), strokeWidth: 1.5 }" />
        </g>
      </g>
      <g v-else-if="i === 1">
        <SkvFolder :x="cx(1) - 36" :y="34" :w="72" :h="54" :tone="tone(1)" />
        <DgArrow :d="`M${cx(1)} 94 V122`" :tone="tone(1)" />
        <DgSlab :x="cx(1) - 48" :y="128" :w="96" :h="40" :rx="7" tone="navy" :label="t.tool" bold :size="16" />
      </g>
      <g v-else>
        <rect v-for="j in 3" :key="j" :x="cx(2) - 54" :y="38 + (j - 1) * 44" width="108" height="34" rx="6" :style="{ fill: j === 1 && now(2) ? '#ece9fc' : '#fff', stroke: j === 1 ? ink(2) : GREY, strokeWidth: 1.5 }" />
        <rect v-for="j in 3" :key="`l${j}`" :x="cx(2) - 40" :y="52 + (j - 1) * 44" :width="[56, 74, 44][j - 1]" height="6" rx="3" :style="{ fill: j === 1 ? ink(2) : GREY }" />
      </g>
    </DgStep>
  </svg>
</template>
