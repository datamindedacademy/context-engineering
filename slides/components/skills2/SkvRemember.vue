<!-- Skills (draft v2), "What to remember about skills". Four takeaways in four columns, in the form of IntroRemember and RagRemember, each with one small drawing.
  State 01: column 1 (a skill packages a task: the folder). Clicks: 1 to 3 one column each (2 the folder's file: SKILL.md with its front matter lit; 3 progressive disclosure: three slabs that grow in a small window; 4 the model chooses: a folder and a code box). The current column is violet, then navy.
  diagram: cols: [[lines], [lines], [lines], [lines]] (three lines each), folder, code. -->
<script setup lang="ts">
import { useDg } from '../../composables/useDg'
const { t, now } = useDg()
const VIOLET = '#543edc', NAVY = '#080635', GREY = '#b4b2c6'
const cx = (i: number) => 106 + i * 218
const tone = (i: number) => (now(i) ? 'violet' : 'navy') as 'violet' | 'navy'
const ink = (i: number) => (now(i) ? VIOLET : NAVY)
</script>

<template>
  <svg class="dg" viewBox="0 0 868 330">
    <DgStep v-for="(lab, i) in t.cols" :key="i" :at="i" :appear="i > 0">
      <rect :x="4 + i * 218" y="6" width="204" height="318" rx="14" class="dg-frame" :style="{ stroke: now(i) ? VIOLET : GREY, strokeDasharray: 'none', transition: 'stroke 0.4s' }" />
      <text v-for="(l, j) in lab" :key="j" :x="cx(i)" :y="246 + j * 24" text-anchor="middle" class="dg-b" :style="{ fontSize: '16px', fill: ink(i), transition: 'fill 0.4s' }">{{ l }}</text>

      <g v-if="i === 0">
        <SkvFolder :x="cx(0) - 62" :y="76" :w="124" :h="92" :tone="tone(0)" :label="t.folder" :size="15" />
      </g>
      <g v-else-if="i === 1">
        <rect :x="cx(1) - 56" y="52" width="112" height="148" rx="6" :style="{ fill: '#fff', stroke: NAVY, strokeWidth: 1.5 }" />
        <rect :x="cx(1) - 48" y="60" width="96" height="42" rx="3" :style="{ fill: now(1) ? '#ece9fc' : '#efeef4' }" />
        <rect v-for="j in 2" :key="j" :x="cx(1) - 40" :y="72 + (j - 1) * 14" :width="j === 1 ? 44 : 76" height="5" rx="2.5" :style="{ fill: ink(1) }" />
        <rect v-for="j in 6" :key="j" :x="cx(1) - 40" :y="116 + (j - 1) * 13" :width="[40, 76, 62, 70, 52, 66][j - 1]" :height="j === 1 ? 5 : 4" rx="2" :style="{ fill: j === 1 ? NAVY : GREY }" />
      </g>
      <g v-else-if="i === 2">
        <rect :x="cx(2) - 46" y="52" width="92" height="148" rx="8" class="dg-window" />
        <rect :x="cx(2) - 39" y="178" width="78" height="14" rx="3" :style="{ fill: '#e8e8f0', stroke: NAVY, strokeWidth: 1.5 }" />
        <rect :x="cx(2) - 39" y="158" width="78" height="14" rx="3" :style="{ fill: now(2) ? '#ece9fc' : '#efeef4', stroke: ink(2), strokeWidth: 1.5 }" />
        <rect :x="cx(2) - 39" y="112" width="78" height="40" rx="3" :style="{ fill: now(2) ? '#ece9fc' : '#efeef4', stroke: ink(2), strokeWidth: 1.5 }" />
        <rect :x="cx(2) - 39" y="86" width="78" height="20" rx="3" :style="{ fill: now(2) ? '#ece9fc' : '#efeef4', stroke: ink(2), strokeWidth: 1.5 }" />
      </g>
      <g v-else>
        <SkvFolder :x="cx(3) - 80" :y="92" :w="70" :h="56" :tone="tone(3)" />
        <text :x="cx(3) - 45" y="176" text-anchor="middle" class="dg-b" :style="{ fontSize: '20px', fill: ink(3) }">?</text>
        <DgSlab :x="cx(3) + 10" :y="98" :w="70" :h="44" :rx="8" tone="navy" :label="t.code" bold :size="15" />
        <path :d="`M${cx(3) + 32} 168 l7 8 l15 -18`" :style="{ fill: 'none', stroke: NAVY, strokeWidth: 3, strokeLinecap: 'round', strokeLinejoin: 'round' }" />
      </g>
    </DgStep>
  </svg>
</template>
