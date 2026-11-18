<!-- RAG, the problem ("Two questions the trip planner can't answer"). Draws the slide; the words come from the page's frontmatter `diagram:`.
  Clicks: 1 the visa question and its general guess, 2 the two visa documents, 3 the itinerary question and the past trips, 4 the two limits.
  diagram: pill, planner, tools: [4], traveller, visa: [2], guess: [2], guessNote, visaDocs: [2], unseen, itinerary: [2], pastTrips, limits: [2].
  The header, traveller and question tags come from RagPlanner. -->
<script setup lang="ts">
import { useDg } from '../../composables/useDg'
const { t, clicks } = useDg()
</script>

<template>
  <svg class="dg" viewBox="0 0 868 380">
    <g class="ix-pill"><rect x="784" y="0" width="84" height="24" rx="12" /><text x="826" y="16" text-anchor="middle">{{ t.pill }}</text></g>
    <RagPlanner :visa-at="1" :visa-done="clicks > 2" :itin-at="3" :itin-done="clicks > 3" />

    <DgStep :at="1">
      <g :class="{ 'ix-done': clicks > 2 }">
        <rect x="90" y="186" width="400" height="52" rx="8" style="fill:#fff;stroke:#b4b2c6;stroke-width:1.5" />
        <text v-for="(l, i) in t.guess" :key="i" x="112" :y="208 + i * 21">{{ l }}</text>
        <text x="90" y="256" class="dg-note">{{ t.guessNote }}</text>
      </g>
    </DgStep>

    <DgStep :at="2">
      <IxGlyph v-for="(y, i) in [138, 184]" :key="i" kind="doc" :tone="clicks > 2 ? 'grey' : 'navy'" :x="578" :y="y" :s="1.5" />
      <g :class="{ 'ix-done': clicks > 2 }">
        <text v-for="(l, i) in t.visaDocs" :key="i" x="604" :y="144 + i * 46" class="dg-b" style="font-size:17px">{{ l }}</text>
      </g>
      <text x="556" y="230" class="dg-note">{{ t.unseen }}</text>
    </DgStep>

    <DgStep :at="3">
      <g :class="{ 'ix-done': clicks > 3 }">
        <text x="604" y="294" class="dg-b" style="font-size:17px">{{ t.pastTrips }}</text>
      </g>
      <IxGlyph kind="doc" :tone="clicks > 3 ? 'grey' : 'navy'" :x="578" :y="292" :s="1.5" />
      <text x="604" y="316" class="dg-note">{{ t.unseen }}</text>
    </DgStep>

    <DgStep :at="4">
      <DgTag :x="90" :y="342" :w="214" :h="30" :lines="t.limits[0]" />
      <DgTag :x="318" :y="342" :w="164" :h="30" :lines="t.limits[1]" />
    </DgStep>
  </svg>
</template>
