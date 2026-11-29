<!-- RAG, "Meaning, not words". One query on the left, one passage on the right, two ways between them. State 01: the query (a tag, the customer's words) and the passage (a tag, the policy's words). Clicks: 1 the search by exact words: a dashed grey path over the top that stops short of the passage (a cross), with its cap, 2 the search by meaning: a violet arrow under it that reaches the passage, with its cap under it; the passage turns violet and its word that carries the meaning (passageHit) bold. Since the polish of 29 November 2026 the tags and arcs are larger (the query 24px serif, the passage 20px) and the drawing is centred between the title and the footer.
  diagram: query: [lines], passage: [lines], passageHit (optional), words (cap), meaning (cap). The source of the passage and why each search finds it or not are in the notes. -->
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
  <svg class="dg" viewBox="0 0 868 290" style="margin-top: 64px">
    <!-- the query: the same height and line as the passage, wide enough for the quote -->
    <DgTag :x="0" :y="90" :w="300" :h="100" :lines="t.query" serif :size="24" :bold="false" bar="navy" />

    <!-- the passage: a tag drawn by hand so that the word that carries the meaning (passageHit) can turn bold at click 2 -->
    <rect x="548" y="90" width="320" height="100" rx="5" class="ix-tag" />
    <rect x="548" y="90" width="4" height="100" class="ix-bar" :style="on2 ? undefined : { fill: '#080635' }" />
    <text v-for="(l, i) in t.passage" :key="i" x="566" :y="133 + i * 28" :style="{ fontSize: '20px', fill: on2 ? '#543edc' : '#080635', transition: 'fill 0.4s' }">
      <tspan v-for="(part, j) in split(l)" :key="j" :font-weight="j % 2 === 1 && on2 ? 700 : undefined">{{ part }}</tspan>
    </text>

    <DgStep :at="1" after="done">
      <DgArrow d="M308 108 C 370 44, 460 36, 512 64" tone="grey" dash :head="false" />
      <path d="M520 66 l14 14 M534 66 l-14 14" class="dg-line g" />
      <text x="420" y="20" text-anchor="middle" class="dg-cap" :class="{ 'dg-violet': now(1) }">{{ t.words }}</text>
    </DgStep>

    <DgStep :at="2">
      <DgArrow d="M308 172 C 370 250, 470 250, 538 180" :tone="now(2) ? 'violet' : 'navy'" />
      <text x="424" y="280" text-anchor="middle" class="dg-cap" :class="{ 'dg-violet': now(2) }">{{ t.meaning }}</text>
    </DgStep>
  </svg>
</template>
