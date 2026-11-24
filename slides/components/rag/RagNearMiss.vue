<!-- RAG, "The near miss". The first RAG of the last slide (RagPipeline small, in the corner, no numbers) and what it returns for one query: a current page that is close in meaning but holds no answer ranks first, the chunk that answers far below. No scores.
  State 01: the corner pipeline and the query. Clicks: 1 the first result (the near miss) in violet with its rank, 2 a gap of dots and the result that answers, with its rank (violet at its click, navy after; the first turns navy), 3 the first result turns coral: the near miss, with its note under the list. The part of each result's text that carries the match (hit) is bold.
  diagram: query { cap, text }, cap, results: [{ n (its rank), text, hit, src }] (two: first the near miss, then the answer), miss. -->
<script setup lang="ts">
import { useDg } from '../../composables/useDg'
const { t, now, past } = useDg()
const on = (n: number) => now(n) || past(n)
const ROW = [118, 214]
// each result is violet at its own click, navy after; the near miss turns coral at click 3
const ink = (i: number) => (now(i + 1) ? '#543edc' : i === 0 && on(3) ? '#c2412a' : '#080635')
const box = (i: number) => (now(i + 1) ? 'violet' : i === 0 && on(3) ? 'coral' : 'ink')
// a result's text split around the part that carries the match (hit): odd parts are the hit
const split = (r: { text: string, hit?: string }) => {
  const k = r.hit ? r.text.indexOf(r.hit) : -1
  return k < 0 ? [r.text] : [r.text.slice(0, k), r.hit as string, r.text.slice(k + (r.hit as string).length)]
}
</script>

<template>
  <RagPipeline small :knobs="false" />
  <svg class="dg" viewBox="0 0 868 318">
    <text x="0" y="14" class="dg-cap">{{ t.query.cap }}</text>
    <DgTag :x="0" :y="24" :w="420" :h="40" :lines="t.query.text" :size="17" bar="navy" />

    <text v-click="1" x="0" y="104" class="dg-cap">{{ t.cap }}</text>
    <DgStep v-for="(r, i) in t.results" :key="i" :at="i + 1">
      <text x="16" :y="ROW[i] + 40" text-anchor="middle" class="dg-serif" :style="{ fontSize: '28px', fill: ink(i) }">{{ r.n ?? i + 1 }}</text>
      <DgSlab :x="44" :y="ROW[i]" :w="824" :h="62" :rx="8" :tone="box(i)" />
      <text x="64" :y="ROW[i] + 27" :style="{ fontSize: '18px', fill: ink(i) }">
        <tspan v-for="(part, j) in split(r)" :key="j" :font-weight="j % 2 === 1 ? 700 : undefined">{{ part }}</tspan>
      </text>
      <text x="64" :y="ROW[i] + 49" class="dg-note">{{ r.src }}</text>
      <text v-if="i > 0" x="16" :y="ROW[i] - 12" text-anchor="middle" class="dg-b" style="font-size:16px; fill:#b4b2c6">⋮</text>
    </DgStep>

    <text v-click="3" x="44" y="310" class="dg-b" style="font-size:17px; fill:#c2412a">{{ t.miss }}</text>
  </svg>
</template>
