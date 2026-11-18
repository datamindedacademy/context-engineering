<!-- Introduction, the moves in the trip planner ("Shortlist and trip file"). Draws the slide; the words come from the page's frontmatter `diagram:`.
  Left: the window many turns later. Clicks: 1 the two search results shrink to shortlists, the full result goes to a file,
  2 the trip file, 3 its decisions come back into the window, 4 the kept itinerary (the trip file turns grey).
  diagram: window, base: [4, bottom up], result, shortlist, hotels, short: [2], full { label, note }, file { cap, kept, lines: [4] }, back,
  card { rows: [6 labels: flights, hotel, 4 days], kept, total, totalValue }. -->
<script setup lang="ts">
import { computed } from 'vue'
import { useDg } from '../../composables/useDg'
const { t, clicks, now } = useDg()
// the base slabs, bottom up: instructions, tool list, trip request, search_flights
const BASE = [{ y: 310, h: 24 }, { y: 282, h: 24 }, { y: 256, h: 22 }, { y: 234, h: 18, size: 13 }]
// the two search results and the hotel call between them; click 1 shrinks the results to shortlists
const slabs = computed(() => {
  const c = clicks.value, d = t.value
  return [
    { k: 'r1', t: c >= 1 ? d.shortlist : d.result, y: c >= 1 ? 216 : 194, h: c >= 1 ? 14 : 36, v: c === 1 },
    { k: 'h', t: d.hotels, y: c >= 1 ? 194 : 172, h: 18, v: false },
    { k: 'r2', t: c >= 1 ? d.shortlist : d.result, y: c >= 1 ? 176 : 102, h: c >= 1 ? 14 : 66, v: c === 1 },
  ]
})
// the itinerary rows: the dash width of each value
const LINES = [60, 90, 32, 24, 40, 20]
const rows = computed(() => t.value.card.rows.map((label: string, i: number) => ({ label, line: LINES[i] })))
</script>

<template>
  <svg class="dg" viewBox="0 0 868 380">
    <rect x="46" y="30" width="194" height="310" rx="12" class="dg-window" style="stroke:#b4b2c6" />
    <text x="143" y="362" text-anchor="middle" class="dg-cap">{{ t.window }}</text>
    <DgSlab v-for="(l, i) in t.base" :key="i" :x="60" :y="BASE[i].y" :w="166" :h="BASE[i].h" :size="BASE[i].size" :label="l" tone="soft" />
    <g v-for="s in slabs" :key="s.k" :class="s.v ? 'dg-slab-v' : 'dg-slab-s'">
      <rect x="60" width="166" rx="4" :style="{ y: s.y + 'px', height: s.h + 'px', transition: 'y 0.5s, height 0.5s' }" />
      <text x="143" y="0" text-anchor="middle" :style="{ transform: `translateY(${s.y + s.h / 2 + 4.5}px)`, fontSize: s.h < 20 ? '13px' : '15px', transition: 'transform 0.5s' }">{{ s.t }}</text>
    </g>
    <g :class="now(1) ? 'dg-slab-v' : 'dg-slab-s'">
      <rect v-for="i in 7" :key="i" x="60" width="166" rx="2" :style="{ y: (clicks >= 1 ? 176 - 7 * i : 101 - 9 * i) + 'px', height: (clicks >= 1 ? 4 : 6) + 'px', transition: 'y 0.5s, height 0.5s' }" />
    </g>
    <DgStep :at="1">
      <text v-for="(l, i) in t.short" :key="i" x="290" :y="214 + i * 22" class="dg-b" :style="{ fill: now(1) ? '#543edc' : '#8a88a3' }">{{ l }}</text>
      <DgArrow d="M248 226 C 268 226, 266 296, 284 296" :tone="now(1) ? 'violet' : 'grey'" />
      <IxGlyph kind="doc" :tone="now(1) ? 'violet' : 'grey'" :x="306" :y="298" :s="1.6" />
      <text x="334" y="294" class="dg-b" :style="{ fill: now(1) ? '#543edc' : '#8a88a3' }">{{ t.full.label }}</text>
      <text x="334" y="314" class="dg-note">{{ t.full.note }}</text>
    </DgStep>
    <DgStep :at="2">
      <DgArrow v-if="now(2)" d="M248 150 C 266 150, 266 118, 282 118" tone="violet" />
      <text x="290" y="46" :class="clicks >= 2 ? 'dg-cap dg-violet' : 'dg-cap'">{{ clicks >= 4 ? t.file.kept : t.file.cap }}</text>
      <g :style="{ stroke: clicks <= 3 ? '#543edc' : '#b4b2c6', strokeWidth: 2, strokeLinejoin: 'round', transition: 'stroke 0.4s' }">
        <path d="M290 58 H484 L500 74 V176 H290 Z" style="fill:#fff" />
        <path d="M484 58 V74 H500" style="fill:none" />
      </g>
      <g :class="{ 'ix-done': clicks >= 4 }">
        <text x="308" y="84" class="dg-b" :style="{ fill: clicks <= 3 ? '#543edc' : undefined }">{{ t.file.lines[0] }}</text>
        <text x="308" y="112" :style="{ fill: now(3) ? '#8a88a3' : undefined }">{{ t.file.lines[1] }}</text>
        <text x="308" y="138" :class="{ 'dg-b dg-violet': now(3) }">{{ t.file.lines[2] }}</text>
        <text x="308" y="164" :class="{ 'dg-b dg-violet': now(3) }">{{ t.file.lines[3] }}</text>
      </g>
    </DgStep>
    <DgStep :at="3">
      <DgArrow d="M286 90 C 262 90, 258 115, 232 115" :tone="now(3) ? 'violet' : 'grey'" />
      <g :class="now(3) ? 'dg-slab-v' : 'dg-slab-s'"><rect x="60" y="107" width="166" height="16" rx="4" /><text x="143" y="119.5" text-anchor="middle" style="font-size:13px">{{ t.back }}</text></g>
    </DgStep>
    <DgStep :at="4">
      <DgItinerary :x="550" :y="40" :rows="rows" :total="{ label: t.card.total, value: t.card.totalValue, hi: 'value' }" />
      <text x="808" y="70" text-anchor="end" class="dg-cap dg-violet">{{ t.card.kept }}</text>
    </DgStep>
  </svg>
</template>
