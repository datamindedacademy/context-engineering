<!-- Skills (draft v2), "Progressive disclosure: each part loads only when needed". Three rows, one per level: the part of the skill on disk, when it enters the window, and a small window that shows how full it is then.
  State 01: level 1, the name and description. Clicks: 1 level 2, the body of SKILL.md; 2 level 3, the other files: one of them is read (violet), the others stay on disk (grey). The row of the current click is violet, then navy.
  diagram: levels: [{ cap, part (in capitals, after the cap), when }] (three). -->
<script setup lang="ts">
import { useDg } from '../../composables/useDg'
const { t, now } = useDg()
const MONO = 'ui-monospace, Menlo, monospace'
const VIOLET = '#543edc', NAVY = '#080635', GREY = '#b4b2c6'
const RY = [66, 174, 282]
const tone = (k: number) => (now(k) ? 'violet' : 'navy') as 'violet' | 'navy'
const ink = (k: number) => (now(k) ? VIOLET : NAVY)
// the small window of row k: frame 112 x 84, slabs from the floor up
const WX = 700
const fill = (k: number, level: number) => level === k && now(k) ? { fill: '#ece9fc', stroke: VIOLET } : { fill: '#e8e8f0', stroke: NAVY }
</script>

<template>
  <svg class="dg" viewBox="0 0 868 340">
    <path v-for="y in [118, 226]" :key="y" :d="`M20 ${y} H848`" style="stroke:#e4e3ec; stroke-width:1.5" />
    <DgStep v-for="(l, k) in t.levels" :key="k" :at="k" :appear="k > 0">
      <text x="20" :y="RY[k] - 38" class="dg-cap" :class="{ 'dg-violet': now(k) }">{{ l.cap }} · {{ l.part }}</text>

      <!-- the part on disk -->
      <g v-if="k === 0">
        <rect x="20" :y="RY[0] - 18" width="190" height="36" rx="5" :style="{ fill: now(0) ? '#ece9fc' : '#fff', stroke: ink(0), strokeWidth: 1.5 }" />
        <rect x="32" :y="RY[0] - 8" width="70" height="5" rx="2.5" :style="{ fill: ink(0) }" />
        <rect x="32" :y="RY[0] + 4" width="150" height="4" rx="2" :style="{ fill: GREY }" />
      </g>
      <SkvDoc v-else-if="k === 1" :x="20" :y="RY[1] - 30" :w="190" :h="62" :lines="6" :tone="tone(1)" />
      <g v-else>
        <SkvDoc :x="20" :y="RY[2] - 30" :w="54" :h="62" :lines="6" :tone="tone(2)" />
        <SkvDoc :x="88" :y="RY[2] - 30" :w="54" :h="62" :lines="6" tone="grey" />
        <SkvDoc :x="156" :y="RY[2] - 30" :w="54" :h="62" :lines="6" code tone="grey" />
      </g>

      <DgArrow :d="`M222 ${RY[k]} H262`" :tone="now(k) ? 'violet' : 'grey'" />
      <text x="278" :y="RY[k] + 7" class="dg-b" :style="{ fontSize: '19px', fill: ink(k), transition: 'fill 0.4s' }">{{ l.when }}</text>

      <!-- how full the window is -->
      <rect :x="WX" :y="RY[k] - 42" width="112" height="84" rx="7" class="dg-window" />
      <rect :x="WX + 7" :y="RY[k] + 26" width="98" height="10" rx="2.5" :style="{ ...fill(k, 0), strokeWidth: 1.2 }" />
      <rect :x="WX + 7" :y="RY[k] + 13" width="98" height="10" rx="2.5" :style="{ fill: '#efeef4' }" />
      <rect v-if="k >= 1" :x="WX + 7" :y="RY[k] - 14" width="98" height="24" rx="2.5" :style="{ ...fill(k, 1), strokeWidth: 1.2 }" />
      <rect v-if="k >= 2" :x="WX + 7" :y="RY[k] - 31" width="98" height="14" rx="2.5" :style="{ ...fill(k, 2), strokeWidth: 1.2 }" />
    </DgStep>
  </svg>
</template>
