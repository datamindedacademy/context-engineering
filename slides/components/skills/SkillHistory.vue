<!-- Skills, "Where skills come from". The history of skills in one timeline: on the left the provider's logo (public/images/skills/anthropic-logo.svg, the wordmark of anthropic.com) over the illustration of its skills article (public/images/skills/skills-illustration.svg); on the right the points on a vertical line, one per click; the year stands left of the first point of that year only. Years only; the months are in the notes.
  State 01: the logo, the illustration and the first point. Clicks: one more point each. The point of the current click is violet (its dot and its main line); earlier points turn navy (the line builds up).
  diagram: logo (the alt text of the logo), art (the alt text of the illustration), steps: [{ year, main, note }] (three). -->
<script setup lang="ts">
import { useDg } from '../../composables/useDg'
const { t } = useDg()
// the timeline: the line at LX, the rows ROW apart from Y0
const LX = 372, Y0 = 62, ROW = 92
const y = (i: number) => Y0 + i * ROW
// the year only where it changes
const showYear = (i: number) => i === 0 || t.value.steps[i - 1].year !== t.value.steps[i].year
</script>

<template>
  <svg class="dg" viewBox="0 0 868 300">
    <image href="/images/skills/anthropic-logo.svg" x="24" y="12" width="210" height="24" :aria-label="t.logo" />
    <image href="/images/skills/skills-illustration.svg" x="44" y="66" width="170" height="170" :aria-label="t.art" />

    <path :d="`M${LX} ${y(0)} V${y(t.steps.length - 1)}`" class="dg-line g" style="stroke-width:2" />
    <DgStep v-for="(s, i) in t.steps" :key="i" v-slot="{ now }" :at="i" :appear="i > 0">
      <text v-if="showYear(i)" :x="LX - 26" :y="y(i) + 6" text-anchor="end" class="dg-b" :class="{ 'dg-violet': now }" style="font-size:18px">{{ s.year }}</text>
      <circle :cx="LX" :cy="y(i)" r="8" :style="{ fill: now ? '#543edc' : '#080635', transition: 'fill 0.4s' }" />
      <text :x="LX + 28" :y="y(i) - 2" class="dg-b" :class="{ 'dg-violet': now }" style="font-size:20px">{{ s.main }}</text>
      <text :x="LX + 28" :y="y(i) + 24" class="dg-note" style="font-size:17px">{{ s.note }}</text>
    </DgStep>
  </svg>
</template>
