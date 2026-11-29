<!-- Skills, "Where skills come from". The history of skills in one timeline: on the left the provider's logo (public/images/skills/anthropic-logo.svg, the wordmark of anthropic.com) over the illustration of its skills article (public/images/skills/skills-illustration.svg); on the right the points on a vertical line, one per click; the year stands left of the first point of that year only. Each point is one bold line; years only; the months, the details and the numbers are in the notes. Since the polish of 29 November 2026 the logo and the illustration are larger and the points 92 apart, level with the illustration.
  State 01: the logo, the illustration and the first point. Clicks: one more point each. The point of the current click is violet (its dot and its line); earlier points turn navy (the line builds up).
  diagram: logo (the alt text of the logo), art (the alt text of the illustration), steps: [{ year, main }] (three). -->
<script setup lang="ts">
import { useDg } from '../../composables/useDg'
const { t } = useDg()
// the timeline: the line at LX, the rows ROW apart from Y0
const LX = 392, Y0 = 84, ROW = 92
const y = (i: number) => Y0 + i * ROW
// the year only where it changes
const showYear = (i: number) => i === 0 || t.value.steps[i - 1].year !== t.value.steps[i].year
</script>

<template>
  <svg class="dg" viewBox="0 0 868 300">
    <image href="/images/skills/anthropic-logo.svg" x="24" y="10" width="240" height="27" :aria-label="t.logo" />
    <image href="/images/skills/skills-illustration.svg" x="34" y="64" width="210" height="210" :aria-label="t.art" />

    <path :d="`M${LX} ${y(0)} V${y(t.steps.length - 1)}`" class="dg-line g" style="stroke-width:2" />
    <DgStep v-for="(s, i) in t.steps" :key="i" v-slot="{ now }" :at="i" :appear="i > 0">
      <text v-if="showYear(i)" :x="LX - 26" :y="y(i) + 6" text-anchor="end" class="dg-b" :class="{ 'dg-violet': now }" style="font-size:18px">{{ s.year }}</text>
      <circle :cx="LX" :cy="y(i)" r="8" :style="{ fill: now ? '#543edc' : '#080635', transition: 'fill 0.4s' }" />
      <text :x="LX + 28" :y="y(i) + 7" class="dg-b" :class="{ 'dg-violet': now }" style="font-size:20px">{{ s.main }}</text>
    </DgStep>
  </svg>
</template>
