<!-- Skills (draft v2), "You want the same steps every run, with the model's judgement in each step". Why a skill and not a fixed flow in code (presenter, 1 December 2026): the procedure as a row of steps, the same on every run; most steps need the model's reasoning on free text, one is exact work for code.
  State 01: the request and the row of steps, with its cap. Clicks: 1 under each step who does it: the agent's mark (the model judges, violet) or a code box (code computes, navy); one grey example under the first step; the legend under the row.
  diagram: request: [2 lines], cap, steps: [{ lines: [2 lines], by: model | code }] (four), eg (the example under step 1), legend { model, code }, code (the word in the code box). -->
<script setup lang="ts">
import { useDg } from '../../composables/useDg'
const { t, now } = useDg()
const X = (k: number) => 14 + k * 216
const W = 192
</script>

<template>
  <svg class="dg" viewBox="0 0 868 340">
    <DgTag :x="X(0)" :y="6" :w="W" :h="60" :lines="t.request" :size="15" serif bar="navy" />
    <DgArrow :d="`M${X(0) + W / 2} 70 V104`" tone="grey" />
    <text :x="X(1)" y="96" class="dg-cap">{{ t.cap }}</text>
    <g v-for="(s, k) in t.steps" :key="k">
      <DgSlab :x="X(k)" :y="110" :w="W" :h="62" :rx="8" tone="ink" :label="s.lines" bold :size="16" />
      <DgArrow v-if="k < t.steps.length - 1" :d="`M${X(k) + W + 3} 141 H${X(k + 1) - 5}`" />
    </g>
    <g v-click="1">
      <g v-for="(s, k) in t.steps" :key="k">
        <path :d="`M${X(k) + W / 2} 176 V196`" class="dg-line g" />
        <IxGlyph v-if="s.by === 'model'" kind="agent" :x="X(k) + W / 2" :y="218" :s="1.5" :tone="now(1) ? 'violet' : 'navy'" />
        <DgSlab v-else :x="X(k) + W / 2 - 30" :y="200" :w="60" :h="36" :rx="7" tone="navy" :label="t.code" bold :size="15" />
      </g>
      <text :x="X(0) + W / 2" y="262" text-anchor="middle" class="dg-note">{{ t.eg }}</text>
      <IxGlyph kind="agent" :x="262" :y="312" :s="1.0" :tone="now(1) ? 'violet' : 'navy'" />
      <text x="284" y="318" class="dg-b" :style="{ fontSize: '17px', fill: now(1) ? '#543edc' : '#080635' }">{{ t.legend.model }}</text>
      <DgSlab :x="492" :y="298" :w="44" :h="28" :rx="6" tone="navy" :label="t.code" bold :size="12" />
      <text x="546" y="318" class="dg-b" style="font-size:17px">{{ t.legend.code }}</text>
    </g>
  </svg>
</template>
