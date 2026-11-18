<!-- RAG, course close ("Right information, right time, right amount"). Draws the slide; the words come from the page's frontmatter `diagram:`.
  Clicks: 1 right information (the hotel row, from the last trip file), 2 right time (the planning skill searches first), 3 right amount (flights, hotel and the total).
  Each rule turns grey once the next one is said.
  diagram: traveller, request: [2 lines], cap, rules: [3 x { head, text }], card { rows: [6 labels: flights, hotel, 4 days], area (the hotel value), total, totalValue }, tripFile, skill. -->
<script setup lang="ts">
import { computed } from 'vue'
import { useDg } from '../../composables/useDg'
const { t, clicks } = useDg()
// the itinerary in grey; click 1 lights the hotel, click 3 lights flights, hotel and the total
const DASH = [60, 0, 32, 24, 40, 20]
const rows = computed(() => (t.value.card?.rows ?? []).map((label: string, i: number) =>
  i === 1 ? { label, value: t.value.card.area, hi: clicks.value === 1 || clicks.value === 3 }
    : { label, line: DASH[i], hi: i === 0 && clicks.value === 3 }))
const total = computed(() => ({ label: t.value.card?.total, value: t.value.card?.totalValue, bold: true, hi: clicks.value === 3 ? 'value' as const : false }))
</script>

<template>
  <svg class="dg" viewBox="0 0 868 380">
    <IxGlyph kind="head" tone="grey" :x="44" :y="90" :s="1.8" />
    <text x="44" y="134" text-anchor="middle" class="dg-note">{{ t.traveller }}</text>
    <g class="ix-done">
      <DgTag :x="90" :y="56" :w="390" :h="84" :rx="8" :lines="t.request" :size="20" :lh="30" :px="22" serif :bold="false" />
    </g>
    <text x="0" y="200" class="dg-cap">{{ t.cap }}</text>
    <DgStep v-for="(r, i) in t.rules" :key="i" :at="i + 1" :after="i < 2 ? 'done' : 'none'">
      <text x="0" :y="236 + i * 40" class="dg-violet" style="font-size:17px"><tspan class="dg-b">{{ r.head }}</tspan> {{ r.text }}</text>
    </DgStep>

    <DgItinerary :x="550" :y="40" muted :rows="rows" :total="total" />

    <DgStep :at="1">
      <rect x="372" y="150" width="170" height="22" rx="4" class="ix-tag" />
      <text x="457" y="166" text-anchor="middle" class="dg-note" style="font-size:13px">{{ t.tripFile }}</text>
      <path d="M542 161 L566 136" class="dg-line g" />
    </DgStep>
    <DgStep :at="2">
      <rect x="372" y="180" width="170" height="22" rx="4" :style="{ fill: clicks === 2 ? '#ece9fc' : '#f3f3f7', transition: 'fill 0.4s' }" />
      <text x="457" y="196" text-anchor="middle" class="dg-b" :style="{ fill: clicks === 2 ? '#543edc' : '#8a88a3', fontSize: '13px' }">{{ t.skill }}</text>
      <path d="M542 191 L566 140" class="dg-line g" />
    </DgStep>
  </svg>
</template>
