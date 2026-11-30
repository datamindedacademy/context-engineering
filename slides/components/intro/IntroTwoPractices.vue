<!-- Introduction, "For every method: two things to keep in mind". Two cards side by side, one per practice, each with one small drawing, one bold line and a grey line. Merges the two full slides "do in code what needs no model" (IntroCodeStep) and "evaluate performance after changes" (IntroMeasureChange), which are extras since 30 November 2026.
  State 01: card 1, do in code: a code box outside the window, and only its output (one slab) in the window. Click 1: card 2, evaluate: the same five tasks before and after a change, a tick or a coral cross each, and a bar that counts the right answers. The marks are an illustration, not a measurement. The current card's frame and accents are violet; the done card turns navy.
  diagram: code, output, cards: [{ b, lines: [lines] }, { b, lines: [lines] }], before, after, runs { before: [5 booleans], after: [5 booleans] }. -->
<script setup lang="ts">
import { useDg } from '../../composables/useDg'
const { t, now } = useDg()
const NAVY = '#080635', VIOLET = '#543edc', GREY = '#b4b2c6', CORAL = '#c2412a'
const X = [4, 440] // the cards' left edges
const W = 424
const cx = (i: number) => X[i] + W / 2
const ROW = { before: 84, after: 148 } as const
const MX = (k: number) => X[1] + 150 + k * 36
const BAR = X[1] + 336, UNIT = 13
const n = (k: 'before' | 'after') => (t.value.runs?.[k] ?? []).filter(Boolean).length
</script>

<template>
  <svg class="dg" viewBox="0 0 868 330">
    <DgStep v-for="(c, i) in t.cards" :key="i" :at="i" :appear="i > 0">
      <rect :x="X[i]" y="6" :width="W" height="318" rx="14" class="dg-frame" :style="{ stroke: now(i) ? VIOLET : GREY, strokeDasharray: 'none', transition: 'stroke 0.4s' }" />
      <text :x="cx(i)" y="250" text-anchor="middle" class="dg-serif" :style="{ fontSize: '24px', fill: now(i) ? VIOLET : NAVY, transition: 'fill 0.4s' }">{{ c.b }}</text>
      <text v-for="(l, j) in c.lines" :key="j" :x="cx(i)" :y="280 + j * 22" text-anchor="middle" style="font-size: 16px">{{ l }}</text>
    </DgStep>

    <!-- 1: code outside the window, only its output inside -->
    <g>
      <DgSlab :x="cx(0) - 150" :y="92" :w="104" :h="50" :rx="8" tone="navy" :label="t.code" bold :size="17" />
      <DgArrow :d="`M${cx(0) - 40} 117 H${cx(0) + 22}`" :tone="now(0) ? 'violet' : 'navy'" />
      <rect :x="cx(0) + 30" y="30" width="120" height="184" rx="10" class="dg-window" />
      <g class="dg-slab"><rect :x="cx(0) + 38" y="188" width="104" height="18" rx="4" /><rect :x="cx(0) + 38" y="166" width="104" height="18" rx="4" /></g>
      <g class="dg-slab-s"><rect :x="cx(0) + 38" y="144" width="104" height="18" rx="4" /></g>
      <DgSlab :x="cx(0) + 38" :y="104" :w="104" :h="26" :rx="4" :tone="now(0) ? 'violet' : 'soft'" :label="t.output" :size="14" />
    </g>

    <!-- 2: the same tasks, before and after a change -->
    <DgStep :at="1">
      <template v-for="lane in (['before', 'after'] as const)" :key="lane">
        <text :x="X[1] + 28" :y="ROW[lane] + 5" class="dg-cap">{{ t[lane] }}</text>
        <g v-for="(ok, k) in t.runs[lane]" :key="k">
          <path v-if="ok" :d="`M${MX(k) - 8} ${ROW[lane]} l5 6 l11 -13`" :style="{ fill: 'none', stroke: lane === 'after' && now(1) ? VIOLET : NAVY, strokeWidth: 3, strokeLinecap: 'round', strokeLinejoin: 'round' }" />
          <path v-else :d="`M${MX(k) - 7} ${ROW[lane] - 7} l14 14 m0 -14 l-14 14`" :style="{ stroke: CORAL, strokeWidth: 3, strokeLinecap: 'round' }" />
        </g>
        <rect :x="BAR" :y="ROW[lane] - 11" :width="5 * UNIT" height="22" rx="4" style="fill:#f3f3f7" />
        <rect :x="BAR" :y="ROW[lane] - 11" :width="n(lane) * UNIT" height="22" rx="4" :style="{ fill: lane === 'after' ? (now(1) ? VIOLET : NAVY) : GREY }" />
      </template>
    </DgStep>
  </svg>
</template>
