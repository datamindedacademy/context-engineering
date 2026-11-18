<!-- Skills, scripts ("The total is wrong"). Draws the slide; the words come from the page's frontmatter `diagram:`.
  The first trip's itinerary (DgItinerary, grey): its six cost lines. Clicks: 1 the six lines slide right into one bar, the total cost of the itinerary;
  2 the shorter bar the model wrote, with a dashed line from the total, and the total row turns violet (the first bar turns grey).
  diagram: trip (the note over the card), card { rows: [6 labels: flights, hotel, 4 days], total, budget (the total value) }, sum, wrote, wroteNote. -->
<script setup lang="ts">
import { computed } from 'vue'
import { useDg } from '../../composables/useDg'
const { t, clicks } = useDg()
// the six cost lines on the card: their y (in the slide), length, and the x shift that lines them up in one bar at y 150
const BARS = [{ y: 102, l: 84, dx: 276 }, { y: 134, l: 126, dx: 360 }, { y: 166, l: 45, dx: 486 }, { y: 198, l: 34, dx: 531 }, { y: 230, l: 56, dx: 565 }, { y: 262, l: 28, dx: 621 }]
const rows = computed(() => (t.value.card?.rows ?? []).map((label: string, i: number) => ({ label, line: BARS[i].l })))
const total = computed(() => ({ label: t.value.card?.total, value: t.value.card?.budget, hi: clicks.value >= 2 ? 'value' as const : undefined }))
</script>

<template>
  <svg class="dg" viewBox="0 0 868 380">
    <text x="40" y="30" class="dg-note">{{ t.trip }}</text>
    <g class="ix-done">
      <DgItinerary :x="40" :y="40" :rows="rows" :total="total" muted />
    </g>
    <path v-for="(b, i) in BARS" :key="b.y" :d="`M154 ${b.y} h${b.l}`" :style="{ fill: 'none', stroke: clicks >= 2 ? '#b4b2c6' : '#543edc', strokeWidth: clicks >= 1 ? 12 : 2, opacity: clicks >= 1 ? 1 : 0, transform: clicks >= 1 ? `translate(${b.dx + i * 4}px, ${150 - b.y}px)` : 'none', transition: 'transform 0.9s, stroke-width 0.9s, opacity 0.3s, stroke 0.4s' }" />
    <g v-click="1">
      <text x="430" y="128" class="dg-b" style="font-size:17px" :style="{ fill: clicks >= 2 ? '#8a88a3' : '#543edc' }">{{ t.sum }}</text>
    </g>
    <g v-click="2">
      <path d="M300 316 C 380 316, 380 236, 424 236" class="dg-line v dash" />
      <path d="M430 236 H710" style="fill:none;stroke:#543edc;stroke-width:12" />
      <text x="430" y="214" class="dg-b dg-violet" style="font-size:17px">{{ t.wrote }}</text>
      <text x="430" y="270" class="dg-note">{{ t.wroteNote }}</text>
    </g>
  </svg>
</template>
