<!-- Introduction: the frame of the move slides, shared by "Write it outside the window", "Shrink what is there",
  "Isolate it in a separate window" and "Give back only what the step needs".
  Draws the goal (only when the page has `goal`; its cap is violet before the first click), the window cap, the window and the base slabs.
  Words from the page's frontmatter `diagram:`: goal { cap, lines: [2] } (optional), window, base: [up to 5, bottom up; each has a fixed height]. -->
<script setup lang="ts">
import { useDg } from '../../composables/useDg'
const { t, clicks } = useDg()
// the base slabs, bottom up: instructions, tool list, question, tool call, tool result
const BASE = [{ y: 244, h: 28 }, { y: 212, h: 28 }, { y: 184, h: 24 }, { y: 158, h: 22 }, { y: 120, h: 34 }]
</script>

<template>
  <g>
    <template v-if="t.goal">
      <text x="0" y="16" class="dg-cap" :class="{ 'dg-violet': clicks === 0 }">{{ t.goal.cap }}</text>
      <text v-for="(l, i) in t.goal.lines" :key="i" x="0" :y="40 + i * 22" class="dg-b" style="font-size:17px">{{ l }}</text>
    </template>
    <text x="434" y="36" text-anchor="middle" class="dg-cap">{{ t.window }}</text>
    <rect x="344" y="50" width="180" height="232" rx="12" class="dg-window" style="stroke:#b4b2c6" />
    <DgSlab v-for="(l, i) in t.base" :key="i" :x="356" :y="BASE[i].y" :w="156" :h="BASE[i].h" :label="l" tone="soft" />
  </g>
</template>
