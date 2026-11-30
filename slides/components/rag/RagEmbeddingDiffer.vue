<!-- RAG, "Embedding: models differ in four ways" (Part 2, 30 November 2026). A list of what differs between embedding models, one row each: the name (bold), the range you find among today's models (grey, under the name) and why it matters (one line on the right). No measurement and no model names on this slide. The pipeline sits small in the corner, embedding lit, so the rows start under it.
  State 01: the first row. Clicks: 1 to 3 one more row each. The bar and the name of the current row are violet, then navy.
  diagram: rows: [{ k, v, why }] (four). -->
<script setup lang="ts">
import { useDg } from '../../composables/useDg'
const { t, now } = useDg()
const N = '#080635', V = '#543edc', G = '#8a88a3'
const Y = (i: number) => 100 + i * 62
</script>

<template>
  <RagPipeline small lit="embedding" />
  <svg class="dg" viewBox="0 0 868 350">
    <DgStep v-for="(r, i) in t.rows" :key="i" :at="i" :appear="i > 0">
      <rect x="0" :y="Y(i)" width="868" height="52" rx="6" class="ix-tag" />
      <rect x="0" :y="Y(i)" width="4" height="52" :style="{ fill: now(i) ? V : N, transition: 'fill 0.4s' }" />
      <text x="20" :y="Y(i) + 23" class="dg-b" :style="{ fontSize: '18px', fill: now(i) ? V : N }">{{ r.k }}</text>
      <text x="20" :y="Y(i) + 42" :style="{ fontSize: '14px', fill: G }">{{ r.v }}</text>
      <text x="330" :y="Y(i) + 32" :style="{ fontSize: '17px', fill: N }">{{ r.why }}</text>
    </DgStep>
  </svg>
</template>
