<!-- RAG, "Embedding" (Part 2, reworked 30 November 2026: how embedding models differ, and what the choice changes on the store's own pages). Left: the list of what differs between embedding models, one row each: a bold name and the range in grey. Right: a measurement on the 44 policy pages of the exercise: the rank of the returns rule for the same question with different models, as a dot on a track from 1st to 25th and the rank as text. The pipeline sits small in the corner, embedding lit.
  State 01: the list on the left. Clicks: 1 the first question (serif) and its two rows: the exercise's small English model and a larger English model; 2 the same question in Dutch and its two rows: the small English model and a multilingual model; 3 a violet tag under the measurement: a new model means a new index. In each pair the better rank is violet at its click (then navy) and the worse one coral.
  diagram: differ { cap, rows: [{ k, v }] }, ranks { cap, groups: [{ q, rows: [{ model, rank (a number), bad (true: coral) }] }] } (two groups of two rows), rule (one line). -->
<script setup lang="ts">
import { useDg } from '../../composables/useDg'
const { t, now } = useDg()
const N = '#080635', V = '#543edc', C = '#c2412a', G = '#8a88a3'
const T0 = 652, T1 = 800, MAX = 25
const tx = (r: number) => T0 + ((Math.min(r, MAX) - 1) / (MAX - 1)) * (T1 - T0)
const ord = (n: number) => n + (n % 10 === 1 && n !== 11 ? 'st' : n % 10 === 2 && n !== 12 ? 'nd' : n % 10 === 3 && n !== 13 ? 'rd' : 'th')
const GY = [136, 230]
</script>

<template>
  <RagPipeline small lit="embedding" />
  <svg class="dg" viewBox="0 0 868 350">
    <!-- how embedding models differ -->
    <text x="0" y="14" class="dg-cap" :class="{ 'dg-violet': now(0) }">{{ t.differ.cap }}</text>
    <g v-for="(r, i) in t.differ.rows" :key="i">
      <rect x="0" :y="30 + i * 62" width="372" height="52" rx="6" class="ix-tag" />
      <rect x="0" :y="30 + i * 62" width="4" height="52" :style="{ fill: now(0) ? V : N }" />
      <text x="18" :y="52 + i * 62" class="dg-b" style="font-size:17px">{{ r.k }}</text>
      <text x="18" :y="72 + i * 62" :style="{ fontSize: '14px', fill: G }">{{ r.v }}</text>
    </g>

    <!-- the rank of the returns rule, measured -->
    <DgStep :at="1">
      <text x="424" y="116" class="dg-cap" :class="{ 'dg-violet': now(1) || now(2) }">{{ t.ranks.cap }}</text>
    </DgStep>
    <DgStep v-for="(g, gi) in t.ranks.groups" :key="gi" :at="gi + 1">
      <text x="424" :y="GY[gi] + 8" class="dg-serif" style="font-size:17px">{{ g.q }}</text>
      <g v-for="(r, ri) in g.rows" :key="ri">
        <text x="424" :y="GY[gi] + 38 + ri * 30" style="font-size:15px; fill:#080635">{{ r.model }}</text>
        <path :d="`M${T0} ${GY[gi] + 33 + ri * 30} H${T1}`" style="stroke:#dcdbe8; stroke-width:3; stroke-linecap:round" />
        <circle :cx="tx(r.rank)" :cy="GY[gi] + 33 + ri * 30" r="6.5" :style="{ fill: r.bad ? C : now(gi + 1) ? V : N, transition: 'fill 0.4s' }" />
        <text x="868" :y="GY[gi] + 38 + ri * 30" text-anchor="end" class="dg-b" :style="{ fontSize: '16px', fill: r.bad ? C : now(gi + 1) ? V : N }">{{ ord(r.rank) }}</text>
      </g>
    </DgStep>

    <!-- 3 · a new model means a new index -->
    <DgStep :at="3">
      <DgTag :x="424" :y="308" :w="444" :h="40" :lines="t.rule" :size="17" :bar="now(3) ? 'violet' : 'navy'" :hi="now(3)" />
    </DgStep>
  </svg>
</template>
