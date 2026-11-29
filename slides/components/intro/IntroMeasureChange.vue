<!-- Introduction, "For every move: measure the change". One simple picture: the same set of your own tasks (a stack of five cards) runs twice through the agent, before a change and after it (the agent after the change is violet); each run gives one row of five marks (a tick for a right answer, a coral cross for a wrong one), and a bar beside each row counts the right answers, so the two runs compare at a glance. The rule under the drawing. The marks are an illustration, not a measurement. Redesigned 30 November 2026 from the approved draft.
  State 01: the stack of tasks. Clicks: 1 the run before the change (arrow, agent, marks, bar), 2 the run after the change (violet at its click), 3 the rule (serif, violet).
  diagram: tasks, before, after, count (the four caps), runs { before: [5 booleans], after: [5 booleans] }, say. -->
<script setup lang="ts">
import { computed } from 'vue'
import { useDg } from '../../composables/useDg'
const { t, now } = useDg()
const NAVY = '#080635', VIOLET = '#543edc', GREY = '#b4b2c6', CORAL = '#c2412a'
const LANE = { before: 92, after: 214 } // the y of each run
const MX = (k: number) => 372 + k * 44 // the x of each mark
const BAR = 640, UNIT = 34
const count = (k: 'before' | 'after') => computed(() => (t.value.runs?.[k] ?? []).filter(Boolean).length)
const nB = count('before'), nA = count('after')
</script>

<template>
  <svg class="dg" viewBox="0 0 868 330">
    <!-- the tasks -->
    <text x="0" y="56" class="dg-cap">{{ t.tasks }}</text>
    <g v-for="k in 5" :key="k">
      <rect x="0" :y="72 + (k - 1) * 34" width="132" height="26" rx="5" style="fill:#f3f3f7; stroke:none" />
      <rect x="0" :y="72 + (k - 1) * 34" width="4" height="26" :style="{ fill: NAVY }" />
      <rect x="16" :y="83 + (k - 1) * 34" :width="k % 2 ? 90 : 70" height="4" rx="2" :style="{ fill: GREY }" />
    </g>

    <!-- one run per click: the same tasks, the agent, the marks, the count -->
    <template v-for="(lane, li) in (['before', 'after'] as const)" :key="lane">
      <g v-click="li + 1">
        <text x="236" :y="LANE[lane] - 34" class="dg-cap" :class="{ 'dg-violet': now(li + 1) }">{{ t[lane] }}</text>
        <DgArrow :d="`M142 155 C 190 155, 190 ${LANE[lane]}, 236 ${LANE[lane]}`" :tone="now(li + 1) ? 'violet' : 'navy'" />
        <IxGlyph kind="agent" :x="266" :y="LANE[lane]" :s="1.6" :tone="lane === 'after' ? 'violet' : 'navy'" />
        <DgArrow :d="`M296 ${LANE[lane]} H340`" :tone="now(li + 1) ? 'violet' : 'navy'" />
        <g v-for="(ok, k) in t.runs[lane]" :key="k">
          <path v-if="ok" :d="`M${MX(k) - 9} ${LANE[lane]} l6 7 l13 -15`" :style="{ fill: 'none', stroke: lane === 'after' && now(2) ? VIOLET : NAVY, strokeWidth: 3, strokeLinecap: 'round', strokeLinejoin: 'round' }" />
          <path v-else :d="`M${MX(k) - 8} ${LANE[lane] - 8} l16 16 m0 -16 l-16 16`" :style="{ stroke: CORAL, strokeWidth: 3, strokeLinecap: 'round' }" />
        </g>
        <rect :x="BAR" :y="LANE[lane] - 12" :width="5 * UNIT" height="24" rx="4" style="fill:#f3f3f7" />
        <rect :x="BAR" :y="LANE[lane] - 12" :width="(lane === 'before' ? nB : nA) * UNIT" height="24" rx="4"
          :style="{ fill: lane === 'after' ? (now(2) ? VIOLET : NAVY) : GREY }" />
      </g>
    </template>

    <g v-click="1"><text :x="BAR" :y="LANE.before - 34" class="dg-cap">{{ t.count }}</text></g>

    <!-- the rule -->
    <g v-click="3">
      <text x="0" y="318" class="dg-serif" :style="{ fontSize: '26px', fill: VIOLET }">{{ t.say }}</text>
    </g>
  </svg>
</template>
