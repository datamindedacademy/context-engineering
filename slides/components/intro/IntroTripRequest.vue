<!-- Introduction, the running example ("A trip request"). Draws the slide; the words come from the page's frontmatter `diagram:`.
  Clicks: 1 the empty itinerary card (cap violet), 2 what it must fit (grey once said), 3 the trip planner between the request and the card.
  diagram: pill, traveller, request: [2], card { cap, rows: [6], total }, fit { cap, tags: [3], note }, planner, plannerNote.
  The request tag comes from IntroRequest (grey from click 1). The card is drawn here, not with DgItinerary: its lines are grey dashes and its cap turns violet. -->
<script setup lang="ts">
import { useDg } from '../../composables/useDg'
const { t, clicks } = useDg()
// the three "must fit" tags: x and width
const FIT = [{ x: 90, w: 104 }, { x: 206, w: 142 }, { x: 360, w: 120 }]
</script>

<template>
  <svg class="dg" viewBox="0 0 868 380">
    <g class="ix-pill"><rect x="784" y="0" width="84" height="24" rx="12" /><text x="826" y="16" text-anchor="middle">{{ t.pill }}</text></g>
    <IxGlyph kind="head" :x="44" :y="110" :s="1.8" />
    <text x="44" y="154" text-anchor="middle" class="dg-note">{{ t.traveller }}</text>
    <IntroRequest :done="clicks > 0" />

    <DgStep :at="1">
      <g transform="translate(603 40) scale(0.94) translate(-550 -40)">
        <rect x="550" y="40" width="280" height="300" rx="10" class="ix-card" />
        <text x="572" y="70" :class="clicks === 1 ? 'dg-cap dg-violet' : 'dg-cap'">{{ t.card.cap }}</text>
        <g>
          <text v-for="(l, i) in t.card.rows" :key="i" x="572" :y="106 + i * 32">{{ l }}</text>
          <text x="572" y="320">{{ t.card.total }}</text>
        </g>
        <path d="M572 290 H808" class="dg-line g" />
        <g class="dg-line g dash">
          <path v-for="i in 6" :key="i" :d="`M664 ${70 + i * 32} H790`" />
          <path d="M664 316 H790" />
        </g>
      </g>
    </DgStep>

    <DgStep :at="2" :cap="t.fit.cap" :cx="90" :cy="208" after="done">
      <DgTag v-for="(b, i) in FIT" :key="i" :x="b.x" :y="222" :w="b.w" :h="32" :lines="t.fit.tags[i]" />
      <text x="90" y="284" class="dg-note">{{ t.fit.note }}</text>
    </DgStep>

    <DgStep :at="3">
      <DgArrow d="M486 118 H512" tone="violet" />
      <IxGlyph kind="agent" :x="543" :y="118" :s="2.2" />
      <DgArrow d="M572 118 H598" tone="violet" />
      <text x="543" y="172" text-anchor="middle" class="dg-b dg-violet">{{ t.planner }}</text>
      <text x="543" y="192" text-anchor="middle" class="dg-note">{{ t.plannerNote }}</text>
    </DgStep>
  </svg>
</template>
