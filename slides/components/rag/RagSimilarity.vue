<!-- RAG, "A search by meaning returns the most similar chunks" (30 November 2026). The journey of one question through a search by meaning: the question, its embedding, the similarity with every chunk as a stack, and the most similar chunk. All values measured with the notebook's `similarity` function (exercises/1-rag/rag_pipeline.ipynb, step 2, model BAAI/bge-small-en-v1.5), 30 November 2026; the chunks are sentences of the store's policies.
  State 01: the question (a serif tag). Clicks: 1 its embedding: an arrow to the embedding model (navy box) and the vector it returns (white box, monospace); 2 the stack: under its cap, one row per chunk, high to low: the chunk's text, a small vector mark (each chunk has its own vector), a bar of its similarity with the question and the value; an arrow from the question's vector down to the stack; 3 the first row turns violet and its label appears on the right of the cap: the search returns the most similar chunk.
  diagram: question: [lines], model, vector, stack { cap, rows: [{ s, v (0 to 1) }] (high to low), back (the label at click 3) }. -->
<script setup lang="ts">
import { useDg } from '../../composables/useDg'
const { t, now, past } = useDg()
const N = '#080635', V = '#543edc'
const MONO = "'DM Mono', ui-monospace, Menlo, monospace"
const BAR = 150
const ROW = (i: number) => 124 + i * 43
const top = (i: number) => i === 0 && (now(3) || past(3))
</script>

<template>
  <svg class="dg" viewBox="0 0 868 346">
    <!-- the question -->
    <DgTag :x="0" :y="0" :w="300" :h="64" :lines="t.question" serif :size="18" :lh="24" :bold="false" bar="navy" />

    <!-- 1 · its embedding -->
    <DgStep :at="1">
      <DgArrow d="M308 32 H342" :tone="now(1) ? 'violet' : 'navy'" />
      <DgSlab :x="350" :y="10" :w="176" :h="44" :rx="8" :label="t.model" tone="navy" :size="16" />
      <DgArrow d="M534 32 H568" :tone="now(1) ? 'violet' : 'navy'" />
      <rect x="576" y="10" width="292" height="44" rx="5" :style="{ fill: '#fff', stroke: now(1) ? V : N, strokeWidth: 1.5 }" />
      <text x="590" y="38" :style="{ fontFamily: MONO, fontSize: '15px', fill: now(1) ? V : N }">{{ t.vector }}</text>
    </DgStep>

    <!-- 2 · the similarity with every chunk -->
    <DgStep :at="2">
      <DgArrow d="M722 60 V112" :tone="now(2) ? 'violet' : 'navy'" />
      <text x="0" y="106" class="dg-cap" :class="{ 'dg-violet': now(2) }">{{ t.stack.cap }}</text>
      <g v-for="(r, i) in t.stack.rows" :key="i">
        <rect x="0" :y="ROW(i)" width="868" height="35" rx="5" :style="{ fill: top(i) ? '#ece9fc' : '#f3f3f7', stroke: top(i) ? V : 'none', strokeWidth: 1.5, transition: 'fill 0.4s' }" />
        <text x="14" :y="ROW(i) + 23" :style="{ fontSize: '15px', fontWeight: top(i) ? 700 : 400, fill: top(i) ? V : N }">{{ r.s }}</text>
        <text x="560" :y="ROW(i) + 22" :style="{ fontFamily: MONO, fontSize: '13px', fill: '#8a88a3' }">[· · ·]</text>
        <rect x="648" :y="ROW(i) + 11" :width="BAR" height="14" rx="3" style="fill:#fff" />
        <rect x="648" :y="ROW(i) + 11" :width="BAR * r.v" height="14" rx="3" :style="{ fill: top(i) ? V : N, transition: 'fill 0.4s' }" />
        <text x="856" :y="ROW(i) + 23" text-anchor="end" class="dg-b" style="font-size:15px">{{ r.v.toFixed(2) }}</text>
      </g>
    </DgStep>

    <!-- 3 · the most similar chunk is what the search returns -->
    <DgStep :at="3">
      <text x="640" y="106" text-anchor="end" class="dg-cap dg-violet">↓ {{ t.stack.back }}</text>
    </DgStep>
  </svg>
</template>
