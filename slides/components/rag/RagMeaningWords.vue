<!-- RAG, "A keyword search misses the answer when the words differ" (reworked 30 November 2026: the slide now opens the embedding slides by showing why a search by exact words is not enough). One question on the left, two passages of the policies on the right: a page that shares a word with the question and does not answer it, and the page that answers it with other words.
  State 01: the question (a serif tag) and the two passages (tags, each with the name of its page above it). Clicks: 1 the search by exact words: the shared word turns bold in the question and in the first passage, a coral arrow reaches that passage (the wrong page comes back), its count of shared words under it in coral; the passage that answers gets its count, zero, in grey; 2 the search by meaning: a violet arrow reaches the passage that answers, which turns violet; the first lane turns grey (said).
  diagram: query: [lines], hit (the shared word), wrong { src, lines, count }, right { src, lines, count }, words (cap), meaning (cap). The measured similarities of the two passages are in the notes. -->
<script setup lang="ts">
import { computed } from 'vue'
import { useDg } from '../../composables/useDg'
const { t, now, past } = useDg()
const on1 = computed(() => now(1) || past(1))
const on2 = computed(() => now(2) || past(2))
const C = '#c2412a', V = '#543edc', N = '#080635', G = '#8a88a3'
// a line split around the shared word: odd parts are that word
const split = (l: string) => {
  const w = t.value.hit
  const m = w ? new RegExp(`\\b${w}\\b`).exec(l) : null
  return m ? [l.slice(0, m.index), w, l.slice(m.index + w.length)] : [l]
}
</script>

<template>
  <svg class="dg" viewBox="0 0 868 320" style="margin-top: 20px">
    <!-- the question -->
    <rect x="0" y="116" width="290" height="88" rx="5" class="ix-tag" />
    <rect x="0" y="116" width="4" height="88" :style="{ fill: N }" />
    <text v-for="(l, i) in t.query" :key="i" x="20" :y="152 + i * 28" class="dg-serif" style="font-size:21px; fill:#080635">
      <tspan v-for="(part, j) in split(l)" :key="j" :style="{ fontWeight: j % 2 === 1 && now(1) ? 700 : 400, fill: j % 2 === 1 && now(1) ? C : N }">{{ part }}</tspan>
    </text>

    <!-- the page that shares a word -->
    <text x="520" y="22" class="dg-cap">{{ t.wrong.src }}</text>
    <rect x="520" y="32" width="348" height="84" rx="5" class="ix-tag" :style="now(1) ? { fill: '#fff0ec' } : undefined" />
    <rect x="520" y="32" width="4" height="84" :style="{ fill: now(1) ? C : on1 ? '#b4b2c6' : N }" />
    <text v-for="(l, i) in t.wrong.lines" :key="i" x="540" :y="66 + i * 27" :style="{ fontSize: '19px', fill: past(1) ? G : N }">
      <tspan v-for="(part, j) in split(l)" :key="j" :style="{ fontWeight: j % 2 === 1 && now(1) ? 700 : 400, fill: j % 2 === 1 && now(1) ? C : undefined }">{{ part }}</tspan>
    </text>

    <!-- the page that answers, with other words -->
    <text x="520" y="194" class="dg-cap" :class="{ 'dg-violet': now(2) }">{{ t.right.src }}</text>
    <rect x="520" y="204" width="348" height="84" rx="5" class="ix-tag" />
    <rect x="520" y="204" width="4" height="84" :style="{ fill: on2 ? V : N }" />
    <text v-for="(l, i) in t.right.lines" :key="i" x="540" :y="238 + i * 27" :style="{ fontSize: '19px', fontWeight: on2 ? 700 : 400, fill: on2 ? V : N, transition: 'fill 0.4s' }">{{ l }}</text>

    <!-- 1 · by exact words: the wrong page comes back -->
    <DgStep :at="1" after="done">
      <DgArrow d="M298 140 C 380 140, 420 74, 510 74" :tone="now(1) ? 'navy' : 'grey'" />
      <text x="300" y="60" class="dg-cap" :style="{ fill: now(1) ? C : undefined }">{{ t.words }}</text>
      <text x="868" y="136" text-anchor="end" :style="{ fontSize: '15px', fontWeight: 700, fill: now(1) ? C : G }">{{ t.wrong.count }}</text>
      <text x="868" y="308" text-anchor="end" :style="{ fontSize: '15px', fontWeight: 700, fill: G }">{{ t.right.count }}</text>
    </DgStep>

    <!-- 2 · by meaning: the page that answers comes back -->
    <DgStep :at="2">
      <DgArrow d="M298 180 C 380 180, 420 246, 510 246" :tone="now(2) ? 'violet' : 'navy'" />
      <text x="300" y="274" class="dg-cap" :class="{ 'dg-violet': now(2) }">{{ t.meaning }}</text>
    </DgStep>
  </svg>
</template>
