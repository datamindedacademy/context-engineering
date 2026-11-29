<!-- RAG, "A plain search instead". One query that names an exact field (an order number), two ways to search the past cases. State 01: the query (a tag, with its cap). Why each search finds the case or not is in the notes. Since the polish of 29 November 2026 the query, the rows (30 high, 16px) and the arrows are larger.
  Clicks: 1 SEARCH BY MEANING: a dashed path up to a bracket on the left of a ranked list: other cases first (paper rows), "…", then the case asked for, far down (coral row), 2 PLAIN SEARCH: a violet path down to one row, the case asked for, first (violet); the meaning lane turns grey (said), 3 the line under the drawing (HTML, sm-say).
  The ranks in the rows are written as ranks (1st, about 60th). diagram: query { cap, text }, meaning { cap, rows: [3 lines], more, hit }, plain { cap, hit }, say. -->
<script setup lang="ts">
import { useDg } from '../../composables/useDg'
const { t, now } = useDg()
const ROW = (k: number) => 10 + k * 38
</script>

<template>
  <svg class="dg" viewBox="0 0 868 290">
    <text x="20" y="106" class="dg-cap">{{ t.query.cap }}</text>
    <DgTag :x="20" :y="118" :w="220" :h="60" :lines="t.query.text" :size="22" bar="navy" />

    <DgStep :at="1" after="done">
      <DgArrow d="M248 136 C 380 136, 400 94, 522 94" :tone="now(1) ? 'violet' : 'grey'" dash />
      <path :d="`M546 ${ROW(0)} H534 V${ROW(3) + 44} H546`" class="dg-line" :class="now(1) ? 'v' : 'g'" style="stroke-width:2; fill:none" />
      <text x="272" y="52" class="dg-cap" :class="{ 'dg-violet': now(1) }">{{ t.meaning.cap }}</text>
      <DgSlab v-for="(r, k) in t.meaning.rows" :key="k" :x="552" :y="ROW(k)" :w="316" :h="30" :rx="4" tone="paper" :label="r" :size="16" anchor="start" muted />
      <text x="566" :y="ROW(3) + 2" class="dg-note" style="font-size:18px">{{ t.meaning.more }}</text>
      <DgSlab :x="552" :y="ROW(3) + 12" :w="316" :h="32" :rx="4" :tone="now(1) ? 'coral' : 'paper'" :label="t.meaning.hit" :size="16" anchor="start" :muted="!now(1)" />
    </DgStep>

    <DgStep :at="2">
      <DgArrow d="M248 160 C 380 160, 410 250, 542 250" :tone="now(2) ? 'violet' : 'navy'" />
      <text x="272" y="284" class="dg-cap" :class="{ 'dg-violet': now(2) }">{{ t.plain.cap }}</text>
      <DgSlab :x="552" :y="233" :w="316" :h="34" :rx="4" :tone="now(2) ? 'violet' : 'navy'" :label="t.plain.hit" :size="17" anchor="start" bold />
    </DgStep>
  </svg>
  <p v-click="3" class="sm-say" style="margin-top: 0.9rem">{{ t.say }}</p>
</template>
