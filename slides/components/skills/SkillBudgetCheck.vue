<!-- Skills, scripts ("The budget check"). Draws the slide; the words come from the page's frontmatter `diagram:`.
  trip.md goes into budget_check.py, left of the context window (seven grey slabs, bottom up).
  Clicks: 1 the call from the window to the script, 2 the dashed frame: the script stays outside, 3 the result comes into the window (one small slab),
  4 the itinerary with the total added up in code. The part of the current click is violet, grey once the next one is said.
  diagram: doc, script, window, items: [7, bottom up], run { call, note }, outside { cap, note }, result { lines: [2], note },
  card { rows: [6 labels: flights, hotel, 4 days], total, value }, from. -->
<script setup lang="ts">
import { computed } from 'vue'
import { useDg } from '../../composables/useDg'
const { t, clicks } = useDg()
// the window's slabs, bottom up: y and height
const ITEMS = [{ y: 302, h: 26 }, { y: 278, h: 20 }, { y: 254, h: 20 }, { y: 230, h: 20 }, { y: 206, h: 20 }, { y: 162, h: 40 }, { y: 122, h: 36 }]
const LINES = [60, 90, 32, 24, 40, 20]
const rows = computed(() => (t.value.card?.rows ?? []).map((label: string, i: number) => ({ label, line: LINES[i] })))
const total = computed(() => ({ label: t.value.card?.total, value: t.value.card?.value, hi: true }))
</script>

<template>
  <svg class="dg" viewBox="0 0 868 380">
    <IxGlyph kind="doc" :x="36" :y="100" :s="1.4" />
    <text x="36" y="142" text-anchor="middle" class="dg-b" style="font-size:14px">{{ t.doc }}</text>
    <DgArrow d="M58 106 H90" />
    <DgSlab :x="96" :y="88" :w="130" :h="36" :rx="6" :label="t.script" :size="14" />
    <text x="376" y="30" text-anchor="middle" class="dg-cap">{{ t.window }}</text>
    <rect x="286" y="40" width="180" height="300" rx="12" class="dg-window" />
    <DgSlab v-for="(b, i) in ITEMS" :key="i" :x="298" :y="b.y" :w="156" :h="b.h" :label="t.items?.[i]" :size="14" tone="soft" />
    <g v-click="1">
      <DgArrow d="M284 190 H180 Q161 190 161 172 V130" :tone="clicks === 1 ? 'navy' : 'grey'" />
      <text x="60" y="216" class="dg-b" :style="{ fill: clicks === 1 ? '#543edc' : '#8a88a3', transition: 'fill 0.4s' }">{{ t.run?.call }}</text>
      <text x="60" y="238" class="dg-note">{{ t.run?.note }}</text>
    </g>
    <DgStep :at="2" :cap="t.outside?.cap" :cx="2" :cy="46">
      <rect x="2" y="60" width="234" height="94" rx="12" class="dg-frame" />
      <text x="142" y="46" class="dg-note">{{ t.outside?.note }}</text>
    </DgStep>
    <g v-click="3">
      <DgArrow d="M228 108 H294" :tone="clicks === 3 ? 'violet' : 'grey'" />
      <DgSlab :x="298" :y="98" :w="156" :h="20" :tone="clicks === 3 ? 'violet' : 'soft'" />
      <path d="M460 108 H474" class="dg-line g" />
      <text v-for="(l, i) in t.result?.lines" :key="i" x="482" :y="104 + i * 20" class="dg-b" :style="{ fill: clicks === 3 ? '#543edc' : '#8a88a3' }">{{ l }}</text>
      <text x="482" y="146" class="dg-note">{{ t.result?.note }}</text>
    </g>
    <g v-click="4">
      <g class="ix-done">
        <DgItinerary :x="644" :y="50" :s="0.8" :rows="rows" :total="total" muted />
      </g>
      <text x="644" y="322" class="dg-b dg-violet">{{ t.from }}</text>
    </g>
  </svg>
</template>
