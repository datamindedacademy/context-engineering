<!-- Skills (draft v2), "Write only what the model can't know". A first draft of the body, one line per row, and two labels on the right. Few words: five lines, no second box (presenter, 1 December 2026).
  State 01: the draft, every line plain. Clicks: 1 the lines the model knows already are struck out and turn grey, with their label; 2 the lines only you know turn violet, with their label.
  diagram: draft { cap, lines: [{ text, keep (true | false) }] }, known, yours. -->
<script setup lang="ts">
import { useDg } from '../../composables/useDg'
const { t, now, clicks } = useDg()
const VIOLET = '#543edc', NAVY = '#080635', GREY = '#8a88a3'
const LY = (k: number) => 92 + k * 44
const ink = (keep: boolean) => keep ? (clicks.value >= 2 ? VIOLET : NAVY) : (clicks.value >= 1 ? GREY : NAVY)
</script>

<template>
  <svg class="dg" viewBox="0 0 868 340">
    <text x="90" y="34" class="dg-cap">{{ t.draft.cap }}</text>
    <rect x="90" y="46" width="400" height="262" rx="8" :style="{ fill: '#fff', stroke: NAVY, strokeWidth: 1.5 }" />
    <g v-for="(l, k) in t.draft.lines" :key="k">
      <text x="114" :y="LY(k)" :style="{ fontSize: '17px', fill: ink(l.keep), fontWeight: l.keep && clicks >= 2 ? 700 : 400, transition: 'fill 0.4s' }">{{ l.text }}</text>
      <path v-if="!l.keep && clicks >= 1" :d="`M108 ${LY(k) - 6} h${l.text.length * 8.4 + 10}`" :style="{ stroke: GREY, strokeWidth: 1.5 }" />
    </g>
    <g v-click="1">
      <path d="M530 136 h40" :style="{ stroke: GREY, strokeWidth: 2 }" />
      <text x="584" y="142" class="dg-b" :style="{ fontSize: '18px', fill: now(1) ? VIOLET : GREY }">{{ t.known }}</text>
    </g>
    <g v-click="2">
      <rect x="530" y="204" width="40" height="8" rx="4" :style="{ fill: VIOLET }" />
      <text x="584" y="214" class="dg-b dg-violet" style="font-size:18px">{{ t.yours }}</text>
    </g>
  </svg>
</template>
