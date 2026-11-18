<!-- Introduction, "The middle is read worst" (Lost in the Middle). Draws the slide; the words come from the page's frontmatter `diagram:`.
  Left: a window of twenty pages; the page that holds the answer is violet. Right: one bar per position, 4.5 units per percent.
  Clicks: 1 first (the answer at the bottom), 2 middle, 3 last (the answer at the top); the bar of the current position is violet,
  except the middle bar, which stays violet on click 2 and from click 4. 4 the dashed line for no documents.
  diagram: axis, bars: [3, first, middle, last], none, below. The percentages that set the bar widths stay here. -->
<script setup lang="ts">
import { useDg } from '../../composables/useDg'
const { t, clicks } = useDg()
</script>

<template>
  <svg class="dg" viewBox="0 0 868 380">
    <text x="270" y="22" class="dg-note">{{ t.axis }}</text>
    <rect x="46" y="30" width="194" height="310" rx="12" style="fill:#fff;stroke:#b4b2c6;stroke-width:2" />
    <g class="dg-slab-s"><rect v-for="i in 20" :key="i" x="60" :y="324 - 14.5 * (i - 1)" width="120" height="10" rx="3" /></g>
    <g v-if="clicks >= 1" class="dg-slab-v"><rect x="60" :y="324 - 14.5 * (clicks === 1 ? 0 : clicks === 3 ? 19 : 9)" width="120" height="10" rx="3" /></g>
    <path d="M260 30 V340" class="dg-line g" />
    <g v-click="1">
      <rect x="260" y="320" :width="75.8 * 4.5" height="18" rx="4" :style="{ fill: clicks === 1 ? '#543edc' : '#e4e3ec', transition: 'fill 0.4s' }" />
      <text x="613" y="334" class="dg-b" :style="{ fill: clicks === 1 ? '#543edc' : '#8a88a3' }">{{ t.bars[0] }}</text>
    </g>
    <g v-click="2">
      <rect x="260" y="189.5" :width="53.8 * 4.5" height="18" rx="4" :style="{ fill: clicks === 3 ? '#e4e3ec' : '#543edc', transition: 'fill 0.4s' }" />
      <text x="530" y="203.5" class="dg-b" :style="{ fill: clicks === 3 ? '#8a88a3' : '#543edc' }">{{ t.bars[1] }}</text>
    </g>
    <g v-click="3">
      <rect x="260" y="44.5" :width="63.2 * 4.5" height="18" rx="4" :style="{ fill: clicks === 3 ? '#543edc' : '#e4e3ec', transition: 'fill 0.4s' }" />
      <text x="556" y="58.5" class="dg-b" :style="{ fill: clicks === 3 ? '#543edc' : '#8a88a3' }">{{ t.bars[2] }}</text>
    </g>
    <g v-click="4">
      <path d="M512.5 34 V344" class="dg-line g dash" />
      <text x="530" y="225" class="dg-note dg-violet">{{ t.below }}</text>
      <text x="524" y="126" class="dg-b">{{ t.none }}</text>
    </g>
  </svg>
</template>
