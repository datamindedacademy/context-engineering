<!-- RAG, Extras, "Check the draft against its passages". The cracked vacuum ticket: a draft reply of two claims on the left, the passage behind each claim on the right; a claim the passages do not support sends the agent to search again.
  State 01: the ticket (grey serif, top left) and under it the draft: two claims, serif, in tags. Clicks: 1 the first claim's source: an arrow to a passage (white box, navy outline) and a navy tick; 2 the second claim: a dashed grey arrow to a dashed coral box (what the passage limits, and the fact that breaks it) and a coral cross, and the claim's text turns coral; 3 SEARCH AGAIN: a violet arrow from the coral box back to the left, to a new query (a tag, bottom left), an arrow to the passage it finds (violet, bottom right) and under it the reply that follows (violet); the first claim's tick turns grey.
  diagram: ticket { cap, lines: [2 lines] }, draft { cap, claims: [2 claims] }, source { cap, found: [2 lines], none: [2 lines] }, again { cap, query, found: [2 lines], fix }. -->
<script setup lang="ts">
import { computed } from 'vue'
import { useDg } from '../../composables/useDg'
const { t, clicks, now, past } = useDg()
const on = (n: number) => now(n) || past(n)
const ROW = [110, 166]
const none = computed(() => [].concat(t.value.source.none))
</script>

<template>
  <svg class="dg" viewBox="0 0 868 322">
    <text x="0" y="14" class="dg-cap">{{ t.ticket.cap }}</text>
    <text v-for="(l, j) in t.ticket.lines" :key="j" x="0" :y="42 + j * 24" class="dg-serif" style="font-size:18px; fill:#8a88a3">{{ l }}</text>

    <text x="0" y="104" class="dg-cap">{{ t.draft.cap }}</text>
    <g v-for="(c, i) in t.draft.claims" :key="i">
      <rect x="0" :y="ROW[i]" width="384" height="44" rx="5" class="ix-tag" />
      <rect x="0" :y="ROW[i]" width="4" height="44" class="ix-bar" style="fill:#080635" />
      <text x="18" :y="ROW[i] + 29" class="dg-serif" :style="{ fontSize: '19px', fill: i === 1 && on(2) ? '#c2412a' : '#080635', transition: 'fill 0.4s' }">{{ c }}</text>
    </g>

    <DgStep :at="1" :cap="t.source.cap" :cx="470" :cy="104">
      <DgArrow d="M392 132 H462" :tone="now(1) ? 'violet' : 'navy'" />
      <DgSlab :x="470" :y="110" :w="340" :h="44" tone="ink" :label="t.source.found" :size="15" :lh="19" anchor="start" />
      <path d="M828 132 l7 7 l14 -17" :style="{ fill: 'none', stroke: clicks >= 3 ? '#b4b2c6' : '#080635', strokeWidth: 3, strokeLinecap: 'round', strokeLinejoin: 'round', transition: 'stroke 0.4s' }" />
    </DgStep>

    <DgStep :at="2">
      <DgArrow d="M392 188 H462" tone="grey" dash />
      <rect x="470" y="166" width="340" height="44" rx="5" style="fill:#fff; stroke:#c2412a; stroke-width:1.5; stroke-dasharray:6 4" />
      <text v-for="(l, j) in none" :key="j" x="484" :y="184 + j * 18" class="dg-b" style="font-size:14px; fill:#c2412a">{{ l }}</text>
      <path d="M830 180 l16 16 M846 180 l-16 16" style="stroke:#c2412a; stroke-width:3; stroke-linecap:round" />
    </DgStep>

    <DgStep :at="3" :cap="t.again.cap" :cx="0" :cy="240">
      <DgArrow d="M640 212 V226 H200 V244" :tone="now(3) ? 'violet' : 'navy'" />
      <DgTag :x="0" :y="248" :w="384" :h="40" :lines="t.again.query" :size="16" bar="navy" />
      <DgArrow d="M392 268 H462" :tone="now(3) ? 'violet' : 'navy'" />
      <DgSlab :x="470" :y="244" :w="340" :h="48" :tone="now(3) ? 'violet' : 'navy'" :label="t.again.found" :size="15" :lh="19" anchor="start" />
      <text x="470" y="316" class="dg-b" style="font-size:15px; fill:#543edc">{{ t.again.fix }}</text>
    </DgStep>
  </svg>
</template>
