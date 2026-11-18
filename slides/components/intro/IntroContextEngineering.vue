<!-- Introduction, "Context engineering". Draws the slide; the words come from the page's frontmatter `diagram:`.
  Clicks: 0 the full window and the definition, 1 the goal (the definition turns grey).
  diagram: stack: [7, bottom up], window, definition: [2], goal { cap, lines: [3] }.
  The stack comes from IntroStack (all soft). -->
<script setup lang="ts">
import { useDg } from '../../composables/useDg'
const { t, clicks } = useDg()
</script>

<template>
  <svg class="dg" viewBox="0 0 868 380">
    <text x="143" y="20" text-anchor="middle" class="dg-cap">{{ t.window }}</text>
    <rect x="46" y="30" width="194" height="310" rx="12" class="dg-window" />
    <IntroStack />
    <g :style="{ fill: clicks > 0 ? '#8a88a3' : '#080635', transition: 'fill 0.4s' }">
      <text v-for="(l, i) in t.definition" :key="i" x="330" :y="76 + i * 32" class="dg-serif" style="fill:inherit">{{ l }}</text>
    </g>
    <DgStep :at="1">
      <text x="330" y="176" class="dg-cap dg-violet">{{ t.goal.cap }}</text>
      <text v-for="(l, i) in t.goal.lines" :key="i" x="330" :y="220 + i * 44" class="dg-serif" style="font-size:34px">{{ l }}</text>
    </DgStep>
  </svg>
</template>
