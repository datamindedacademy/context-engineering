<!-- RAG, "Meaning, not words". One query on the left, one passage on the right, two ways between them. State 01: the query (a tag, the customer's words) and the passage (a tag, the policy's words, with its source). Clicks: 1 the search by exact words: a dashed grey path over the top that stops short of the passage, with its cap and note (no word in common), 2 the search by meaning: a violet arrow under it that reaches the passage, with its cap and note under it (the same order as the top); the passage turns violet and its word that carries the meaning (passageHit) bold.
  diagram: query: [lines], queryNote, passage: [lines], passageHit (optional), passageNote, words { cap, note }, meaning { cap, note }. -->
<script setup lang="ts">
import { useDg } from '../../composables/useDg'
import { computed } from 'vue'
const { t, now, past } = useDg()
const on2 = computed(() => now(2) || past(2))
// a line split around the word that carries the meaning: odd parts are that word
const split = (l: string) => {
  const w = t.value.passageHit
  const k = w ? l.indexOf(w) : -1
  return k < 0 ? [l] : [l.slice(0, k), w, l.slice(k + w.length)]
}
</script>

<template>
  <svg class="dg" viewBox="0 0 868 300">
    <!-- the query: the same height and line as the passage, wide enough for the quote -->
    <DgTag :x="18" :y="108" :w="272" :h="80" :lines="t.query" serif :size="21" :bold="false" bar="navy" />
    <text x="34" y="214" class="dg-note">{{ t.queryNote }}</text>

    <!-- the passage: a tag drawn by hand so that the word that carries the meaning (passageHit) can turn bold at click 2 -->
    <rect x="566" y="108" width="284" height="80" rx="5" class="ix-tag" />
    <rect x="566" y="108" width="4" height="80" class="ix-bar" :style="on2 ? undefined : { fill: '#080635' }" />
    <text v-for="(l, i) in t.passage" :key="i" x="582" :y="141 + i * 26" :style="{ fontSize: '17px', fill: on2 ? '#543edc' : '#080635', transition: 'fill 0.4s' }">
      <tspan v-for="(part, j) in split(l)" :key="j" :font-weight="j % 2 === 1 && on2 ? 700 : undefined">{{ part }}</tspan>
    </text>
    <text x="582" y="214" class="dg-note">{{ t.passageNote }}</text>

    <DgStep :at="1" after="done">
      <DgArrow d="M298 124 C 350 76, 440 70, 500 96" tone="grey" dash :head="false" />
      <path d="M508 98 l14 14 M522 98 l-14 14" class="dg-line g" />
      <text x="400" y="26" text-anchor="middle" class="dg-cap" :class="{ 'dg-violet': now(1) }">{{ t.words.cap }}</text>
      <text x="400" y="50" text-anchor="middle" class="dg-note">{{ t.words.note }}</text>
    </DgStep>

    <DgStep :at="2">
      <DgArrow d="M298 172 C 350 232, 480 232, 556 176" :tone="now(2) ? 'violet' : 'navy'" />
      <text x="410" y="252" text-anchor="middle" class="dg-cap" :class="{ 'dg-violet': now(2) }">{{ t.meaning.cap }}</text>
      <text x="410" y="276" text-anchor="middle" class="dg-note">{{ t.meaning.note }}</text>
    </DgStep>
  </svg>
</template>
