<!-- RAG, "An embedding turns a text into a vector". One word becomes a vector, and the vector becomes a point on a plot with an x and a y axis. All numbers are measured with the course's embedding model (BAAI/bge-small-en-v1.5): the first numbers of the vector, and the two numbers of the plot, which are the two PCA directions of the exercise notebook (step 2).
  State 01: left, the word (a tag), the embedding model (navy box) and the vector it returns (white box, monospace, two lines), with its size (one bold line). Clicks: 1 the vector is squeezed into two numbers (a second white box, x and y) and the word is one point on the plot (RagPlot), violet, with dashed lines to both axes and its two numbers; 2 two more words on the same plot (only the first word shows its two numbers and its dashed lines): one with a similar meaning lands next to the first, one with another meaning lands far away.
  diagram: text, tokens (optional: one grey line beside the first arrow, the tokens the model reads), model, vector: [2 lines], vectorNote, squeeze (cap), xy (the two numbers as text), points: [{ w, x, y, side, dy }] (the first is the word of the slide, the others come at click 2). -->
<script setup lang="ts">
import { computed } from 'vue'
import { useDg } from '../../composables/useDg'
const { t, clicks, now } = useDg()
const MONO = "'DM Mono', ui-monospace, Menlo, monospace"
const pts = computed(() => (t.value.points ?? []).filter((_: any, i: number) => i === 0 || clicks.value >= 2).map((q: any, i: number) => ({
  label: q.w, vx: q.x, vy: q.y, side: q.side, dy: q.dy, coords: i === 0,
  guides: i === 0,
  tone: i === 0 ? (now(1) ? 'violet' : 'navy') : (now(2) ? 'violet' : 'navy'),
})))
</script>

<template>
  <svg class="dg" viewBox="0 0 868 346">
    <!-- the word, the model, the vector -->
    <DgTag :x="0" :y="0" :w="150" :h="44" :lines="t.text" serif :size="22" :bold="false" bar="navy" />
    <DgArrow d="M75 50 V72" />
    <text v-if="t.tokens" x="92" y="66" class="dg-note" style="font-size:14px">{{ t.tokens }}</text>
    <DgSlab :x="0" :y="78" :w="200" :h="44" :rx="8" :label="t.model" tone="navy" :size="17" />
    <DgArrow d="M75 128 V150" />
    <rect x="0" y="156" width="296" height="62" rx="5" style="fill:#fff; stroke:#080635; stroke-width:1.5" />
    <text v-for="(l, i) in t.vector" :key="i" x="14" :y="181 + i * 24" :style="{ fontFamily: MONO, fontSize: '15px', fill: '#080635' }">{{ l }}</text>
    <text x="308" y="193" class="dg-b" style="font-size:15px" />
    <text x="0" y="240" class="dg-b" style="font-size:16px">{{ t.vectorNote }}</text>

    <!-- 1 · two numbers for the plot, and the word as one point -->
    <DgStep :at="1">
      <DgArrow d="M75 250 V278" :tone="now(1) ? 'violet' : 'navy'" />
      <text x="92" y="270" class="dg-cap" :class="{ 'dg-violet': now(1) }">{{ t.squeeze }}</text>
      <rect x="0" y="284" width="296" height="44" rx="5" :style="{ fill: '#fff', stroke: now(1) ? '#543edc' : '#080635', strokeWidth: 1.5 }" />
      <text x="14" y="312" :style="{ fontFamily: MONO, fontSize: '16px', fill: now(1) ? '#543edc' : '#080635' }">{{ t.xy }}</text>
      <RagPlot :x="340" :y="8" :w="520" :h="300" :points="pts" />
    </DgStep>
  </svg>
</template>
