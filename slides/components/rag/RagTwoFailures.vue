<!-- RAG, "A useful version is hard". Draws the slide, with the grey pipeline (RagPipe, bare) over it; the words come from the page's frontmatter `diagram:`.
  Clicks: 0 the visa question and its wrong answer (grey from click 1), 1 the itinerary question: one search, an empty itinerary (grey from click 2), 2 the two challenges (the pipeline's half caps turn violet).
  diagram: visa { question, passages: [3, the near miss first], answer }, itinerary { question: [2], note, passages: [3], card, row }, challenges. -->
<script setup lang="ts">
import { useDg } from '../../composables/useDg'
const { t, clicks, past } = useDg()
</script>

<template>
  <div style="position: relative">
    <svg class="dg" viewBox="0 0 868 380">
      <g :class="{ 'ix-done': past(0) }">
        <DgTag :x="0" :y="206" :w="340" :h="32" :rx="6" :px="18" :lines="t.visa.question" />
        <rect x="0" y="246" width="320" height="24" rx="4" :style="{ fill: '#fff', stroke: past(0) ? '#b4b2c6' : '#543edc', strokeWidth: 2 }" />
        <text x="12" y="263" style="font-size:14px">{{ t.visa.passages[0] }}</text>
        <g :style="{ fill: '#fff', stroke: past(0) ? '#b4b2c6' : '#080635', strokeWidth: 1.5 }">
          <rect x="0" y="276" width="320" height="24" rx="4" /><rect x="0" y="306" width="320" height="24" rx="4" />
        </g>
        <text v-for="(l, i) in t.visa.passages.slice(1)" :key="i" x="12" :y="293 + i * 30" style="font-size:14px">{{ l }}</text>
        <DgSlab :x="0" :y="338" :w="320" :h="32" :rx="6" :label="t.visa.answer" tone="paper" anchor="start" :px="14" bold />
      </g>
      <DgStep :at="1" after="done" v-slot="{ past: done }">
        <DgTag :x="388" :y="206" :w="312" :h="50" :rx="6" :px="18" :lh="20" :lines="t.itinerary.question" />
        <text x="388" y="280" class="dg-note">{{ t.itinerary.note }}</text>
        <g :style="{ fill: '#fff', stroke: done ? '#b4b2c6' : '#080635', strokeWidth: 1.5 }">
          <rect v-for="i in 3" :key="i" x="388" :y="262 + i * 28" width="186" height="22" rx="4" />
        </g>
        <text v-for="(l, i) in t.itinerary.passages" :key="i" x="400" :y="306 + i * 28" style="font-size:14px">{{ l }}</text>
        <rect x="588" y="270" width="280" height="92" rx="10" class="ix-card" />
        <text x="610" y="300" class="dg-cap">{{ t.itinerary.card }}</text>
        <text x="610" y="336">{{ t.itinerary.row }}</text>
        <path d="M702 332 H828" class="dg-line g dash" />
      </DgStep>
      <DgStep :at="2" :cap="t.challenges" :cx="0" :cy="12" />
    </svg>
    <div style="position: absolute; left: 228px; top: 0; width: 640px"><RagPipe grey bare :halves="clicks >= 2 ? 'violet' : false" /></div>
  </div>
</template>
