<!-- RAG, "A plain search instead". One query that names an exact field (an order number), two ways to search the past cases. State 01: the query (a tag) and its note.
  Clicks: 1 SEARCH BY MEANING: a dashed path up to a bracket on the left of a ranked list: other cases first (paper rows), "…", then the case asked for, far down (coral row), 2 PLAIN SEARCH: a violet path down to one row, the case asked for, first (violet), with its note; the meaning lane turns grey (said), 3 the line under the drawing (HTML, sm-say).
  diagram: query { cap, text, note }, meaning { cap, note, rows: [3 lines], more, hit }, plain { cap, note, hit, hitNote }, say. -->
<script setup lang="ts">
import { useDg } from '../../composables/useDg'
const { t, now } = useDg()
const ROW = (k: number) => 8 + k * 28
</script>

<template>
  <svg class="dg" viewBox="0 0 868 248">
    <text x="20" y="86" class="dg-cap">{{ t.query.cap }}</text>
    <DgTag :x="20" :y="96" :w="200" :h="52" :lines="t.query.text" :size="20" bar="navy" />
    <text x="20" y="172" class="dg-note">{{ t.query.note }}</text>

    <DgStep :at="1" after="done">
      <DgArrow d="M228 110 C 360 110, 390 75, 522 75" :tone="now(1) ? 'violet' : 'grey'" dash />
      <path :d="`M546 ${ROW(0)} H534 V${ROW(3) + 42} H546`" class="dg-line" :class="now(1) ? 'v' : 'g'" style="stroke-width:2; fill:none" />
      <text x="262" y="22" class="dg-cap" :class="{ 'dg-violet': now(1) }">{{ t.meaning.cap }}</text>
      <text x="262" y="44" class="dg-note">{{ t.meaning.note }}</text>
      <DgSlab v-for="(r, k) in t.meaning.rows" :key="k" :x="552" :y="ROW(k)" :w="296" :h="24" :rx="4" tone="paper" :label="r" :size="14" anchor="start" muted />
      <text x="564" :y="ROW(3) + 8" class="dg-note" style="font-size:18px">{{ t.meaning.more }}</text>
      <DgSlab :x="552" :y="ROW(3) + 16" :w="296" :h="26" :rx="4" :tone="now(1) ? 'coral' : 'paper'" :label="t.meaning.hit" :size="14" anchor="start" :muted="!now(1)" />
    </DgStep>

    <DgStep :at="2">
      <DgArrow d="M228 134 C 360 134, 400 192, 542 192" :tone="now(2) ? 'violet' : 'navy'" />
      <text x="262" y="210" class="dg-cap" :class="{ 'dg-violet': now(2) }">{{ t.plain.cap }}</text>
      <text x="262" y="232" class="dg-note">{{ t.plain.note }}</text>
      <DgSlab :x="552" :y="178" :w="296" :h="28" :rx="4" :tone="now(2) ? 'violet' : 'navy'" :label="t.plain.hit" :size="15" anchor="start" bold />
      <text x="564" y="228" class="dg-note">{{ t.plain.hitNote }}</text>
    </DgStep>
  </svg>
  <p v-click="3" class="sm-say" style="margin-top: 0.4rem">{{ t.say }}</p>
</template>
