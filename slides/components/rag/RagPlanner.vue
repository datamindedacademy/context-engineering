<!-- RAG: the trip planner header, shared by "Two questions the trip planner can't answer" and "The two questions, answered".
  Draws the planner glyph with its four tool tags, the optional search tool tag, the traveller and the two question tags.
  Words from the page's frontmatter `diagram:`: planner, tools: [4], search (only with `search`), traveller, visa: [2 lines], itinerary: [2 lines].
  Props: grey (planner and traveller glyphs grey, a callback). search: draw the search tool tag; searchHi: its text and bar violet.
  visaAt / itinAt: the click where the traveller with the visa question / the itinerary question appears (0: from the start).
  visaDone / itinDone: that question tag turns grey (ix-done). -->
<script setup lang="ts">
import { useDg } from '../../composables/useDg'
withDefaults(defineProps<{ grey?: boolean, search?: boolean, searchHi?: boolean, visaAt?: number, itinAt?: number, visaDone?: boolean, itinDone?: boolean }>(), { visaAt: 0, itinAt: 0 })
const { t } = useDg()
// the four tool tags: x and width (fixed layout)
const TOOLS = [{ x: 96, w: 190 }, { x: 296, w: 130 }, { x: 436, w: 102 }, { x: 548, w: 124 }]
</script>

<template>
  <g>
    <IxGlyph kind="agent" :tone="grey ? 'grey' : 'navy'" :x="44" :y="56" :s="1.6" />
    <text x="44" y="98" text-anchor="middle" class="dg-note">{{ t.planner }}</text>
    <g class="ix-done">
      <DgTag v-for="(b, i) in TOOLS" :key="i" :x="b.x" :y="40" :w="b.w" :h="30" :lines="t.tools[i]" />
    </g>
    <DgTag v-if="search" :x="96" :y="78" :w="226" :h="30" :lines="t.search" :hi="searchHi" :bar="searchHi ? 'violet' : 'navy'" />
    <DgStep :at="visaAt" :appear="visaAt > 0">
      <IxGlyph kind="head" :tone="grey ? 'grey' : 'navy'" :x="44" :y="150" :s="1.8" />
      <text x="44" y="194" text-anchor="middle" class="dg-note">{{ t.traveller }}</text>
      <g :class="{ 'ix-done': visaDone }">
        <rect x="90" y="122" width="400" height="56" rx="8" class="ix-tag" /><rect x="90" y="122" width="4" height="56" class="ix-bar" />
        <text v-for="(l, i) in t.visa" :key="i" x="112" :y="145 + i * 23" class="dg-b" style="font-size:17px">{{ l }}</text>
      </g>
    </DgStep>
    <DgStep :at="itinAt" :appear="itinAt > 0">
      <g :class="{ 'ix-done': itinDone }">
        <rect x="90" y="270" width="400" height="56" rx="8" class="ix-tag" /><rect x="90" y="270" width="4" height="56" class="ix-bar" />
        <text v-for="(l, i) in t.itinerary" :key="i" x="112" :y="293 + i * 23" class="dg-b" style="font-size:17px">{{ l }}</text>
      </g>
    </DgStep>
  </g>
</template>
