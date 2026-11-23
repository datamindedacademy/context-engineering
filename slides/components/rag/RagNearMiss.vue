<!-- RAG, "The easy part". The first RAG of the last slide (RagPipeline small, in the corner, no numbers) and what it returns for one query: the archived 14-day page ranks just above the current 30-day page. State 01: the corner pipeline and the query. Clicks: 1 the first result (the archived page) in violet with its score (the word scoreCap before each score), 2 the second result (the current page, the one that answers) in violet, with its score (each navy after its click), 3 the first result turns coral: the near miss, with its note under the list. The part of each result's text that differs (hit) is bold.
  diagram: query { cap, text }, cap, scoreCap, results: [{ text, hit, src, score }] (two: first the near miss, then the answer), miss. -->
<script setup lang="ts">
import { useDg } from '../../composables/useDg'
const { t, now, past } = useDg()
const on = (n: number) => now(n) || past(n)
const ROW = [118, 196]
// each result is violet at its own click, navy after; the near miss turns coral at click 3
const ink = (i: number) => (now(i + 1) ? '#543edc' : i === 0 && on(3) ? '#c2412a' : '#080635')
const box = (i: number) => (now(i + 1) ? 'violet' : i === 0 && on(3) ? 'coral' : 'ink')
// a result's text split around the part that differs (hit): odd parts are the hit
const split = (r: { text: string, hit?: string }) => {
  const k = r.hit ? r.text.indexOf(r.hit) : -1
  return k < 0 ? [r.text] : [r.text.slice(0, k), r.hit as string, r.text.slice(k + (r.hit as string).length)]
}
</script>

<template>
  <RagPipeline small :knobs="false" />
  <svg class="dg" viewBox="0 0 868 300">
    <text x="0" y="14" class="dg-cap">{{ t.query.cap }}</text>
    <DgTag :x="0" :y="24" :w="380" :h="40" :lines="t.query.text" :size="17" bar="navy" />

    <text v-click="1" x="0" y="104" class="dg-cap">{{ t.cap }}</text>
    <DgStep v-for="(r, i) in t.results" :key="i" :at="i + 1">
      <text x="14" :y="ROW[i] + 40" text-anchor="middle" class="dg-serif" :style="{ fontSize: '28px', fill: ink(i) }">{{ i + 1 }}</text>
      <DgSlab :x="44" :y="ROW[i]" :w="824" :h="62" :rx="8" :tone="box(i)" />
      <text x="64" :y="ROW[i] + 27" :style="{ fontSize: '18px', fill: ink(i) }">
        <tspan v-for="(part, j) in split(r)" :key="j" :font-weight="j % 2 === 1 ? 700 : undefined">{{ part }}</tspan>
      </text>
      <text x="64" :y="ROW[i] + 49" class="dg-note">{{ r.src }}</text>
      <text x="848" :y="ROW[i] + 38" text-anchor="end" class="dg-b" :style="{ fontSize: '20px', fill: ink(i) }">{{ r.score }}</text>
      <text x="784" :y="ROW[i] + 37" text-anchor="end" class="dg-note">{{ t.scoreCap }}</text>
    </DgStep>

    <text v-click="3" x="44" y="292" class="dg-b" style="font-size:17px; fill:#c2412a">{{ t.miss }}</text>
  </svg>
</template>
