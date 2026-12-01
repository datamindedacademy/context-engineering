<!-- Skills (draft v2), "Make a skill when you repeat the same task with an agent". Three signals on the left, one row each with a small drawing; each has an arrow to one folder on the right: a skill.
  State 01: the first signal, its arrow and the folder. Clicks: 1 and 2 one more signal each. The row of the current click is violet, then navy.
  diagram: signals: [[2 lines], [2 lines], [2 lines]], folder. -->
<script setup lang="ts">
import { useDg } from '../../composables/useDg'
const { t, now } = useDg()
const RY = [84, 180, 276]
const tone = (k: number) => (now(k) ? 'violet' : 'navy') as 'violet' | 'navy'
</script>

<template>
  <svg class="dg" viewBox="0 0 868 340">
    <SkvFolder :x="670" :y="122" :w="170" :h="116" tone="violet" :label="t.folder" :size="18" />
    <DgStep v-for="(s, k) in t.signals" :key="k" :at="k" :appear="k > 0">
      <rect x="20" :y="RY[k] - 38" width="500" height="76" rx="8" style="fill:#f3f3f7" />
      <rect x="20" :y="RY[k] - 38" width="4" height="76" :style="{ fill: now(k) ? '#543edc' : '#080635', transition: 'fill 0.4s' }" />
      <!-- the small drawing of each signal -->
      <g v-if="k === 0">
        <SkvDoc v-for="j in 3" :key="j" :x="36 + (j - 1) * 22" :y="RY[0] - 28 + (j - 1) * 4" :w="38" :h="48" :lines="4" :tone="j === 3 ? tone(0) : 'grey'" />
      </g>
      <g v-else-if="k === 1">
        <rect x="52" :y="RY[1] - 30" width="50" height="60" rx="6" class="dg-window" />
        <rect x="57" :y="RY[1] - 14" width="40" height="39" rx="3" :style="{ fill: now(1) ? '#ece9fc' : '#e8e8f0', stroke: now(1) ? '#543edc' : '#080635', strokeWidth: 1.2 }" />
        <rect v-for="j in 4" :key="j" x="62" :y="RY[1] - 8 + (j - 1) * 8" width="30" height="3.5" rx="1.75" style="fill:#b4b2c6" />
      </g>
      <g v-else>
        <IxGlyph kind="agent" :x="58" :y="RY[2]" :s="1.3" :tone="tone(2)" />
        <IxGlyph kind="agent" :x="98" :y="RY[2]" :s="1.3" tone="grey" />
      </g>
      <text v-for="(l, j) in s" :key="j" x="140" :y="RY[k] - 4 + j * 24" class="dg-b" :style="{ fontSize: '18px', fill: now(k) ? '#543edc' : '#080635', transition: 'fill 0.4s' }">{{ l }}</text>
      <DgArrow :d="`M526 ${RY[k]} C 600 ${RY[k]}, 600 ${166 + k * 14}, 664 ${166 + k * 14}`" :tone="now(k) ? 'violet' : 'grey'" />
    </DgStep>
  </svg>
</template>
