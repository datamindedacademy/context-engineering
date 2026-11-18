<!-- Skills, writing a skill ("Write only what the model doesn't know"). Draws the slide; the words come from the page's frontmatter `diagram:`.
  0 the quote at the bottom (violet, grey from click 1). Clicks: 1 the verbose text and its long token bar (grey once the next one is said),
  2 the concise text and its short violet token bar, right of a dashed line, with the label of the bars.
  diagram: quote, verbose { cap, lines: [2] }, concise { cap, lines: [2] }, tokens. -->
<script setup lang="ts">
import { useDg } from '../../composables/useDg'
const { t, clicks } = useDg()
</script>

<template>
  <svg class="dg" viewBox="0 0 868 380">
    <text x="434" y="300" text-anchor="middle" class="dg-serif" style="font-size:24px" :style="{ fill: clicks === 0 ? '#543edc' : '#8a88a3', transition: 'fill 0.4s' }">{{ t.quote }}</text>
    <g v-click="1">
      <g :class="{ 'ix-done': clicks > 1 }">
        <text x="20" y="40" class="dg-cap">{{ t.verbose?.cap }}</text>
        <text v-for="(l, i) in t.verbose?.lines" :key="i" x="20" :y="84 + i * 26" style="font-size:17px">{{ l }}</text>
      </g>
      <rect x="20" y="140" width="375" height="22" rx="5" :style="{ fill: clicks > 1 ? '#b4b2c6' : '#080635', transition: 'fill 0.4s' }" />
    </g>
    <g v-click="2">
      <path d="M434 20 V200" class="dg-line g dash" />
      <text x="476" y="40" class="dg-cap dg-violet">{{ t.concise?.cap }}</text>
      <text v-for="(l, i) in t.concise?.lines" :key="i" x="476" :y="84 + i * 26" style="font-size:17px">{{ l }}</text>
      <rect x="476" y="140" width="125" height="22" rx="5" style="fill:#543edc" />
      <text x="434" y="230" text-anchor="middle" class="dg-note">{{ t.tokens }}</text>
    </g>
  </svg>
</template>
