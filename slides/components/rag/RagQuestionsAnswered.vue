<!-- RAG, in the agent ("The two questions, answered"). Draws the slide; the words come from the page's frontmatter `diagram:`.
  Clicks: 1 the visa answer with its two sources, 2 the itinerary with the area from the last Lisbon trip.
  diagram: planner, tools: [4], search, traveller, visa: [2], itinerary: [2], answer: [2], sources: [2], tripFile,
    card { rows: [6 labels: flights, hotel, 4 days], area (the hotel value), total }.
  The header, the search tool tag, traveller and question tags come from RagPlanner (grey: a callback of the first slide). -->
<script setup lang="ts">
import { computed } from 'vue'
import { useDg } from '../../composables/useDg'
const { t, clicks } = useDg()
// the itinerary: hotel gets the area in violet, the other rows a navy dash of fixed width
const DASH = [60, 0, 32, 24, 40, 20]
const rows = computed(() => (t.value.card?.rows ?? []).map((label: string, i: number) =>
  i === 1 ? { label, value: t.value.card.area, hi: true } : { label, line: DASH[i] }))
</script>

<template>
  <svg class="dg" viewBox="0 0 868 380">
    <RagPlanner grey search :search-hi="!clicks" visa-done itin-done />

    <DgStep :at="1">
      <rect x="90" y="186" width="410" height="76" rx="8" style="fill:#fff;stroke:#b4b2c6;stroke-width:1.5" />
      <g :style="{ fill: clicks > 1 ? '#080635' : '#543edc', transition: 'fill 0.4s' }">
        <text v-for="(l, i) in t.answer" :key="i" x="104" :y="207 + i * 21" class="dg-b" style="fill:inherit">{{ l }}</text>
      </g>
      <g style="fill:#f3f3f7;stroke:#b4b2c6;stroke-width:1.2"><rect x="104" y="236" width="128" height="20" rx="4" /><rect x="240" y="236" width="168" height="20" rx="4" /></g>
      <text x="168" y="250" text-anchor="middle" class="dg-note" style="font-size:13px">{{ t.sources[0] }}</text>
      <text x="324" y="250" text-anchor="middle" class="dg-note" style="font-size:13px">{{ t.sources[1] }}</text>
    </DgStep>

    <DgStep :at="2">
      <DgArrow d="M490 298 C 540 298, 560 158, 616 158" tone="violet" :width="1.5" :head="false" />
      <DgItinerary :x="606" :y="84" :s="0.8" :size="16" :rows="rows" :total="{ label: t.card.total, line: 46 }" />
      <rect x="606" y="332" width="224" height="24" rx="4" class="ix-tag" /><rect x="606" y="332" width="4" height="24" class="ix-bar" />
      <text x="620" y="349" class="dg-note">{{ t.tripFile }}</text>
    </DgStep>
  </svg>
</template>
