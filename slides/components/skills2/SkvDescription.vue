<!-- Skills (draft v2), "The description decides if the skill loads". Two requests on the left; on the right two descriptions of the same skill: a vague one, then one that says what the skill does, when to use it and when not.
  State 01: the two requests and the vague description. Clicks: 1 its result per request: a line to the description, a tick (it loads) or a dashed line and a coral cross (it does not load); 2 the better description, with a mark per part, and its result: both requests load it; the vague one dims.
  diagram: reqs: [[2 lines], [2 lines]], vague { cap, text }, good { cap, parts: [{ mark, lines: [2 lines] }] (three) }, loads, misses. -->
<script setup lang="ts">
import { useDg } from '../../composables/useDg'
const { t, now, clicks } = useDg()
const MONO = 'ui-monospace, Menlo, monospace'
const VIOLET = '#543edc', NAVY = '#080635', CORAL = '#c2412a'
const QY = [70, 214]
</script>

<template>
  <svg class="dg" viewBox="0 0 868 340">
    <DgTag v-for="(r, k) in t.reqs" :key="k" :x="10" :y="QY[k] - 30" :w="250" :h="60" :lines="r" :size="15" serif bar="navy" />

    <g v-click="1">
      <text x="14" :y="QY[0] + 52" class="dg-b" :style="{ fontSize: '15px', fill: clicks >= 2 || now(1) ? VIOLET : NAVY }">✓ {{ t.loads }}</text>
      <text x="14" :y="QY[1] + 52" class="dg-b" :style="{ fontSize: '15px', fill: clicks >= 2 ? VIOLET : CORAL }">{{ clicks >= 2 ? `✓ ${t.loads}` : `✕ ${t.misses}` }}</text>
    </g>

    <!-- the vague description -->
    <g :class="{ 'dg-dim': clicks >= 2 }">
      <text x="470" y="36" class="dg-cap">{{ t.vague.cap }}</text>
      <rect x="470" y="46" width="388" height="44" rx="6" :style="{ fill: '#fff', stroke: '#b4b2c6', strokeWidth: 1.5 }" />
      <text x="486" y="73" :style="{ fontSize: '14px', fontFamily: MONO }">{{ t.vague.text }}</text>
      <g v-click="1">
        <DgArrow :d="`M266 ${QY[0]} H464`" :tone="now(1) ? 'violet' : 'navy'" />
        <path :d="`M266 ${QY[1]} C 380 ${QY[1]}, 380 84, 464 84`" :style="{ fill: 'none', stroke: CORAL, strokeWidth: 2, strokeDasharray: '6 5' }" />
      </g>
    </g>

    <!-- what, when, and when not -->
    <g v-click="2">
      <text x="470" y="140" class="dg-cap dg-violet">{{ t.good.cap }}</text>
      <rect x="470" y="150" width="388" height="132" rx="6" :style="{ fill: '#fff', stroke: VIOLET, strokeWidth: 1.5 }" />
      <g v-for="(p, k) in t.good.parts" :key="k">
        <text x="486" :y="182 + k * 38" class="dg-cap dg-violet" style="font-size:12px">{{ p.mark }}</text>
        <text v-for="(l, j) in p.lines" :key="j" x="552" :y="182 + k * 38 + j * 19" style="font-size:15.5px">{{ l }}</text>
      </g>
      <DgArrow :d="`M266 ${QY[0] + 14} C 380 ${QY[0] + 14}, 380 196, 464 196`" tone="violet" />
      <DgArrow :d="`M266 ${QY[1] + 14} C 360 ${QY[1] + 14}, 380 236, 464 236`" tone="violet" />
    </g>
  </svg>
</template>
